"""Weekly CWAR update from contractor WPRs (engmostafa2982-sudo/PROJECTS-).

usage: python3 cwar_update.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE OUT.xlsx
  BASE.xlsx    last CWAR workbook (e.g. CWAR-08Dec2026-R00.xlsx)
  CALIB_WEEK   week folder prefix whose WPRs fed BASE (e.g. W11)  -> used to prove each field mapping
  CUR_WEEK     week folder prefix to apply (e.g. W12)
  REPORT_DATE  YYYY-MM-DD, written to CWAR!B4 and BC of updated rows
Writes OUT.xlsx (cell values edited in the XML: formulas, charts, pivots, slicers untouched,
fullCalcOnLoad set), plus OUT.changes.md and OUT.csv (CWAR sheet).
"""
import sys, re, glob, os, zipfile, datetime, warnings, csv
import openpyxl, json
from openpyxl.utils import column_index_from_string as CI, get_column_letter as CL
warnings.filterwarnings('ignore')

# project folder number -> CWAR project ID
IDS = {'01':'RDH4-02-002','02':'JDH3-02-009','03':'KHJ1-02-007','04':'JDH3-02-008','05':'DAM3-02-007',
       '06':'DAM2-02-009','07':'SUD1-02-011','08':'JDH1-02-003','09':'TAB1-02-003','10':'DAM3-02-008',
       '11':'DAM3-05-011','12':'DHRT-02-001','13':'DAMT-02-001','14':'MKH2-02-003','15':'MKH2-02-004',
       '16':'SUD1-05-018','17':'MLTX-02-003','18':'MLTX-02-004','19':'MLTX-02-005','20':'JDH3-02-011'}
# Substantially complete: no more weekly updates; every cell stays as in the base CWAR
COMPLETE = {'JDH3-02-008', 'JDH3-02-011'}
# CWAR column <- source key. Core progress always applied; others only when calibrated.
CORE = [('BG','AD'),('BH','AE'),('CP','AF'),('CQ','AG')]
OPT  = [('AY','T'),('CG','EU'),('CH','EV'),('CI','AI'),('CK','AH'),('CL','BD'),('CE','CSCV'),
        ('CF','CX'),('CD','CU'),('AL','AA'),('AE','CD'),('AF','CN')]
NAMES = {'BF':'Original Baseline Plan %','BG':'Revised Plan %','BH':'Actual %','CO':'Original Physical Plan %',
         'CP':'Revised Physical Plan %','CQ':'Physical Actual %','AY':'Forecast / IHO Date','CG':'Total Manhours',
         'CH':'Safe Manhours','CI':'Safety Score','CK':'Quality Score','CL':'Quality NCRs','CE':'Actual Manpower',
         'CF':'Saudi Manpower','CD':'Plan Manpower','AL':'Value of Invoices Submitted',
         'AE':'Count of Invoices Submitted','AD':'Total FIR Approved Value','AG':'Count of Invoices Approved','AH':'Count of Invoices Paid','AJ':'Date Last Invoice Paid','AM':'Value of Invoices Approved','AN':'Value of Invoices Paid','AK':'Value of Last Invoice Paid','AF':'Last Invoice Period','BC':'Data Date','CJ':'Safety NCRs'}
# AK = Gross Value of invoice number AH in the WPR Invoice Log
LABELLED = [('AD','FIRV')]
PCT = {'BF','BG','BH','CO','CP','CQ','CI','CK'}
# cumulative columns: a value lower than last week is taken from the source but flagged as not normal
CUMUL = {'AD','AE','AG','AH','AL','AM','AN','BF','BG','BH','CO','CP','CQ','CG','CH','CJ','CL'}
TRUST_WPR = os.environ.get('CWAR_CALIBRATE') != '1'  # take every mapped WPR value (no last-week check)
num = lambda v: isinstance(v,(int,float)) and not isinstance(v,bool)

def sheetnames(f):
    try:
        x = zipfile.ZipFile(f).read('xl/workbook.xml').decode('utf8','ignore')
        return re.findall(r'<sheet [^>]*name="([^"]+)"', x)
    except Exception: return []

def right(r, j, n=3):
    for k in range(j+1, min(j+1+n, len(r))):
        if r[k] not in (None, ''): return r[k], k
    return None, None

