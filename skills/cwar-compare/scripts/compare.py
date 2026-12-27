"""Compare the automated CWAR with the manual CWAR for the same week.
usage: python3 -I compare.py AUTO.xlsx MANUAL.xlsx OUT.md [SOURCES.json]
Checks the weekly-update columns for the 20 PROJECTS- projects and lists every difference, with
where the automated value comes from (AUTO.sources.json written by cwar_update.py). Also writes OUT.xlsx."""
import sys, datetime, warnings, os, json
import openpyxl
from openpyxl.utils import column_index_from_string as CI
warnings.filterwarnings('ignore')
# PROJECTS- folder number -> CWAR Project ID (keep in step with tools/cwar_update.py in the CWAR repo)
IDS = {'01':'RDH4-02-002','02':'JDH3-02-009','03':'KHJ1-02-007','04':'JDH3-02-008','05':'DAM3-02-007',
       '06':'DAM2-02-009','07':'SUD1-02-011','08':'JDH1-02-003','09':'TAB1-02-003','10':'DAM3-02-008',
       '11':'DAM3-05-011','12':'DHRT-02-001','13':'DAMT-02-001','14':'MKH2-02-003','15':'MKH2-02-004',
       '16':'SUD1-05-018','17':'MLTX-02-003','18':'MLTX-02-004','19':'MLTX-02-005','20':'JDH3-02-011'}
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

NOTREAD = {'CJ': 'not in the contractor WPR: the script never changes it (manual column)'}

def source(S, pid, c):
    base = S.get('_base', 'the base CWAR')
    d = S.get(pid, {})
    t = d.get(c) or d.get('*')
    if not t: t = 'kept from base CWAR: ' + NOTREAD.get(c, 'this column was not read from the WPR for this project')
    return t.replace('kept from base CWAR', f'kept from {base}')

def main(auto, manual, out, sources=None):
    A, hdr, ad = load(auto); M, _, md = load(manual)
    sources = sources or auto[:-5] + '.sources.json'
    S = json.load(open(sources, encoding='utf8')) if os.path.exists(sources) else {}
    name = lambda c: str(hdr[CI(c)-1] or c).replace('\n', ' ').strip()
    diffs = []; rows = []; total = 0; per_col = {c: [0, 0] for c in COLS}
    projects = list(IDS.items()) + [('S', q) for q in S if q != '_base' and q not in IDS.values()]
    for p, pid in projects:
        if pid not in A or pid not in M: continue
        for c in COLS:
            a, m = A[pid][CI(c)-1], M[pid][CI(c)-1]; total += 1; per_col[c][1] += 1
            sm = same(c, a, m); rows.append((p, pid, c, a, m, sm))
            if not sm: diffs.append((p, pid, c, a, m)); per_col[c][0] += 1
    ok = total - len(diffs)
    L = [f'# CWAR comparison — automated vs manual\n',
         f'- Automated: **{os.path.basename(auto)}** (report date {fmt("BC", ad)})',
         f'- Manual: **{os.path.basename(manual)}** (report date {fmt("BC", md)})',
         f'- Checked {total} cells (27 weekly columns × {total//len(COLS)} projects; S = supervision contract from the financial file): **{ok} match ({ok/total*100:.1f}%)**, **{len(diffs)} differ**.',
         '- Tolerance: 0.05 percentage points for %, 1 SAR for amounts, same day for dates.',
         f'- Excel: **{os.path.basename(out)[:-3]}.xlsx**, sheets Summary (by column and by project), Differences, and All cells (every checked cell, ✓ / ✗); values lower than last week are marked ⚠.\n',
         '## By column\n', '| Col | Field | Differ / checked |', '|---|---|---|']
    L += [f'| {c} | {name(c)} | {d} / {n} |' for c, (d, n) in per_col.items() if d]
    if not any(d for d, n in per_col.values()): L.append('| — | all columns match | — |')
    L += ['\n## Differences\n', 'Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.\n',
          '| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |', '|---|---|---|---|---|---|---|']
    L += [f'| {p} | {pid} | {c} | {name(c)} | {fmt(c,a)} | {fmt(c,m)} | {source(S, pid, c).replace("|", "/")} |' for p, pid, c, a, m in diffs]
    open(out, 'w', encoding='utf8').write('\n'.join(L) + '\n')
    write_xlsx(out[:-3] + '.xlsx', auto, manual, ad, md, rows, per_col, name, S, ok, total)
    print(f'{ok}/{total} match, {len(diffs)} differ')

DATES = ('AF','AJ','AY','BC')
COUNTS = ('AE','AG','AH','CD','CE','CF','CG','CH','CJ','CL')

def typed(c, v):
    """The cell value as Excel should hold it (date, number) and its number format."""
    if v in (None, ''): return None, None
    if c in DATES:
        d = todate(v)
        return (datetime.datetime(d.year, d.month, d.day), 'dd-mmm-yyyy') if d else (str(v), None)
    if num(v):
        if c in PCT: return v, '0.00%'
        if c in COUNTS: return v, '#,##0'
        return v, '#,##0.00'
    return str(v), None

