"""Rebuild README.md so the repo front page shows the latest CWAR report.
usage: python3 tools/make_readme.py DDMonYYYY   (run from the repo root, e.g. 15Dec2026)"""
import sys, datetime
tag = sys.argv[1]; d = datetime.datetime.strptime(tag, '%d%b%Y').strftime('%d-%b-%Y')
t = open(f'CHANGES-{tag}.md', encoding='utf8').read()
body = t.split('## All cell changes')[0].split('\n', 1)[1].strip()
open('README.md', 'w', encoding='utf8').write(f"""# CWAR — Weekly Report

**Latest: {d}**

| File | Open |
|---|---|
| Workbook (Excel) | [Download CWAR-{tag}-R00.xlsx](https://github.com/elgarhyrabiey/CWAR/raw/main/CWAR-{tag}-R00.xlsx) |
| CWAR sheet (table view) | [CWAR-sheet-{tag}.csv](CWAR-sheet-{tag}.csv) |
| Every changed cell | [CHANGES-{tag}.md](CHANGES-{tag}.md) |

Updated every Thursday from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-).

## Report {d}

{body}
""")