def read_wpr(f):
    """Merge DB sheet row 4 (if valid) with the 'Weekly Progress Report' header block and HSE-Stat."""
    wb = openpyxl.load_workbook(f, read_only=True, data_only=True); d = {}; ref = {}; d['_ref'] = ref
    if 'DB' in wb.sheetnames:
        r = list(list(wb['DB'].iter_rows(min_row=4, max_row=4, values_only=True))[0])
        g = lambda c: r[CI(c)-1] if CI(c)-1 < len(r) else None
        a = g('A')
        if isinstance(a, datetime.datetime) and a.year >= 2026:  # skip broken (#REF!) or stale DB sheets
            for k in ['A','T','AA','AD','AE','AF','AG','AH','AI','BD','CD','CN','CS','CU','CV','CX','EU','EV']:
                d[k] = g(k); ref[k] = f'DB!{k}4'
            if num(g('CV')): d['CSCV'] = (g('CS') or 0) + g('CV') if (g('CS') is None or num(g('CS'))) else None
            ref['CSCV'] = 'DB!CS4 + DB!CV4'
    nm = [n for n in wb.sheetnames if n.strip().lower() == 'weekly progress report']
    if nm:
        rows = [list(x) for x in wb[nm[0]].iter_rows(min_row=1, max_row=9, max_col=40, values_only=True)]
        rows += [[] for _ in range(9 - len(rows))]
        cell = lambda r, c: rows[r][c] if c < len(rows[r]) else None
        WP = nm[0]
        w = {'AD':cell(2,21), 'AE':cell(3,21), 'AF':cell(2,23), 'AG':cell(3,23)}
        wr = {'AD':f'{WP}!V3', 'AE':f'{WP}!V4', 'AF':f'{WP}!X3', 'AG':f'{WP}!X4'}
        if not all(num(v) for v in w.values()):
            # same template shifted (e.g. KHJ1-02-007): find the values by their labels
            lab = {'plan value':'AD', 'earned value':'AE', 'earn value':'AE', 'phys. plan value':'AF', 'phys. earn value':'AG',
                   'submitted invoices (gross value)':'AA', 'quality score':'AH', 'safety score':'AI'}
            w = {}; wr = {}
            for ri, r in enumerate(rows):
                for j, v in enumerate(r):
                    k = lab.get(' '.join(str(v).split()).lower()) if isinstance(v, str) else None
                    if k and k not in w:
                        x, xj = right(r, j)
                        if num(x): w[k] = x; wr[k] = f'{WP}!{CL(xj+1)}{ri+1} (next to "{str(v).strip()}")'
                        elif isinstance(x, str) and x.startswith('#') and k in ('AD','AE','AF','AG'):
                            ref[k] = f'{WP}!{CL(xj+1)}{ri+1} (next to "{str(v).strip()}", the contractor file shows {x})'
            # keep a plan/actual pair only when both are there (e.g. MLTX-02-003 W13: overall % is #REF!, physical % is fine)
            for a, b2 in (('AD','AE'), ('AF','AG')):
                if not (num(w.get(a)) and num(w.get(b2))): w.pop(a, None); w.pop(b2, None)
        for k,v in w.items():
            if k not in d or d[k] is None: d[k] = v; ref[k] = wr[k]
        for ri, r in enumerate(rows):
            for j,v in enumerate(r):
                if isinstance(v,str) and v.strip().lower().startswith('forecast completion') and 'T' not in d:
                    x, xj = right(r, j, 7)
                    if isinstance(x, datetime.datetime): d['T'] = x; ref['T'] = f'{WP}!{CL(xj+1)}{ri+1} (Forecast Completion)'
                if isinstance(v,str) and v.strip().lower() == 'data date' and 'A' not in d:
                    dd = [x for x in r[j+1:j+4] if isinstance(x, datetime.datetime)]
                    if dd: d['A'] = dd[0]
        dd = [x for x in rows[0][31:40] if isinstance(x, datetime.datetime)]
        if dd: d.setdefault('A', dd[0])
        for ri, r in enumerate(rows[3:8], start=3):  # AD: 'FIR Value (Todate)' label in the header block
            for j, v in enumerate(r):
                if isinstance(v, str) and v.strip().lower().startswith('fir value'):
                    n = [(x, k) for k, x in enumerate(r[j+1:j+4], start=j+1) if num(x)]
                    if n: d['FIRV'] = n[0][0]; ref['FIRV'] = f'{WP}!{CL(n[0][1]+1)}{ri+1} (FIR Value (Todate))'
    if nm:  # CD: 'Total Plan' head count (management + non-management) in the Resources at Site block
        WP = nm[0]
        rr = [list(x) for x in wb[WP].iter_rows(min_row=1, max_row=160, max_col=60, values_only=True)]
        for ri, r in enumerate(rr):
            js = [j for j, v in enumerate(r) if isinstance(v, str) and ' '.join(v.split()).lower() == 'total plan']
            if not js: continue
            j = js[0]
            for k in (1, 2):
                x = rr[ri+k][j] if ri+k < len(rr) and j < len(rr[ri+k]) else None
                if num(x) and x > 0: d['CU'] = x; ref['CU'] = f'{WP}!{CL(j+1)}{ri+k+1} (under "Total Plan")'; break
            break
    il = [n for n in wb.sheetnames if n.strip().lower().startswith('invoice log')]
    if il:  # AK: gross value of the last invoice that has a 'Date Paid'
        rr = [list(x) for x in wb[il[0]].iter_rows(min_row=1, max_row=200, max_col=40, values_only=True)]
        for hi, r in enumerate(rr[:20]):
            lab = [str(v).strip().lower() if v is not None else '' for v in r]
            if 'gross value' in lab and 'date paid' in lab:
                gi, pi = lab.index('gross value'), lab.index('date paid'); last = None
                for x in rr[hi+1:]:
                    if len(x) > pi and isinstance(x[pi], datetime.datetime) and num(x[gi]): last = x[gi]
                if last: d['LASTPAID'] = last
                IL = il[0].strip()
                d['INV'] = [x[gi] for x in rr[hi+1:] if len(x) > gi and num(x[gi]) and x[gi] > 0]
                d['INVR'] = [f'{IL}!{CL(gi+1)}{n+hi+2}' for n, x in enumerate(rr[hi+1:]) if len(x) > gi and num(x[gi]) and x[gi] > 0]
                d['IL'] = f'{IL} (Gross Value, column {CL(gi+1)})'
                if 'invoice no.' in lab or '#' in lab:  # invoice number -> gross value
                    ni = lab.index('invoice no.') if 'invoice no.' in lab else lab.index('#')
                    ok = lambda x: len(x) > max(gi, ni) and num(x[ni]) and x[ni] == int(x[ni]) and num(x[gi]) and x[gi] > 0
                    d['INVN'] = {int(x[ni]): x[gi] for x in rr[hi+1:] if ok(x)}
                    d['INVNR'] = {int(x[ni]): f'{IL}!{CL(gi+1)}{n+hi+2}' for n, x in enumerate(rr[hi+1:]) if ok(x)}
                break
    if nm:  # header scores and submitted invoices by label (the value to the right of the label)
        lab = {'safety score':'AI', 'quality score':'AH', 'submitted invoices (gross value)':'AA'}
        got = {}
        for ri, r in enumerate(wb[nm[0]].iter_rows(min_row=1, max_row=9, max_col=40, values_only=True)):
            r = list(r)
            for j, v in enumerate(r):
                k = lab.get(' '.join(str(v).split()).lower()) if isinstance(v, str) else None
                if k and k not in got:
                    x, xj = right(r, j)
                    if num(x) and x > 0: got[k] = x; ref[k] = f'{nm[0]}!{CL(xj+1)}{ri+1} (next to "{" ".join(v.split())}")'
        d.update(got)
    fs = [n for n in wb.sheetnames if n.strip().lower().startswith('fir summary')]
    for n in fs:  # AD: 'Total FIR Amount' (value under the label) in the FIR Summary sheet
        rr = [list(x) for x in wb[n].iter_rows(min_row=1, max_row=6, max_col=20, values_only=True)]
        below = lambda i, j: rr[i+1][j] if j < len(rr[i+1]) else None
        budget = [r[j+1] for r in rr for j, v in enumerate(r[:-1]) if isinstance(v, str) and v.strip().lower() == 'project budget']
        cands = {}
        for i, r in enumerate(rr[:-1]):
            for j, v in enumerate(r):
                t = ' '.join(str(v).split()).lower() if isinstance(v, str) else ''
                if t.startswith('cum up to date fi') or t == 'total fir amount':
                    x = below(i, j)
                    if num(x) and x > 0 and x not in budget and not (num(d.get('AA')) and x < d['AA']):
                        cands.setdefault('cum' if t.startswith('cum') else 'tot', (x, f'{n.strip()}!{CL(j+1)}{i+2} (under "{" ".join(v.split())}")'))
        x = cands.get('cum', cands.get('tot'))
        if x and (not num(d.get('FIRV')) or x[0] >= d['FIRV'] or 'cum' in cands): d['FIRV'], ref['FIRV'] = x
    # approved FIR value can't be below the invoiced (submitted gross) value: use the larger
    if num(d.get('AA')) and d['AA'] > 0 and (not num(d.get('FIRV')) or d['FIRV'] < d['AA']):
        d['FIRV'] = d['AA']; ref['FIRV'] = ref.get('AA', '?') + ' = Submitted Invoices (AD can not be lower than invoiced value)'
    qs = [n for n in wb.sheetnames if n.strip().lower() == 'quality-stat']
    if qs:  # CL: NCRs issued (cumulative) in Quality-Stat, column C of the NCR row; DB!BD4 can be stale (DAM2-02-009: 4 vs 64)
        for ri, r in enumerate(wb[qs[0]].iter_rows(min_row=1, max_row=12, max_col=6, values_only=True)):
            t = ' '.join(str(r[0]).split()).lower() if r and r[0] else ''
            if t.startswith('non confor') and '(ncr)' in t:
                x = r[2] if len(r) > 2 else None
                if num(x) and x > 0 and not (num(d.get('BD')) and d['BD'] > x):
                    d['BD'] = x; ref['BD'] = f'{qs[0].strip()}!C{ri+1} (NCR issued)'
                break
    hs = [n for n in wb.sheetnames if n.strip() == 'HSE-Stat']
    if hs:
        hh = [list(x) for x in wb[hs[0]].iter_rows(min_row=1, max_row=6, max_col=10, values_only=True)]
        h = hh[3] if len(hh) > 3 else []
        hdr = [' '.join(str(x).split()).lower() if x is not None else '' for x in (hh[2] if len(hh) > 2 else [])]
        cu = hdr.index('cumulative') if 'cumulative' in hdr else 6
        lab = ' '.join(str(h[1]).split()).lower() if len(h) > 1 and h[1] else ''
        if lab == 'total hours worked' and cu < len(h) and num(h[cu]) and h[cu] > 0:
            # CG = cumulative Total Hours Worked (DB!EU4 can be year-to-date only)
            dbu = d.get('EU'); d['EU'] = h[cu]; ref['EU'] = f'{hs[0]}!{CL(cu+1)}4 (Total Hours Worked, Cumulative)'
            # CH = safe manhours DB!EV4 when it is below the DB's own total DB!EU4: the safe-hours counter
            # restarted after an accident (taken as is, even if lower). Otherwise CH = the cumulative total.
            if num(d.get('EV')) and num(dbu) and 0 < d['EV'] < dbu:
                d['RESET'] = True; ref['EV'] = ref.get('EV', 'DB!EV4') + f' (safe manhours since the last accident; DB!EU4 total = {dbu:,.0f})'
            else: d['EV'] = h[cu]; ref['EV'] = ref['EU']
        else:
            if len(h) > 5 and num(h[5]) and d.get('EU') is None: d['EU'] = h[5]; ref['EU'] = f'{hs[0]}!F4'
            if len(h) > 6 and num(h[6]) and d.get('EV') is None: d['EV'] = h[6]; ref['EV'] = f'{hs[0]}!G4'
    return d if all(num(d.get(k)) for k in ('AD','AE')) or all(num(d.get(k)) for k in ('AF','AG')) else None

