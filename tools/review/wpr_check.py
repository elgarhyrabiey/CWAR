"""WPR vs schedule cross-check (wpr-vs-schedule-check skill), for the MODON WPR template.

usage: python3 wpr_check.py CUR_WPR.xlsx P6.json OUT.xlsx [--prev PREV_WPR.xlsx] [--id PROJECT_ID] [--email OUT.md]
Values are found by their labels (the template shifts rows between projects). Compares the WPR with the P6
update of the same week (P6.json written by p6_review.py) and checks the WPR internally. Writes the Arabic
RTL workbook, the contractor email (markdown) and prints a JSON summary used by the one-page review.
"""
import argparse, datetime, difflib, json, re, sys, warnings
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as CL
warnings.filterwarnings('ignore')

num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
norm = lambda v: ' '.join(str(v).split()).lower() if isinstance(v, str) else ''
LRM = '\u200e'

def todate(v):
    if isinstance(v, datetime.datetime): return v
    if isinstance(v, datetime.date): return datetime.datetime(v.year, v.month, v.day)
    if isinstance(v, str):
        for f in ('%Y-%m-%d', '%d-%m-%Y', '%d/%m/%Y', '%d-%b-%Y', '%d-%b-%y'):
            try: return datetime.datetime.strptime(v.strip()[:11], f)
            except ValueError: pass
    return None

def fdate(v):
    d = todate(v); return d.strftime('%d-%m-%Y') if d else ('—' if v in (None, '') else str(v))

class WPR:
    """The workbook as grids of values, with label lookups."""
    def __init__(self, path, rows=200, cols=60):
        wb = load_workbook(path, read_only=True, data_only=True)
        self.path = path; self.names = [s.strip() for s in wb.sheetnames]; self.g = {}
        for ws in wb.worksheets:
            n = 700 if 'procurement' in ws.title.lower() else rows
            self.g[ws.title.strip()] = [list(r) for r in ws.iter_rows(min_row=1, max_row=n, max_col=cols, values_only=True)]
    def sheet(self, *keys):
        for k in keys:
            for n in self.g:
                if n.lower() == k.lower(): return n
        for k in keys:
            for n in self.g:
                if n.lower().startswith(k.lower()): return n
        return None
    def cell(self, sh, r, c):
        g = self.g.get(sh) or []
        return g[r][c] if 0 <= r < len(g) and 0 <= c < len(g[r]) else None
    def find(self, sh, label, exact=False, start=False):
        """(row, col) of the first cell whose text matches the label."""
        lab = norm(label)
        for i, r in enumerate(self.g.get(sh) or []):
            for j, v in enumerate(r):
                t = norm(v)
                if t and (t == lab if exact else t.startswith(lab) if start else lab in t): return i, j
        return None
    def right(self, sh, label, n=4, kind=None, **kw):
        p = self.find(sh, label, **kw)
        if not p: return None
        for k in range(1, n + 1):
            v = self.cell(sh, p[0], p[1] + k)
            if v in (None, ''): continue
            if kind == 'date' and not todate(v): continue
            if kind == 'num' and not num(v): continue
            return v
        return None
    def below(self, sh, label, n=2, **kw):
        p = self.find(sh, label, **kw)
        if not p: return None
        for k in range(1, n + 1):
            v = self.cell(sh, p[0] + k, p[1])
            if v not in (None, ''): return v
        return None

def milestones_main(w, sh):
    """Construction milestones table of the main sheet: [(name, original, latest, forecast)]."""
    p = w.find(sh, 'Milestones', exact=True)
    out = []
    if not p: return out
    hdr = [norm(x) for x in w.g[sh][p[0]]]
    col = lambda key: next((j for j, h in enumerate(hdr) if h.startswith(key)), None)
    co, cl, cf = col('original'), col('latest'), col('forecast')
    for i in range(p[0] + 1, min(p[0] + 25, len(w.g[sh]))):
        nm = w.cell(sh, i, p[1])
        if not isinstance(nm, str) or not nm.strip() or nm.strip().startswith('#'): continue
        out.append((nm.strip(), todate(w.cell(sh, i, co)) if co is not None else None, todate(w.cell(sh, i, cl)) if cl is not None else None,
                    todate(w.cell(sh, i, cf)) if cf is not None else None))
    return out

