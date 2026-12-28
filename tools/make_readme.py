"""Rebuild README.md so the repo front page shows the latest CWAR report and every weekly folder.
usage: python3 tools/make_readme.py DDMonYYYY   (run from the repo root, e.g. 15Dec2026)"""
import sys, os, re, glob, datetime
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import weeks

R = weeks.ROOT
tag = sys.argv[1]; d = datetime.datetime.strptime(tag, '%d%b%Y').strftime('%d-%b-%Y')
wk = weeks.folder(tag); u = lambda p: quote(p)  # links: spaces in folder names
t = open(os.path.join(R, wk, f'CHANGES-{tag}.md'), encoding='utf8').read()
body = t.split('## All cell changes')[0].split('\n', 1)[1].strip()
wb = weeks.latest(tag); wbk = os.path.basename(wb) if wb else weeks.name(tag, 0)

def result(md):
    m = re.search(r'\*\*Result: ([^*]+)\*\*|\*\*(\d+ match[^*]*)\*\*', open(md, encoding='utf8').read())
    return (m.group(1) or m.group(2)) if m else ''

rows = []
for w in reversed(weeks.week_folders()):
    p = os.path.join(R, w)
    cw = sorted(f for f in glob.glob(os.path.join(p, 'CWAR-*.xlsx')) if weeks.NAME.match(os.path.basename(f)))
    cm = sorted(glob.glob(os.path.join(p, 'COMPARE-*.md')))
    a = ' · '.join(f'[{os.path.basename(f)}]({u(w + "/" + os.path.basename(f))})' for f in cw) or '—'
    c = ' · '.join(f'[{os.path.basename(f)}]({u(w + "/" + os.path.basename(f))})' + (f' — {result(f)}' if result(f) else '') for f in cm) or '—'
    rows.append(f'| [{w}]({u(w)}) | {a} | {c} |')

open(os.path.join(R, 'README.md'), 'w', encoding='utf8').write(f"""# CWAR — Weekly Report

**Latest: {d}** — folder [{wk}]({u(wk)})

| File | Open |
|---|---|
| Workbook (Excel) | [Download {wbk}](https://github.com/elgarhyrabiey/CWAR/raw/main/{u(wk + '/' + wbk)}) |
| CWAR sheet (table view) | [CWAR-sheet-{tag}.csv]({u(wk + '/CWAR-sheet-' + tag + '.csv')}) |
| Every changed cell | [CHANGES-{tag}.md]({u(wk + '/CHANGES-' + tag + '.md')}) |

Updated every Thursday (scheduled) from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-), and otherwise only when the user asks; uploading files does not change the CWAR data. A comparison with the manual CWAR uses the latest automatic revision as it is.

## Weekly folders

One folder per Thursday, named as in PROJECTS- (`W12 - 17-Dec-2026`): the automated CWAR of that week, its CHANGES and CSV, and the comparison with the manual CWAR of the same date. Earlier revisions of a week are in its `{weeks.OLD}` folder. Weekly run: `python3 tools/run_week.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE`.

| Week | Automated CWAR | Automated vs manual |
|---|---|---|
{chr(10).join(rows)}

## Report review

Weekly review of each contractor's P6 update and WPR against the approved baseline and last week, in [report review]({u('report review')}): one folder per week (`report review/W12 - 17-Dec-2026/<NN-ProjectID>/`), each with the P6 update review, the WPR vs schedule check with its contractor email, and the one-page review for the PM. Weekly run: `python3 tools/review/run_reviews.py PROJECTS_ROOT PREV_WEEK CUR_WEEK`.

## Report {d}

{body}
""")