def find_wpr(root, p, week):
    for f in sorted(glob.glob(f'{root}/{p}-*/4-Weekly update/{week} *-*/All Files/**/*.xls[xm]', recursive=True)):
        u = os.path.basename(f).upper()
        if any(s in u for s in ('PROCUREMENT','RISK','_RI_','RI-REGISTER','LOG','TRACK','SUBMITTAL','FIR','QUANTIT')): continue
        n = sheetnames(f)
        if 'DB' in n or any(x.strip().lower()=='weekly progress report' for x in n):
            d = read_wpr(f)
            if d: return f, d
    return None, None

def pptx_physical(root, p, week):
    """DAM3-05-011 style: progress % only in the PowerPoint (MD copy)."""
    for f in sorted(glob.glob(f'{root}/{p}-*/4-Weekly update/{week} *-*/MD Files/*.md'), key=lambda x: 'pptx' not in x and 'tracking' not in x.lower()):
        t = open(f, encoding='utf8').read()
        m = re.search(r'نسبة الإنجاز المخطط له \| ([\d.]+)% \| نسبة الإنجاز الفعلي \| ([\d.]+)%', t)
        if m:
            d = {'AF': float(m.group(1))/100, 'AG': float(m.group(2))/100, '_ref': {'AF': 'PowerPoint: نسبة الإنجاز المخطط له', 'AG': 'PowerPoint: نسبة الإنجاز الفعلي'}}
            # safety slide: "عدد ساعات العمل بدون إصابة" then (a few lines on) the number = total and safe manhours
            h = re.search(r'عدد ساعات العمل بدون إصابة(?:\n[^\n]*){0,4}?\n\s*(\d[\d,]{3,})\s*\n', t)
            if h:
                d['EU'] = d['EV'] = float(h.group(1).replace(',', ''))
                d['_ref']['EU'] = d['_ref']['EV'] = 'PowerPoint safety slide: عدد ساعات العمل بدون إصابة'
            return f, d
        # MKH2-02-004 tracking sheet: overall progress (actual first, then plan)
        m = re.search(r'([\d.]+) ?% \| نسبة إنجاز المشروع الفعلية \| ([\d.]+) ?% \| نسبة تقدم المشروع المخططة', t)
        if m: return f, {'AD': round(float(m.group(2))/100, 4), 'AE': round(float(m.group(1))/100, 4), '_ref': {'AD': 'PowerPoint tracking sheet: نسبة تقدم المشروع المخططة', 'AE': 'PowerPoint tracking sheet: نسبة إنجاز المشروع الفعلية'}}
    return None, None

AR_MONTHS = {'يناير':1,'فبراير':2,'مارس':3,'ابريل':4,'أبريل':4,'إبريل':4,'مايو':5,'يونيو':6,'يونية':6,'يوليو':7,'يولية':7,
             'أغسطس':8,'اغسطس':8,'سبتمبر':9,'أكتوبر':10,'اكتوبر':10,'نوفمبر':11,'ديسمبر':12}

