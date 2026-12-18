"""Reproduce the UK cohorts and backfill synthetic pre-registration funnels."""
import csv
import random
import sqlite3
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
rng = random.Random(20251231)
# App share, website share, iOS share, relative traffic multiplier
weights = {
    'Direct': (.32, .62, .60, .85), 'Organic': (.43, .52, .55, 1.07),
    'Paid search': (.39, .56, .56, 1.14), 'Paid social': (.72, .21, .48, 1.55),
    'Referral': (.62, .25, .53, .88), 'KOL': (.68, .20, .45, 1.28),
    'BD': (.26, .24, .58, .81)
}
campaigns = [('08-11','08-16'), ('10-06','10-10'), ('11-24','11-30')]


def read(name):
    with (ROOT / name).open() as f:
        yield from csv.DictReader(f)


def assign(a):
    path = urlsplit(a['path']).path.rstrip('/')
    channel = {'Creators':'KOL','Partners':'BD'}.get(a['source'], a['source'])
    if path in ('/mexc-uk','/mexcuk','/mexc-ukgb'):
        assert channel == 'Referral'
        channel = 'Direct'
    ok = a['abuse']=='clear' and (a['vpn']=='0' or a['recheck']=='passed')
    app, web, ios, _ = weights[channel]
    route = rng.choices(['App','Website','Other'],[app,web,1-app-web])[0]
    device = 'N/A'
    if route == 'App':
        device = 'iOS' if rng.random()<ios else 'Android'
    return int(a['user_id']), a['signup'], channel, ok, route, device


def upstream(day, channel, route, device, n):
    weekend = date.fromisoformat(day).weekday() >= 5
    campaign = any(a<=day[5:]<=b for a,b in campaigns)
    volume = weights[channel][3] * (1.22 if weekend else 1)
    volume *= (1.64 if campaign else 1) * rng.uniform(.78,1.22)
    # Reverse simulation. Non-converters add traffic even in zero-signup cells.
    def losses(rate):
        return sum(rng.random()<.5 for _ in range(round(2*rate*volume*(n+.45))))
    if route == 'App':
        opened = n + losses(1.05)
        clicks = opened + losses(1.85 if device=='iOS' else 1.25)
        return clicks + losses(2.4), clicks, opened
    return n + losses(2.9 if route=='Website' else 1.6), None, None


def build():
    rng.seed(20251231)
    db = sqlite3.connect(':memory:')
    db.executescript('''CREATE TABLE accounts(id INTEGER PRIMARY KEY,signup,channel,ok,route,device);
    CREATE TABLE events(eid INTEGER PRIMARY KEY,id INTEGER,kind,day);
    CREATE INDEX idx ON events(id,kind,day);''')
    db.executemany('INSERT INTO accounts VALUES(?,?,?,?,?,?)',
                   map(assign,read('inputs/accounts.csv')))
    db.executemany('INSERT INTO events VALUES(?,?,?,?)',
                   ((e['event_id'],int(e['user_id']),e['kind'],e['day'])
                    for e in read('inputs/activity.csv')))
    db.executescript((ROOT/'sql/funnel.sql').read_text())
    issues = db.execute((ROOT/'sql/audit.sql').read_text()).fetchall()
    if issues:
        raise ValueError(f'Account-level reconciliation failed: {issues}')
    actual = {(m,c):list(values) for m,c,*values in db.execute("""
        SELECT substr(signup,1,7),channel,count(*),count(verified),count(funded),count(paid)
        FROM cohorts WHERE ok GROUP BY 1,2""")}
    expected = {(r['month'],r['channel']):[int(r[k]) for k in ('n','kyc','funded','ft')]
                for r in read('reference.csv')}
    assert actual == expected and len(actual)==42
    totals = db.execute('SELECT count(*),count(distinct id),count(paid),sum(ok),sum(ok AND paid IS NOT NULL) FROM cohorts').fetchone()
    assert totals == (12023,12023,4211,11582,4064), totals
    base = {tuple(r[:4]):r[4:] for r in db.execute('SELECT * FROM breakdown')}
    rows = []
    for day, in db.execute('SELECT DISTINCT signup FROM cohorts ORDER BY signup'):
        for channel in weights:
            for route, device in [('App','Android'),('App','iOS'),('Website','N/A'),('Other','N/A')]:
                key = day,channel,route,device
                counts = base.get(key,(0,)*6)
                traffic = upstream(*key,counts[0])
                seq = [v for v in traffic if v is not None]+list(counts[:4])
                assert seq==sorted(seq,reverse=True)
                rows.append((*key,*traffic,*counts))
    assert len(rows)==184*28 and sum(r[7] for r in rows)==12023
    with (ROOT/'results/funnel.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('date channel route device visits clicks opens registrations kyc deposits paid eligible eligible_paid'.split())
        w.writerows(rows)
    print('42 cohort checks passed', totals)
    for route in ['App','Website','Other','All']:
        print(route,[sum(r[i] or 0 for r in rows if route in (r[2],'All')) for i in range(4,13)])


if __name__=='__main__':
    build()
