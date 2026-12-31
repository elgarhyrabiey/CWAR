# CWAR — Weekly Report

**Latest: 29-Dec-2026** — folder [W14 - 31-Dec-2026](W14%20-%2031-Dec-2026)

| File | Open |
|---|---|
| Workbook (Excel) | [Download CWAR-29Dec2026-automatic-R02.xlsx](https://github.com/elgarhyrabiey/CWAR/raw/main/W14%20-%2031-Dec-2026/CWAR-29Dec2026-automatic-R02.xlsx) |
| CWAR sheet (table view) | [CWAR-sheet-29Dec2026.csv](W14%20-%2031-Dec-2026/CWAR-sheet-29Dec2026.csv) |
| Every changed cell | [CHANGES-29Dec2026.md](W14%20-%2031-Dec-2026/CHANGES-29Dec2026.md) |

Updated every Thursday (scheduled) from the contractor weekly reports in [engmostafa2982-sudo/PROJECTS-](https://github.com/engmostafa2982-sudo/PROJECTS-), and otherwise only when the user asks; uploading files does not change the CWAR data. A comparison with the manual CWAR uses the latest automatic revision as it is.

## Weekly folders

One folder per Thursday, named as in PROJECTS- (`W12 - 17-Dec-2026`): the automated CWAR of that week, its CHANGES and CSV, and the comparison with the manual CWAR of the same date. Earlier revisions of a week are in its `old revisions` folder. Weekly run: `python3 tools/run_week.py BASE.xlsx PROJECTS_ROOT CALIB_WEEK CUR_WEEK REPORT_DATE`.

| Week | Automated CWAR | Automated vs manual |
|---|---|---|
| [W14 - 31-Dec-2026](W14%20-%2031-Dec-2026) | [CWAR-29Dec2026-automatic-R02.xlsx](W14%20-%2031-Dec-2026/CWAR-29Dec2026-automatic-R02.xlsx) | [COMPARE-29Dec2026.md](W14%20-%2031-Dec-2026/COMPARE-29Dec2026.md) — 633 match (90.2%) |
| [W13 - 24-Dec-2026](W13%20-%2024-Dec-2026) | [CWAR-22Dec2026-automatic-R01.xlsx](W13%20-%2024-Dec-2026/CWAR-22Dec2026-automatic-R01.xlsx) | [COMPARE-22Dec2026.md](W13%20-%2024-Dec-2026/COMPARE-22Dec2026.md) — 606 match (86.3%) |
| [W12 - 17-Dec-2026](W12%20-%2017-Dec-2026) | [CWAR-15Dec2026-automatic-R07.xlsx](W12%20-%2017-Dec-2026/CWAR-15Dec2026-automatic-R07.xlsx) | [COMPARE-15Dec2026.md](W12%20-%2017-Dec-2026/COMPARE-15Dec2026.md) — 626 match (89.2%) |
| [W11 - 10-Dec-2026](W11%20-%2010-Dec-2026) | [CWAR-08Dec2026-automatic-R01.xlsx](W11%20-%2010-Dec-2026/CWAR-08Dec2026-automatic-R01.xlsx) | [COMPARE-08Dec2026.md](W11%20-%2010-Dec-2026/COMPARE-08Dec2026.md) — 571 of 702 cells match (81.3%) |
| [W09 - 26-Nov-2026](W09%20-%2026-Nov-2026) | — | [COMPARE-trial-24Nov2026.md](W09%20-%2026-Nov-2026/COMPARE-trial-24Nov2026.md) — 434 of 540 cells match (80.4%) |

## Report review

Weekly review of each contractor's P6 update and WPR against the approved baseline and last week, in [report review](report%20review): one folder per week (`report review/W12 - 17-Dec-2026/<NN-ProjectID>/`), each with the P6 update review, the WPR vs schedule check with its contractor email, and the one-page review for the PM. Weekly run: `python3 tools/review/run_reviews.py PROJECTS_ROOT PREV_WEEK CUR_WEEK`.

## Report 29-Dec-2026

Base: **CWAR-22Dec2026-manual.xlsx**. Source: contractor WPRs in engmostafa2982-sudo/PROJECTS- folder `W14`; mapping checked against `W13`.

- CWAR!B4 report date -> 29-Dec-2026. Hidden `old` sheet rolled to the base values of BG/BH (Weekly Delta).
- Input cells only; formulas, charts, pivots and slicers untouched; Excel recalculates on open.
- Finance: AM/AN/AJ from the Portfolio Financial Performance file (Master Data); supervision contracts (column D = Supervision) take every weekly field from that file; AG/AH by matching AM/AN to the WPR Invoice Log running total; AK = Gross Value of invoice number AH in the Invoice Log; AD from the WPR "FIR Value (Todate)".
- Projects with no WPR Excel: progress from the contractor PowerPoint (Planned / Earned chart, cumulative S-curve at the report date, invoice period and FIR value on the financial slide). Plan manpower (CD) = WPR "Total Plan" (manual + non-manual planned). Total manhours (CG) = HSE-Stat "Total Hours Worked" Cumulative; safe manhours (CH) = DB!EV4, which restarts after an accident (then it is taken even if lower). Quality NCRs (CL) = Quality-Stat NCR issued (or DB!BD4 if larger).
- Substantial Complete, not updated: JDH3-02-008, JDH3-02-011.
- A cumulative value lower than last week is taken from the source file and listed under "Lower than last week (not normal)".

## Summary

| # | ID | Source | Plan % | Actual % |
|---|---|---|---|---|
| 01 | RDH4-02-002 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AD4 | 29.13% → 29.69% | 29.54% → 30.18% |
| 02 | JDH3-02-009 | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AD4 | 60.61% → 61.17% | 63.64% → 64.70% |
| 03 | KHJ1-02-007 | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AD4 | 41.95% → 42.28% | 41.93% → 42.42% |
| 05 | DAM3-02-007 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AD4 | 99.99% → 100.00% | 79.91% → 81.30% |
| 06 | DAM2-02-009 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!AE4 | unchanged | 68.33% → 71.02% |
| 07 | SUD1-02-011 | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AD4 | 73.71% → 76.26% | 67.79% → 68.80% |
| 08 | JDH1-02-003 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AD4 | 64.85% → 65.58% | 86.71% → 87.01% |
| 09 | TAB1-02-003 | WPR 28-12-2026.xlsx → DB!AD4 | 42.40% → 42.89% | 56.76% → 57.12% |
| 10 | DAM3-02-008 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!V3 | 93.17% → 93.36% | 78.94% → 79.06% |
| 11 | DAM3-05-011 | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint: نسبة الإنجاز المخطط له | unchanged | unchanged |
| 12 | DHRT-02-001 | DHRT-01-001_WPR_-45- 28-12Rev.2026 | 65.51% → 70.52% | 31.92% → 32.94% |
| 14 | MKH2-02-003 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AD4 | 67.97% → 68.80% | 95.16% → 96.27% |
| 15 | MKH2-02-004 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AD4 | 56.00% → 60.11% | 64.12% → 68.34% |
| 16 | SUD1-05-018 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AD4 | 59.19% → 61.69% | 29.60% → 30.04% |
| 17 | MLTX-02-003 | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!V3 | 74.59% → 76.19% | 74.74% → 76.31% |
| 18 | MLTX-02-004 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AD4 | 88.92% → 93.46% | 57.67% → 60.10% |
| 19 | MLTX-02-005 | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AD4 | 50.88% → 51.64% | 51.61% → 51.72% |
| S | MLTX-01-100 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value | 39.17% → 45.50% | 39.17% → 45.50% |
| S | ORG1-06-005 | CWAR report date | unchanged | unchanged |
| S | ORG1-06-006 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid | unchanged | unchanged |
| S | MLTX-01-113 | CWAR report date | unchanged | unchanged |
| S | WAS1-02-002S | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% | 57.27% → 59.36% | 57.27% → 59.36% |
| S | MLTX-07-006 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid | 95.07% → 86.59% | 95.07% → 86.59% |

## Not updated

| # | ID | Reason |
|---|---|---|
| 04 | JDH3-02-008 | Substantial Complete: no weekly update |
| 13 | DAMT-02-001 | no readable WPR in W14 |
| 20 | JDH3-02-011 | Substantial Complete: no weekly update |

## Lower than last week (not normal)

Cumulative values that went down. The new value from the source file is in the CWAR; please check it with the contractor.

| ID | Cell | Field | Last week | This week | Source |
|---|---|---|---|---|---|
| RDH4-02-002 | AL547 | Value of Invoices Submitted | 101,842,741.92 | 101,842,740.67 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| JDH3-02-009 | AD962 | Total FIR Approved Value | 320,524,046.19 | 289,631,541.35 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 39 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| SUD1-02-011 | AD598 | Total FIR Approved Value | 43,220,450.18 | 41,934,424.62 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| JDH1-02-003 | CG964 | Total Manhours | 602,482 | 594,034 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| JDH1-02-003 | CH964 | Safe Manhours | 602,482 | 594,034 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 28-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| MKH2-02-003 | AD1102 | Total FIR Approved Value | 46,936,586.43 | 41,808,665.00 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| MKH2-02-004 | AD1105 | Total FIR Approved Value | 13,401,307.05 | 10,330,796.93 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| SUD1-05-018 | AD625 | Total FIR Approved Value | 5,895,462.04 | 5,476,443.04 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 11,133,567.59 | 9,183,670.21 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid |
| MLTX-07-006 | BF963 | Original Baseline Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | BG963 | Revised Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | BH963 | Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CO963 | Original Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CP963 | Revised Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |
| MLTX-07-006 | CQ963 | Physical Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% |

## Points to check

- DAM3-02-007 Actual Manpower: 226 → 308
- DAM3-02-007 Saudi Manpower: 118 → 163
- JDH1-02-003 Saudi Manpower: 24 → 47
- TAB1-02-003 forecast moved 365 days: 03-Sep-2026 → 03-Sep-2027
- JDH3-02-009 Safe Manhours: 147,980 → 153,200, below the total manhours: the safe-hours counter restarted after an accident
- JDH3-02-009 Actual Manpower: WPR DB!CS4 + DB!CV4 = 3,704.05 is not a whole number; not changed
- JDH3-02-009 Saudi Manpower: WPR DB!CX4 = 216.84 is not a whole number; not changed
- JDH3-02-009 Plan Manpower: WPR Weekly Progress Report!T90 (under "Total Plan") = 4,621.82 is not a whole number (nor the actual manpower); not changed
- JDH3-02-009 BF kept (tracked separately from BG)
- TAB1-02-003 BF kept (tracked separately from BG)
- MLTX-02-003 BF kept (tracked separately from BG)
- MLTX-02-003 CO kept (tracked separately from CP)
- Finance (AJ, AM, AN) from PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx.
- DAM3-02-008 AG: invoice values in the WPR Invoice Log do not add up to the approved value; not changed
- DAM3-02-008 AH: invoice values in the WPR Invoice Log do not add up to the paid value; not changed