def sheet_changes(cur, prev):
    """Changed cells per sheet, prev vs current WPR."""
    out = {}
    for n, g in cur.g.items():
        pg = prev.g.get(n)
        if pg is None: out[n] = None; continue
        ch = tot = 0
        for i, r in enumerate(g):
            for j, v in enumerate(r):
                pv = pg[i][j] if i < len(pg) and j < len(pg[i]) else None
                if v in (None, '') and pv in (None, ''): continue
                tot += 1
                if v != pv and not (num(v) and num(pv) and abs(v - pv) < 1e-9): ch += 1
        out[n] = (ch, tot)
    return out

AR = {'Weekly Progress Report': 'الملف الرئيسي', 'Manpower': 'ملف العمالة', 'Procurement': 'ملف المشتريات', 'Milestones': 'ملف المعالم',
      'HSE-Stat': 'ملف إحصائيات السلامة', 'HSE': 'ملف السلامة', 'Quality-Stat': 'ملف إحصائيات الجودة', 'Quality': 'ملف الجودة',
      'FIR Summary': 'ملف ملخص طلبات الفحص', 'Invoice Log': 'ملف سجل المستخلصات', 'Major Quantities': 'ملف الكميات الرئيسية',
      'Progress': 'ملف الإنجاز', 'Schedule': 'ملف الجدول الزمني', 'Testing': 'ملف الاختبار والتشغيل', 'Conclusion': 'ملف الخلاصة',
      'EV-Chart Data Weekly': 'ملف بيانات منحنى القيمة المكتسبة', 'Physical-Chart Data Weekly': 'ملف بيانات المنحنى الفيزيائي',
      'Financial Progress': 'ملف الإنجاز المالي', 'General Information': 'ملف المعلومات العامة', 'CCO': 'ملف أوامر التغيير', 'Photos': 'ملف الصور',
      'DB': 'ملف قاعدة البيانات', 'Codes': 'ملف الأكواد'}
def ar(n):
    for k, v in AR.items():
        if n.strip().lower() == k.lower(): return v
    return f'ملف {n.strip()}'
MUST_CHANGE = ('weekly progress report', 'manpower', 'hse-stat', 'progress', 'ev-chart', 'physical-chart', 'milestones', 'quality-stat', 'procurement', 'db')

