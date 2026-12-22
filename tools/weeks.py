"""Weekly folders of the CWAR repository, named as in engmostafa2982-sudo/PROJECTS-:
"W12 - 17-Dec-2026" = week 12, Thursday 17-Dec-2026 (W01 = Thursday 01-Oct-2026).
A CWAR whose report date is the Tuesday 15-Dec-2026 goes in the folder of that week's Thursday."""
import datetime, glob, os, re

EPOCH = datetime.datetime(2026, 10, 1)          # Thursday of W01, as in PROJECTS-
OLD = 'old revisions'                            # sub-folder for superseded revisions of the week
AUTO = 'automatic'                               # automated CWAR file name: CWAR-15Dec2026-automatic-R07.xlsx
NAME = re.compile(r'^CWAR-(\d{1,2}[A-Za-z]{3}\d{4})-(?:automatic-)?R(\d+)\.xlsx$')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def thursday(d):
    return d + datetime.timedelta(days=(3 - d.weekday()) % 7)

def folder(d):
    """Folder name for a report date (datetime or 'DDMonYYYY' tag)."""
    if isinstance(d, str): d = datetime.datetime.strptime(d, '%d%b%Y')
    th = thursday(d)
    return f'W{(th - EPOCH).days // 7 + 1:02d} - {th:%d-%b-%Y}'

def latest(tag, root=ROOT):
    """Path of the highest revision of CWAR-<tag>-R<nn>.xlsx in its weekly folder (or the top folder), or None."""
    fs = glob.glob(os.path.join(root, folder(tag), f'CWAR-{tag}-*R*.xlsx')) + glob.glob(os.path.join(root, f'CWAR-{tag}-*R*.xlsx'))
    fs = [f for f in fs if NAME.match(os.path.basename(f))]
    return max(fs, key=lambda f: int(NAME.match(os.path.basename(f))[2])) if fs else None

def next_rev(tag, root=ROOT):
    d = os.path.join(root, folder(tag))
    fs = glob.glob(os.path.join(d, f'CWAR-{tag}-*R*.xlsx')) + glob.glob(os.path.join(d, OLD, f'CWAR-{tag}-*R*.xlsx'))
    revs = [int(NAME.match(os.path.basename(f))[2]) for f in fs if NAME.match(os.path.basename(f))]
    return max(revs) + 1 if revs else 0

def name(tag, rev):
    return f'CWAR-{tag}-{AUTO}-R{rev:02d}.xlsx'

def week_folders(root=ROOT):
    return sorted(n for n in os.listdir(root) if re.match(r'^W\d{2} - \d{2}-[A-Za-z]{3}-\d{4}$', n) and os.path.isdir(os.path.join(root, n)))