def pptx_deck(root, p, week, rd):
    """Contractor progress PowerPoint (e.g. the DAM2-02-009 SAJCO report) when there is no WPR Excel:
    physical plan / earned from the 'Planned / Earned' chart, revised plan % from the cumulative
    S-curve at the report date, last invoice period and FIR value from the financial slide."""
    fs = [f for f in sorted(glob.glob(f'{root}/{p}-*/4-Weekly update/{week} *-*/All Files/**/*.pptx', recursive=True))
          if not any(s in os.path.basename(f).upper() for s in ('PROCUREMENT', 'RISK', 'LOOKAHEAD'))]
    vals = lambda x: re.findall(r'<c:v>([^<]*)</c:v>', x)
    pts = lambda x: {int(i): v for i, v in re.findall(r'<c:pt idx="(\d+)"[^>]*>\s*<c:v>([^<]*)</c:v>', x)}
    def part(tag, x):
        m = re.search(rf'<c:{tag}>(.*?)</c:{tag}>', x, re.S); return m.group(1) if m else ''
    for f in fs:
        try: z = zipfile.ZipFile(f)
        except Exception: continue
        d, ref = {}, {}
        slides = sorted((n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)), key=lambda n: int(re.findall(r'\d+', n)[0]))
        for sl in slides:
            no = re.findall(r'\d+', sl)[0]
            rel = f'ppt/slides/_rels/slide{no}.xml.rels'
            charts = re.findall(r'Target="\.\./charts/(chart\d+\.xml)"', z.read(rel).decode('utf8', 'ignore')) if rel in z.namelist() else []
            for ch in charts:
                x = z.read(f'ppt/charts/{ch}').decode('utf8', 'ignore')
                for ser in re.findall(r'<c:ser>(.*?)</c:ser>', x, re.S):
                    name = ' '.join(vals(part('tx', ser))).strip(); pc, pv = pts(part('cat', ser)), pts(part('val', ser))
                    ix = [i for i in sorted(pc) if i in pv]  # points that have both a category and a value
                    cat = [pc[i].strip() for i in ix]; v = [pv[i] for i in ix]; lc = [c.lower() for c in cat]
                    if not v: continue
                    if 'planned' in lc and 'earned' in lc and 'AF' not in d:
                        d['AF'], d['AG'] = float(v[lc.index('planned')]), float(v[lc.index('earned')])
                        ref['AF'], ref['AG'] = (f'slide {no} chart "Planned / Earned": {c}' for c in ('Planned', 'Earned'))
                    n = name.lower()
                    if 'cumm' in n and '%' in n and 'baseline' not in n and 'AD' not in d and rd.strftime('%d/%m/%Y') in cat:
                        w = rd.strftime('%d/%m/%Y'); d['AD'] = float(v[cat.index(w)]); ref['AD'] = f'slide {no} S-curve "{name}" at {w}'
                    if 'اجمالي ما تم صرفه' in cat and 'paid' not in d:
                        d['paid'] = float(v[cat.index('اجمالي ما تم صرفه')]); ref['paid'] = f'slide {no} chart "اجمالي ما تم صرفه"'
            t = z.read(sl).decode('utf8', 'ignore')
            paras = [' '.join(''.join(re.findall(r'<a:t>([^<]*)</a:t>', q)).split()) for q in re.findall(r'<a:p>.*?</a:p>', t, re.S)]
            paras = [q for q in paras if q]
            for k, q in enumerate(paras):
                m = re.search(r'مستخلص.*?حتى\s*(\d{1,2})\s*(\S+)', q)
                if m and m.group(2) in AR_MONTHS and 'CN' not in d:
                    mo = AR_MONTHS[m.group(2)]; y = rd.year if mo <= rd.month else rd.year - 1
                    d['CN'] = datetime.datetime(y, mo, int(m.group(1))); ref['CN'] = f'slide {no} text "{m.group(0)}"'
                if 'التي لم تصرف' in q and k > 0 and 'unpaid' not in d:
                    u = re.match(r'([\d,]+(?:\.\d+)?)\s*SAR$', paras[k-1])
                    if u: d['unpaid'] = float(u.group(1).replace(',', '')); ref['unpaid'] = f'slide {no} "{paras[k-1]}" ({q})'
        if 'paid' in d and 'unpaid' in d:  # FIR value = works paid + works executed and not yet paid
            d['FIRV'] = round(d['paid'] + d['unpaid'], 2); ref['FIRV'] = f"{ref['paid']} + {ref['unpaid']}"
        if any(k in d for k in ('AD', 'AF')):
            d['_ref'] = ref; return f, d
    return None, None

