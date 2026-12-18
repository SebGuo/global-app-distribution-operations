"""Build an offline, self-contained view of the SQLite funnel output."""
import csv
import json
from analyse import ROOT

TEMPLATE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>App distribution | Channel performance</title>
<style>
*{box-sizing:border-box}body{background:#f4f6f7;color:#132e42;font:16px/1.5 system-ui;margin:auto;max-width:980px;padding:4vw}
small{font-weight:700;letter-spacing:1.6px;color:#09685f}h1{font-size:clamp(28px,5vw,47px);letter-spacing:-.04em;margin:10px 0}
section{background:white;border:1px solid #dfe6ea;padding:24px;border-radius:16px;margin:20px 0}
select{font:inherit;border:1px solid #aebdc6;color:inherit;background:white;padding:8px;border-radius:8px;margin:5px 12px 5px 0}
#metrics{display:flex;flex-wrap:wrap;gap:32px}strong{display:block;font-size:30px}
.row{display:grid;grid-template-columns:100px auto 68px;align-items:center;margin:20px 0;text-transform:capitalize}
.track{background:#edf1f3;border-radius:5px}i{display:block;background:#087d72;height:19px;border-radius:5px}
b{text-align:right}footer{color:#486174;font-size:14px}h2{font-size:20px}p{max-width:70ch}
</style>
<small>PRODUCT OPERATIONS &nbsp; / &nbsp; SYNTHETIC DATA</small>
<h1>Where do visitors drop out?</h1>
<p>Compare clicks with matched first opens within 24 hours. Every platform and channel pair starts with 500 simulated visits.</p>
<label>Platform <select id="device"><option>All</option><option>Android</option><option>iOS</option></select></label>
<label>Measure <select id="measure"><option>First opens per visit</option><option>Clicks per visit</option><option>First opens per click</option></select></label>
<section id="metrics"></section>
<section><h2 id="heading"></h2><div id="chart"></div><p id="note" aria-live="polite"></p></section>
<footer>Sebastian Guo · Illustrative analysis only. A missing first open may reflect lost attribution. Channel differences do not establish causality.</footer>
<script>
const data=DATA_ROWS, el=id=>document.getElementById(id);
function draw(){
 const rows=data.filter(r=>el('device').value==='All'||r.platform===el('device').value);
 const sums=group=>['visits','clicks','first_opens'].map(k=>group.reduce((a,r)=>a+Number(r[k]),0));
 const [v,c,o]=sums(rows), pct=x=>(100*x).toFixed(1)+'%';
 el('metrics').innerHTML=['Visits','Clicks','First opens','Opens / visit'].map((l,i)=>'<div>'+l+'<strong>'+[v,c,o,pct(o/v)][i]+'</strong></div>').join('');
 const index=el('measure').selectedIndex;
 const values=[...new Set(rows.map(r=>r.channel))].map(name=>{
  const [a,b,d]=sums(rows.filter(r=>r.channel===name));
  return [name,[d/a,b/a,d/b][index]];
 }).sort((a,b)=>b[1]-a[1]);
 el('heading').textContent=el('measure').value+' · 0–100%';
 el('chart').innerHTML=values.map(([name,x])=>'<div class="row">'+name+'<div class="track"><i style="width:'+pct(x)+'"></i></div><b>'+pct(x)+'</b></div>').join('');
 el('note').textContent=index===1?'Community leads on clicks. Switch to first opens per visit to see whether that lead holds.':'Website traffic leads on this measure. Check attribution through the store handoff before changing channel budgets.';
}
el('device').onchange=el('measure').onchange=draw;draw();
</script></html>"""


def build():
    with (ROOT / 'results/funnel.csv').open() as source:
        rows = list(csv.DictReader(source))
    output = ROOT / 'results/app-distribution.html'
    output.write_text(TEMPLATE.replace('DATA_ROWS', json.dumps(rows)))
    return output


if __name__ == '__main__':
    print(build())
