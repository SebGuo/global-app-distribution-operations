"""Generate one static, offline-capable page from aggregate rows only."""
from pathlib import Path
from analyse import campaigns
import json

root = Path(__file__).resolve().parent
page = (root / 'view.html').read_text()
data = (root / 'results/funnel.csv').read_text()
assert '<' not in data and len(data.splitlines()) == 5153
page = page.replace('__DATA__', data.strip()).replace('__WINDOWS__',json.dumps(campaigns))
(root / 'docs').mkdir(exist_ok=True)
(root / 'docs/index.html').write_text(page)