def find_pfp(root, extra_dirs=(), week=None):
    """The week's file in 'main files/2-Portfolio financial performance/<week> - ...', else the newest
    PORTFOLIO_FINANCIAL_PERFORMANCE_DD-MM-YYYY.xlsx anywhere in PROJECTS- or extra dirs."""
    def fdate(f):
        m = re.search(r'(\d{1,2})-(\d{1,2})-(\d{4})', os.path.basename(f))
        return datetime.datetime(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None
    if week:
        wk = [f for f in glob.glob(f'{root}/main files/2-Portfolio*/{week} *-*/*.xls*') if not os.path.basename(f).startswith('~$')]
        if wk:
            f = sorted(wk, key=lambda x: fdate(x) or datetime.datetime(1900,1,1))[-1]
            if fdate(f) is None:  # no date in the name: use the folder's Thursday
                m = re.search(r'(\d{1,2}-\w{3}-\d{4})', os.path.basename(os.path.dirname(f)))
                return f, datetime.datetime.strptime(m.group(1), '%d-%b-%Y') if m else None
            return f, fdate(f)
    fs = glob.glob(f'{root}/**/PORTFOLIO*FINANCIAL*PERFORMANCE*.xls*', recursive=True)
    for d in extra_dirs: fs += glob.glob(f'{d}/**/PORTFOLIO*FINANCIAL*PERFORMANCE*.xls*', recursive=True)
    fs = sorted(fs, key=lambda x: fdate(x) or datetime.datetime(1900,1,1))
    return (fs[-1], fdate(fs[-1])) if fs else (None, None)

def read_pfp(f):
    wb = openpyxl.load_workbook(f, read_only=True, data_only=True)
    ws = [w for w in wb.worksheets if w.title.strip().lower().startswith('master data')][0]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    h = [str(x).strip() if x is not None else '' for x in rows[0]]
    out = {}
    for r in rows[1:]:
        code = str(r[h.index('Project_Code')] or '').strip()
        if code and code != 'N/A': out.setdefault(code, {k: r[h.index(k)] for k in h if k})
    return out

def pfp_date(v, cur, fdate, note):
    """Date_Last_Invoice_Paid is typed dd-mm-yyyy. Dates with day > 12 stay text; dates with day <= 12
    were read by Excel as mm-dd, so a real date in this column has day and month swapped."""
    def parse(x):
        if isinstance(x, str):
            m = re.match(r'\s*(\d{1,2})[-/](\d{1,2})[-/](\d{4})', x)
            return datetime.datetime(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None
        return x if isinstance(x, datetime.datetime) else None
    if isinstance(v, str): return parse(v)
    if not isinstance(v, datetime.datetime): return None
    sw = v.replace(month=v.day, day=v.month) if v.day <= 12 else v
    lo = parse(cur) or datetime.datetime(1900,1,1); hi = fdate or datetime.datetime(2100,1,1)
    for c in (sw, v):
        if lo <= c <= hi: return c
    note(f'{sw:%d-%b-%Y} is earlier than the current date or after the file date; not changed')
    return None

def match(cw, cv):
    if isinstance(cw, datetime.datetime) and isinstance(cv, datetime.datetime): return None if cw.date()==cv.date() else False
    if not (num(cw) and num(cv)): return False
    if abs(cw-cv) <= 1e-9*max(1,abs(cv)): return None
    for dp in (4,3,2,0):
        if abs(cw-round(cv,dp)) < 1e-12*max(1,abs(cv)): return dp
    return False

def read_sheet(path, name, data_only=True):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=data_only)
    return [list(r) for r in wb[name].iter_rows(min_row=1, max_row=wb[name].max_row, values_only=True)]

def main(base, root, calw, curw, rdate, out):
    rd = datetime.datetime.strptime(rdate, '%Y-%m-%d')
    b = read_sheet(base, 'CWAR')
    rowi = {str(r[2]).strip(): i for i, r in enumerate(b) if len(r) > 2 and r[2]}
    plan, notes, skipped, wprs = [], [], [], {}
    why = {}  # (pid, col) -> where the value comes from / why it was kept
    def W(pid, c, t): why[(pid, c)] = t
    for p, pid in IDS.items():
        if pid not in rowi: skipped.append((p,pid,'not in CWAR')); continue
        i = rowi[pid]; r = b[i]; cw = lambda c: r[CI(c)-1]
        if pid in COMPLETE:
            skipped.append((p,pid,'Substantial Complete: no weekly update'))
            W(pid, '*', 'kept from base CWAR: project is Substantial Complete, no weekly update'); continue
        f, cur = find_wpr(root, p, curw); cf, cal = find_wpr(root, p, calw)
        fields = CORE + OPT
        if not cur:
            f, cur = pptx_physical(root, p, curw); cf, cal = pptx_physical(root, p, calw)
            df, deck = pptx_deck(root, p, curw, rd)
            if deck and not cur: f, cur, cal = df, deck, None
            elif deck:  # MD regex values first, the deck charts fill the rest
                for k, v in deck.items():
                    if k != '_ref' and k not in cur: cur[k] = v; cur['_ref'][k] = deck['_ref'][k]
            fields = [(c, k) for c, k in CORE + [('AF','CN'), ('CG','EU'), ('CH','EV')] if cur and k in cur]
        if not cur:
            skipped.append((p,pid,f'no readable WPR in {curw}'))
            W(pid, '*', f'kept from base CWAR: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the {curw} folder'); continue
        wprs[pid] = (cur, os.path.basename(f))
        fn = os.path.basename(f); R = cur.get('_ref', {}); CR = (cal or {}).get('_ref', {})
        at = lambda k: R.get(k, f'DB!{k}4')
        if cal is None: notes.append(f'{pid}: no {calw} WPR to verify the mapping; values taken from the {curw} file as reported ({os.path.basename(f)})')
        for c, k in fields:
            nv = cur.get(k)
            if not (num(nv) or isinstance(nv, datetime.datetime)):
                W(pid, c, f'kept from base CWAR: {fn} has no value at {at(k)}' + (f' ({nv!r})' if nv not in (None, '') else '')); continue
            if num(nv) and nv == 0 and c != 'CL': W(pid, c, f'kept from base CWAR: {fn} {at(k)} is 0'); continue
            if cal is None or cal.get(k) is None:  # nothing to check against: take the WPR value
                rnd = 4 if (c in PCT and num(cw(c)) and round(cw(c),4)==cw(c)) else None
            else:
                rnd = match(cw(c), cal.get(k))
                if rnd is False and TRUST_WPR:  # the user takes these values from the WPR: follow it
                    rnd = 4 if (c in PCT and num(cw(c)) and round(cw(c),4)==cw(c)) else None
                elif rnd is False:
                    if c not in ('BG','BH','CP','CQ'):
                        W(pid, c, f'kept from base CWAR: last week\'s {calw} WPR had {fmt(c, cal.get(k))} at {CR.get(k, "DB!"+k+"4")}, but the base CWAR has {fmt(c, cw(c))}, so this cell is not taken from the WPR (it does not follow it). {curw} WPR value: {fmt(c, nv)} at {at(k)}')
                        continue
                    rnd = 4 if (num(cw(c)) and round(cw(c),4)==cw(c)) else None
                    notes.append(f'{pid} {c}: CWAR value did not match the {calw} WPR; updated anyway (main progress field)')
            if num(nv) and rnd is not None: nv = round(nv, rnd) if rnd > 0 else int(round(nv))
            old = cw(c)
            if c == 'CD' and num(nv):
                ce_raw = cur.get('CSCV')
                if num(ce_raw) and abs(ce_raw - round(ce_raw)) > 0.01 and abs(nv - round(nv)) > 0.01:
                    # the whole manpower table is in decimals (e.g. JDH3-02-009 W14): not head counts, keep it like CE/CF
                    W(pid, c, f'kept from base CWAR: {fn} {at(k)} = {nv:,.2f} and the actual manpower are not whole numbers, so they are not head counts')
                    notes.append(f'{pid} {NAMES[c]}: WPR {at(k)} = {nv:,.2f} is not a whole number (nor the actual manpower); not changed'); continue
                nv = int(round(nv))  # planned manpower may be an average: round it
            if c in ('CE','CF','CL','AE') and num(nv) and abs(nv - round(nv)) > 0.01:  # head counts are whole numbers
                W(pid, c, f'kept from base CWAR: {fn} {at(k)} = {nv:,.2f} is not a whole number, so it is not a head count')
                notes.append(f'{pid} {NAMES[c]}: WPR {at(k)} = {nv:,.2f} is not a whole number; not changed'); continue
            if c == 'CH' and cur.get('RESET') and num(nv):  # safe-hours counter restarted after an accident
                notes.append(f'{pid} Safe Manhours: {fmt(c, old)} → {fmt(c, nv)}, below the total manhours: the safe-hours counter restarted after an accident')
            W(pid, c, f'{fn} → {at(k)}')
            if old == nv or (num(old) and num(nv) and abs(old-nv) < 1e-6): continue
            if isinstance(old, datetime.datetime) and isinstance(nv, datetime.datetime) and old.date()==nv.date(): continue
            plan.append(dict(p=p, id=pid, row=i+1, col=c, old=old, new=nv, src=f'{fn} → {at(k)}'))
        for fc, gc in (('BF','BG'), ('CO','CP')):
            if num(cw(fc)) and num(cw(gc)) and abs(cw(fc)-cw(gc)) < 1e-12:
                g = [x for x in plan if x['id']==pid and x['col']==gc]
                if g: plan.append(dict(g[0], col=fc, old=cw(fc), src=g[0]['src']+f' (same as {gc})'))
                W(pid, fc, f'same as {gc}: ' + why.get((pid, gc), 'kept'))
            elif num(cw(fc)):
                notes.append(f'{pid} {fc} kept (tracked separately from {gc})')
                W(pid, fc, f'kept from base CWAR: in the base {fc} ({fmt(fc, cw(fc))}) is not equal to {gc} ({fmt(gc, cw(gc))}), so it is treated as a frozen baseline')
        for c, k in LABELLED:  # labelled fields: taken as reported
            nv, old = cur.get(k), cw(c)
            if not num(nv) or nv <= 0: W(pid, c, f'kept from base CWAR: no FIR value found in {fn} (FIR Summary / FIR Value (Todate) / Submitted Invoices)')
            else: W(pid, c, f'{fn} → {R.get(k, "?")}')
            if num(nv) and nv > 0 and not (num(old) and abs(old-nv) < 1):
                plan.append(dict(p=p, id=pid, row=i+1, col=c, old=old, new=nv, src=f'{fn} → {R.get(k, "?")}'))
        if any(x['id']==pid for x in plan):
            dd = cur.get('A')
            plan.append(dict(p=p, id=pid, row=i+1, col='BC', old=cw('BC'), new=rd, src='CWAR report date'))
            W(pid, 'BC', 'CWAR report date (set for every updated project)')
            if isinstance(dd, datetime.datetime) and (rd-dd).days > 10: notes.append(f'{pid}: WPR data date {dd:%d-%b-%Y} is old')
        else:
            skipped.append((p,pid,'no change in WPR')); W(pid, 'BC', 'kept from base CWAR: nothing changed for this project')
    # finance from PORTFOLIO FINANCIAL PERFORMANCE (official MODON figures, taken as reported)
    pf, pdt = find_pfp(root, [os.path.dirname(os.path.abspath(base))], curw)
    if pf:
        P = read_pfp(pf); src = os.path.basename(pf)
        for p, pid in IDS.items():
            if pid not in rowi or pid not in P or pid in COMPLETE: continue
            i = rowi[pid]; r = b[i]; q = P[pid]
            for c, k in (('AM','Executed_Work_Value'), ('AN','Value_of_Invoice_Paid'), ('AJ','Date_Last_Invoice_Paid')):
                old = r[CI(c)-1]; nv = q.get(k)
                W(pid, c, f'{src} → Master Data, row Project_Code = {pid}, column {k}' + (' (dd-mm-yyyy; day/month corrected)' if c == 'AJ' else ''))
                if c == 'AJ':
                    if num(old): old = datetime.datetime(1899,12,30) + datetime.timedelta(days=old)
                    nv = pfp_date(nv, old, pdt, lambda m: (notes.append(f'{pid} AJ: {m}'), W(pid, 'AJ', f'kept from base CWAR: {src} Master Data {k} = {m}')))
                    po = pfp_date(old, None, None, lambda m: None) if isinstance(old, str) else old
                    if nv is None or (isinstance(po, datetime.datetime) and po.date() == nv.date()): continue
                else:
                    if not num(nv) or nv <= 0: W(pid, c, f'kept from base CWAR: {src} Master Data {k} is empty/0 for {pid}'); continue
                    if num(old) and abs(old-nv) < 1: continue
                    if c == 'AG': nv = int(nv)
                plan.append(dict(p=p, id=pid, row=i+1, col=c, old=r[CI(c)-1], new=nv, src=why[(pid, c)]))
        notes.append(f'Finance (AJ, AM, AN) from {src}.')
        # supervision contracts (CWAR column D = Supervision): every weekly field from the financial file
        for pid, i in rowi.items():
            r = b[i]
            if pid in IDS.values() or pid not in P or str(r[3] or '').strip().lower() != 'supervision': continue
            q = P[pid]; ev, pd, li, fp = q.get('Executed_Work_Value'), q.get('Value_of_Invoice_Paid'), q.get('Last_invoice'), q.get('Financial_Progress_%')
            M = f'{src} → Master Data, row Project_Code = {pid}, column'
            want = {}
            if num(ev) and ev > 0:
                for c in ('AD', 'AL', 'AM'): want[c] = (ev, f'{M} Executed_Work_Value')
            if num(pd) and pd > 0: want['AN'] = (pd, f'{M} Value_of_Invoice_Paid')
            if num(ev) and num(pd) and ev >= pd: want['AK'] = (ev - pd, f'{M} Executed_Work_Value − Value_of_Invoice_Paid')
            if num(li) and li > 0:
                want['AE'] = want['AG'] = (int(li), f'{M} Last_invoice')
                want['AH'] = (int(li) - 1, f'{M} Last_invoice − 1')
            if num(fp) and fp > 0:
                for c in ('BF', 'BG', 'BH', 'CO', 'CP', 'CQ'): want[c] = (fp, f'{M} Financial_Progress_%')
            old = r[CI('AJ')-1]
            if num(old): old = datetime.datetime(1899,12,30) + datetime.timedelta(days=old)
            dj = pfp_date(q.get('Date_Last_Invoice_Paid'), old, pdt, lambda m: W(pid, 'AJ', f'kept from base CWAR: {M} Date_Last_Invoice_Paid = {m}'))
            if dj: want['AJ'] = (dj, f'{M} Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected)')
            ch = False
            for c, (nv, t) in want.items():
                W(pid, c, t); o = r[CI(c)-1]
                if isinstance(nv, datetime.datetime):
                    po = pfp_date(o, None, None, lambda m: None) if isinstance(o, str) else (datetime.datetime(1899,12,30) + datetime.timedelta(days=o) if num(o) else o)
                    if isinstance(po, datetime.datetime) and po.date() == nv.date(): continue
                elif num(o) and abs(o - nv) < (1e-6 if c in PCT else 0.01): continue
                plan.append(dict(p='S', id=pid, row=i+1, col=c, old=o, new=nv, src=t)); ch = True
            for c in ('AF', 'AY', 'CD', 'CE', 'CF', 'CG', 'CH', 'CI', 'CJ', 'CK', 'CL'):
                W(pid, c, 'kept from base CWAR: supervision contract, this column is not in the financial file')
            # the manual CWAR moves BC of every supervision contract to the report date, changed or not
            plan.append(dict(p='S', id=pid, row=i+1, col='BC', old=r[CI('BC')-1], new=rd, src='CWAR report date'))
            W(pid, 'BC', 'CWAR report date (set for every supervision contract)')
    # AG / AH = number of invoices whose running total in the WPR Invoice Log equals AM / AN; AK = value of invoice no. AH
    for pid, (cur, wsrc) in wprs.items():
        inv = cur.get('INV') or []
        if not inv:
            for c in ('AG','AH','AK'): W(pid, c, f'kept from base CWAR: no Invoice Log sheet (with Gross Value / Date Paid columns) in {wsrc}')
            continue
        i = rowi[pid]; r = b[i]; p = [k for k, v in IDS.items() if v == pid][0]
        val = lambda c: next((x['new'] for x in plan if x['id'] == pid and x['col'] == c), r[CI(c)-1])
        cum, t = [], 0
        for g in inv: t += g; cum.append(t)
        def count(v):
            if not num(v) or v <= 0: return None
            k = [n+1 for n, c in enumerate(cum) if abs(c - v) <= max(5, v * 0.0005)]
            return k[0] if k else None
        ag, ah = count(val('AM')), count(val('AN'))
        for c, nv in (('AG', ag), ('AH', ah)):
            if c == 'AK' and ah is None and nv is not None: continue
            old = r[CI(c)-1]
            tgt = 'AM' if c == 'AG' else 'AN'
            if nv is None:
                notes.append(f'{pid} {c}: invoice values in the WPR Invoice Log do not add up to the {"approved" if c=="AG" else "paid"} value; not changed')
                W(pid, c, f'kept from base CWAR: no running total of the {wsrc} {cur.get("IL","Invoice Log")} equals {tgt} = {fmt(tgt, val(tgt))} (totals: ' + ', '.join(f'{n+1}: {x:,.0f}' for n, x in enumerate(cum)) + ')'); continue
            W(pid, c, f'{wsrc} → {cur.get("IL","Invoice Log")}: invoices 1..{nv} add up to {tgt} = {fmt(tgt, val(tgt))}')
            if num(old) and abs(old - nv) < 0.5: continue
            if c in ('AG', 'AH') and num(old) and nv < old:
                notes.append(f'{pid} {c}: lowered {old} -> {nv}: the Invoice Log running total matches the {"approved" if c=="AG" else "paid"} value at invoice {nv} (please check)')
            plan.append(dict(p=p, id=pid, row=i+1, col=c, old=old, new=nv, src=why[(pid, c)]))
        # AK = Gross Value of invoice number AH (the final AH: updated or as in the CWAR)
        fah = val('AH'); old = r[CI('AK')-1]
        invn = cur.get('INVN') or {}
        if num(fah) and fah == int(fah) and (int(fah) in invn or 1 <= int(fah) <= len(inv)):
            nv = invn[int(fah)] if int(fah) in invn else inv[int(fah)-1]
            rf = (cur.get('INVNR') or {}).get(int(fah)) if int(fah) in invn else cur['INVR'][int(fah)-1]
            W(pid, 'AK', f'{wsrc} → {rf}: Gross Value of invoice #{int(fah)} (invoice number = AH {int(fah)})')
            if not (num(old) and abs(old - nv) < 1):
                plan.append(dict(p=p, id=pid, row=i+1, col='AK', old=old, new=nv, src=why[(pid, 'AK')]))
        else: W(pid, 'AK', f'kept from base CWAR: invoice #{fah} (AH) is not in the {wsrc} Invoice Log')
    else:
        if not pf: notes.append('No PORTFOLIO_FINANCIAL_PERFORMANCE file found: AG, AJ, AM, AN not changed.')
    for x in plan:  # a cumulative value lower than last week: taken, but flagged as not normal
        o, n = x['old'], x['new']
        if x['col'] in CUMUL and num(o) and num(n) and n < o - (1e-6 if x['col'] in PCT else 0.5):
            x['low'] = True; flag = f' ⚠ LOWER than last week ({fmt(x["col"], o)} → {fmt(x["col"], n)}): not normal, please check'
            x['src'] += flag; why[(x['id'], x['col'])] = why.get((x['id'], x['col']), '') + flag
    write(base, out, plan, b, rd)
    report(out, plan, notes, skipped, base, calw, curw, rd)
    srcs = {}
    for pid in list(IDS.values()) + sorted({q for q, c in why if q not in IDS.values()}):
        if pid not in rowi: continue
        d = srcs[pid] = {}
        for (q, c), t in why.items():
            if q == pid: d[c] = t
    srcs['_base'] = os.path.basename(base)
    json.dump(srcs, open(out[:-5] + '.sources.json', 'w'), ensure_ascii=False, indent=1)

def ser(v):
    if isinstance(v, datetime.datetime): return str((v-datetime.datetime(1899,12,30)).days)
    return repr(float(v)) if isinstance(v, float) else str(v)

def setcells(xml, changes):
    for ref, val in changes.items():
        m = re.search(r'<c r="%s"((?: [a-z]+="[^"]*")*)(?:/>|>(.*?)</c>)' % ref, xml, re.S)
        if not m: raise SystemExit('missing cell ' + ref)
        if '<f' in (m.group(2) or ''): raise SystemExit('refusing to overwrite formula cell ' + ref)
        attrs = re.sub(r' t="[^"]*"', '', m.group(1))
        xml = xml[:m.start()] + f'<c r="{ref}"{attrs}><v>{ser(val)}</v></c>' + xml[m.end():]
    return xml

def sheet_paths(z):
    wbx = z.read('xl/workbook.xml').decode('utf8'); rels = z.read('xl/_rels/workbook.xml.rels').decode('utf8')
    out = {}
    for name, rid in re.findall(r'<sheet name="([^"]+)" sheetId="\d+"(?: state="\w+")? r:id="(rId\d+)"', wbx):
        t = re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid, rels).group(1)
        out[name] = 'xl/' + t.lstrip('/').replace('xl/','')
    return out

