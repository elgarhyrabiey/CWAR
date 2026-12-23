# Report review – W13 - 24-Dec-2026

Contractor weekly update (W13) reviewed against the approved baseline and last week (W12), from the PROJECTS- repo.

Each project folder has:

- `<ID>_Update_<date>_Review.xlsx`: P6 update vs previous update vs approved baseline (p6-weekly-update-review).
- `<ID>_WPR_vs_Schedule_<date>.xlsx` and `<ID>_WPR_email_<date>.md`: the WPR checked against the P6 update and itself (wpr-vs-schedule-check).
- `<ID>_مراجعة_التقرير_الأسبوعي_<date>.xlsx`: one A4 page for the MODON PM (wpr-one-page-review).

| # | Project | Data date | Finish | Delay (days) | Earned / planned % | OD / links +/- | OOS (prev → cur) | WPR mismatches | Sheets not updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 03 | [KHJ1-02-007](<03-KHJ1-02-007/>) | 2026-12-21 | 2027-11-29 | -3 | 31.96 / 41.95 | 0 / +6 -3 | 703 → 715 | 5 of 19 | — | — |
| 07 | [SUD1-02-011](<07-SUD1-02-011/>) | 2026-12-21 | 2027-09-18 | 75 | 67.79 / 73.32 | 1 / +860 -1420 | 0 → 0 | 6 of 18 | Procurement | — |
| 16 | [SUD1-05-018](<16-SUD1-05-018/>) | 2026-12-21 | 2028-01-13 | 160 | 29.6 / 55.67 | 147 / +533 -915 | 1 → 0 | 3 of 18 | Procurement | — |
| 18 | [MLTX-02-004](<18-MLTX-02-004/>) | 2026-12-22 | 2027-06-05 | 131 | 57.67 / 88.79 | 0 / +124 -536 | 0 → 0 | 7 of 22 | Procurement | — |

Rerun: `python3 tools/review/run_reviews.py <PROJECTS- clone> W12 W13`
