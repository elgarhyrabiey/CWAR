"""Key findings of a week's report review as one Arabic PDF (A4, MODON identity).

points(p6, wp, res) -> short findings for one project (used by run_reviews.py, kept in summary.json)
build(week_dir)     -> <week>/أهم_الملاحظات_<week tag>.pdf from the week's summary.json
usage: python3 tools/review/highlights.py "report review/W12 - 17-Dec-2026"
"""
import base64, html, io, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

def dmy(s): return f'{s[8:10]}-{s[5:7]}-{s[:4]}' if s and re.match(r'\d{4}-\d\d-\d\d', str(s)) else (s or '—')
def L(v):
    """Numbers and dates, isolated left-to-right inside the Arabic text."""
    if isinstance(v, float): v = f'{v:,.0f}' if abs(v) >= 100 or v == int(v) else f'{v:,.2f}' if abs(v) < 1 else f'{v:,.1f}'
    elif isinstance(v, int): v = f'{v:,}' if abs(v) >= 10000 else str(v)
    else:
        try: f = float(str(v).replace(',', '')); v = L(f)[len('<bdi class="n" dir="ltr">'):-6] if re.fullmatch(r'-?[\d,]*\.\d{3,}', str(v)) else v
        except ValueError: pass
    return f'<bdi class="n" dir="ltr">{E(str(v))}</bdi>'

def verdict(p6, wp):
    sc, pg = (p6 or {}).get('struct', {}), (p6 or {}).get('progress', {})
    bad = sum(sc.get(k, 0) for k in ('od', 'links_added', 'links_deleted', 'cstr', 'rsrc_budget'))
    mism = (wp or {}).get('mismatch', 0)
    return 'مرفوض' if p6 and (bad or pg.get('oos', 0) or mism > 3) else 'مقبول بملاحظات' if mism else 'مقبول' if (p6 or wp) else '—'