def analyze(cur, p6, prev=None, pid=None):
    R = {k: [] for k in ('summary', 'milestones', 'ev', 'manpower', 'hours', 'procurement', 'fir', 'hse', 'other')}
    def row(sec, item, a, asrc, b, bsrc, ok, note='', diff=None):
        if not p6 and (str(bsrc).startswith('Primavera') or bsrc == 'غير موجود في الجدول' or sec == 'milestones'): return   # no XER this week
        R[sec].append(dict(item=item, a=a, asrc=asrc, b=b, bsrc=bsrc, ok=ok, note=note, diff=diff))
    M = cur.sheet('Weekly Progress Report')
    st = p6.get('status', {}); cn = p6.get('counts', {}); pr = p6.get('project', {})
    p6fin, p6dd = todate(st.get('finish_cur')), todate(st.get('dd_cur'))
    cfin = todate(st.get('contract_finish'))
    s = {}
    if M:
        dd = cur.right(M, 'Data Date', 6, kind='date', exact=True)
        fc = cur.right(M, 'Forecast Completion', 3, kind='date')
        rc = cur.right(M, 'Revised Completion', 3, kind='date')
        oc = cur.right(M, 'Original Completion', 3, kind='date', start=True)
        var = cur.right(M, 'Variance', 3, kind='num', exact=True)
        s.update(dd=todate(dd), fc=todate(fc), rc=todate(rc), oc=todate(oc), var=var)
        s.update(pname=cur.right(M, 'Project Name', 3, exact=True), contractor=cur.right(M, 'Contractor', 3, exact=True), consultant=cur.right(M, 'Consultant', 3, exact=True))
        row('summary', 'تاريخ التحديث الأسبوعي', fdate(dd), 'الملف الرئيسي', fdate(p6dd), 'Primavera P6',
            bool(todate(dd) and p6dd and abs((todate(dd) - p6dd).days) <= 2), 'تاريخ التقرير يختلف عن تاريخ التحديث' if todate(dd) and p6dd and abs((todate(dd) - p6dd).days) > 2 else '')
        okf = bool(todate(fc) and p6fin and abs((todate(fc) - p6fin).days) <= 1)
        row('summary', 'تاريخ الانتهاء المتوقع', fdate(fc), 'الملف الرئيسي', fdate(p6fin), 'Primavera P6', okf,
            '' if okf else f'فرق {LRM}{(todate(fc) - p6fin).days if todate(fc) and p6fin else "—"}{LRM} يوم', diff=(todate(fc) - p6fin).days if todate(fc) and p6fin else None)
        p6delay = st.get('delay_cur')
        okv = num(var) and p6delay is not None and abs(-var - p6delay) <= 1 or (num(var) and p6delay is not None and abs(var - p6delay) <= 1)
        row('summary', 'التأخير عن التاريخ التعاقدي (يوم)', var, 'الملف الرئيسي', p6delay, 'Primavera P6', bool(okv),
            '' if okv else 'قيمة التأخير في التقرير لا تطابق الجدول الزمني')
        if todate(rc) and todate(rc) == todate(cur.right(M, 'Site Handover', 3, kind='date')):
            row('summary', 'تاريخ Revised Completion', fdate(rc), 'الملف الرئيسي', 'يساوي تاريخ استلام الموقع', '', False, 'تاريخ غير صحيح')
        pe = cur.right(M, 'Phys. Earned %', 3, kind='num'); pp = cur.right(M, 'Phys. Plan %', 3, kind='num')
        s.update(phys_earned=pe, phys_plan=pp)
        lb, le = cn.get('labor_budget') or 0, p6.get('progress', {}).get('labor_earned')
        la = p6.get('progress', {}).get('labor_actual')
        if num(pe) and lb and num(le):
            p6e = le / lb; ok = abs(pe - p6e) <= 0.005
            uses_actual = not ok and num(la) and abs(pe - la / lb) <= 0.002
            row('ev', 'الإنجاز الفيزيائي المكتسب', f'{pe:.2%}', 'الملف الرئيسي', f'{p6e:.2%}', 'Primavera P6 (الساعات المكتسبة ÷ المخططة)', ok,
                '' if ok else 'التقرير يحسب الإنجاز من الساعات الفعلية بدلا من المكتسبة' if uses_actual else 'نسبة الإنجاز الفيزيائي لا تطابق الجدول الزمني')
            s['uses_actual'] = bool(uses_actual)
        if num(la) and num(le) and le and abs(la - le) / le > 0.01:
            row('hours', 'الساعات الفعلية في الجدول الزمني', round(la), 'Primavera P6', round(le), 'الساعات المكتسبة', False,
                'الساعات الفعلية لا تساوي المكتسبة')
        # schedule statistics
        p = cur.find(M, 'Total Act.', start=True)
        if p:
            vals = {norm(cur.cell(M, p[0], p[1] + k)): cur.cell(M, p[0] + 1, p[1] + k) for k in range(0, 5)}
            for lab, key, nm in (('total act.', 'total', 'إجمالي الأنشطة'), ('not started', 'not_started', 'أنشطة لم تبدأ'),
                                 ('in progress', 'active', 'أنشطة جارية'), ('completed', 'complete', 'أنشطة مكتملة')):
                v = vals.get(lab)
                if num(v) and cn.get(key) is not None:
                    row('summary', nm, v, 'الملف الرئيسي', cn[key], 'Primavera P6', abs(v - cn[key]) < 0.5, '' if abs(v - cn[key]) < 0.5 else 'لا يطابق عدد الأنشطة في الجدول')
        crit = cur.below(M, 'Critical Path Activities', 2)
        if num(crit) and cn.get('critical') is not None:
            row('summary', 'الأنشطة الحرجة', crit, 'الملف الرئيسي', cn['critical'], 'Primavera P6 (فائض ≤ صفر)', abs(crit - cn['critical']) < 0.5,
                '' if abs(crit - cn['critical']) < 0.5 else 'عدد الأنشطة الحرجة لا يطابق الجدول')
        # milestones
        p6m = p6.get('milestones') or []
        names = [m['name'].lower() for m in p6m]
        for nm, o, l, f in milestones_main(cur, M):
            if re.search(r'award|sign|handover|commencement', nm, re.I): continue   # contract dates, not P6 milestones
            best = difflib.get_close_matches(nm.lower(), names, 1, 0.55)
            fx = f or l
            if best:
                m = p6m[names.index(best[0])]; c6 = todate(m['cur'])
                ok = bool(fx and c6 and abs((fx - c6).days) <= 1)
                note = '' if ok else (f'فرق {LRM}{(fx - c6).days}{LRM} يوم عن الجدول' if fx and c6 else 'التاريخ غير موجود')
                if fx and s.get('dd') and fx < s['dd'] and not m['done']: ok = False; note = 'تاريخ متوقع منقضي لمعلم لم يكتمل'
                row('milestones', nm[:60], fdate(fx), 'الملف الرئيسي', fdate(c6), f'Primavera P6 {m["code"]}', ok, note, diff=(fx - c6).days if fx and c6 else None)
            else:
                row('milestones', nm[:60], fdate(fx), 'الملف الرئيسي', '—', 'غير موجود في الجدول', False, 'المعلم غير موجود في الجدول الزمني')
        # headcount vs hours
        tp, ta = cur.below(M, 'Total Plan', 2, exact=True), cur.below(M, 'Total Actual', 2, exact=True)
        s.update(hc_plan=tp, hc_act=ta)
        if num(tp) and num(ta):
            row('manpower', 'إجمالي العمالة (مخطط / فعلي)', f'{tp:,.0f} / {ta:,.0f}', 'الملف الرئيسي', '', '', ta >= 0.8 * tp,
                '' if ta >= 0.8 * tp else f'العمالة الفعلية أقل من المخطط بنسبة {LRM}{1 - ta / tp:.0%}{LRM}' if tp else '')
        H = cur.sheet('HSE-Stat')
        if H and num(ta) and ta:
            wk = cur.right(H, 'Total Hours Worked', 3, kind='num')
            if num(wk):
                exp = ta * 60; ok = 0.6 * exp <= wk <= 1.4 * exp
                row('hours', 'ساعات العمل الأسبوعية', f'{wk:,.0f}', 'ملف إحصائيات السلامة', f'{exp:,.0f}', 'العمالة الفعلية × 6 أيام × 10 ساعات', ok,
                    '' if ok else 'ساعات العمل لا تتناسب مع العمالة')
    # FIR / invoices
    F = cur.sheet('FIR Summary')
    if F and M:
        sub = cur.right(M, 'Submitted Invoices', 3, kind='num')
        tot = None
        for lab in ('Cum Up To Date FIR', 'Total FIR Amount'):
            tot = cur.below(F, lab, 2)
            if num(tot): break
        if num(sub) and num(tot):
            ok = tot >= sub - 1
            row('fir', 'إجمالي طلبات الفحص مقابل المستخلصات المقدمة', f'{tot:,.2f}', 'ملف ملخص طلبات الفحص', f'{sub:,.2f}', 'الملف الرئيسي', ok,
                '' if ok else 'إجمالي طلبات الفحص أقل من المستخلصات المقدمة', diff=tot - sub)
    Q = cur.sheet('Quality-Stat')
    if Q:
        for i, r in enumerate(cur.g[Q][:15]):
            lab = norm(r[0]) if r else ''
            if lab and len(r) > 3 and num(r[2]) and num(r[3]) and r[3] > r[2] and r[2] > 0:
                row('other', f'{str(r[0]).strip()[:40]}: المغلق أكبر من المصدر', r[3], 'ملف إحصائيات الجودة', r[2], 'ملف إحصائيات الجودة', False, 'عدد المغلق أكبر من المصدر')
    # procurement
    P = cur.sheet('Procurement')
    if P:
        g = cur.g[P]; hi = None
        for i, r in enumerate(g[:15]):
            t = [norm(x) for x in r]
            if any('a.d.a' in x or 'actual delivery' in x for x in t) or any(x.startswith('e.d.a') for x in t): hi = i; break
        if hi is not None:
            t = [norm(x) for x in g[hi]]
            c = lambda *ks: next((j for j, x in enumerate(t) if any(x.startswith(k) for k in ks)), None)
            cpo, ceda, cada, cpct = c('po date', 'p.o date', 'po issue'), c('e.d.a', 'expected delivery'), c('a.d.a', 'actual delivery'), c('completion', '% complete')
            bad_ada = bad_pct = bad_eda = 0; n = 0
            for r in g[hi + 1:]:
                if not any(x not in (None, '') for x in r[:10]): continue
                n += 1
                if cada is not None and todate(r[cada] if cada < len(r) else None) and s.get('dd') and todate(r[cada]) > s['dd']: bad_ada += 1
                if cpct is not None and cpct < len(r) and num(r[cpct]) and r[cpct] > 1.0001: bad_pct += 1
                if cpo is not None and ceda is not None and max(cpo, ceda) < len(r) and todate(r[cpo]) and todate(r[ceda]) and todate(r[ceda]) < todate(r[cpo]): bad_eda += 1
            row('procurement', 'بنود المشتريات', n, 'ملف المشتريات', len(p6.get('proc') or []), 'أنشطة المشتريات في الجدول', True, '')
            if bad_ada: row('procurement', 'تاريخ توريد فعلي بعد تاريخ التحديث', bad_ada, 'ملف المشتريات', 0, '', False, 'تواريخ توريد فعلية مستقبلية')
            if bad_pct: row('procurement', 'نسبة إنجاز أكبر من 100%', bad_pct, 'ملف المشتريات', 0, '', False, 'نسب إنجاز غير صحيحة')
            if bad_eda: row('procurement', 'تاريخ التوريد المتوقع قبل تاريخ أمر الشراء', bad_eda, 'ملف المشتريات', 0, '', False, 'تواريخ غير منطقية')
    # identity: project ID on other sheets
    if pid:
        for sh, lab in ((cur.sheet('HSE'), 'Project'), (cur.sheet('FIR Summary'), 'Project')):
            if not sh: continue
            for r in cur.g[sh][:8]:
                for v in r:
                    if isinstance(v, str) and re.match(r'^[A-Z]{3,4}\d-\d{2}-\d{3}$', v.strip()) and v.strip() != pid:
                        row('other', f'رقم المشروع في {ar(sh)}', v.strip(), ar(sh), pid, 'رقم المشروع', False, 'بيانات منقولة من مشروع آخر')
        C = cur.sheet('Conclusion')
        if C:
            ids = {v.strip() for r in cur.g[C][:40] for v in r if isinstance(v, str) and re.match(r'^[A-Z]{3,4}\d-\d{2}-\d{3}$', v.strip())}
            for v in ids - {pid}: row('other', 'رقم المشروع في ملف الخلاصة', v, 'ملف الخلاصة', pid, 'رقم المشروع', False, 'بيانات منقولة من مشروع آخر')
    # errors (#REF!) by sheet
    for n, g in cur.g.items():
        k = sum(1 for r in g for v in r if isinstance(v, str) and v.strip().startswith('#REF'))
        if k >= 3: row('other', f'أخطاء معادلات في {ar(n)}', k, ar(n), 0, '', False, 'خلايا بها أخطاء معادلات')
    changes = sheet_changes(cur, prev) if prev else {}
    status = []
    for n, v in changes.items():
        if v is None: continue
        ch, tot = v
        must = any(n.lower().startswith(m) for m in MUST_CHANGE)
        st_ = 'غير محدث' if ch == 0 and must else 'محدث جزئيا' if must and tot and ch / tot < 0.02 else 'محدث' if ch else 'بدون تغيير'
        status.append(dict(sheet=n, ar=ar(n), changed=ch, cells=tot, status=st_, must=must))
    return R, s, status

