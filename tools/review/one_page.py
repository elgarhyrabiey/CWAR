"""One-page management review (wpr-one-page-review skill): one A4 portrait sheet, MODON identity.

usage: python3 one_page.py P6.json WPR.json OUT.xlsx [--name "اسم المشروع"] [--id PROJECT_ID]
P6.json from p6_review.py, WPR.json from wpr_check.py (either can be '-' when the file is missing).
"""
import argparse, datetime, json, os
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY, DARK, INK, GOLD, GRAY, LIGHT, ZEBRA, BORDER, RED, GREEN, AMBER = '1F5C8B', '153F63', '1F2A36', 'E8B33C', '5C6B7A', 'EAF1F7', 'F6F9FC', 'C9D8E6', 'A93226', '1E6E4E', 'B7791F'
FP, FBD = 'TheSansArabic Plain', 'TheSansArabic Bold'
L = '\u200e'
def n(v): return f'{L}{v}{L}'
def d(s):
    if not s: return '—'
    try: return n(datetime.datetime.strptime(str(s)[:10], '%Y-%m-%d').strftime('%d-%m-%Y'))
    except ValueError: return n(s)
def pct(v): return n(f'{v:.1f}%') if isinstance(v, (int, float)) else '—'
def cut(t, k=62): t = str(t); return t if len(t) <= k else t[:k - 1] + '…'

