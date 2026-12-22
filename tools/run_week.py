"""The weekly CWAR run: writes everything of one week in its Thursday folder (e.g. "W12 - 17-Dec-2026").

usage: python3 tools/run_week.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE
  e.g. python3 tools/run_week.py manual/CWAR-15Dec2026-manual.xlsx ../projects- W12 W13 2026-12-22
Writes, in the week folder:
  CWAR-<DDMonYYYY>-automatic-R<nn>.xlsx (+ .sources.json)   the automated CWAR (next revision of that date)
  CHANGES-<DDMonYYYY>.md, CWAR-sheet-<DDMonYYYY>.csv
  COMPARE-<DDMonYYYY>.md / .xlsx                  when manual/CWAR-<DDMonYYYY>-manual.xlsx exists
Earlier revisions of the same date move to "<week folder>/old revisions/". README.md is rebuilt.
"""
import sys, os, glob, shutil, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import weeks

def main(base, root, calw, curw, rdate):
    rd = datetime.datetime.strptime(rdate, '%Y-%m-%d'); tag = rd.strftime('%d%b%Y')
    here = os.path.dirname(os.path.abspath(__file__)); repo = weeks.ROOT
    d = os.path.join(repo, weeks.folder(rd)); os.makedirs(d, exist_ok=True)
    rev = weeks.next_rev(tag)
    prev = [f for f in glob.glob(os.path.join(d, f'CWAR-{tag}-*R*')) if f.endswith(('.xlsx', '.sources.json'))]
    out = os.path.join(d, weeks.name(tag, rev))
    subprocess.run([sys.executable, os.path.join(here, 'cwar_update.py'), base, root, calw, curw, rdate, out], check=True)
    os.replace(out[:-5] + '.changes.md', os.path.join(d, f'CHANGES-{tag}.md'))
    os.replace(out[:-5] + '.csv', os.path.join(d, f'CWAR-sheet-{tag}.csv'))
    if prev:  # superseded revisions of this date
        os.makedirs(os.path.join(d, weeks.OLD), exist_ok=True)
        for f in prev: shutil.move(f, os.path.join(d, weeks.OLD, os.path.basename(f)))
    ph = os.path.join(d, 'README.md')  # placeholder of an empty week
    if os.path.exists(ph) and os.path.getsize(ph) < 300: os.remove(ph)
    man = os.path.join(repo, 'manual', f'CWAR-{tag}-manual.xlsx')
    if os.path.exists(man):
        subprocess.run([sys.executable, os.path.join(here, 'compare.py'), out, man, os.path.join(d, f'COMPARE-{tag}.md'),
                        out[:-5] + '.sources.json'], check=True)
    subprocess.run([sys.executable, os.path.join(here, 'make_readme.py'), tag], check=True, cwd=repo)
    print(f'{weeks.folder(rd)}/{os.path.basename(out)}')

if __name__ == '__main__':
    main(*sys.argv[1:6])
