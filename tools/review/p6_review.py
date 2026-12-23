#!/usr/bin/env python3
"""Weekly P6 update review: current update vs previous update vs approved baseline -> Arabic RTL Excel.
From the p6-weekly-update-review skill, with the wpr-one-page-review patches (utf-8, calendar names,
name noise, 0.5-day OD threshold, resource budget tolerance) and extra status checks for the one-page review."""
import argparse, collections, datetime, json, re
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

def parse_xer(path):
    tables, cur, fields = {}, None, None
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            p = line.rstrip('\r\n').split('\t')
            if p[0] == '%T': cur = p[1]; tables[cur] = {'fields': [], 'rows': []}
            elif p[0] == '%F': fields = p[1:]; tables[cur]['fields'] = fields
            elif p[0] == '%R': tables[cur]['rows'].append(dict(zip(fields, p[1:] + [''] * (len(fields) - len(p) + 1))))
    return tables

def load(path):
    t = parse_xer(path)
    for k in ('CALENDAR', 'TASKPRED', 'RSRC', 'TASKRSRC', 'PROJWBS'): t.setdefault(k, {'fields': [], 'rows': []})
    id2 = {r['task_id']: r['task_code'] for r in t['TASK']['rows']}
    cal = {c['clndr_id']: dict(c, clndr_name=re.sub(r'\)-\d+$', ')', c['clndr_name'] or '')) for c in t['CALENDAR']['rows']}
    T = {}
    for r in t['TASK']['rows']:
        c = cal.get(r['clndr_id'], {}); hp = float(c.get('day_hr_cnt') or 8) or 8
        T[r['task_code']] = dict(r, hp=hp, nmk=re.sub(r'[^\x00-\x7f]', '?', r['task_name'].replace('""', '"')).strip(), cal=c.get('clndr_name'), od=float(r['target_drtn_hr_cnt'] or 0) / hp,
            rd=float(r['remain_drtn_hr_cnt'] or 0) / hp, pct=float(r['phys_complete_pct'] or 0),
            tf=float(r['total_float_hr_cnt']) / hp if r['total_float_hr_cnt'] else None)
    # relationships as a MULTISET: P6 allows several links (e.g. FS + FF) between the same two activities
    R = collections.Counter((id2[r['pred_task_id']], id2[r['task_id']], r['pred_type'], float(r['lag_hr_cnt'] or 0))
                            for r in t['TASKPRED']['rows'] if r['pred_task_id'] in id2 and r['task_id'] in id2)
    rs = {r['rsrc_id']: r for r in t['RSRC']['rows']}
    A = {(id2[r['task_id']], rs.get(r['rsrc_id'], {}).get('rsrc_short_name')): dict(r, rname=rs.get(r['rsrc_id'], {}).get('rsrc_name'))
         for r in t['TASKRSRC']['rows'] if r['task_id'] in id2}
    # activity % complete as P6 uses it: by the activity's percent complete type (physical, duration or units),
    # not always the physical % field (unused, often 0, on duration-type activities)
    ua, ur = collections.defaultdict(float), collections.defaultdict(float)
    for (c, _), x in A.items():
        ua[c] += float(x.get('act_reg_qty') or 0) + float(x.get('act_ot_qty') or 0); ur[c] += float(x.get('remain_qty') or 0)
    for c, r in T.items():
        r['pct_phys'] = r['pct']
        if r['status_code'] == 'TK_Complete': r['pct'] = 100.0
        elif r['status_code'] == 'TK_NotStart' and r.get('complete_pct_type') != 'CP_Phys': r['pct'] = 0.0
        elif r.get('complete_pct_type') == 'CP_Drtn':
            o = float(r['target_drtn_hr_cnt'] or 0)
            r['pct'] = max(0.0, min(100.0, 100 * (1 - float(r['remain_drtn_hr_cnt'] or 0) / o))) if o else 0.0
        elif r.get('complete_pct_type') == 'CP_Units':
            r['pct'] = 100 * ua[c] / (ua[c] + ur[c]) if ua[c] + ur[c] else 0.0
    P = t['PROJECT']['rows'][0]
    return dict(T=T, R=R, A=A, dd=P['last_recalc_date'], fin=P['scd_end_date'], plan_end=P['plan_end_date'],
                name=P['proj_short_name'], cal={c['clndr_name']: (c.get('day_hr_cnt'), frozenset(re.findall(r'\(d\|(\d+)\)', c.get('clndr_data') or ''))) for c in cal.values()},
                wbs={w['wbs_id']: w for w in t['PROJWBS']['rows']},
                used_cal=set(x['cal'] for x in T.values()))