def build(p6, wp, out, name='', pid=''):
    st, sc, pg, cn = p6.get('status', {}), p6.get('struct', {}), p6.get('progress', {}), p6.get('counts', {})
    s = (wp or {}).get('s', {}); rows = (wp or {}).get('rows', {}); status = (wp or {}).get('status', [])
    wb = Workbook(); ws = wb.active; ws.title = 'المراجعة'; ws.sheet_view.rightToLeft = True; ws.sheet_view.showGridLines = False
    for c, w in zip('ABCDEFG', (1.5, 4.5, 30, 21, 21, 40, 1.5)): ws.column_dimensions[c].width = w
    ps = ws.page_setup; ps.paperSize = ws.PAPERSIZE_A4; ps.orientation = 'portrait'; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ps.fitToWidth = 1; ps.fitToHeight = 1; ws.print_options.horizontalCentered = True
    for k in ('left', 'right', 'top', 'bottom'): setattr(ws.page_margins, k, 0.3)
    th = Side(style='thin', color=BORDER); B = Border(left=th, right=th, top=th, bottom=th)
    def put(r, c, v, font=FP, size=9, color=INK, bold=False, fill=None, h='right', border=False, merge=None):
        if merge: ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=merge)
        x = ws.cell(r, c, v); x.font = Font(name=FBD if bold else font, size=size, color=color)
        x.alignment = Alignment(horizontal=h, vertical='center', readingOrder=2, wrap_text=False)
        if fill: x.fill = PatternFill('solid', fgColor=fill)
        if border:
            for cc in range(c, (merge or c) + 1): ws.cell(r, cc).border = B
        return x
    # top strip
    try:
        im = Image.open(os.path.join(HERE, 'modon_pattern.png')); im = im.crop((0, 650, im.width, min(830, im.height))).resize((880, 54))
        p = os.path.join(os.path.dirname(os.path.abspath(out)), '.strip.png'); im.save(p); xi = XLImage(p); ws.add_image(xi, 'A1')
    except Exception: p = None
    ws.row_dimensions[1].height = 42
    r = 2
    put(r, 2, f'مراجعة تحديث الجدول الزمني والتقرير الأسبوعي للمقاول بتاريخ {d(st.get("dd_cur") or s.get("dd"))}', size=13, color=DARK, bold=True, merge=6); ws.row_dimensions[r].height = 24; r += 1
    put(r, 2, ' | '.join(x for x in (f'{cut(name or s.get("pname") or "", 48)} ({pid})', f'المقاول: {cut(s.get("contractor") or "—", 30)}', f'الاستشاري: {cut(s.get("consultant") or "—", 24)}') if x), size=9, color=GRAY, merge=6); r += 1
    for c in range(2, 7): ws.cell(r, c).border = Border(bottom=Side(style='medium', color=GOLD))
    ws.row_dimensions[r].height = 6; r += 2
    # status cards
    delay = st.get('delay_cur')
    bad_struct = (sc.get('od', 0) + sc.get('links_added', 0) + sc.get('links_deleted', 0) + sc.get('cstr', 0) + sc.get('rsrc_budget', 0)) > 0
    mism = (wp or {}).get('mismatch', 0)
    verdict = 'مرفوض' if p6 and (bad_struct or pg.get('oos', 0) > 0 or mism > 3) else 'مقبول بملاحظات' if mism else 'مقبول'
    cards = [('تاريخ الانتهاء المتوقع', f'{d(st.get("finish_cur"))}', f'التعاقدي {d(st.get("contract_finish"))}', NAVY),
             ('التأخير', n(f'{delay} يوم') if isinstance(delay, int) and delay > 0 else 'لا يوجد تأخير' if isinstance(delay, int) else '—', 'عن التاريخ التعاقدي', RED if isinstance(delay, int) and delay > 0 else GREEN),
             ('الإنجاز الفعلي', pct(st.get('earned_cur')), f'المخطط {pct(st.get("planned_cur"))}', AMBER if (st.get('earned_cur') or 0) < (st.get('planned_cur') or 0) else GREEN),
             ('نتيجة المراجعة', verdict, f'{n(mism)} ملاحظة على التقرير' if wp else 'بدون تقرير أسبوعي', RED if verdict == 'مرفوض' else AMBER if 'بملاحظات' in verdict else GREEN)]
    cols = [(2, 3), (4, 4), (5, 5), (6, 6)]
    for (c1, c2), (t, v, sub, col) in zip(cols, cards):
        for k, (txt, sz, clr, bold) in enumerate(((t, 8, GRAY, False), (v, 12, col, True), (sub, 8, GRAY, False))):
            x = put(r + k, c1, txt, size=sz, color=clr, bold=bold, fill=LIGHT, h='center', merge=c2 if c2 != c1 else None)
        for cc in range(c1, c2 + 1): ws.cell(r, cc).border = Border(top=Side(style='thick', color=col))
    r += 4
    def section(no, title, heads, data, merge_last=False):
        nonlocal r
        put(r, 2, no, size=10, bold=True, color=DARK, fill=GOLD, h='center'); put(r, 3, title, size=10, bold=True, color='FFFFFF', fill=NAVY, merge=6)
        ws.row_dimensions[r].height = 20; r += 1
        for j, h in enumerate(heads):
            put(r, 3 + j, h, size=8.5, bold=True, color=DARK, fill=LIGHT, h='center', border=True, merge=6 if (merge_last and j == len(heads) - 1) else None)
        put(r, 2, 'م', size=8.5, bold=True, color=DARK, fill=LIGHT, h='center', border=True); r += 1
        for i, row in enumerate(data, 1):
            fill = ZEBRA if i % 2 == 0 else None
            put(r, 2, n(i), size=8.5, h='center', fill=fill, border=True)
            vals, colors = row[0], row[1] if len(row) > 1 else {}
            for j, v in enumerate(vals):
                last = j == len(vals) - 1
                put(r, 3 + j, cut(v, 62 if last else 34), size=8.5, color=colors.get(j, INK), bold=j in colors, fill=fill, h='right' if j in (0, len(vals) - 1) else 'center',
                    border=True, merge=6 if (merge_last and last) else None)
            ws.row_dimensions[r].height = 19; r += 1
        r += 1
    # 1 P6 vs baseline
    if p6:
        ok = lambda b: {3: GREEN if b else RED}
        sec1 = [((f'عدد الأنشطة', n(cn.get('acts_bl')), n(cn.get('total')), 'مطابق' if not sc.get('missing') and not sc.get('extra') else f'إضافة {n(sc.get("extra"))} وحذف {n(sc.get("missing"))}'), ok(not sc.get('missing') and not sc.get('extra'))),
                (('المدد الأصلية', '—', f'{n(sc.get("od", 0))} نشاط معدل', 'مطابق' if not sc.get('od') else 'تعديل غير معتمد على المدد'), ok(not sc.get('od'))),
                (('العلاقات المنطقية', n(cn.get('links_bl')), n(cn.get('links_cur')), 'مطابق' if not (sc.get('links_added') or sc.get('links_deleted')) else f'إضافة {n(sc.get("links_added"))} وحذف {n(sc.get("links_deleted"))} علاقة'), ok(not (sc.get('links_added') or sc.get('links_deleted')))),
                (('القيود والتقويمات والموارد', '—', n(sc.get('cstr', 0) + sc.get('cal_assign', 0) + sc.get('rsrc_budget', 0)), 'مطابق' if not (sc.get('cstr') or sc.get('cal_assign') or sc.get('rsrc_budget')) else 'تعديلات غير معتمدة'), ok(not (sc.get('cstr') or sc.get('cal_assign') or sc.get('rsrc_budget')))),
                (('أنشطة بفائض سالب', '—', n(st.get('neg_float', 0)), 'لا يوجد' if not st.get('neg_float') else f'أقل فائض {n(round(st.get("min_float") or 0))} يوم'), ok(not st.get('neg_float'))),
                (('تواريخ غير مرتبطة بالعلاقات', '—', n(cn.get('not_logic', 0)), 'تاريخ الانتهاء غير موثوق' if cn.get('not_logic', 0) > 10 else 'مطابق'), ok(cn.get('not_logic', 0) <= 10)),
                (('تحديث الأنشطة الجارية', '—', f'{n(pg.get("no_progress", 0))} من {n(pg.get("active_both", 0))}', 'أنشطة جارية بدون تقدم' if pg.get('no_progress') else 'مطابق'), ok(not pg.get('no_progress'))),
                (('التنفيذ خارج التسلسل', n(pg.get('oos_prev', 0)), n(pg.get('oos', 0)), 'لا يوجد' if not pg.get('oos') else 'الأسبوع السابق مقابل الحالي'), ok(not pg.get('oos')))]
        section('1', 'مطابقة تحديث Primavera P6 مع الجدول الزمني الأساسي المعتمد', ['البند', 'الجدول الأساسي', 'التحديث', 'الملاحظة'], sec1)
    # 2 file status
    if status:
        order = {'غير محدث': 0, 'محدث جزئيا': 1, 'بدون تغيير': 2, 'محدث': 3}
        shown = [x for x in sorted(status, key=lambda x: order[x['status']]) if x['must'] or x['status'] != 'محدث'][:7]
        col = {'غير محدث': RED, 'محدث جزئيا': AMBER, 'محدث': GREEN, 'بدون تغيير': GRAY}
        sec2 = [((x['ar'], x['status'], f'{n(x["changed"])} خلية متغيرة' if x['changed'] else 'لا يوجد أي تغيير'), {1: col[x['status']]}) for x in shown]
        section('2', 'حالة تحديث ملفات التقرير مقارنة بالتقرير السابق', ['الملف', 'الحالة', 'الملاحظة'], sec2, merge_last=True)
    # 3 conflicts inside the WPR
    inside = [x for k in ('manpower', 'hours', 'fir', 'procurement', 'other') for x in rows.get(k, []) if not x['ok'] and x['asrc'] != 'Primavera P6']
    if inside:
        section('3', 'التعارض بين ملفات التقرير', ['البند', 'المصدر الأول', 'المصدر الثاني', 'الملاحظة'],
                [((x['item'], f'{x["asrc"]}: {x["a"]}', f'{x["bsrc"] or ""} {x["b"]}'.strip() or '—', x['note']), {}) for x in inside[:7]])
    # 4 WPR vs P6
    vs = [x for k in ('summary', 'milestones', 'ev', 'hours') for x in rows.get(k, []) if not x['ok']]
    good = [x['item'] for k in ('summary', 'milestones', 'ev') for x in rows.get(k, []) if x['ok']]
    if vs or good:
        data = [((x['item'], n(x['a']), n(x['b']), x['note']), {}) for x in vs[:8]]
        if good: data.append((('مطابق', '، '.join(good[:4]), '', ''), {0: GREEN, 1: GREEN}))
        section('4', 'التعارض بين التقرير وتحديث Primavera P6', ['البند', 'التقرير', 'Primavera P6', 'الملاحظة'], data)
    # 5 actions
    acts = []
    if p6 and bad_struct: acts.append('إلغاء جميع التعديلات غير المعتمدة على الجدول الأساسي')
    if p6 and (pg.get('no_progress') or pg.get('oos')): acts.append('تصحيح بيانات التقدم والمدد المتبقية والتنفيذ خارج التسلسل')
    if vs or inside: acts.append('مطابقة ملفات التقرير مع تحديث الجدول الزمني ومع بعضها')
    if any(x['status'] == 'غير محدث' for x in status): acts.append('تحديث ملفات التقرير غير المحدثة')
    acts = acts[:3] + ['إعادة تقديم التحديث والتقرير خلال ثلاثة أيام عمل']
    put(r, 2, '5', size=10, bold=True, color=DARK, fill=GOLD, h='center'); put(r, 3, 'المطلوب من المقاول', size=10, bold=True, color='FFFFFF', fill=NAVY, merge=6); r += 1
    for i, a in enumerate(acts, 1):
        put(r, 2, n(i), size=9, h='center'); put(r, 3, a, size=9, merge=6); ws.row_dimensions[r].height = 18; r += 1
    r += 1
    put(r, 3, 'إعداد: مهندس التحكم بالمشاريع', size=8.5, color=GRAY); put(r, 4, 'التوقيع:', size=8.5, color=GRAY); put(r, 6, 'التاريخ:', size=8.5, color=GRAY); r += 1
    put(r, 2, 'Confidential | مقيد', size=8, bold=True, color=DARK, fill=GOLD, h='center', merge=6)
    ws.print_area = f'A1:G{r}'
    wb.save(out)
    if p and os.path.exists(p): os.remove(p)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p6json'); ap.add_argument('wprjson'); ap.add_argument('out'); ap.add_argument('--name', default=''); ap.add_argument('--id', default='')
    a = ap.parse_args()
    rd = lambda f: json.load(open(f, encoding='utf-8')) if f != '-' and os.path.exists(f) else {}
    build(rd(a.p6json), rd(a.wprjson), a.out, a.name, a.id)

if __name__ == '__main__':
    main()