def points(p6, wp, res):
    """[(level, text)] level 'h' = high, 'm' = medium. Text is HTML-safe with numbers wrapped."""
    P = []
    st, sc, pg, cn = (p6 or {}).get('status', {}), (p6 or {}).get('struct', {}), (p6 or {}).get('progress', {}), (p6 or {}).get('counts', {})
    if p6:
        d, dp = st.get('delay_cur'), st.get('delay_prev')
        if isinstance(d, int) and d > 0:
            t = f'تأخير {L(d)} يوما عن تاريخ الانتهاء التعاقدي {L(dmy(st.get("contract_finish")))}، وتاريخ الانتهاء المتوقع {L(dmy(st.get("finish_cur")))}'
            if isinstance(dp, int) and d > dp: t += f'، بزيادة {L(d - dp)} يوما عن الأسبوع السابق'
            elif isinstance(dp, int) and d < dp: t += f'، بتحسن {L(dp - d)} يوما عن الأسبوع السابق'
            P.append(('h' if d >= 30 else 'm', t))
        e, pl = st.get('earned_cur'), st.get('planned_cur')
        if isinstance(e, (int, float)) and isinstance(pl, (int, float)) and pl > 0 and pl - e >= 5:
            P.append(('h' if pl - e >= 15 else 'm', f'الإنجاز الفعلي {L(f"{e:.1f}%")} مقابل مخطط {L(f"{pl:.1f}%")} بانحراف {L(f"{pl - e:.1f}")} نقطة'))
        parts = []
        if sc.get('od'): parts.append(f'تعديل المدد الأصلية لعدد {L(sc["od"])} نشاطا')
        if sc.get('links_added') or sc.get('links_deleted'): parts.append(f'إضافة {L(sc.get("links_added", 0))} وحذف {L(sc.get("links_deleted", 0))} علاقة منطقية')
        if sc.get('extra') or sc.get('missing'): parts.append(f'إضافة {L(sc.get("extra", 0))} وحذف {L(sc.get("missing", 0))} نشاط')
        if sc.get('cstr'): parts.append(f'تعديل القيود على {L(sc["cstr"])} نشاطا')
        if sc.get('cal_assign'): parts.append(f'تغيير تقويم {L(sc["cal_assign"])} نشاطا')
        if sc.get('rsrc_budget'): parts.append(f'تعديل كميات الموارد في {L(sc["rsrc_budget"])} تخصيصا')
        if parts: P.append(('h', 'تعديلات غير معتمدة على الجدول الأساسي: ' + '، '.join(parts)))
        o, op = pg.get('oos', 0), pg.get('oos_prev', 0)
        if op and not o and sc.get('links_deleted'):
            P.append(('h', f'اختفاء حالات التنفيذ خارج التسلسل (من {L(op)} إلى صفر) مع حذف {L(sc["links_deleted"])} علاقة، أي معالجتها بتعديل العلاقات وليس بتصحيح بيانات التقدم'))
        elif o:
            P.append(('m', f'{L(o)} حالة تنفيذ خارج التسلسل (الأسبوع السابق {L(op)})'))
        if st.get('neg_float'): P.append(('m', f'{L(st["neg_float"])} نشاطا بفائض زمني سالب، أقل فائض {L(round(st.get("min_float") or 0))} يوما'))
        if (cn.get('not_logic') or 0) > 10: P.append(('m', f'{L(cn["not_logic"])} نشاطا تواريخها غير ناتجة عن العلاقات المنطقية، وتاريخ الانتهاء غير موثوق'))
        npg, ab = pg.get('no_progress', 0), pg.get('active_both', 0)
        if npg and ab and npg / ab >= 0.2: P.append(('m', f'{L(npg)} نشاطا جاريا من {L(ab)} بدون تقدم ولم تتغير مدتها المتبقية'))
        if pg.get('act_ne_earned'): P.append(('m', f'الساعات الفعلية لا تساوي الساعات المكتسبة في {L(pg["act_ne_earned"])} نشاطا'))
    if wp:
        rows = wp.get('rows', {}); bad = lambda k: [r for r in rows.get(k, []) if not r['ok']]
        for r in bad('summary'):
            if r['item'] == 'تاريخ الانتهاء المتوقع': P.append(('h', f'تاريخ الانتهاء المتوقع في التقرير {L(r["a"])} غير مطابق للجدول الزمني {L(r["b"])}'))
            elif r['item'].startswith('التأخير'): P.append(('h', f'التأخير في التقرير {L(r["a"])} يوما بينما الجدول الزمني {L(r["b"])} يوما'))
            elif r['item'] == 'تاريخ التحديث الأسبوعي': P.append(('m', f'تاريخ التحديث الأسبوعي في التقرير {L(r["a"])} يختلف عن الجدول الزمني {L(r["b"])}'))
        stats = [r for r in bad('summary') if r['item'].startswith('أنشطة') or r['item'].startswith('إجمالي الأنشطة') or r['item'] == 'الأنشطة الحرجة']
        if stats: P.append(('m', 'إحصائيات الأنشطة في التقرير غير مطابقة للجدول الزمني: ' + '، '.join(f'{E(r["item"])} {L(r["a"])} مقابل {L(r["b"])}' for r in stats[:3])))
        ms = bad('milestones')
        if ms: P.append(('h' if len(ms) >= 3 else 'm', f'{L(len(ms))} معلما في التقرير بتواريخ غير مطابقة للجدول الزمني'))
        for r in bad('ev') + bad('hours') + bad('manpower') + bad('fir') + bad('procurement') + bad('other'):
            if r['item'].startswith('الساعات الفعلية في الجدول'): continue   # covered by the P6 count above
            t = E(r['note'] or r['item'])
            if r['item'] not in (r['note'] or ''): t = f'{E(r["item"])}: {t}'
            if all(t not in x[1] for x in P): P.append(('m', t))
        nu = [x['ar'] for x in wp.get('status', []) if x['status'] == 'غير محدث']
        if nu: P.append(('m', 'ملفات غير محدثة مقارنة بالتقرير السابق: ' + '، '.join(E(x) for x in nu)))
    for n in (res or {}).get('notes', []):
        if n.startswith('P6 review skipped'): P.append(('m', 'لم يقدم المقاول ملف Primavera P6 لهذا الأسبوع والأسبوع السابق'))
    P.sort(key=lambda x: x[0] != 'h')
    return P

