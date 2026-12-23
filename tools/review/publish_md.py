"""GitHub pages (README.md) for the report review: one per project, one per week, one for the whole folder.
Every file gets a view link and a direct download link."""
import glob, json, os, re
from urllib.parse import quote

BASE = 'https://github.com/elgarhyrabiey/CWAR'
KIND = [('_مراجعة_التقرير_الأسبوعي_', 'pdf', 'المراجعة في صفحة واحدة (PDF)'),
        ('_مراجعة_التقرير_الأسبوعي_', 'xlsx', 'المراجعة في صفحة واحدة (Excel)'),
        ('_Update_', 'xlsx', 'مراجعة تحديث Primavera P6 (Excel)'),
        ('_WPR_vs_Schedule_', 'xlsx', 'مقارنة التقرير الأسبوعي بالجدول الزمني (Excel)'),
        ('_WPR_email_', 'md', 'نص الإيميل للمقاول')]

def rel(repo, path): return os.path.relpath(path, repo).replace(os.sep, '/')
def view(repo, path): return f'{BASE}/blob/main/{quote(rel(repo, path))}'
def raw(repo, path): return f'{BASE}/raw/main/{quote(rel(repo, path))}'
def esc(v): return str(v if v not in (None, '') else '—').replace('|', '/').replace('\n', ' ')
def dmy(s): return f'{s[8:10]}-{s[5:7]}-{s[:4]}' if s and re.match(r'\d{4}-\d\d-\d\d', str(s)) else esc(s)

def files_table(repo, folder, label=True):
    L = ['| الملف | عرض | تنزيل |', '|---|---|---|']
    for key, ext, name in KIND:
        for f in sorted(glob.glob(os.path.join(folder, f'*{key}*.{ext}'))):
            L.append(f'| {name} | [عرض]({view(repo, f)}) | [تنزيل]({raw(repo, f)}) |')
    return L