SEC = [('summary', 'ملخص المقارنة'), ('milestones', 'المعالم'), ('ev', 'القيمة المكتسبة'), ('manpower', 'العمالة والمعدات'),
       ('hours', 'ساعات العمل'), ('procurement', 'المشتريات'), ('fir', 'FIR والمستخلصات'), ('hse', 'السلامة'), ('other', 'ملاحظات أخرى')]

def write_xlsx(path, R, status, title):
    F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True); FT = Font(name='Arial', size=12, bold=True, color='1F3B57')
    HF = PatternFill('solid', fgColor='DDE7F0'); BAD = PatternFill('solid', fgColor='F8D7D3'); th = Side(style='thin', color='9FB3C8'); B = Border(left=th, right=th, top=th, bottom=th)
    wb = Workbook(); wb.remove(wb.active)
    for key, name in SEC:
        rows = R[key]
        if not rows: continue
        ws = wb.create_sheet(name); ws.sheet_view.rightToLeft = True
        ws['A1'] = f'{title} – {name}'; ws['A1'].font = FT
        heads = ['البند', 'قيمة التقرير', 'المصدر في التقرير', 'القيمة في الجدول أو المصدر الثاني', 'المصدر الثاني', 'الفرق', 'النتيجة', 'الملاحظة']
        for j, h in enumerate(heads, 1):
            c = ws.cell(3, j, h); c.font = FB; c.fill = HF; c.border = B; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        for i, r in enumerate(rows, 4):
            diff = f'=IF(AND(ISNUMBER(B{i}),ISNUMBER(D{i})),B{i}-D{i},"")' if num(r['a']) and num(r['b']) else r['diff'] if r['diff'] is not None else ''
            vals = [r['item'], r['a'], r['asrc'], r['b'], r['bsrc'], diff, 'يطابق' if r['ok'] else 'لا يطابق', r['note']]
            vals = [f'خطأ معادلة ({v[1:]})' if isinstance(v, str) and v.startswith('#') else v for v in vals]
            for j, v in enumerate(vals, 1):
                c = ws.cell(i, j, v); c.font = F; c.border = B; c.alignment = Alignment(vertical='center', horizontal='right' if j in (1, 3, 5, 8) else 'center', wrap_text=j in (1, 8))
                if not r['ok']: c.fill = BAD
                if j in (2, 4, 6) and num(v): c.number_format = '#,##0.##'
        for j, w_ in enumerate((40, 18, 22, 22, 30, 12, 12, 40), 1): ws.column_dimensions[CL(j)].width = w_
        ws.freeze_panes = 'A4'
    if status:
        ws = wb.create_sheet('حالة تحديث الملفات'); ws.sheet_view.rightToLeft = True
        ws['A1'] = f'{title} – حالة تحديث ملفات التقرير مقارنة بالتقرير السابق'; ws['A1'].font = FT
        for j, h in enumerate(('الملف', 'اسم الملف في التقرير', 'الخلايا المتغيرة', 'إجمالي الخلايا', 'الحالة'), 1):
            c = ws.cell(3, j, h); c.font = FB; c.fill = HF; c.border = B
        order = {'غير محدث': 0, 'محدث جزئيا': 1, 'بدون تغيير': 2, 'محدث': 3}
        for i, x in enumerate(sorted(status, key=lambda x: order[x['status']]), 4):
            for j, v in enumerate((x['ar'], x['sheet'], x['changed'], x['cells'], x['status']), 1):
                c = ws.cell(i, j, v); c.font = F; c.border = B
                if x['status'] == 'غير محدث': c.fill = BAD
        for j, w_ in enumerate((34, 30, 16, 14, 14), 1): ws.column_dimensions[CL(j)].width = w_
    if not wb.worksheets:
        ws = wb.create_sheet('ملخص المقارنة'); ws.sheet_view.rightToLeft = True; ws['A1'] = f'{title}: لا توجد بيانات قابلة للمقارنة'
    wb.save(path)

