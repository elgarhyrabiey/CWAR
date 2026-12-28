---
name: cwar-compare
description: Compare the automated MODON CWAR workbook with the manual CWAR of the same report date, cell by cell, and deliver the result in two formats — a Markdown report and an Excel workbook — listing every difference with where the automated value came from. Use whenever the user says "اعمل المقارنة ل cwar", "قارن الاوتوماتيك باليدوي", "compare automated vs manual CWAR", uploads a manual CWAR (CWAR-DATE-R00.xlsx or -manual.xlsx) to PROJECTS- main files/1-CWAR, or asks why the automated CWAR differs from the manual one, even if they don't say "compare".
---

# CWAR: automated vs manual comparison

The user (MODON owner-side project controls) keeps a manual CWAR and an automated one built from the contractors' weekly reports. Every week they want to know where the two disagree and why, so they can fix either the manual sheet, the contractor file, or the script. Reply in Egyptian Arabic.

## Where things are
- Automated CWAR: repo **elgarhyrabiey/CWAR**, week folder `Wnn - DD-Mon-YYYY/CWAR-<DDMonYYYY>-automatic-R<nn>.xlsx` + `.sources.json` (where each value came from). Folder = the Thursday of the report week (W01 = Thursday 01-Oct-2026; a Tuesday report date 22-Dec-2026 → `W13 - 24-Dec-2026`).
- Manual CWAR: uploaded by the user to **engmostafa2982-sudo/PROJECTS-** `main files/1-CWAR/<week folder>/CWAR-<date>-R00.xlsx`; the CWAR repo keeps a copy as `manual/CWAR-<DDMonYYYY>-manual.xlsx`.
- Weekly contractor files: PROJECTS- `<NN-project>/4-Weekly update/<week folder>/All Files/`.
- Pull both repos first (another session pushes to them); `git pull --rebase` before every push.

## Steps
1. **Find the manual file for the date** and copy it to `manual/CWAR-<DDMonYYYY>-manual.xlsx` in the CWAR repo.
2. **Do not update the CWAR data yourself.** The user's rule: the automated CWAR is updated only on Thursday (the scheduled "CWAR weekly update" task) or when the user explicitly asks for an update ("حدث الـ CWAR"). A request to compare is not a request to update: compare against the latest automatic revision as it is. If contractor files were uploaded after that revision, say so in the reply and ask whether to build a new revision; build it only if the user says yes:
   `python3 tools/run_week.py manual/CWAR-<previous week>-manual.xlsx <PROJECTS- clone> <prev Wnn> <cur Wnn> <YYYY-MM-DD>` — it writes R<n+1>, moves older revisions to `old revisions/`, and runs the comparison itself when the manual copy exists.
3. **Run the comparison** with the bundled script (no other repo files needed):
   `python3 -I scripts/compare.py AUTO.xlsx MANUAL.xlsx <week folder>/COMPARE-<DDMonYYYY>.md AUTO.sources.json`
   It writes both formats:
   - `COMPARE-<date>.md`: match %, differences per column, and a table of every difference with the automated value's source (file → sheet!cell) or why the base value was kept.
   - `COMPARE-<date>.xlsx`: sheets Summary (by column, by project), Differences (typed values, Automated − Manual, ⚠ lower-than-last-week flag, source, an empty "Your comment" column), All cells (✓/✗).
   Tolerances: 0.05 percentage points for %, 1 SAR for amounts, same day for dates. 27 weekly columns × the projects (AD AE AF AG AH AJ AK AL AM AN AY BC BF BG BH CD CE CF CG CH CI CJ CK CL CO CP CQ).
4. **Publish**: commit the md + xlsx (and the manual copy) to CWAR; copy the two COMPARE files next to the manual file in PROJECTS- `main files/1-CWAR/<week>/`. If a hand-written COMPARE md already exists for that date, keep its text and regenerate only the xlsx.

## Reading the result (what the user wants in the reply)
Give the score (e.g. 606/702 = 86.3%) and group the differences by cause, not by cell — this is what makes the comparison useful:
- **No report this week** (source says "kept from …: no readable WPR"): the project folder is empty or holds only a rar/README; name it and say the differences go once the file is uploaded.
- **Lower than last week in the contractor file** (⚠): the rule is to take the new value and flag it as not normal — list the project, field and old → new.
- **Invoice counts/values (AG/AH/AK)**: automated counts invoices until the Invoice Log running total equals the approved/paid totals in the financial file; one more than manual usually means the manual sheet missed the last invoice.
- **Contractor data errors**: wrong year in a forecast date, plan manpower that jumps, counts that don't match — quote both values.
- **Script gaps**: cells the script could not read (no value at a DB cell, #REF! in the WPR, column not read for that project) — offer to fix them.
Known rules to respect: projects JDH3-02-008 and JDH3-02-011 are Substantial Complete (not compared as updated); safe manhours (CH) restart after an accident, so a lower CH can be correct.

End with one question: whether to fix the script gaps and rerun.