CSS = """
@font-face{font-family:Plex;font-weight:400;src:url(data:font/woff2;base64,%(ar400)s) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E}
@font-face{font-family:Plex;font-weight:700;src:url(data:font/woff2;base64,%(ar700)s) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E}
@font-face{font-family:Plex;font-weight:400;src:url(data:font/woff2;base64,%(la400)s) format('woff2')}
@font-face{font-family:Plex;font-weight:700;src:url(data:font/woff2;base64,%(la700)s) format('woff2')}
@page{size:A4;margin:12mm 11mm 14mm 11mm}
*{box-sizing:border-box}
body{font-family:Plex,'DejaVu Sans',sans-serif;color:#1F2A36;font-size:9.6pt;line-height:1.55;margin:0;direction:rtl}
.n{direction:ltr;unicode-bidi:isolate;font-weight:700}
.strip{height:46px;background:url(data:image/png;base64,%(strip)s) center/cover;border-radius:3px}
h1{font-size:17pt;color:#153F63;margin:10px 0 0}
.sub{color:#5C6B7A;font-size:9.5pt;border-bottom:2.5px solid #E8B33C;padding-bottom:7px;margin-bottom:10px}
.cards{display:flex;gap:8px;margin:4px 0 12px}
.card{flex:1;background:#EAF1F7;border-top:4px solid #1F5C8B;padding:7px 8px;text-align:center;border-radius:2px}
.card b{display:block;font-size:16pt;color:#153F63;line-height:1.3}.card span{font-size:8.3pt;color:#5C6B7A}
.card.r{border-color:#A93226}.card.r b{color:#A93226}.card.a{border-color:#B7791F}.card.a b{color:#B7791F}
h2{font-size:11pt;color:#fff;background:#1F5C8B;padding:4px 10px;margin:12px 0 6px;border-right:8px solid #E8B33C;break-after:avoid}
ul{margin:0;padding:0 16px 0 0}li{margin:2px 0}
li.h::marker{color:#A93226}li.m::marker{color:#B7791F}
table{width:100%%;border-collapse:collapse;font-size:8.6pt}
th{background:#EAF1F7;color:#153F63;font-weight:700;border:1px solid #C9D8E6;padding:3px 4px}
td{border:1px solid #C9D8E6;padding:2px 4px;text-align:center}td.t{text-align:right}
tr:nth-child(even) td{background:#F6F9FC}
.bad{color:#A93226;font-weight:700}.mid{color:#B7791F;font-weight:700}.ok{color:#1E6E4E;font-weight:700}
.proj{border:1px solid #C9D8E6;border-radius:3px;margin:0 0 7px;break-inside:avoid}
.ph{display:flex;justify-content:space-between;align-items:center;background:#F6F9FC;padding:3px 9px;border-bottom:1px solid #C9D8E6}
.ph b{color:#153F63;font-size:10pt}.ph small{color:#5C6B7A}
.chip{font-size:8.2pt;font-weight:700;padding:1px 8px;border-radius:9px;color:#fff;background:#1E6E4E}.chip.r{background:#A93226}.chip.a{background:#B7791F}
.proj ul{padding:3px 22px 4px 8px}
.foot{margin-top:12px;background:#E8B33C;color:#153F63;text-align:center;font-weight:700;font-size:8.5pt;padding:3px}
.note{color:#5C6B7A;font-size:8.3pt;margin-top:6px}
"""

def strip_png():
    from PIL import Image
    im = Image.open(os.path.join(HERE, 'modon_pattern.png')); im = im.crop((0, 650, im.width, min(830, im.height))).resize((1400, 86))
    b = io.BytesIO(); im.save(b, 'PNG'); return base64.b64encode(b.getvalue()).decode()

def font(n): return base64.b64encode(open(os.path.join(HERE, 'fonts', n), 'rb').read()).decode()

def chip(v): return f'<span class="chip {"r" if v == "مرفوض" else "a" if "بملاحظات" in v else ""}">{E(v)}</span>'

