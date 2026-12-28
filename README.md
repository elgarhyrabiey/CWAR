# CWAR — Weekly Report

**Latest: 22-Dec-2026** — folder [W13 - 24-Dec-2026](W13%20-%2024-Dec-2026)

| File | Open |
|---|---|
| Workbook (Excel) | [Download CWAR-22Dec2026-automatic-R01.xlsx](https://github.com/elgarhyrabiey/CWAR/raw/main/W13%20-%2024-Dec-2026/CWAR-22Dec2026-automatic-R01.xlsx) |
| CWAR sheet (table view) | [CWAR-sheet-22Dec2026.csv](W13%20-%2024-Dec-2026/CWAR-sheet-22Dec2026.csv) |
| Every changed cell | [CHANGES-22Dec2026.md](W13%20-%2024-Dec-2026/CHANGES-22Dec2026.md) |

Updated every Thursday (scheduled) from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-), and otherwise only when the user asks; uploading files does not change the CWAR data. A comparison with the manual CWAR uses the latest automatic revision as it is.

## Weekly folders

One folder per Thursday, named as in PROJECTS- (`W12 - 17-Dec-2026`): the automated CWAR of that week, its CHANGES and CSV, and the comparison with the manual CWAR of the same date. Earlier revisions of a week are in its `old revisions` folder. Weekly run: `python3 tools/run_week.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE`.

| Week | Automated CWAR | Automated vs manual |
|---|---|---|
| [W14 - 31-Dec-2026](W14%20-%2031-Dec-2026) | — | — |
| [W13 - 24-Dec-2026](W13%20-%2024-Dec-2026) | [CWAR-22Dec2026-automatic-R01.xlsx](W13%20-%2024-Dec-2026/CWAR-22Dec2026-automatic-R01.xlsx) | [COMPARE-22Dec2026.md](W13%20-%2024-Dec-2026/COMPARE-22Dec2026.md) — 606 match (86.3%) |
| [W12 - 17-Dec-2026](W12%20-%2017-Dec-2026) | [CWAR-15Dec2026-automatic-R07.xlsx](W12%20-%2017-Dec-2026/CWAR-15Dec2026-automatic-R07.xlsx) | [COMPARE-15Dec2026.md](W12%20-%2017-Dec-2026/COMPARE-15Dec2026.md) — 626 match (89.2%) |
| [W11 - 10-Dec-2026](W11%20-%2010-Dec-2026) | [CWAR-08Dec2026-automatic-R01.xlsx](W11%20-%2010-Dec-2026/CWAR-08Dec2026-automatic-R01.xlsx) | [COMPARE-08Dec2026.md](W11%20-%2010-Dec-2026/COMPARE-08Dec2026.md) — 571 of 702 cells match (81.3%) |
| [W09 - 26-Nov-2026](W09%20-%2026-Nov-2026) | — | [COMPARE-trial-24Nov2026.md](W09%20-%2026-Nov-2026/COMPARE-trial-24Nov2026.md) — 434 of 540 cells match (80.4%) |

## Report review

Weekly review of each contractor's P6 update and WPR against the approved baseline and last week, in [report review](report%20review): one folder per week (`report review/W12 - 17-Dec-2026/<NN-ProjectID>/`), each with the P6 update review, the WPR vs schedule check with its contractor email, and the one-page review for the PM. Weekly run: `python3 tools/review/run_reviews.py PROJECTS_ROOT PREV_WEEK CUR_WEEK`.

## Report 22-Dec-2026

Base: **CWAR-15Dec2026-manual.xlsx**. Source: contractor WPRs in engmostafa2982-sudo/PROJECTS- folder `W13`; mapping checked against `W12`.

- CWAR!B4 report date -> 22-Dec-2026. Hidden `old` sheet rolled to the base values of BG/BH (Weekly Delta).
- Input cells only; formulas, charts, pivots and slicers untouched; Excel recalculates on open.
- Finance: AM/AN/AJ from the Portfolio Financial Performance file (Master Data); supervision contracts (column D = Supervision) take every weekly field from that file; AG/AH by matching AM/AN to the WPR Invoice Log running total; AK = Gross Value of invoice number AH in the Invoice Log; AD from the WPR "FIR Value (Todate)".
- Projects with no WPR Excel: progress from the contractor PowerPoint (Planned / Earned chart, cumulative S-curve at the report date, invoice period and FIR value on the financial slide). Plan manpower (CD) = WPR "Total Plan" (manual + non-manual planned). Total manhours (CG) = HSE-Stat "Total Hours Worked" Cumulative; safe manhours (CH) = DB!EV4, which restarts after an accident (then it is taken even if lower). Quality NCRs (CL) = Quality-Stat NCR issued (or DB!BD4 if larger).
- Substantial Complete, not updated: JDH3-02-008, JDH3-02-011.
- A cumulative value lower than last week is taken from the source file and listed under "Lower than last week (not normal)".

## Summary