def write_xlsx(path, auto, manual, ad, md, rows, per_col, name, S, ok, total):
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.formatting.rule import FormulaRule
    BLUE, RED, GREEN, AMBER = '1F4E78', 'F8CBAD', 'C6EFCE', 'FFE699'
    hfont = Font(bold=True, color='FFFFFF'); hfill = PatternFill('solid', fgColor=BLUE)
    thin = Side(style='thin', color='BFBFBF'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
    def header(ws, r, vals):
        for j, v in enumerate(vals, 1):
            x = ws.cell(r, j, v); x.font = hfont; x.fill = hfill; x.alignment = Alignment(wrap_text=True, vertical='center'); x.border = box
    def widths(ws, ws_w):
        for j, w in enumerate(ws_w, 1): ws.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w
    wb = openpyxl.Workbook()
    # Summary
    sm = wb.active; sm.title = 'Summary'
    sm['A1'] = 'CWAR comparison — automated vs manual'; sm['A1'].font = Font(bold=True, size=14, color=BLUE)
    info = [('Automated CWAR', os.path.basename(auto)), ('Manual CWAR', os.path.basename(manual)),
            ('Report date (automated)', typed('BC', ad)[0]), ('Report date (manual)', typed('BC', md)[0]),
            ('Cells checked', total), ('Match', ok), ('Differ', total - ok), ('Match %', ok / total if total else 0),
            ('Tolerance', '0.05 percentage points for %, 1 SAR for amounts, same day for dates')]
    for i, (k, v) in enumerate(info, 3):
        sm.cell(i, 1, k).font = Font(bold=True); x = sm.cell(i, 2, v)
        x.alignment = Alignment(horizontal='left')
        if isinstance(v, datetime.datetime): x.number_format = 'dd-mmm-yyyy'
        if k == 'Match %': x.number_format = '0.0%'; x.font = Font(bold=True, size=12, color=BLUE)
    r0 = len(info) + 5
    sm.cell(r0 - 1, 1, 'By column').font = Font(bold=True, size=12, color=BLUE)
    header(sm, r0, ['Col', 'Field', 'Checked', 'Match', 'Differ', 'Match %'])
    for i, (c, (d, n)) in enumerate(per_col.items(), r0 + 1):
        for j, v in enumerate([c, name(c), n, n - d, d, (n - d) / n if n else 0], 1):
            x = sm.cell(i, j, v); x.border = box
        sm.cell(i, 6).number_format = '0.0%'
        if d: sm.cell(i, 5).fill = PatternFill('solid', fgColor=RED)
    r1 = r0 + len(per_col) + 3
    sm.cell(r1 - 1, 1, 'By project').font = Font(bold=True, size=12, color=BLUE)
    header(sm, r1, ['#', 'Project', 'Checked', 'Match', 'Differ', 'Match %'])
    proj = {}
    for p, pid, c, a, m, ok_ in rows:
        q = proj.setdefault(pid, [p, 0, 0]); q[1] += 1; q[2] += 0 if ok_ else 1
    for i, (pid, (p, n, d)) in enumerate(proj.items(), r1 + 1):
        for j, v in enumerate([p, pid, n, n - d, d, (n - d) / n if n else 0], 1):
            x = sm.cell(i, j, v); x.border = box
        sm.cell(i, 6).number_format = '0.0%'
        if d: sm.cell(i, 5).fill = PatternFill('solid', fgColor=RED)
    widths(sm, (26, 40, 10, 10, 10, 10)); sm.sheet_view.showGridLines = False
    # Differences and All cells
    def table(ws, items, all_cells):
        cols = ['#', 'Project', 'Col', 'Field', 'Automated', 'Manual', 'Automated − Manual'] + (['Same?'] if all_cells else []) + \
               ['Lower than last week', 'Where the automated value comes from', 'Your comment']
        header(ws, 1, cols); ws.row_dimensions[1].height = 30
        for i, (p, pid, c, a, m, ok_) in enumerate(items, 2):
            ta, fa = typed(c, a); tm, fm = typed(c, m)
            src = source(S, pid, c); low = '⚠ yes' if '⚠ LOWER' in src else ''
            dif = ta - tm if num(ta) and num(tm) else None
            vals = [p, pid, c, name(c), ta, tm, dif] + (['✓' if ok_ else '✗'] if all_cells else []) + [low, src.split(' ⚠')[0], '']
            for j, v in enumerate(vals, 1):
                x = ws.cell(i, j, v); x.border = box; x.alignment = Alignment(vertical='top', wrap_text=j >= len(vals) - 1)
            for j, f in ((5, fa), (6, fm), (7, fa if c not in DATES else None)):
                if f: ws.cell(i, j).number_format = f
            if low:
                for j in range(1, len(vals) + 1): ws.cell(i, j).fill = PatternFill('solid', fgColor=AMBER)
            if all_cells:
                ws.cell(i, 8).fill = PatternFill('solid', fgColor=GREEN if ok_ else RED); ws.cell(i, 8).alignment = Alignment(horizontal='center', vertical='top')
        widths(ws, (5, 14, 6, 30, 17, 17, 16) + ((8,) if all_cells else ()) + (12, 80, 36))
        ws.freeze_panes = 'E2'; ws.auto_filter.ref = ws.dimensions
    table(wb.create_sheet('Differences'), [x for x in rows if not x[5]], False)
    table(wb.create_sheet('All cells'), rows, True)
    wb.active = 1
    wb.save(path)

if __name__ == '__main__':
    main(*sys.argv[1:5])