def page(week, results):
    m = re.match(r'(W\d+) - (\d+-\w+-\d+)', week)
    rs = [r for r in results if r.get('files')]
    p6s = [r for r in rs if r.get('p6')]
    late = sorted([r for r in p6s if (r['p6']['status'].get('delay_cur') or 0) > 0], key=lambda r: -r['p6']['status']['delay_cur'])
    struct = [r for r in p6s if sum(r['p6']['struct'].get(k, 0) for k in ('od', 'links_added', 'links_deleted', 'cstr', 'rsrc_budget'))]
    oosfix = [r for r in p6s if r['p6']['progress'].get('oos_prev') and not r['p6']['progress'].get('oos') and r['p6']['struct'].get('links_deleted')]
    worse = [r for r in p6s if isinstance(r['p6']['status'].get('delay_prev'), int) and (r['p6']['status'].get('delay_cur') or 0) > r['p6']['status']['delay_prev'] and r['p6']['status']['delay_cur'] > 0]
    gap = [r for r in p6s if (r['p6']['status'].get('planned_cur') or 0) - (r['p6']['status'].get('earned_cur') or 0) >= 15]
    finmis = [r for r in rs if any('تاريخ الانتهاء المتوقع في التقرير' in t for _, t in r.get('key', []))]
    nu = [r for r in rs if (r.get('wpr') or {}).get('not_updated')]
    noxer = [r for r in rs if not r.get('p6')]
    big = [r for r in p6s if r['p6']['struct'].get('od', 0) > 100 or r['p6']['struct'].get('links_deleted', 0) > 500]
    ids = lambda xs: '، '.join(L(r['id']) for r in xs)
    G = []
    if late: G.append(('h', f'{L(len(late))} مشروعا من {L(len(p6s))} متأخرة عن تاريخ الانتهاء التعاقدي، أكبرها: ' + '، '.join(f'{L(r["id"])} ({L(r["p6"]["status"]["delay_cur"])} يوما)' for r in late[:4])))
    if worse: G.append(('h', f'زاد التأخير عن الأسبوع السابق في {L(len(worse))} مشروعا: {ids(worse)}'))
    if gap: G.append(('h', f'انحراف الإنجاز الفعلي عن المخطط 15 نقطة أو أكثر في: {ids(gap)}'))
    if struct: G.append(('h', f'تعديلات غير معتمدة على الجدول الأساسي (مدد أو علاقات أو قيود أو موارد) في {L(len(struct))} مشروعا: {ids(struct)}'))
    if oosfix: G.append(('h', f'اختفاء التنفيذ خارج التسلسل مع حذف علاقات منطقية في: {ids(oosfix)}'))
    if finmis: G.append(('h', f'تاريخ الانتهاء المتوقع في التقرير الأسبوعي غير مطابق للجدول الزمني في: {ids(finmis)}'))
    if nu: G.append(('m', f'ملفات في التقرير الأسبوعي غير محدثة عن الأسبوع السابق في: {ids(nu)}'))
    if noxer: G.append(('m', f'لم يقدم ملف Primavera P6: {ids(noxer)}'))
    avg = round(sum(r['p6']['status']['delay_cur'] for r in late) / len(late)) if late else 0
    cards = [(len(rs), 'مشروعا تمت مراجعته', ''), (len(late), 'مشروعا متأخرا', 'r' if late else ''),
             (late[0]['p6']['status']['delay_cur'] if late else 0, f'يوما أكبر تأخير ({late[0]["id"]})' if late else 'يوما أكبر تأخير', 'r' if late else ''),
             (len(struct), 'مشروعا بتعديلات غير معتمدة', 'a' if struct else ''),
             (sum(1 for r in rs if r.get('verdict') == 'مرفوض'), 'تحديثا مرفوضا', 'r')]
    H = [f'<div class="strip"></div><h1>أهم ملاحظات مراجعة التقارير الأسبوعية</h1>',
         f'<div class="sub">الأسبوع {L(m.group(1) if m else week)} | {L(m.group(2) if m else "")} | مراجعة تحديث Primavera P6 والتقرير الأسبوعي للمقاولين مقارنة بالجدول الأساسي المعتمد والأسبوع السابق</div>',
         '<div class="cards">' + ''.join(f'<div class="card {c}"><b class="n">{v}</b><span>{E(t)}</span></div>' for v, t, c in cards) + '</div>',
         '<h2>1. أبرز الملاحظات العامة</h2><ul>' + ''.join(f'<li class="{lv}">{t}</li>' for lv, t in G) + '</ul>']
    if big: H.append(f'<div class="note">ملاحظة: عدد التعديلات كبير في {ids(big)}؛ يلزم التأكد من أن ملف الجدول الأساسي المرفوع في مجلد 3-Baseline هو آخر جدول أساسي معتمد.</div>')
    H.append('<h2>2. ملخص المشاريع</h2><table><tr><th>م</th><th>المشروع</th><th>تاريخ التحديث</th><th>الانتهاء المتوقع</th><th>التأخير (يوم)</th><th>الفعلي / المخطط</th><th>ملاحظات التقرير</th><th>النتيجة</th></tr>')
    for r in rs:
        st = (r.get('p6') or {}).get('status', {}); d = st.get('delay_cur')
        dc = 'bad' if isinstance(d, int) and d >= 30 else 'mid' if isinstance(d, int) and d > 0 else 'ok'
        v = r.get('verdict', '—'); vc = 'bad' if v == 'مرفوض' else 'mid' if 'بملاحظات' in v else 'ok'
        ep = f'{st["earned_cur"]:.1f}% / {st["planned_cur"]:.1f}%' if st else '—'
        w = r.get('wpr')
        H.append(f'<tr><td>{L(r["p"])}</td><td class="t">{L(r["id"])}</td><td>{L(dmy(st.get("dd_cur")))}</td><td>{L(dmy(st.get("finish_cur")))}</td>'
                 f'<td class="{dc}">{L(d if d is not None else "—")}</td><td>{L(ep)}</td><td>{L(f"{w["mismatch"]} / {w["checked"]}") if w else "—"}</td><td class="{vc}">{E(v)}</td></tr>')
    H.append('</table>')
    H.append('<h2>3. أهم الملاحظات لكل مشروع</h2>')
    for r in rs:
        pts = r.get('key') or []
        name = re.sub(r'\s+', ' ', r.get('pname') or '')[:70]
        H.append(f'<div class="proj"><div class="ph"><span><b>{L(r["p"])} – {L(r["id"])}</b> <small>{E(name)}</small></span>{chip(r.get("verdict", "—"))}</div><ul>'
                 + (''.join(f'<li class="{lv}">{t}</li>' for lv, t in pts[:7]) or '<li>لا توجد ملاحظات جوهرية</li>') + '</ul></div>')
    H.append('<div class="note">التفاصيل الكاملة لكل مشروع (ملفات Excel ونص الإيميل للمقاول) في مجلد المشروع داخل نفس الأسبوع.</div><div class="foot">Confidential | مقيد</div>')
    return '<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>' + CSS % dict(
        ar400=font('plex-ar-400.woff2'), ar700=font('plex-ar-700.woff2'), la400=font('plex-la-400.woff2'), la700=font('plex-la-700.woff2'), strip=strip_png()) + '</style></head><body>' + ''.join(H) + '</body></html>'

JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="font-size:7px;width:100%;text-align:center;color:#5C6B7A"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
margin:{top:'12mm',bottom:'14mm',left:'11mm',right:'11mm'}});await b.close();})();"""

def build(week_dir):
    week_dir = os.path.abspath(week_dir); week = os.path.basename(os.path.normpath(week_dir))
    results = json.load(open(os.path.join(week_dir, 'summary.json'), encoding='utf-8'))
    m = re.match(r'(W\d+)', week); out = os.path.join(week_dir, f'أهم_الملاحظات_{m.group(1) if m else week}.pdf')
    with tempfile.TemporaryDirectory() as t:
        h = os.path.join(t, 'h.html'); open(h, 'w', encoding='utf-8').write(page(week, results))
        js = os.path.join(t, 'p.js'); open(js, 'w').write(JS)
        r = subprocess.run(['node', js, h, out], capture_output=True, text=True, timeout=300)
        if r.returncode or not os.path.exists(out): raise RuntimeError((r.stderr or r.stdout)[-600:])
    return out

if __name__ == '__main__':
    for d in sys.argv[1:]: print(build(d))
