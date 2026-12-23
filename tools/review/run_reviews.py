"""Weekly report review for every project: P6 update review, WPR vs schedule check, one-page review.

usage: python3 tools/review/run_reviews.py PROJECTS_ROOT PREV_WEEK CUR_WEEK [--only 03,05]
  e.g. python3 tools/review/run_reviews.py ../PROJECTS- W11 W12
Inputs (from PROJECTS-): <NN-*>/3-Baseline (XER, or a .rar holding one) and the PREV/CUR week folders
(<NN-*>/4-Weekly update/<Wnn - DD-Mon-YYYY>/All Files: the update XER and the WPR workbook).
Output: report review/<CUR week folder>/<NN-ProjectID>/ in this repo, plus a README for the week.
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
import cwar_update as CU  # IDS, COMPLETE, find_wpr
import publish_md as PM
import highlights as HL
from urllib.parse import quote

PY = [sys.executable, '-I']
RECALC = next((p for p in ('/mnt/skills/public/xlsx/scripts/recalc.py',) + tuple(glob.glob('/root/.claude/skills/synced/*/xlsx/scripts/recalc.py')) if os.path.exists(p)), None)

def week_dir(root, p, week):
    g = glob.glob(f'{root}/{p}-*/4-Weekly update/{week} *-*')
    return g[0] if g else None

def xer_in(folder, tmp, tag):
    """The XER in a folder, extracting a .rar/.zip when there is no plain XER."""
    if not folder or not os.path.isdir(folder): return None
    x = sorted(glob.glob(f'{folder}/**/*.xer', recursive=True) + glob.glob(f'{folder}/**/*.XER', recursive=True))
    if x: return x[0]
    for a in sorted(glob.glob(f'{folder}/**/*.rar', recursive=True) + glob.glob(f'{folder}/**/*.zip', recursive=True)):
        out = os.path.join(tmp, tag); os.makedirs(out, exist_ok=True)
        subprocess.run(['unar', '-q', '-f', '-o', out, a], capture_output=True)
        x = sorted(glob.glob(f'{out}/**/*.[xX][eE][rR]', recursive=True))
        if x: return x[0]
    return None

def baseline(root, p, tmp):
    d = glob.glob(f'{root}/{p}-*/3-Baseline')
    return xer_in(d[0], tmp, f'{p}-bl') if d else None

def recalc(f):
    if not RECALC: return 'recalc.py not found'
    r = subprocess.run([sys.executable, RECALC, f, '90'], capture_output=True, text=True)
    try: return json.loads(r.stdout).get('total_errors', 0)
    except Exception: return r.stdout[-200:]

def pages(xlsx, tmp):
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, xlsx], capture_output=True, timeout=240)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(xlsx))[0] + '.pdf')
    r = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True)
    m = re.search(r'Pages:\s+(\d+)', r.stdout)
    return int(m.group(1)) if m else None

def ddmmyyyy(s): return f'{s[8:10]}-{s[5:7]}-{s[:4]}' if s else ''

def run_project(root, p, pw, cw, outroot, tmp):
    pid = CU.IDS.get(p, p)
    res = dict(p=p, id=pid, files=[], notes=[])
    if pid in CU.COMPLETE: res['notes'].append('Substantial Complete: no review'); return res
    cdir, pdir = week_dir(root, p, cw), week_dir(root, p, pw)
    if not cdir: res['notes'].append(f'no {cw} folder'); return res
    bl = baseline(root, p, tmp)
    cx, px = xer_in(os.path.join(cdir, 'All Files'), tmp, f'{p}-cur'), xer_in(os.path.join(pdir, 'All Files'), tmp, f'{p}-prev') if pdir else None
    cwpr, _ = CU.find_wpr(root, p, cw); pwpr, _ = CU.find_wpr(root, p, pw)
    res['inputs'] = {k: os.path.relpath(v, root) if v and v.startswith(root) else (os.path.basename(v) if v else None)
                     for k, v in (('baseline', bl), ('prev_xer', px), ('cur_xer', cx), ('prev_wpr', pwpr), ('cur_wpr', cwpr))}
    out = os.path.join(outroot, f'{p}-{pid}'); os.makedirs(out, exist_ok=True)
    j6, jw = os.path.join(tmp, f'{p}-p6.json'), os.path.join(tmp, f'{p}-wpr.json')
    p6 = {}
    if bl and px and cx:
        tmpx = os.path.join(tmp, f'{p}-p6.xlsx')
        r = subprocess.run(PY + [os.path.join(HERE, 'p6_review.py'), '--baseline', bl, '--prev', px, '--cur', cx, '--out', tmpx, '--json', j6], capture_output=True, text=True)
        if r.returncode == 0:
            p6 = json.load(open(j6, encoding='utf-8'))
            dd = ddmmyyyy(p6['project']['dd'])
            f = os.path.join(out, f'{pid}_Update_{dd}_Review.xlsx'); shutil.move(tmpx, f)
            e = recalc(f); res['files'].append(os.path.basename(f))
            if e not in (0, None): res['notes'].append(f'P6 review recalc: {e}')
            res['p6'] = dict(status=p6['status'], struct={k: p6['struct'][k] for k in ('od', 'links_added', 'links_deleted', 'cstr', 'rsrc_budget')},
                             progress={k: p6['progress'][k] for k in ('no_progress', 'active_both', 'oos', 'oos_prev', 'act_ne_earned')})
        else:
            res['notes'].append('P6 review failed: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:160])
    else:
        res['notes'].append('P6 review skipped: missing ' + ', '.join(k for k, v in (('baseline XER', bl), (f'{pw} XER', px), (f'{cw} XER', cx)) if not v))
    wp = {}
    if cwpr:
        dd = ddmmyyyy((p6.get('project') or {}).get('dd')) or cw
        f = os.path.join(out, f'{pid}_WPR_vs_Schedule_{dd}.xlsx')
        args = PY + [os.path.join(HERE, 'wpr_check.py'), cwpr, j6 if p6 else '-', f, '--id', pid, '--email', os.path.join(out, f'{pid}_WPR_email_{dd}.md'), '--json', jw]
        if pwpr: args += ['--prev', pwpr]
        r = subprocess.run(args, capture_output=True, text=True)
        if r.returncode == 0:
            wp = json.load(open(jw, encoding='utf-8')); e = recalc(f)
            res['files'] += [os.path.basename(f), f'{pid}_WPR_email_{dd}.md']
            res['wpr'] = dict(checked=wp['checked'], mismatch=wp['mismatch'], not_updated=[x['sheet'] for x in wp['status'] if x['status'] == 'غير محدث'])
            if e not in (0, None): res['notes'].append(f'WPR check recalc: {e}')
        else:
            res['notes'].append('WPR check failed: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:160])
        if not pwpr: res['notes'].append(f'no {pw} WPR: sheet update status not checked')
    else:
        res['notes'].append(f'no WPR Excel in {cw}')
    if p6 or wp:
        dd = ddmmyyyy((p6.get('project') or {}).get('dd') or (wp.get('s') or {}).get('dd')) or cw
        f = os.path.join(out, f'{pid}_مراجعة_التقرير_الأسبوعي_{dd}.xlsx')
        r = subprocess.run(PY + [os.path.join(HERE, 'one_page.py'), j6 if p6 else '-', jw if wp else '-', f, '--id', pid], capture_output=True, text=True)
        if r.returncode == 0:
            res['files'].append(os.path.basename(f)); n = pages(f, tmp)
            if n != 1: res['notes'].append(f'one-page review prints on {n} pages')
            pdf = os.path.join(tmp, os.path.splitext(os.path.basename(f))[0] + '.pdf')
            if os.path.exists(pdf): shutil.move(pdf, os.path.splitext(f)[0] + '.pdf'); res['files'].append(os.path.basename(os.path.splitext(f)[0] + '.pdf'))
        else:
            res['notes'].append('one-page review failed: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:160])
    res['key'] = HL.points(p6, wp, res); res['verdict'] = HL.verdict(p6, wp); res['pname'] = (wp.get('s') or {}).get('pname') or ''
    PM.project(REPO, out, res, p6, wp, os.path.basename(outroot))
    return res

AR_ST = lambda r: 'مرفوض' if r.get('p6') and (sum(r['p6']['struct'].values()) or r['p6']['progress']['oos']) else 'بملاحظات' if r.get('wpr', {}).get('mismatch') else 'مقبول' if r.get('files') else '—'

def readme(outroot, cw, pw, results):
    L = [f'# Report review – {os.path.basename(outroot)}', '',
         f'Contractor weekly update ({cw}) reviewed against the approved baseline and last week ({pw}), from the PROJECTS- repo.', '',
         'Each project folder has:', '',
         '- `<ID>_Update_<date>_Review.xlsx`: P6 update vs previous update vs approved baseline (p6-weekly-update-review).',
         '- `<ID>_WPR_vs_Schedule_<date>.xlsx` and `<ID>_WPR_email_<date>.md`: the WPR checked against the P6 update and itself (wpr-vs-schedule-check).',
         '- `<ID>_مراجعة_التقرير_الأسبوعي_<date>.xlsx`: one A4 page for the MODON PM (wpr-one-page-review).', '',
         f"**أهم الملاحظات (PDF):** [عرض]({PM.view(REPO, os.path.join(outroot, 'أهم_الملاحظات_' + cw + '.pdf'))}) | [تنزيل]({PM.raw(REPO, os.path.join(outroot, 'أهم_الملاحظات_' + cw + '.pdf'))})", '',
         'Click a project to see its review on GitHub; PDF / Excel open or download directly.', '',
         '| # | Project | One page (PDF) | Download Excel | Data date | Finish | Delay (days) | Earned / planned % | OD / links +/- | OOS (prev → cur) | WPR mismatches | Sheets not updated | Notes |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in results:
        p6, wp = r.get('p6'), r.get('wpr')
        st = p6['status'] if p6 else {}
        L.append('| ' + ' | '.join(str(x) for x in (
            r['p'], f"[{r['id']}](<{r['p']}-{r['id']}/>)" if r.get('files') else r['id'],
            ' '.join(f"[PDF]({PM.raw(REPO, os.path.join(outroot, r['p'] + '-' + r['id'], x))})" for x in r.get('files', []) if x.endswith('.pdf')) or '—',
            ' '.join(f"[{'one page' if 'مراجعة' in x else 'P6' if '_Update_' in x else 'WPR'}]({PM.raw(REPO, os.path.join(outroot, r['p'] + '-' + r['id'], x))})" for x in r.get('files', []) if x.endswith('.xlsx')) or '—',
            st.get('dd_cur', '—'), st.get('finish_cur', '—'), st.get('delay_cur', '—'),
            f"{st['earned_cur']} / {st['planned_cur']}" if p6 else '—',
            f"{p6['struct']['od']} / +{p6['struct']['links_added']} -{p6['struct']['links_deleted']}" if p6 else '—',
            f"{p6['progress']['oos_prev']} → {p6['progress']['oos']}" if p6 else '—',
            f"{wp['mismatch']} of {wp['checked']}" if wp else '—',
            ', '.join(wp['not_updated']) or '—' if wp else '—',
            '; '.join(r['notes']).replace('|', '/') or '—')) + ' |')
    L += ['', 'Rerun: `python3 tools/review/run_reviews.py <PROJECTS- clone> ' + f'{pw} {cw}`', '']
    open(os.path.join(outroot, 'README.md'), 'w', encoding='utf-8').write('\n'.join(L))
    json.dump(results, open(os.path.join(outroot, 'summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    try: HL.build(outroot)
    except Exception as e: print('highlights PDF failed:', e)
    PM.root(REPO)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('root'); ap.add_argument('prev'); ap.add_argument('cur'); ap.add_argument('--only')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    projs = sorted({os.path.basename(d)[:2] for d in glob.glob(f'{root}/[0-9][0-9]-*') if os.path.isdir(d)})
    if a.only: projs = [p for p in projs if p in a.only.split(',')]
    wk = next((os.path.basename(d) for d in sorted(glob.glob(f'{root}/*/4-Weekly update/{a.cur} *-*'))), a.cur)
    outroot = os.path.join(REPO, 'report review', wk); os.makedirs(outroot, exist_ok=True)
    old = {}
    if a.only and os.path.exists(os.path.join(outroot, 'summary.json')):
        old = {r['p']: r for r in json.load(open(os.path.join(outroot, 'summary.json'), encoding='utf-8'))}
    tmp = tempfile.mkdtemp(prefix='review-')
    for p in projs:
        try: old[p] = run_project(root, p, a.prev, a.cur, outroot, tmp)
        except Exception: old[p] = dict(p=p, id=CU.IDS.get(p, p), files=[], notes=['error: ' + traceback.format_exc().strip().splitlines()[-1][:160]])
        r = old[p]; print(p, r['id'], len(r['files']), 'files |', '; '.join(r['notes']), flush=True)
    readme(outroot, a.cur, a.prev, [old[k] for k in sorted(old)])
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main()
