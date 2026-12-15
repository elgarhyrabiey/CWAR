"""Rebuild README.md so the repo front page shows the latest CWAR report.
usage: python3 tools/make_readme.py DDMonYYYY   (run from the repo root, e.g. 15Dec2026)"""
import sys, datetime
tag = sys.argv[1]; d = datetime.datetime.strptime(tag, '%d%b%Y').strftime('%d-%b-%Y')
t = open(f'CHANGES-{tag}.md', encoding='utf8').read()
body = t.split('## All cell changes')[0].split('\n', 1)[1].strip()
import glob as _gg, os as _oo
_w = sorted(_gg.glob(_oo.path.join(_oo.path.dirname(_oo.path.abspath(__file__)), '..', f'CWAR-{tag}-R*.xlsx')))
wbk = _oo.path.basename(_w[-1]) if _w else f'CWAR-{tag}-R00.xlsx'

import glob as _g, os as _o, re as _re
_fs = sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..', 'COMPARE-*.md')))
cmp = ''
if _fs:
    cmp = '## Automated vs manual CWAR (trial)\n\n' + ''.join(
        f'- [{_o.path.basename(f)}]({_o.path.basename(f)})' + (lambda m: f' — {m.group(1) or m.group(2)}' if m else '')(_re.search(r'\*\*Result: ([^*]+)\*\*|\*\*(\d+ match[^*]*)\*\*', open(f).read())) + '\n' for f in _fs) + '\n'

open('README.md', 'w', encoding='utf8').write(f"""# CWAR — Weekly Report

**Latest: {d}**

| File | Open |
|---|---|
| Workbook (Excel) | [Download {wbk}](https://github.com/elgarhyrabiey/CWAR/raw/main/{wbk}) |
| CWAR sheet (table view) | [CWAR-sheet-{tag}.csv](CWAR-sheet-{tag}.csv) |
| Every changed cell | [CHANGES-{tag}.md](CHANGES-{tag}.md) |

Updated every Thursday from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-).

{cmp}## Report {d}

{body}
""")
