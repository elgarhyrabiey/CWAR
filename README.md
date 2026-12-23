# CWAR — Weekly Report

**Latest: 15-Dec-2026** — folder [W12 - 17-Dec-2026](W12%20-%2017-Dec-2026)

| File | Open |
|---|---|
| Workbook (Excel) | [Download CWAR-15Dec2026-automatic-R07.xlsx](https://github.com/elgarhyrabiey/CWAR/raw/main/W12%20-%2017-Dec-2026/CWAR-15Dec2026-automatic-R07.xlsx) |
| CWAR sheet (table view) | [CWAR-sheet-15Dec2026.csv](W12%20-%2017-Dec-2026/CWAR-sheet-15Dec2026.csv) |
| Every changed cell | [CHANGES-15Dec2026.md](W12%20-%2017-Dec-2026/CHANGES-15Dec2026.md) |

Updated every Thursday from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-).

## Weekly folders

One folder per Thursday, named as in PROJECTS- (`W12 - 17-Dec-2026`): the automated CWAR of that week, its CHANGES and CSV, and the comparison with the manual CWAR of the same date. Earlier revisions of a week are in its `old revisions` folder. Weekly run: `python3 tools/run_week.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE`.

| Week | Automated CWAR | Automated vs manual |
|---|---|---|
| [W14 - 31-Dec-2026](W14%20-%2031-Dec-2026) | — | — |
| [W13 - 24-Dec-2026](W13%20-%2024-Dec-2026) | — | — |
| [W12 - 17-Dec-2026](W12%20-%2017-Dec-2026) | [CWAR-15Dec2026-automatic-R07.xlsx](W12%20-%2017-Dec-2026/CWAR-15Dec2026-automatic-R07.xlsx) | [COMPARE-15Dec2026.md](W12%20-%2017-Dec-2026/COMPARE-15Dec2026.md) — 626 match (89.2%) |
| [W11 - 10-Dec-2026](W11%20-%2010-Dec-2026) | [CWAR-08Dec2026-automatic-R01.xlsx](W11%20-%2010-Dec-2026/CWAR-08Dec2026-automatic-R01.xlsx) | [COMPARE-08Dec2026.md](W11%20-%2010-Dec-2026/COMPARE-08Dec2026.md) — 571 of 702 cells match (81.3%) |
| [W09 - 26-Nov-2026](W09%20-%2026-Nov-2026) | — | [COMPARE-trial-24Nov2026.md](W09%20-%2026-Nov-2026/COMPARE-trial-24Nov2026.md) — 434 of 540 cells match (80.4%) |

## Report review

Weekly review of each contractor's P6 update and WPR against the approved baseline and last week, in [report review](report%20review): one folder per week (`report review/W12 - 17-Dec-2026/<NN-ProjectID>/`), each with the P6 update review, the WPR vs schedule check with its contractor email, and the one-page review for the PM. Weekly run: `python3 tools/review/run_reviews.py PROJECTS_ROOT PREV_WEEK CUR_WEEK`.

## Report 15-Dec-2026

Base: **CWAR-08Dec2026-manual.xlsx**. Source: contractor WPRs in engmostafa2982-sudo/PROJECTS- folder `W12`; mapping checked against `W11`.

- CWAR!B4 report date -> 15-Dec-2026. Hidden `old` sheet rolled to the base values of BG/BH (Weekly Delta).
- Input cells only; formulas, charts, pivots and slicers untouched; Excel recalculates on open.
- Finance: AM/AN/AJ from the Portfolio Financial Performance file (Master Data); supervision contracts (column D = Supervision) take every weekly field from that file; AG/AH by matching AM/AN to the WPR Invoice Log running total; AK = Gross Value of invoice number AH in the Invoice Log; AD from the WPR "FIR Value (Todate)".
- Projects with no WPR Excel: progress from the contractor PowerPoint (Planned / Earned chart, cumulative S-curve at the report date, invoice period and FIR value on the financial slide). Plan manpower (CD) = WPR "Total Plan" (manual + non-manual planned). Total manhours (CG) = HSE-Stat "Total Hours Worked" Cumulative; safe manhours (CH) = DB!EV4, which restarts after an accident (then it is taken even if lower). Quality NCRs (CL) = Quality-Stat NCR issued (or DB!BD4 if larger).
- Substantial Complete, not updated: JDH3-02-008, JDH3-02-011.
- A cumulative value lower than last week is taken from the source file and listed under "Lower than last week (not normal)".

## Summary

