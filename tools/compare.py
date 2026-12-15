"""Compare the automated CWAR with the manual CWAR for the same week.
usage: python3 compare.py AUTO.xlsx MANUAL.xlsx OUT.md
Checks the weekly-update columns for the 20 PROJECTS- projects and lists every difference."""
import sys, datetime, warnings, os
import openpyxl
from openpyxl.utils import column_index_from_string as CI
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cwar_update import IDS
COLS = ['AD','AE','AF','AG','AH','AJ','AK','AL','AM','AN','AY','BC','BF','BG','BH','CD','CE','CF','CG','CH','CI','CJ','CK','CL','CO','CP','CQ']
PCT = {'BF','BG','BH','CO','CP','CQ','CI','CK'}
num = lambda v: isinstance(v,(int,float)) and not isinstance(v,bool)

def load(f):
    wb = openpyxl.load_workbook(f, read_only=True, data_only=True)
    rows = [list(r) for r in wb['CWAR'].iter_rows(values_only=True)]
    hdr = rows[5]; d = {str(r[2]).strip(): r for r in rows[6:] if len(r) > 2 and r[2]}
    return d, hdr, rows[3][1]

def todate(v):
    if isinstance(v, datetime.datetime): return v.date()
    if num(v) and 30000 < v < 60000: return (datetime.datetime(1899,12,30) + datetime.timedelta(days=v)).date()
    if isinstance(v, str):
        for f in ('%d-%m-%Y', '%d/%m/%Y', '%Y-%m-%d'):
            try: return datetime.datetime.strptime(v.strip(), f).date()
            except ValueError: pass
    return None

def same(c, a, m):
    if c in ('AF','AJ','AY','BC'):
        return todate(a) == todate(m)
    if (a in (None,'') and m in (None,'',0)) or (m in (None,'') and a in (None,'',0)): return True
    if num(a) and num(m):
        if c in PCT: return abs(a-m) < 0.0005          # 0.05 percentage points
        if c in ('AE','AG','AH','CD','CE','CF','CJ','CL'): return abs(a-m) < 0.5  # counts: exact
        return abs(a-m) <= max(1, abs(m)*1e-6)
    return str(a).strip() == str(m).strip()

def fmt(c, v):
    if v in (None, ''): return '—'
    d = todate(v) if c in ('AF','AJ','AY','BC') else None
    if d: return d.strftime('%d-%b-%Y')
    if c in PCT and num(v): return f'{v*100:.2f}%'
    if num(v): return f'{v:,.2f}' if abs(v) >= 1000 and not float(v).is_integer() else f'{v:,.0f}'
    return str(v)

def main(auto, manual, out):
    A, hdr, ad = load(auto); M, _, md = load(manual)
    name = lambda c: str(hdr[CI(c)-1] or c).replace('\n', ' ').strip()
    diffs = []; total = 0; per_col = {c: [0, 0] for c in COLS}
    for p, pid in IDS.items():
        if pid not in A or pid not in M: continue
        for c in COLS:
            a, m = A[pid][CI(c)-1], M[pid][CI(c)-1]; total += 1; per_col[c][1] += 1
            if not same(c, a, m): diffs.append((p, pid, c, a, m)); per_col[c][0] += 1
    ok = total - len(diffs)
    L = [f'# CWAR comparison — automated vs manual\n',
         f'- Automated: **{os.path.basename(auto)}** (report date {fmt("BC", ad)})',
         f'- Manual: **{os.path.basename(manual)}** (report date {fmt("BC", md)})',
         f'- Checked {total} cells (27 weekly columns × {total//len(COLS)} projects): **{ok} match ({ok/total*100:.1f}%)**, **{len(diffs)} differ**.',
         '- Tolerance: 0.05 percentage points for %, 1 SAR for amounts, same day for dates.\n',
         '## By column\n', '| Col | Field | Differ / checked |', '|---|---|---|']
    L += [f'| {c} | {name(c)} | {d} / {n} |' for c, (d, n) in per_col.items() if d]
    if not any(d for d, n in per_col.values()): L.append('| — | all columns match | — |')
    L += ['\n## Differences\n', '| # | Project | Col | Field | Automated | Manual |', '|---|---|---|---|---|---|']
    L += [f'| {p} | {pid} | {c} | {name(c)} | {fmt(c,a)} | {fmt(c,m)} |' for p, pid, c, a, m in diffs]
    open(out, 'w', encoding='utf8').write('\n'.join(L) + '\n')
    print(f'{ok}/{total} match, {len(diffs)} differ')

if __name__ == '__main__':
    main(*sys.argv[1:4])