| # | ID | Source | Plan % | Actual % |
|---|---|---|---|---|
| 01 | RDH4-02-002 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AD4 | 28.50% → 29.13% | 28.82% → 29.54% |
| 03 | KHJ1-02-007 | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AD4 | 41.46% → 41.95% | 41.31% → 41.93% |
| 05 | DAM3-02-007 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AD4 | 99.94% → 99.99% | 79.42% → 79.91% |
| 06 | DAM2-02-009 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AD4 | 98.38% → 100.00% | 67.07% → 68.33% |
| 07 | SUD1-02-011 | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AD4 | 70.43% → 73.71% | 66.88% → 67.79% |
| 08 | JDH1-02-003 | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!V3 | 63.87% → 64.85% | 86.00% → 86.71% |
| 09 | TAB1-02-003 | WPR 21-12-2026.xlsx → DB!AD4 | 41.96% → 42.40% | 55.60% → 56.76% |
| 10 | DAM3-02-008 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!V3 | 92.96% → 93.17% | 76.63% → 78.94% |
| 11 | DAM3-05-011 | DAM3-05-11_WPR44_2026-12-22.pptx.md → PowerPoint: نسبة الإنجاز المخطط له | unchanged | unchanged |
| 12 | DHRT-02-001 | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!AD4 | 60.47% → 65.51% | unchanged |
| 13 | DAMT-02-001 | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AD4 | 66.66% → 72.16% | 44.31% → 45.83% |
| 14 | MKH2-02-003 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AD4 | 67.17% → 67.97% | 93.85% → 95.16% |
| 15 | MKH2-02-004 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AD4 | 51.92% → 56.00% | 61.46% → 64.12% |
| 16 | SUD1-05-018 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AD4 | 55.28% → 59.19% | 29.04% → 29.60% |
| 17 | MLTX-02-003 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 | unchanged | unchanged |
| 18 | MLTX-02-004 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AD4 | 82.57% → 88.92% | 53.35% → 57.67% |
| 19 | MLTX-02-005 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AD4 ⚠ LOWER than last week | 84.98% → 50.88% | 50.43% → 51.61% |
| 02 | JDH3-02-009 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid ⚠ LOWER than last week | unchanged | unchanged |
| S | MLTX-01-100 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value | 39.17% → 45.50% | 39.17% → 45.50% |
| S | ORG1-06-006 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid | unchanged | unchanged |
| S | WAS1-02-002S | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice | 57.27% → 59.36% | 57.27% → 59.36% |
| S | MLTX-07-006 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid | 95.07% → 86.59% | 95.07% → 86.59% |

## Not updated

| # | ID | Reason |
|---|---|---|
| 02 | JDH3-02-009 | no readable WPR in W13 |
| 04 | JDH3-02-008 | Substantial Complete: no weekly update |
| 20 | JDH3-02-011 | Substantial Complete: no weekly update |

## Lower than last week (not normal)

Cumulative values that went down. The new value from the source file is in the CWAR; please check it with the contractor.

| ID | Cell | Field | Last week | This week | Source |
|---|---|---|---|---|---|
| DAM3-02-007 | CG835 | Total Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CH835 | Safe Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 38 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| SUD1-02-011 | AD598 | Total FIR Approved Value | 42,452,507.98 | 41,934,424.62 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 21-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| MKH2-02-003 | AD1102 | Total FIR Approved Value | 46,210,366.35 | 41,808,665.00 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| MKH2-02-004 | AD1105 | Total FIR Approved Value | 13,261,763.05 | 10,330,796.93 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| MLTX-02-003 | CP616 | Revised Physical Plan % | 99.68% | 82.70% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") |
| MLTX-02-003 | CQ616 | Physical Actual % | 89.17% | 84.31% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X4 (next to "Phys. Earn Value") |
| MLTX-02-003 | CO616 | Original Physical Plan % | 99.68% | 82.70% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") (same as CP) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 9,061,012.82 | 8,337,267.84 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| MLTX-02-005 | BG872 | Revised Plan % | 84.98% | 50.88% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AD4 |
| MLTX-02-005 | CP872 | Revised Physical Plan % | 86.06% | 72.60% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AF4 |
| MLTX-02-005 | BF872 | Original Baseline Plan % | 84.98% | 50.88% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AD4 (same as BG) |
| MLTX-02-005 | CO872 | Original Physical Plan % | 86.06% | 72.60% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AF4 (same as CP) |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid |
| MLTX-07-006 | BF963 | Original Baseline Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | BG963 | Revised Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | BH963 | Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CO963 | Original Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CP963 | Revised Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CQ963 | Physical Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |

## Points to check

- TAB1-02-003 forecast moved -43 days: 16-Oct-2027 → 03-Sep-2027
- MLTX-02-004 Actual Manpower: 50 → 75
- MLTX-02-004 Saudi Manpower: 8 → 14
- TAB1-02-003 BF kept (tracked separately from BG)
- DAM3-05-011: no W12 WPR to verify the mapping; values taken from the W13 file as reported (DAM3-05-11_WPR44_2026-12-22.pptx.md)
- Finance (AJ, AM, AN) from PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx.
- DAM3-02-008 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
- DAM3-02-008 AH: invoice values in the WPR Invoice Log do not add up to the paid value; not changed
- DAMT-02-001 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