D = lambda s: datetime.datetime.strptime(s[:16], '%Y-%m-%d %H:%M') if s else None
DT = lambda s: datetime.datetime.strptime(s[:10], '%Y-%m-%d') if s else None
ST = {'TK_Complete': 'مكتمل', 'TK_Active': 'جاري', 'TK_NotStart': 'لم يبدأ'}

def labor(X):
    a, b = collections.defaultdict(float), collections.defaultdict(float)
    for (c, _), x in X['A'].items():
        if x['rsrc_type'] != 'RT_Labor': continue
        a[c] += float(x['act_reg_qty'] or 0) + float(x['act_ot_qty'] or 0); b[c] += float(x['target_qty'] or 0)
    return a, b

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--baseline', required=True); ap.add_argument('--prev', required=True); ap.add_argument('--cur', required=True)
    ap.add_argument('--ref', help='older accepted update to check history rewrites against (optional)')
    ap.add_argument('--contract-finish', help='YYYY-MM-DD; default = baseline project plan end')
    ap.add_argument('--out', required=True); ap.add_argument('--json', help='write the JSON summary here')
    a = ap.parse_args()
    BL, PR, N = load(a.baseline), load(a.prev), load(a.cur); REF = load(a.ref) if a.ref else None
    T, TB, TP = N['T'], BL['T'], PR['T']
    cf = DT(a.contract_finish) if a.contract_finish else DT(BL['plan_end'] or BL['fin'])
    dd, ddp = D(N['dd']), D(PR['dd'])
    S = {}  # summary numbers
    # ---------- A. structure vs approved baseline ----------
    od = [(c, T[c]['task_name'].strip(), round(TB[c]['od'], 1), round(T[c]['od'], 1)) for c in TB if c in T and abs(TB[c]['od'] - T[c]['od']) >= 0.5]
    nm = [(c, TB[c]['task_name'].strip(), T[c]['task_name'].strip()) for c in TB if c in T and TB[c]['nmk'] != T[c]['nmk']]
    miss, extra = sorted(set(TB) - set(T)), sorted(set(T) - set(TB))
    rel_add, rel_del = sum((N['R'] - BL['R']).values()), sum((BL['R'] - N['R']).values())   # typed links incl. type/lag changes
    cpb = collections.Counter((p, s) for p, s, _, _ in BL['R'].elements()); cpn = collections.Counter((p, s) for p, s, _, _ in N['R'].elements())
    link_add, link_del = sum((cpn - cpb).values()), sum((cpb - cpn).values())   # the counts to quote in the email ("added X / deleted Y")
    pb, pn = collections.defaultdict(list), collections.defaultdict(list)
    for (p, s, ty, l), v in BL['R'].items(): pb[(p, s)] += [(ty[3:], round(l / TB[p]['hp'], 2))] * v
    for (p, s, ty, l), v in N['R'].items(): pn[(p, s)] += [(ty[3:], round(l / T[p]['hp'], 2))] * v
    fm = lambda l: ' + '.join(f'{x} {g:g}' for x, g in sorted(l)) or '-'
    rel = []
    for k in sorted(set(pb) | set(pn)):
        b, n = sorted(pb.get(k, [])), sorted(pn.get(k, []))
        if b == n: continue
        kind = 'علاقة جديدة' if not b else 'علاقة محذوفة' if not n else 'تغيير النوع أو الـ Lag أو عدد العلاقات'
        tn = lambda c: (T.get(c) or TB.get(c) or {}).get('task_name', '').strip()   # a side can be deleted from the update
        rel.append((k[0], tn(k[0]), k[1], tn(k[1]), fm(b), fm(n), kind, 'نعم' if any(g < 0 for _, g in n) else 'لا'))
    neg = sum(v for k, v in N['R'].items() if k[3] < 0)
    cstr = [(c, T[c]['task_name'].strip(), f"{TB[c]['cstr_type']} {TB[c]['cstr_date'][:10]}", f"{T[c]['cstr_type']} {T[c]['cstr_date'][:10]}") for c in TB if c in T and (TB[c]['cstr_type'], TB[c]['cstr_date']) != (T[c]['cstr_type'], T[c]['cstr_date'])]
    calch = [(c, T[c]['task_name'].strip(), TB[c]['cal'], T[c]['cal']) for c in TB if c in T and TB[c]['cal'] != T[c]['cal']]
    newcal = [k for k in N['cal'] if k not in BL['cal']]
    calmod = [k for k in N['cal'] if k in BL['cal'] and BL['cal'][k] != N['cal'][k] and k in N['used_cal']]
    rsc = []
    for k in BL['A']:
        if k not in N['A']: continue
        x, y = BL['A'][k], N['A'][k]; qa, qb = float(x['target_qty'] or 0), float(y['target_qty'] or 0)
        ua, ub = float(x['target_qty_per_hr'] or 0), float(y['target_qty_per_hr'] or 0)
        if abs(qa - qb) > max(0.05, 0.005 * qa):   # budget changes only; units/time-only differences are XER rounding
            rsc.append((k[0], T[k[0]]['task_name'].strip(), y['rname'] or k[1], round(qa, 2), round(qb, 2), round(ua, 3), round(ub, 3),
                        'تغيرت الكمية المخططة' if abs(qa - qb) > 0.01 else 'تغير المعدل لكل ساعة فقط'))
    cost = lambda X: sum(float(r['target_cost'] or 0) for r in X['A'].values())
    S['struct'] = dict(od=len(od), names=len(nm), missing=len(miss), extra=len(extra), links_added=link_add, links_deleted=link_del, typed_add=rel_add, typed_del=rel_del, rel_pairs=len(rel),
                       neg_lag=neg, cstr=len(cstr), cal_assign=len(calch), new_cal=newcal, cal_data_changed=calmod,
                       rsrc=len(rsc), rsrc_budget=sum(1 for r in rsc if r[7].startswith('تغيرت')), cost_bl=round(cost(BL)), cost_cur=round(cost(N)))
    # ---------- B. progress data ----------
    fut = [(c, T[c]['task_name'].strip(), 'بداية فعلية' if s else 'نهاية فعلية', DT(x)) for c in T for s, x in ((1, T[c]['act_start_date']), (0, T[c]['act_end_date'])) if x and D(x) > dd]
    new_st = [c for c in T if c in TP and not TP[c]['act_start_date'] and T[c]['act_start_date']]
    new_fn = [c for c in T if c in TP and not TP[c]['act_end_date'] and T[c]['act_end_date']]
    back = [(c, T[c]['task_name'].strip(), DT(T[c]['act_start_date']), DT(T[c]['act_end_date']), ST[T[c]['status_code']], T[c]['pct'] / 100) for c in new_st if D(T[c]['act_start_date']) < ddp]
    hist = []
    for lbl, X in (('التحديث السابق', PR),) + ((('التحديث المرجعي', REF),) if REF else ()):
        for c in T:
            if c not in X['T']: continue
            for f, nmf in (('act_start_date', 'البداية الفعلية'), ('act_end_date', 'النهاية الفعلية')):
                o, n = X['T'][c][f], T[c][f]
                if o and o != n: hist.append((c, T[c]['task_name'].strip(), nmf, lbl, DT(o), DT(n)))
    act = [c for c in T if T[c]['status_code'] == 'TK_Active']
    both = [c for c in act if c in TP and TP[c]['status_code'] == 'TK_Active']
    prog = []
    for c in both:
        p0, p1, r0, r1 = TP[c]['pct'], T[c]['pct'], round(TP[c]['rd'], 1), round(T[c]['rd'], 1)
        note = ('زادت نسبة الإنجاز دون تحديث المدة المتبقية' if p1 > p0 and r0 == r1 else 'لا تقدم ولم تتغير المدة المتبقية' if p1 == p0 and r0 == r1
                else 'لا تقدم' if p1 == p0 else 'تقدم مع تحديث المتبقي')
        prog.append((c, T[c]['task_name'].strip(), DT(T[c]['act_start_date']), p0 / 100, p1 / 100, r0, r1, round(T[c]['tf'], 1) if T[c]['tf'] is not None else None, note))
    rd_full = [(c, T[c]['task_name'].strip(), T[c]['pct'] / 100, round(T[c]['od'], 1), round(T[c]['rd'], 1)) for c in act if abs(T[c]['rd'] - T[c]['od']) < 0.01]
    full_active = [(c, T[c]['task_name'].strip(), round(T[c]['rd'], 1)) for c in act if T[c]['pct'] >= 100]
    regress = [(c, T[c]['task_name'].strip(), TP[c]['pct'] / 100, T[c]['pct'] / 100) for c in T if c in TP and T[c]['pct'] < TP[c]['pct'] - 0.01]
    la, lb = labor(N)
    ae = [(c, T[c]['task_name'].strip(), T[c]['pct'] / 100, round(lb[c], 1), round(la[c], 1)) for c in la if abs(la[c] - lb[c] * T[c]['pct'] / 100) > 1]
    oos = sorted(set((p, s) for p, s, ty, l in N['R'] if ty == 'PR_FS' and T[s]['act_start_date'] and not T[p]['act_end_date']))
    oos_prev = set((p, s) for p, s, ty, l in PR['R'] if ty == 'PR_FS' and PR['T'][s]['act_start_date'] and not PR['T'][p]['act_end_date'])
    S['progress'] = dict(new_starts=len(new_st), new_finishes=len(new_fn), backdated=len(back), future=len(fut), hist_changed=len(hist),
                         active=len(act), active_both=len(both), no_progress=sum(1 for r in prog if r[8].startswith('لا تقدم ولم')),
                         pct_up_rd_same=sum(1 for r in prog if r[8].startswith('زادت')), rd_equals_od=len(rd_full), full_but_active=len(full_active),
                         regress=len(regress), act_ne_earned=len(ae), labor_actual=round(sum(la.values())), labor_earned=round(sum(lb[c] * T[c]['pct'] / 100 for c in lb)),
                         oos=len(oos), oos_prev=len(oos_prev))
    # ---------- C. status ----------
    cs = collections.defaultdict(float)
    for (c, _), x in N['A'].items(): cs[c] += float(x['target_cost'] or 0)
    tot = sum(cs.values()) or 1
    def planned(X, at):
        v = 0
        for c in cs:
            if c not in TB: continue   # activity added after the baseline: no planned value
            s, f = D(TB[c]['early_start_date'] or TB[c].get('target_start_date', '')), D(TB[c]['early_end_date'] or TB[c].get('target_end_date', ''))
            if not s or not f: continue
            v += cs[c] * (1 if at >= f else 0 if at <= s else (at - s) / (f - s))
        return v / tot
    negf = [T[c]['tf'] for c in T if T[c]['tf'] is not None and T[c]['tf'] < 0]
    mil = [(c, T[c]['task_name'].strip(), DT(TB[c]['early_end_date'] or TB[c].get('target_end_date', '')), DT(T[c]['act_end_date'] or T[c]['early_end_date'])) for c in T
           if T[c]['task_type'] in ('TT_Mile', 'TT_FinMile') and c in TB]
    S['status'] = dict(dd_prev=PR['dd'][:10], dd_cur=N['dd'][:10], finish_prev=PR['fin'][:10], finish_cur=N['fin'][:10], contract_finish=str(cf.date()),
                       delay_prev=(DT(PR['fin']) - cf).days, delay_cur=(DT(N['fin']) - cf).days,
                       earned_prev=round(sum(cs[c] * PR['T'][c]['pct'] for c in cs if c in PR['T']) / tot, 2), earned_cur=round(sum(cs[c] * T[c]['pct'] for c in cs) / tot, 2),
                       planned_cur=round(planned(N, dd) * 100, 2), neg_float=len(negf), min_float=min(negf) if negf else 0)
    # ---------- extra status checks (one-page review) ----------
    preds = collections.defaultdict(list)
    for p, s_, ty, l in N['R']: preds[s_].append((p, ty))
    lim = dd + datetime.timedelta(days=14)
    notlogic = [c for c in T if T[c]['status_code'] == 'TK_NotStart' and preds.get(c) and all(T[p]['status_code'] == 'TK_Complete' for p, _ in preds[c])
                and D(T[c]['early_start_date']) and D(T[c]['early_start_date']) > lim]
    notlogic += [c for c in act if D(T[c].get('restart_date') or '') and D(T[c]['restart_date']) > lim]
    cnt = collections.Counter(T[c]['status_code'] for c in T)
    crit = [c for c in T if T[c]['status_code'] != 'TK_Complete' and T[c]['tf'] is not None and T[c]['tf'] <= 0]
    S['counts'] = dict(total=len(T), not_started=cnt['TK_NotStart'], active=cnt['TK_Active'], complete=cnt['TK_Complete'], critical=len(crit),
                       not_logic=len(notlogic), links_bl=sum(BL['R'].values()), links_cur=sum(N['R'].values()), acts_bl=len(TB),
                       labor_budget=round(sum(lb.values())))
    S['milestones'] = [dict(code=c, name=n, bl=str(b.date()) if b else None, cur=str(x.date()) if x else None, days=(x - b).days if b and x else None,
                            done=bool(T[c]['act_end_date'])) for c, n, b, x in mil]
    S['not_logic_examples'] = sorted(notlogic, key=lambda c: T[c]['early_start_date'])[:5]
    S['project'] = dict(name=N['name'], baseline=BL['name'], dd=N['dd'][:10], dd_prev=PR['dd'][:10], dd_bl=BL['dd'][:10] if BL['dd'] else None)
    S['proc'] = [dict(code=c, name=T[c]['task_name'].strip(), status=T[c]['status_code'], pct=T[c]['pct'], start=(T[c]['act_start_date'] or T[c]['early_start_date'])[:10],
                      finish=(T[c]['act_end_date'] or T[c]['early_end_date'])[:10]) for c in T if re.match(r'^(PRO|PR-|PO|DL|PROC)', c, re.I)][:400]
    # ---------- Excel ----------
    F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True); FT = Font(name='Arial', size=12, bold=True, color='1F3B57')
    HF = PatternFill('solid', fgColor='DDE7F0'); th = Side(style='thin', color='9FB3C8'); B = Border(left=th, right=th, top=th, bottom=th)
    wb = Workbook(); wb.remove(wb.active); refs = {}
    def sheet(name, title, heads, rows, widths, fmt=None, formulas=None, note=None):
        if not rows: return
        ws = wb.create_sheet(name[:31]); ws.sheet_view.rightToLeft = True; ws['A1'] = title; ws['A1'].font = FT
        if note: ws['A2'] = note; ws['A2'].font = Font(name='Arial', size=9, italic=True, color='555555')
        for j, h in enumerate(heads, 1):
            c = ws.cell(3, j, h); c.font = FB; c.fill = HF; c.border = B; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        for i, row in enumerate(rows, 4):
            for j, v in enumerate(row, 1):
                if formulas and j in formulas: v = formulas[j].format(r=i)
                c = ws.cell(i, j, v); c.font = F; c.border = B
                c.alignment = Alignment(vertical='center', horizontal='left' if isinstance(v, str) and not v.startswith('=') and len(v) > 14 else 'center')
                if isinstance(v, datetime.datetime): c.number_format = 'dd-mm-yyyy'
                if fmt and j in fmt: c.number_format = fmt[j]
        for j, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(j)].width = w
        ws.freeze_panes = 'A4'; ws.auto_filter.ref = f'A3:{get_column_letter(len(heads))}{3 + len(rows)}'; ws.row_dimensions[3].height = 32
        refs[name[:31]] = len(rows)
    sheet('1-المدد المعدلة', 'أنشطة تغيرت مدتها الأصلية عن الجدول الأساسي المعتمد (بالأيام)', ['رقم النشاط', 'اسم النشاط', 'المدة في الأساسي', 'المدة الحالية', 'الفرق'],
          [r + (None,) for r in od], [22, 50, 14, 14, 10], formulas={5: '=D{r}-C{r}'})
    sheet('1-العلاقات', 'علاقات منطقية تختلف عن الجدول الأساسي المعتمد (الـ Lag بالأيام)', ['رقم النشاط السابق', 'النشاط السابق', 'رقم النشاط اللاحق', 'النشاط اللاحق', 'العلاقة في الأساسي', 'العلاقة الحالية', 'نوع التعديل', 'Lag سالب'],
          rel, [22, 40, 22, 40, 16, 16, 26, 10])
    sheet('1-أسماء الأنشطة', 'أنشطة تغير اسمها عن الجدول الأساسي المعتمد', ['رقم النشاط', 'الاسم في الأساسي', 'الاسم الحالي'], nm, [22, 55, 55])
    sheet('1-تخصيصات الموارد', 'تخصيصات موارد تختلف عن الجدول الأساسي المعتمد', ['رقم النشاط', 'اسم النشاط', 'المورد', 'Budgeted Units في الأساسي', 'Budgeted Units الحالية', 'Units/Time في الأساسي', 'Units/Time الحالية', 'الملاحظة'],
          rsc, [22, 40, 22, 16, 16, 16, 16, 24], fmt={4: '#,##0.00', 5: '#,##0.00', 6: '#,##0.000', 7: '#,##0.000'})
    sheet('1-القيود والتقويمات', 'قيود أو تقويمات أنشطة تختلف عن الجدول الأساسي المعتمد', ['رقم النشاط', 'اسم النشاط', 'في الأساسي', 'الحالي'], cstr + calch, [22, 45, 30, 30])
    sheet('2-تواريخ بعد تاريخ البيانات', 'تواريخ فعلية لاحقة لتاريخ البيانات', ['رقم النشاط', 'اسم النشاط', 'نوع التاريخ', 'التاريخ'], fut, [22, 50, 16, 14])
    sheet('2-بدايات بأثر رجعي', 'بدايات جديدة مسجلة بتاريخ سابق لتاريخ بيانات التحديث السابق', ['رقم النشاط', 'اسم النشاط', 'البداية الفعلية', 'النهاية الفعلية', 'الحالة', 'نسبة الإنجاز', 'أيام قبل تاريخ البيانات السابق'],
          [r + (None,) for r in sorted(back, key=lambda r: r[2])], [22, 44, 14, 14, 10, 12, 16], fmt={6: '0%', 7: '0'}, formulas={7: f'=DATE({ddp.year},{ddp.month},{ddp.day})-C{{r}}'})
    sheet('2-تواريخ فعلية معدلة', 'تواريخ فعلية سبق تسجيلها وتم تغييرها', ['رقم النشاط', 'اسم النشاط', 'التاريخ', 'المقارنة مع', 'التاريخ السابق', 'التاريخ الحالي', 'الفرق (يوم)'],
          [r + (None,) for r in hist], [22, 44, 14, 18, 14, 14, 12], fmt={7: '0'}, formulas={7: '=IF(F{r}="","",F{r}-E{r})'})
    sheet('3-أنشطة جارية', 'الأنشطة الجارية في التحديثين: نسبة الإنجاز والمدة المتبقية', ['رقم النشاط', 'اسم النشاط', 'البداية الفعلية', 'الإنجاز السابق', 'الإنجاز الحالي', 'المتبقي السابق (يوم)', 'المتبقي الحالي (يوم)', 'الفائض الكلي (يوم)', 'الملاحظة'],
          sorted(prog, key=lambda r: (['زادت', 'لا تقدم ولم', 'لا تقدم', 'تقدم'].index(next(p for p in ['زادت', 'لا تقدم ولم', 'لا تقدم', 'تقدم'] if r[8].startswith(p))), r[7] if r[7] is not None else 999)),
          [22, 42, 14, 12, 12, 14, 14, 14, 40], fmt={4: '0%', 5: '0%'})
    sheet('3-مدد متبقية كاملة', 'أنشطة جارية مدتها المتبقية تساوي المدة الأصلية', ['رقم النشاط', 'اسم النشاط', 'نسبة الإنجاز', 'المدة الأصلية (يوم)', 'المدة المتبقية (يوم)', 'المتبقي حسب الإنجاز (يوم)'],
          [r + (None,) for r in rd_full], [22, 44, 12, 14, 14, 18], fmt={3: '0%', 6: '0.0'}, formulas={6: '=ROUND(D{r}*(1-C{r}),1)'}, note='المتبقي حسب الإنجاز للاسترشاد فقط')
    sheet('3-ملاحظات التقدم', 'ملاحظات أخرى على بيانات التقدم', ['رقم النشاط', 'اسم النشاط', 'الملاحظة'],
          [(c, n, f'نسبة الإنجاز 100% والنشاط ما زال جارياً بمدة متبقية {r:g} يوماً') for c, n, r in full_active] +
          [(c, n, f'انخفضت نسبة الإنجاز من {p0:.0%} إلى {p1:.0%}') for c, n, p0, p1 in regress], [22, 44, 60])
    sheet('4-الفعلي مقابل المكتسب', 'أنشطة لا تتساوى فيها ساعات العمالة الفعلية مع المكتسبة', ['رقم النشاط', 'اسم النشاط', 'نسبة الإنجاز', 'Budgeted Units (ساعة)', 'الفعلي (ساعة)', 'المكتسب (ساعة)', 'الفرق (ساعة)'],
          [r + (None, None) for r in ae], [22, 42, 12, 18, 14, 14, 14], fmt={3: '0%', 7: '#,##0.0;-#,##0.0;0'}, formulas={6: '=ROUND(D{r}*C{r},1)', 7: '=E{r}-F{r}'})
    sheet('5-خارج التسلسل', 'حالات التنفيذ خارج التسلسل (علاقات FS بدأ فيها اللاحق قبل انتهاء السابق)', ['رقم النشاط السابق', 'النشاط السابق', 'إنجازه', 'رقم النشاط اللاحق', 'النشاط اللاحق', 'بداية اللاحق الفعلية', 'جديدة هذا الأسبوع'],
          [(p, T[p]['task_name'].strip(), T[p]['pct'] / 100, s, T[s]['task_name'].strip(), DT(T[s]['act_start_date']), 'نعم' if (p, s) not in oos_prev else 'لا') for p, s in oos],
          [22, 38, 10, 22, 38, 16, 14], fmt={3: '0%'})
    sheet('6-المعالم', 'المعالم مقارنة بالجدول الأساسي المعتمد', ['رقم النشاط', 'اسم المعلم', 'التاريخ في الأساسي', 'التاريخ الحالي', 'الفرق (يوم)'],
          [r + (None,) for r in mil], [22, 44, 16, 16, 12], fmt={5: '0'}, formulas={5: '=D{r}-C{r}'})
    ws = wb.create_sheet('ملخص', 0); ws.sheet_view.rightToLeft = True
    ws['A1'] = f"{N['name']} – مراجعة تحديث الجدول الزمني بتاريخ بيانات {dd:%d-%m-%Y}"; ws['A1'].font = FT
    st = S['status']; rows = [('البند', f'التحديث السابق {ddp:%d-%m-%Y}', f'التحديث الحالي {dd:%d-%m-%Y}'),
        ('تاريخ النهاية المتوقع', DT(PR['fin']), DT(N['fin'])), (f'التأخير عن تاريخ النهاية التعاقدي {cf:%d-%m-%Y} (يوم)', st['delay_prev'], st['delay_cur']),
        ('الإنجاز الفعلي الموزون بالتكلفة', st['earned_prev'] / 100, st['earned_cur'] / 100), ('الإنجاز المخطط حسب الجدول المعتمد', '', st['planned_cur'] / 100),
        ('أنشطة بفائض زمني سالب', '', st['neg_float'])]
    for i, row in enumerate(rows, 3):
        for j, v in enumerate(row, 1):
            c = ws.cell(i, j, v); c.border = B; c.font = FB if i == 3 else F; c.alignment = Alignment(horizontal='right' if j == 1 else 'center', wrap_text=True)
            if i == 3: c.fill = HF
            if isinstance(v, datetime.datetime): c.number_format = 'dd-mm-yyyy'
            if i in (6, 7) and j > 1: c.number_format = '0.00%'
    r0 = 11; ws.cell(r0 - 1, 1, 'الملاحظات').font = FB
    for j, h in enumerate(('الورقة', 'العدد'), 1):
        c = ws.cell(r0, j, h); c.font = FB; c.fill = HF; c.border = B
    for i, (k, v) in enumerate(refs.items(), r0 + 1):
        for j, x in enumerate((k, f"=COUNTA('{k}'!A4:A{3 + v})"), 1):
            c = ws.cell(i, j, x); c.font = F; c.border = B; c.alignment = Alignment(horizontal='right' if j == 1 else 'center')
    extra_notes = [f'تقويمات جديدة غير موجودة بالأساسي: {", ".join(newcal)}'] if newcal else []
    if calmod: extra_notes.append(f'تقويمات مستخدمة تغيرت بياناتها عن الأساسي: {", ".join(calmod)}')
    for i, t_ in enumerate(extra_notes, r0 + 2 + len(refs)): ws.cell(i, 1, t_).font = F
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['B'].width = 22; ws.column_dimensions['C'].width = 22
    wb.save(a.out)
    if a.json: json.dump(S, open(a.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    print(json.dumps({k: S[k] for k in ('struct', 'progress', 'status')}, ensure_ascii=False, default=str))

if __name__ == '__main__': main()