EMAIL_SEC = [('أولا: الموقف الزمني', ('summary', 'milestones')), ('ثانيا: الإنجاز', ('ev',)), ('ثالثا: العمالة والمعدات وساعات العمل', ('manpower', 'hours')),
             ('رابعا: المشتريات', ('procurement',)), ('خامسا: طلبات الفحص والمستخلصات', ('fir',)), ('سادسا: السلامة', ('hse',)), ('سابعا: ملاحظات أخرى', ('other',))]

def email(R, status, s, pname, ddtxt):
    L = ['السلام عليكم ورحمة الله وبركاته،', 'تحية طيبة وبعد،', '',
         f'بالإشارة إلى التقرير الأسبوعي المقدم بتاريخ {ddtxt} لمشروع {pname}، وبعد مراجعته ومقارنته بتحديث الجدول الزمني المقدم بنفس تاريخ التحديث الأسبوعي، تبين وجود الملاحظات التالية:', '']
    k = 0
    for title, keys in EMAIL_SEC:
        pts = []
        for key in keys:
            bad = [r for r in R[key] if not r['ok']]
            if key == 'milestones' and bad: pts.append('تواريخ المعالم غير مطابقة للجدول الزمني.'); continue
            for r in bad:
                if r['item'] == 'تاريخ الانتهاء المتوقع': pts.append('تاريخ الانتهاء المتوقع في التقرير غير مطابق للجدول الزمني.')
                elif r['item'].startswith('التأخير'): pts.append('قيمة التأخير في التقرير غير مطابقة للجدول الزمني.')
                elif r['item'] == 'تاريخ التحديث الأسبوعي': pts.append('تاريخ التحديث الأسبوعي في التقرير يختلف عن تاريخ تحديث الجدول الزمني.')
                elif r['item'].startswith('أنشطة') or r['item'].startswith('إجمالي الأنشطة'):
                    t = 'إحصائيات الأنشطة في الملف الرئيسي غير مطابقة للجدول الزمني.'
                    if t not in pts: pts.append(t)
                else:
                    t = f'{r["note"] or r["item"]}.'
                    if t not in pts: pts.append(t)
        if key == 'other' and status:
            nu = [x['ar'] for x in status if x['status'] == 'غير محدث']
            if nu: pts.insert(0, f'{"، ".join(nu[:6])} غير محدث{"ة" if len(nu) > 1 else ""} مقارنة بالتقرير السابق.')
        if pts:
            L.append(title)
            for i, p in enumerate(pts, 1): L.append(f'{i}. {p}')
            L.append(''); k += 1
    if not k: L += ['لا توجد ملاحظات جوهرية على مطابقة التقرير مع تحديث الجدول الزمني.', '']
    L += ['يلزم تحديث جميع ملفات التقرير ومطابقتها مع تحديث الجدول الزمني ومع بعضها، وإعادة تقديمه خلال ثلاثة أيام عمل.', '(البيان التفصيلي في الملف المرفق)', '', 'وتفضلوا بقبول التحية،']
    return '\n'.join(L) + '\n'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cur'); ap.add_argument('p6json'); ap.add_argument('out')
    ap.add_argument('--prev'); ap.add_argument('--id'); ap.add_argument('--name', default=''); ap.add_argument('--email'); ap.add_argument('--json')
    a = ap.parse_args()
    p6 = json.load(open(a.p6json, encoding='utf-8')) if a.p6json != '-' else {}
    cur = WPR(a.cur); prev = WPR(a.prev) if a.prev else None
    R, s, status = analyze(cur, p6, prev, a.id)
    dd = s.get('dd') or todate(p6.get('status', {}).get('dd_cur'))
    write_xlsx(a.out, R, status, f'{a.id or ""} مقارنة التقرير الأسبوعي بالجدول الزمني {dd:%d-%m-%Y}' if dd else 'مقارنة التقرير الأسبوعي بالجدول الزمني')
    if a.email: open(a.email, 'w', encoding='utf-8').write(email(R, status, s, a.name or a.id or '', dd.strftime('%d/%m/%Y') if dd else ''))
    out = dict(rows={k: v for k, v in R.items()}, s={k: (v.strftime('%Y-%m-%d') if isinstance(v, datetime.datetime) else v) for k, v in s.items()}, status=status,
               mismatch=sum(1 for v in R.values() for r in v if not r['ok']), checked=sum(len(v) for v in R.values()))
    if a.json: json.dump(out, open(a.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print(f'{out["checked"]} checks, {out["mismatch"]} do not match')

if __name__ == '__main__':
    main()