def project(repo, out, res, p6, wp, week):
    pid = res['id']; st = (p6 or {}).get('status', {}); sc = (p6 or {}).get('struct', {}); pg = (p6 or {}).get('progress', {}); cn = (p6 or {}).get('counts', {})
    s = (wp or {}).get('s', {})
    L = [f'# {pid} – مراجعة التقرير الأسبوعي {dmy(st.get("dd_cur") or s.get("dd"))}', '',
         f'{esc(s.get("pname"))} | المقاول: {esc(s.get("contractor"))} | الاستشاري: {esc(s.get("consultant"))} | الأسبوع: {week}', '',
         '## الملفات', ''] + files_table(repo, out) + ['']
    pdf = glob.glob(os.path.join(out, '*.pdf'))
    if p6:
        L += ['## الموقف', '', '| البند | القيمة |', '|---|---|',
              f'| تاريخ الانتهاء المتوقع | {dmy(st.get("finish_cur"))} (السابق {dmy(st.get("finish_prev"))}) |',
              f'| تاريخ الانتهاء التعاقدي | {dmy(st.get("contract_finish"))} |',
              f'| التأخير (يوم) | {esc(st.get("delay_cur"))} (السابق {esc(st.get("delay_prev"))}) |',
              f'| الإنجاز الفعلي / المخطط | {esc(st.get("earned_cur"))}% / {esc(st.get("planned_cur"))}% |',
              f'| أنشطة بفائض سالب | {esc(st.get("neg_float"))} |', '',
              '## مطابقة تحديث Primavera P6 مع الجدول الأساسي المعتمد', '', '| البند | الجدول الأساسي | التحديث | الملاحظة |', '|---|---|---|---|',
              f'| عدد الأنشطة | {esc(cn.get("acts_bl"))} | {esc(cn.get("total"))} | إضافة {sc.get("extra", 0)} وحذف {sc.get("missing", 0)} |',
              f'| المدد الأصلية المعدلة | — | {sc.get("od", 0)} | {"مطابق" if not sc.get("od") else "تعديل غير معتمد"} |',
              f'| العلاقات المنطقية | {esc(cn.get("links_bl"))} | {esc(cn.get("links_cur"))} | إضافة {sc.get("links_added", 0)} وحذف {sc.get("links_deleted", 0)} |',
              f'| القيود / التقويمات / الموارد | — | {sc.get("cstr", 0)} / {sc.get("cal_assign", 0)} / {sc.get("rsrc_budget", 0)} | {"مطابق" if not (sc.get("cstr") or sc.get("cal_assign") or sc.get("rsrc_budget")) else "تعديلات غير معتمدة"} |',
              f'| تواريخ غير مرتبطة بالعلاقات | — | {esc(cn.get("not_logic"))} | |',
              f'| أنشطة جارية بدون تقدم | — | {pg.get("no_progress", 0)} من {pg.get("active_both", 0)} | |',
              f'| التنفيذ خارج التسلسل | {pg.get("oos_prev", 0)} (السابق) | {pg.get("oos", 0)} | |', '']
    if wp:
        bad = [r for v in wp['rows'].values() for r in v if not r['ok']]
        L += [f'## ملاحظات التقرير الأسبوعي ({len(bad)} من {wp["checked"]} بند)', '']
        if bad:
            L += ['| البند | قيمة التقرير | المصدر الثاني | الملاحظة |', '|---|---|---|---|']
            L += [f'| {esc(r["item"])} | {esc(r["a"])} ({esc(r["asrc"])}) | {esc(r["b"])} ({esc(r["bsrc"])}) | {esc(r["note"])} |' for r in bad]
        else: L.append('لا توجد ملاحظات.')
        L.append('')
        if wp.get('status'):
            L += ['## حالة تحديث ملفات التقرير', '', '| الملف | الحالة | الخلايا المتغيرة |', '|---|---|---|']
            order = {'غير محدث': 0, 'محدث جزئيا': 1, 'بدون تغيير': 2, 'محدث': 3}
            L += [f'| {x["ar"]} | {x["status"]} | {x["changed"]} |' for x in sorted(wp['status'], key=lambda x: order[x['status']])]
            L.append('')
    em = glob.glob(os.path.join(out, '*_WPR_email_*.md'))
    if em:
        L += ['## الإيميل للمقاول', '', '<details><summary>عرض النص</summary>', '', '```text', open(em[0], encoding='utf-8').read().strip(), '```', '', '</details>', '']
    if res.get('notes'): L += ['## ملاحظات التشغيل', ''] + [f'- {n}' for n in res['notes']] + ['']
    if res.get('inputs'): L += ['## الملفات المستخدمة من PROJECTS-', ''] + [f'- {k}: `{v}`' for k, v in res['inputs'].items() if v] + ['']
    open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write('\n'.join(L))

def root(repo):
    top = os.path.join(repo, 'report review')
    L = ['# Report review – المراجعة الأسبوعية للتقارير', '',
         'مراجعة أسبوعية لتحديث Primavera P6 والتقرير الأسبوعي لكل مشروع مقارنة بالجدول الأساسي المعتمد والأسبوع السابق.', '',
         'افتح الأسبوع ثم المشروع: كل مشروع له صفحة تعرض المراجعة وروابط تنزيل الملفات.', '',
         '| الأسبوع | أهم الملاحظات (PDF) | عدد المشاريع | تنزيل الصفحة الواحدة (PDF) لكل المشاريع |', '|---|---|---|---|']
    for wk in sorted((d for d in os.listdir(top) if os.path.isdir(os.path.join(top, d))), reverse=True):
        projs = sorted(d for d in os.listdir(os.path.join(top, wk)) if os.path.isdir(os.path.join(top, wk, d)))
        links = []
        for p in projs:
            pdf = glob.glob(os.path.join(top, wk, p, '*.pdf'))
            if pdf: links.append(f'[{p[:2]}]({raw(repo, pdf[0])})')
        hl = glob.glob(os.path.join(top, wk, 'أهم_الملاحظات_*.pdf'))
        hlt = f'[عرض]({view(repo, hl[0])}) / [تنزيل]({raw(repo, hl[0])})' if hl else '—'
        L.append(f'| [{wk}](<{quote(wk)}/>) | {hlt} | {len(projs)} | {" ".join(links) or "—"} |')
    open(os.path.join(top, 'README.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
