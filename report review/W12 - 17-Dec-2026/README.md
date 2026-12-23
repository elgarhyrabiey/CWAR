# Report review – W12 - 17-Dec-2026

Contractor weekly update (W12) reviewed against the approved baseline and last week (W11), from the PROJECTS- repo.

Each project folder has:

- `<ID>_Update_<date>_Review.xlsx`: P6 update vs previous update vs approved baseline (p6-weekly-update-review).
- `<ID>_WPR_vs_Schedule_<date>.xlsx` and `<ID>_WPR_email_<date>.md`: the WPR checked against the P6 update and itself (wpr-vs-schedule-check).
- `<ID>_مراجعة_التقرير_الأسبوعي_<date>.xlsx`: one A4 page for the MODON PM (wpr-one-page-review).

| # | Project | Data date | Finish | Delay (days) | Earned / planned % | OD / links +/- | OOS (prev → cur) | WPR mismatches | Sheets not updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | [RDH4-02-002](<01-RDH4-02-002/>) | — | — | — | — | — | — | 1 of 5 | — | P6 review skipped: missing W11 XER, W12 XER |
| 02 | [JDH3-02-009](<02-JDH3-02-009/>) | 2026-12-14 | 2028-03-21 | 6 | 63.03 / 60.51 | 1582 / +2031 -1983 | 0 → 0 | 8 of 16 | — | no W11 WPR: sheet update status not checked |
| 03 | [KHJ1-02-007](<03-KHJ1-02-007/>) | 2026-12-14 | 2027-11-30 | -2 | 30.85 / 41.47 | 0 / +6 -3 | 725 → 703 | 4 of 19 | — | — |
| 05 | [DAM3-02-007](<05-DAM3-02-007/>) | 2026-12-15 | 2027-09-22 | 253 | 79.42 / 99.95 | 0 / +111 -372 | 12 → 0 | 13 of 20 | — | — |
| 06 | [DAM2-02-009](<06-DAM2-02-009/>) | 2026-12-15 | 2027-03-25 | 55 | 67.52 / 52.4 | 919 / +2316 -526 | 788 → 772 | 7 of 15 | — | — |
| 07 | [SUD1-02-011](<07-SUD1-02-011/>) | 2026-12-14 | 2027-09-11 | 68 | 66.88 / 70.12 | 1 / +859 -1420 | 1249 → 0 | 6 of 18 | — | — |
| 08 | [JDH1-02-003](<08-JDH1-02-003/>) | 2026-12-15 | 2028-04-29 | 163 | 86.03 / 63.83 | 0 / +6 -6 | 334 → 334 | 8 of 22 | Procurement, Manpower | — |
| 09 | [TAB1-02-003](<09-TAB1-02-003/>) | 2026-12-14 | 2027-10-16 | 43 | 55.6 / 41.98 | 0 / +0 -0 | 328 → 324 | 7 of 15 | Manpower | — |
| 10 | [DAM3-02-008](<10-DAM3-02-008/>) | 2026-12-12 | 2027-12-02 | 198 | 39.1 / 92.98 | 34 / +42 -23 | 850 → 0 | 12 of 18 | Procurement | — |
| 11 | [DAM3-05-011](<11-DAM3-05-011/>) | 2026-12-15 | 2027-02-18 | -16 | 92.41 / 64.46 | 117 / +1178 -1157 | 222 → 198 | 7 of 18 | — | no W11 WPR: sheet update status not checked |
| 12 | [DHRT-02-001](<12-DHRT-02-001/>) | 2026-12-14 | 2027-06-06 | 93 | 31.92 / 19.19 | 139 / +96 -1733 | 1 → 8 | 8 of 19 | Quality-Stat | — |
| 13 | [DAMT-02-001](<13-DAMT-02-001/>) | 2026-12-15 | 2027-07-22 | 149 | 44.31 / 66.28 | 1 / +97 -35 | 0 → 0 | 6 of 21 | — | — |
| 14 | [MKH2-02-003](<14-MKH2-02-003/>) | 2026-12-15 | 2027-05-03 | -103 | 93.85 / 67.09 | 0 / +0 -0 | 34 → 31 | 4 of 16 | — | — |
| 15 | [MKH2-02-004](<15-MKH2-02-004/>) | 2026-12-15 | 2027-11-02 | 70 | 61.46 / 51.77 | 0 / +0 -0 | 74 → 87 | 5 of 16 | — | — |
| 16 | [SUD1-05-018](<16-SUD1-05-018/>) | 2026-12-14 | 2028-01-06 | 153 | 29.04 / 51.88 | 147 / +531 -912 | 160 → 1 | 2 of 17 | — | — |
| 17 | [MLTX-02-003](<17-MLTX-02-003/>) | 2026-12-13 | 2027-04-07 | 112 | 74.76 / 98.19 | 0 / +439 -0 | 233 → 233 | 7 of 15 | DB, Manpower | — |
| 18 | [MLTX-02-004](<18-MLTX-02-004/>) | 2026-12-15 | 2027-05-29 | 124 | 53.35 / 81.9 | 0 / +123 -531 | 57 → 0 | 8 of 22 | Procurement, Quality-Stat | — |
| 19 | [MLTX-02-005](<19-MLTX-02-005/>) | 2026-12-15 | 2027-04-19 | 107 | 50.43 / 84.99 | 2 / +43 -265 | 0 → 0 | 3 of 19 | — | — |

Rerun: `python3 tools/review/run_reviews.py <PROJECTS- clone> W11 W12`
