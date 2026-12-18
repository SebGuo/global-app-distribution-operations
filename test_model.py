"""Cross-check the exported dashboard against the source ledger independently."""
import csv
from collections import Counter
from datetime import date
from analyse import ROOT, read, campaigns

data = (ROOT/'results/funnel.csv').read_text()
assert data.strip() in (ROOT/'docs/index.html').read_text()
rows = list(read('results/funnel.csv'))
assert len(set(tuple(r.values())[:4] for r in rows)) == len(rows) == 5152
total = Counter()
days = Counter()
monthly = Counter()
for r in rows:
    values = {k:int(v or 0) for k,v in list(r.items())[4:]}
    total.update(values)
    days[r['date']] += values['visits']
    monthly[r['date'][:7], r['channel']] += values['eligible_paid']
    assert bool(r['opens']) == (r['device'] != 'N/A') == (r['route']=='App')
    assert values['eligible_paid'] <= min(values['paid'],values['eligible'])
    assert values['eligible'] <= values['registrations']
assert monthly == {(r['month'],r['channel']):int(r['ft']) for r in read('reference.csv')}
account_ids = {a['user_id'] for a in read('inputs/accounts.csv')}
assert len(account_ids) == total['registrations'] == 12023
for kind,stage in [('kyc','kyc'),('deposit','deposits'),('trade','paid'),('waived','waived')]:
    users = {e['user_id'] for e in read('inputs/activity.csv') if e['kind']==kind}
    assert users <= account_ids
    if kind=='waived':
        assert len(users-paid)==369
    else:
        assert len(users)==total[stage]
        if kind=='trade':
            paid=users
assert len(days)==184
for segment in ('Weekend','Weekday','Campaign'):
    sample=[]
    for d,v in days.items():
        event=any(a<=d[5:]<=b for a,b in campaigns)
        label='Campaign' if event else 'Weekend' if date.fromisoformat(d).weekday()>=5 else 'Weekday'
        if label==segment:
            sample.append(v)
    print(segment,len(sample),round(sum(sample)/len(sample),1))
print(total)