def write(base, out, plan, b, rd):
    z = zipfile.ZipFile(base); sp = sheet_paths(z)
    s9 = z.read(sp['CWAR']).decode('utf8')
    ch = {f"{x['col']}{x['row']}": x['new'] for x in plan}; ch['B4'] = rd
    s9 = setcells(s9, ch)
    # roll hidden 'old' sheet (previous week, used by Weekly Delta and CMC) to BASE values of BG/BH
    o = read_sheet(base, 'old')
    orow = {}
    for i, r in enumerate(o[6:], start=7):
        if len(r) > 2 and r[2]: orow.setdefault(str(r[2]).strip(), i)
    s8 = z.read(sp['old']).decode('utf8'); och = {}
    for r in b[6:]:
        pid = str(r[2]).strip() if len(r) > 2 and r[2] else None
        if pid not in orow: continue
        for col, idx in (('BG',58), ('BH',59)):
            ref = f'{col}{orow[pid]}'
            m = re.search(r'<c r="%s"((?: [a-z]+="[^"]*")*)(?:/>|>(.*?)</c>)' % ref, s8, re.S)
            if num(r[idx]) and m and '<f' not in (m.group(2) or ''): och[ref] = r[idx]
    s8 = setcells(s8, och)
    wbx = z.read('xl/workbook.xml').decode('utf8')
    if 'fullCalcOnLoad' not in wbx: wbx = re.sub(r'<calcPr ', '<calcPr fullCalcOnLoad="1" ', wbx, count=1)
    with zipfile.ZipFile(out, 'w') as zo:
        for it in z.infolist():
            d = z.read(it.filename)
            if it.filename == sp['CWAR']: d = s9.encode('utf8')
            elif it.filename == sp['old']: d = s8.encode('utf8')
            elif it.filename == 'xl/workbook.xml': d = wbx.encode('utf8')
            zo.writestr(it, d, compress_type=zipfile.ZIP_DEFLATED)
    # CSV of CWAR sheet (stored values; formulas recalculate in Excel)
    n = read_sheet(out, 'CWAR')
    with open(out[:-5] + '.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); w.writerow([str(h or '').replace('\n',' ') for h in n[5][1:145]])
        for r in n[6:]:
            if len(r) > 2 and r[2]:
                w.writerow([(v.strftime('%d-%b-%Y') if isinstance(v, datetime.datetime) else
                             (v.replace('\n',' | ') if isinstance(v,str) else ('' if v is None else v))) for v in r[1:145]])

def fmt(c, v):
    if v is None: return '—'
    if isinstance(v, datetime.datetime): return v.strftime('%d-%b-%Y')
    if c in PCT and num(v): return f'{v*100:.2f}%'
    if c in ('AL','AD','AK','AM','AN') and num(v): return f'{v:,.2f}'
    return f'{v:,.0f}' if num(v) else str(v)

def report(out, plan, notes, skipped, base, calw, curw, rd):
    L = [f'# CWAR update — {rd:%d-%b-%Y}\n',
         f'Base: **{os.path.basename(base)}**. Source: contractor WPRs in engmostafa2982-sudo/PROJECTS- folder `{curw}`; mapping checked against `{calw}`.\n',
         f'- CWAR!B4 report date -> {rd:%d-%b-%Y}. Hidden `old` sheet rolled to the base values of BG/BH (Weekly Delta).',
         '- Input cells only; formulas, charts, pivots and slicers untouched; Excel recalculates on open.',
         '- Finance: AM/AN/AJ from the Portfolio Financial Performance file (Master Data); supervision contracts (column D = Supervision) take every weekly field from that file; AG/AH by matching AM/AN to the WPR Invoice Log running total; AK = Gross Value of invoice number AH in the Invoice Log; AD from the WPR "FIR Value (Todate)".',
         '- Projects with no WPR Excel: progress from the contractor PowerPoint (Planned / Earned chart, cumulative S-curve at the report date, invoice period and FIR value on the financial slide). Plan manpower (CD) = WPR "Total Plan" (manual + non-manual planned). Total manhours (CG) = HSE-Stat "Total Hours Worked" Cumulative; safe manhours (CH) = DB!EV4, which restarts after an accident (then it is taken even if lower). Quality NCRs (CL) = Quality-Stat NCR issued (or DB!BD4 if larger).',
         f'- Substantial Complete, not updated: {", ".join(sorted(COMPLETE))}.',
         '- A cumulative value lower than last week is taken from the source file and listed under "Lower than last week (not normal)".\n',
         '## Summary\n', '| # | ID | Source | Plan % | Actual % |', '|---|---|---|---|---|']
    ids = []
    for x in plan:
        if x['id'] not in ids: ids.append(x['id'])
    for pid in ids:
        xs = [x for x in plan if x['id']==pid]; g = {x['col']: x for x in xs}
        pl = f"{fmt('BG',g['BG']['old'])} → {fmt('BG',g['BG']['new'])}" if 'BG' in g else 'unchanged'
        ac = f"{fmt('BH',g['BH']['old'])} → {fmt('BH',g['BH']['new'])}" if 'BH' in g else 'unchanged'
        L.append(f"| {xs[0]['p']} | {pid} | {xs[0]['src'].split(' (')[0]} | {pl} | {ac} |")
    L += ['\n## Not updated\n', '| # | ID | Reason |', '|---|---|---|'] + [f'| {p} | {i} | {r} |' for p,i,r in skipped]
    low = [x for x in plan if x.get('low')]
    L += ['\n## Lower than last week (not normal)\n']
    L += ['Cumulative values that went down. The new value from the source file is in the CWAR; please check it with the contractor.\n',
          '| ID | Cell | Field | Last week | This week | Source |', '|---|---|---|---|---|---|']
    L += [f"| {x['id']} | {x['col']}{x['row']} | {NAMES[x['col']]} | {fmt(x['col'],x['old'])} | {fmt(x['col'],x['new'])} | {x['src'].split(' ⚠')[0]} |" for x in low] or ['| — | | none | | | |']
    L += ['\n## Points to check\n']
    for x in plan:
        o, n = x['old'], x['new']
        if x['col']=='AY' and isinstance(o,datetime.datetime) and abs((n-o).days) > 30: L.append(f"- {x['id']} forecast moved {(n-o).days} days: {fmt('AY',o)} → {fmt('AY',n)}")
        if x['col'] in ('CE','CF') and num(o) and o and abs(n-o)/o > 0.3: L.append(f"- {x['id']} {NAMES[x['col']]}: {o} → {n}")
    L += [f'- {n}' for n in notes]
    L += ['\n## All cell changes (CWAR sheet)\n', '| ID | Cell | Field | Before | After | Source |', '|---|---|---|---|---|---|']
    L += [f"| {x['id']} | {x['col']}{x['row']} | {NAMES[x['col']]} | {fmt(x['col'],x['old'])} | {fmt(x['col'],x['new'])} | {x['src']} |" for x in plan]
    open(out[:-5] + '.changes.md', 'w').write('\n'.join(L) + '\n')
    print(f'{len(plan)} cells, {len(ids)} projects updated, {len(skipped)} not updated')

if __name__ == '__main__':
    main(*sys.argv[1:7])