| # | ID | Source | Plan % | Actual % |
|---|---|---|---|---|
| 01 | RDH4-02-002 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AD4 | 27.88% → 28.50% | 28.12% → 28.82% |
| 02 | JDH3-02-009 | WPR.xlsx → DB!AD4 | 59.69% → 60.02% | 62.70% → 63.03% |
| 03 | KHJ1-02-007 | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AD4 | 40.80% → 41.46% | 40.66% → 41.31% |
| 05 | DAM3-02-007 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AD4 | 99.64% → 99.94% | 78.83% → 79.42% |
| 06 | DAM2-02-009 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AD4 | 96.85% → 98.38% | 65.89% → 67.07% |
| 07 | SUD1-02-011 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AD4 | 67.51% → 70.43% | 62.28% → 66.88% |
| 08 | JDH1-02-003 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!V3 | 62.88% → 63.87% | 85.11% → 86.00% |
| 09 | TAB1-02-003 | WPR 14-12-2026.xlsx → DB!AD4 | 41.25% → 41.96% | 54.37% → 55.60% |
| 10 | DAM3-02-008 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!V3 | 92.54% → 92.96% | 78.75% → 76.63% |
| 11 | DAM3-05-011 | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AD4 | 86.71% → 88.96% | 91.52% → 92.41% |
| 12 | DHRT-02-001 | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AD4 | 55.29% → 60.47% | 30.69% → 31.92% |
| 13 | DAMT-02-001 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AD4 | 61.60% → 66.66% | 43.74% → 44.31% |
| 14 | MKH2-02-003 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AD4 | 65.56% → 67.17% | 91.47% → 93.85% |
| 15 | MKH2-02-004 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AD4 | 47.84% → 51.92% | 57.86% → 61.46% |
| 16 | SUD1-05-018 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AD4 | 50.81% → 55.28% | 28.20% → 29.04% |
| 17 | MLTX-02-003 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!V3 | 95.80% → 98.30% | 74.38% → 74.76% |
| 18 | MLTX-02-004 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AD4 | 75.26% → 82.57% | 49.29% → 53.35% |
| 19 | MLTX-02-005 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AD4 | 71.53% → 84.98% | 49.41% → 50.43% |
| S | MLTX-01-100 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value | 39.17% → 45.50% | 39.17% → 45.50% |
| S | ORG1-06-006 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid | unchanged | unchanged |
| S | WAS1-02-002S | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice | 57.27% → 59.36% | 57.27% → 59.36% |
| S | MLTX-07-006 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid | unchanged | unchanged |

## Not updated

| # | ID | Reason |
|---|---|---|
| 04 | JDH3-02-008 | Substantial Complete: no weekly update |
| 20 | JDH3-02-011 | Substantial Complete: no weekly update |

## Lower than last week (not normal)

Cumulative values that went down. The new value from the source file is in the CWAR; please check it with the contractor.

| ID | Cell | Field | Last week | This week | Source |
|---|---|---|---|---|---|
| JDH3-02-009 | CH962 | Safe Manhours | 2,174,956 | 130,820 | WPR.xlsx → DB!EV4 (safe manhours since the last accident; DB!EU4 total = 2,191,696) |
| JDH3-02-009 | AD962 | Total FIR Approved Value | 304,899,123.89 | 289,631,541.35 | WPR.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| DAM3-02-007 | CG835 | Total Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CH835 | Safe Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 38 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 14-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAM3-02-008 | BH839 | Actual % | 78.75% | 76.63% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!V4 |
| DAM3-02-008 | CP839 | Revised Physical Plan % | 97.17% | 96.07% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X3 |
| DAM3-02-008 | CQ839 | Physical Actual % | 77.95% | 77.18% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X4 |
| DAM3-02-008 | CO839 | Original Physical Plan % | 97.17% | 96.07% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X3 (same as CP) |
| DAMT-02-001 | CL869 | Quality NCRs | 45 | 28 | DAMT-01-002_WPR44_15-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 8,931,779.01 | 6,741,120.00 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid |

## Points to check

- SUD1-02-011 forecast moved -94 days: 14-Dec-2027 → 11-Sep-2027
- JDH1-02-003 forecast moved 163 days: 18-Nov-2027 → 29-Apr-2028
- MKH2-02-003 forecast moved -44 days: 16-Jun-2027 → 03-May-2027
- MLTX-02-004 Actual Manpower: 35 → 50
- MLTX-02-004 Saudi Manpower: 4 → 8
- MLTX-02-005 Actual Manpower: 89 → 62
- JDH3-02-009: no W11 WPR to verify the mapping; values taken from the W12 file as reported (WPR.xlsx)
- JDH3-02-009 Safe Manhours: 2,174,956 → 130,820, below the total manhours: the safe-hours counter restarted after an accident
- JDH3-02-009 Actual Manpower: WPR DB!CS4 + DB!CV4 = 2,858.16 is not a whole number; not changed
- JDH3-02-009 Saudi Manpower: WPR DB!CX4 = 145.50 is not a whole number; not changed
- TAB1-02-003 BF kept (tracked separately from BG)
- DAM3-05-011: no W11 WPR to verify the mapping; values taken from the W12 file as reported (DAM3-05-11_WPR43_2026-12-15.xlsx)
- Finance (AJ, AM, AN) from PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx.
- DAM3-02-008 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
- DAM3-02-008 AH: invoice values in the WPR Invoice Log do not add up to the paid value; not changed
- DAMT-02-001 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
- MLTX-02-003 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
