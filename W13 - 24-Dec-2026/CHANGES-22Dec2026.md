# CWAR update — 22-Dec-2026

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

## All cell changes (CWAR sheet)

| ID | Cell | Field | Before | After | Source |
|---|---|---|---|---|---|
| RDH4-02-002 | BG547 | Revised Plan % | 28.50% | 29.13% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AD4 |
| RDH4-02-002 | BH547 | Actual % | 28.82% | 29.54% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AE4 |
| RDH4-02-002 | CP547 | Revised Physical Plan % | 35.54% | 36.56% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AF4 |
| RDH4-02-002 | CQ547 | Physical Actual % | 35.65% | 37.00% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AG4 |
| RDH4-02-002 | AY547 | Forecast / IHO Date | 13-Sep-2028 | 16-Sep-2028 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!T4 |
| RDH4-02-002 | CG547 | Total Manhours | 640,140 | 656,020 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CH547 | Safe Manhours | 640,140 | 656,020 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CL547 | Quality NCRs | 64 | 80 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| RDH4-02-002 | CD547 | Plan Manpower | 44 | 157 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| RDH4-02-002 | BF547 | Original Baseline Plan % | 28.50% | 29.13% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AD4 (same as BG) |
| RDH4-02-002 | CO547 | Original Physical Plan % | 35.54% | 36.56% | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → DB!AF4 (same as CP) |
| RDH4-02-002 | AD547 | Total FIR Approved Value | 103,665,942.77 | 107,559,896.89 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → FIR Summary Block!I3 (under "Total FIR Amount") |
| RDH4-02-002 | BC547 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| KHJ1-02-007 | BG621 | Revised Plan % | 41.46% | 41.95% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AD4 |
| KHJ1-02-007 | BH621 | Actual % | 41.31% | 41.93% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AE4 |
| KHJ1-02-007 | CP621 | Revised Physical Plan % | 54.36% | 54.81% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AF4 |
| KHJ1-02-007 | CQ621 | Physical Actual % | 54.68% | 55.29% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AG4 |
| KHJ1-02-007 | AY621 | Forecast / IHO Date | 30-Nov-2027 | 29-Nov-2027 | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!T4 |
| KHJ1-02-007 | CG621 | Total Manhours | 1,403,015 | 1,443,415 | KHJ1-02-007_WPR54_2026-12-21.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CH621 | Safe Manhours | 1,403,015 | 1,443,415 | KHJ1-02-007_WPR54_2026-12-21.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CI621 | Safety Score | 90.00% | 91.00% | KHJ1-02-007_WPR54_2026-12-21.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| KHJ1-02-007 | CK621 | Quality Score | 93.05% | 93.43% | KHJ1-02-007_WPR54_2026-12-21.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| KHJ1-02-007 | CE621 | Actual Manpower | 674 | 680 | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!CS4 + DB!CV4 |
| KHJ1-02-007 | CD621 | Plan Manpower | 299 | 196 | KHJ1-02-007_WPR54_2026-12-21.xlsx → Weekly Progress Report!T83 (under "Total Plan") |
| KHJ1-02-007 | BF621 | Original Baseline Plan % | 41.46% | 41.95% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AD4 (same as BG) |
| KHJ1-02-007 | CO621 | Original Physical Plan % | 54.36% | 54.81% | KHJ1-02-007_WPR54_2026-12-21.xlsx → DB!AF4 (same as CP) |
| KHJ1-02-007 | AD621 | Total FIR Approved Value | 73,162,981.33 | 75,118,574.03 | KHJ1-02-007_WPR54_2026-12-21.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| KHJ1-02-007 | BC621 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DAM3-02-007 | BG835 | Revised Plan % | 99.94% | 99.99% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AD4 |
| DAM3-02-007 | BH835 | Actual % | 79.42% | 79.91% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AE4 |
| DAM3-02-007 | CP835 | Revised Physical Plan % | 92.19% | 93.54% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AF4 |
| DAM3-02-007 | CQ835 | Physical Actual % | 84.17% | 85.29% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AG4 |
| DAM3-02-007 | AY835 | Forecast / IHO Date | 17-Oct-2027 | 28-Sep-2027 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!T4 |
| DAM3-02-007 | CG835 | Total Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| DAM3-02-007 | CH835 | Safe Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 38 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (47 → 38): not normal, please check |
| DAM3-02-007 | CD835 | Plan Manpower | 500 | 214 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| DAM3-02-007 | AE835 | Count of Invoices Submitted | 21 | 22 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!CD4 |
| DAM3-02-007 | BF835 | Original Baseline Plan % | 99.94% | 99.99% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AD4 (same as BG) |
| DAM3-02-007 | CO835 | Original Physical Plan % | 92.19% | 93.54% | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!AF4 (same as CP) |
| DAM3-02-007 | BC835 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DAM2-02-009 | BG838 | Revised Plan % | 98.38% | 100.00% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AD4 |
| DAM2-02-009 | BH838 | Actual % | 67.07% | 68.33% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AE4 |
| DAM2-02-009 | CP838 | Revised Physical Plan % | 99.68% | 100.00% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AF4 |
| DAM2-02-009 | CQ838 | Physical Actual % | 80.76% | 82.35% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AG4 |
| DAM2-02-009 | AY838 | Forecast / IHO Date | 10-Mar-2027 | 17-Mar-2027 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!T4 |
| DAM2-02-009 | CG838 | Total Manhours | 1,096,225 | 1,172,845 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM2-02-009 | CH838 | Safe Manhours | 1,096,225 | 1,172,845 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM2-02-009 | BF838 | Original Baseline Plan % | 98.38% | 100.00% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AD4 (same as BG) |
| DAM2-02-009 | CO838 | Original Physical Plan % | 99.68% | 100.00% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → DB!AF4 (same as CP) |
| DAM2-02-009 | AD838 | Total FIR Approved Value | 108,202,008.51 | 110,875,619.73 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| DAM2-02-009 | BC838 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| SUD1-02-011 | BG598 | Revised Plan % | 70.43% | 73.71% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AD4 |
| SUD1-02-011 | BH598 | Actual % | 66.88% | 67.79% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AE4 |
| SUD1-02-011 | CP598 | Revised Physical Plan % | 55.32% | 57.16% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AF4 |
| SUD1-02-011 | CQ598 | Physical Actual % | 61.26% | 62.03% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AG4 |
| SUD1-02-011 | AY598 | Forecast / IHO Date | 11-Sep-2027 | 18-Sep-2027 | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!T4 |
| SUD1-02-011 | CG598 | Total Manhours | 1,136,906 | 1,158,386 | SUD1-02-011 WPR 38-21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CH598 | Safe Manhours | 1,136,906 | 1,158,386 | SUD1-02-011 WPR 38-21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CK598 | Quality Score | 91.00% | 97.90% | SUD1-02-011 WPR 38-21-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| SUD1-02-011 | CL598 | Quality NCRs | 27 | 28 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| SUD1-02-011 | BF598 | Original Baseline Plan % | 70.43% | 73.71% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-02-011 | CO598 | Original Physical Plan % | 55.32% | 57.16% | SUD1-02-011 WPR 38-21-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-02-011 | AD598 | Total FIR Approved Value | 42,452,507.98 | 41,934,424.62 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (42,452,507.98 → 41,934,424.62): not normal, please check |
| SUD1-02-011 | BC598 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| JDH1-02-003 | BG964 | Revised Plan % | 63.87% | 64.85% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!V3 |
| JDH1-02-003 | BH964 | Actual % | 86.00% | 86.71% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!V4 |
| JDH1-02-003 | CP964 | Revised Physical Plan % | 59.24% | 60.70% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!X3 |
| JDH1-02-003 | CQ964 | Physical Actual % | 83.24% | 83.94% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!X4 |
| JDH1-02-003 | AY964 | Forecast / IHO Date | 29-Apr-2028 | 06-May-2028 | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| JDH1-02-003 | CG964 | Total Manhours | 585,586 | 602,482 | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → HSE-Stat !G4 (Total Hours Worked, Cumulative) |
| JDH1-02-003 | CH964 | Safe Manhours | 585,586 | 602,482 | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → HSE-Stat !G4 (Total Hours Worked, Cumulative) |
| JDH1-02-003 | CK964 | Quality Score | 86.76% | 86.93% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| JDH1-02-003 | BF964 | Original Baseline Plan % | 63.87% | 64.85% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!V3 (same as BG) |
| JDH1-02-003 | CO964 | Original Physical Plan % | 59.24% | 60.70% | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!X3 (same as CP) |
| JDH1-02-003 | AD964 | Total FIR Approved Value | 64,341,412.09 | 65,473,270.33 | 00. JDH1-02-003 -ENJ-WPR-057-22-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| JDH1-02-003 | BC964 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| TAB1-02-003 | BG969 | Revised Plan % | 41.96% | 42.40% | WPR 21-12-2026.xlsx → DB!AD4 |
| TAB1-02-003 | BH969 | Actual % | 55.60% | 56.76% | WPR 21-12-2026.xlsx → DB!AE4 |
| TAB1-02-003 | CP969 | Revised Physical Plan % | 42.86% | 43.79% | WPR 21-12-2026.xlsx → DB!AF4 |
| TAB1-02-003 | CQ969 | Physical Actual % | 61.78% | 63.92% | WPR 21-12-2026.xlsx → DB!AG4 |
| TAB1-02-003 | AY969 | Forecast / IHO Date | 16-Oct-2027 | 03-Sep-2027 | WPR 21-12-2026.xlsx → DB!T4 |
| TAB1-02-003 | CG969 | Total Manhours | 447,434 | 458,354 | WPR 21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CH969 | Safe Manhours | 447,434 | 458,354 | WPR 21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CI969 | Safety Score | 90.22% | 91.30% | WPR 21-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 21-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (13 → 12): not normal, please check |
| TAB1-02-003 | CE969 | Actual Manpower | 413 | 426 | WPR 21-12-2026.xlsx → DB!CS4 + DB!CV4 |
| TAB1-02-003 | AL969 | Value of Invoices Submitted | 59,017,694.43 | 61,259,227.43 | WPR 21-12-2026.xlsx → Weekly Progress Report!S4 (next to "Submitted Invoices (Gross Value)") |
| TAB1-02-003 | AE969 | Count of Invoices Submitted | 18 | 19 | WPR 21-12-2026.xlsx → DB!CD4 |
| TAB1-02-003 | AF969 | Last Invoice Period | 30-Nov-2026 | 15-Dec-2026 | WPR 21-12-2026.xlsx → DB!CN4 |
| TAB1-02-003 | CO969 | Original Physical Plan % | 42.86% | 43.79% | WPR 21-12-2026.xlsx → DB!AF4 (same as CP) |
| TAB1-02-003 | AD969 | Total FIR Approved Value | 65,468,584.28 | 67,040,962.60 | WPR 21-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| TAB1-02-003 | BC969 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DAM3-02-008 | BG839 | Revised Plan % | 92.96% | 93.17% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!V3 |
| DAM3-02-008 | BH839 | Actual % | 76.63% | 78.94% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!V4 |
| DAM3-02-008 | CP839 | Revised Physical Plan % | 96.07% | 96.39% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!X3 |
| DAM3-02-008 | CQ839 | Physical Actual % | 77.18% | 79.15% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!X4 |
| DAM3-02-008 | CG839 | Total Manhours | 1,702,776 | 1,726,716 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | CH839 | Safe Manhours | 1,702,776 | 1,726,716 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | CL839 | Quality NCRs | 62 | 63 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAM3-02-008 | CD839 | Plan Manpower | 68 | 33 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!T102 (under "Total Plan") |
| DAM3-02-008 | AL839 | Value of Invoices Submitted | 68,456,866.38 | 68,456,866.26 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| DAM3-02-008 | BF839 | Original Baseline Plan % | 92.96% | 93.17% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!V3 (same as BG) |
| DAM3-02-008 | CO839 | Original Physical Plan % | 96.07% | 96.39% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!X3 (same as CP) |
| DAM3-02-008 | AD839 | Total FIR Approved Value | 93,352,558.51 | 95,532,667.49 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → FIR Summary!H3 (under "Total FIR Amount") |
| DAM3-02-008 | BC839 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DAM3-05-011 | CP870 | Revised Physical Plan % | 92.22% | 93.87% | DAM3-05-11_WPR44_2026-12-22.pptx.md → PowerPoint: نسبة الإنجاز المخطط له |
| DAM3-05-011 | CQ870 | Physical Actual % | 92.79% | 94.31% | DAM3-05-11_WPR44_2026-12-22.pptx.md → PowerPoint: نسبة الإنجاز الفعلي |
| DAM3-05-011 | CO870 | Original Physical Plan % | 92.22% | 93.87% | DAM3-05-11_WPR44_2026-12-22.pptx.md → PowerPoint: نسبة الإنجاز المخطط له (same as CP) |
| DAM3-05-011 | BC870 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DHRT-02-001 | BG871 | Revised Plan % | 60.47% | 65.51% | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!AD4 |
| DHRT-02-001 | CP871 | Revised Physical Plan % | 63.24% | 66.88% | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!AF4 |
| DHRT-02-001 | AY871 | Forecast / IHO Date | 06-Jun-2027 | 13-Jun-2027 | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!T4 |
| DHRT-02-001 | CD871 | Plan Manpower | 151 | 204 | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| DHRT-02-001 | BF871 | Original Baseline Plan % | 60.47% | 65.51% | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!AD4 (same as BG) |
| DHRT-02-001 | CO871 | Original Physical Plan % | 63.24% | 66.88% | DHRT-01-001_WPR_-44- 21-12Rev.2026.1_.xlsx → DB!AF4 (same as CP) |
| DHRT-02-001 | BC871 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| DAMT-02-001 | BG869 | Revised Plan % | 66.66% | 72.16% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AD4 |
| DAMT-02-001 | BH869 | Actual % | 44.31% | 45.83% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AE4 |
| DAMT-02-001 | CP869 | Revised Physical Plan % | 73.38% | 76.12% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AF4 |
| DAMT-02-001 | CQ869 | Physical Actual % | 43.72% | 44.78% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AG4 |
| DAMT-02-001 | AY869 | Forecast / IHO Date | 22-Jul-2027 | 29-Jul-2027 | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!T4 |
| DAMT-02-001 | CG869 | Total Manhours | 318,884 | 344,144 | DAMT-01-002_WPR44_22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAMT-02-001 | CH869 | Safe Manhours | 318,884 | 344,144 | DAMT-01-002_WPR44_22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAMT-02-001 | CL869 | Quality NCRs | 28 | 33 | DAMT-01-002_WPR44_22-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAMT-02-001 | CE869 | Actual Manpower | 121 | 115 | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!CS4 + DB!CV4 |
| DAMT-02-001 | CD869 | Plan Manpower | 93 | 92 | DAMT-01-002_WPR44_22-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| DAMT-02-001 | AE869 | Count of Invoices Submitted | 4 | 14 | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!CD4 |
| DAMT-02-001 | BF869 | Original Baseline Plan % | 66.66% | 72.16% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AD4 (same as BG) |
| DAMT-02-001 | CO869 | Original Physical Plan % | 73.38% | 76.12% | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!AF4 (same as CP) |
| DAMT-02-001 | BC869 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MKH2-02-003 | BG1102 | Revised Plan % | 67.17% | 67.97% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AD4 |
| MKH2-02-003 | BH1102 | Actual % | 93.85% | 95.16% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AE4 |
| MKH2-02-003 | CP1102 | Revised Physical Plan % | 63.41% | 64.85% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AF4 |
| MKH2-02-003 | CQ1102 | Physical Actual % | 94.31% | 95.52% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AG4 |
| MKH2-02-003 | AY1102 | Forecast / IHO Date | 03-May-2027 | 10-May-2027 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!T4 |
| MKH2-02-003 | CG1102 | Total Manhours | 233,140 | 237,700 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CH1102 | Safe Manhours | 233,140 | 237,700 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CK1102 | Quality Score | 91.02% | 91.21% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| MKH2-02-003 | CE1102 | Actual Manpower | 152 | 124 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MKH2-02-003 | CF1102 | Saudi Manpower | 65 | 55 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!CX4 |
| MKH2-02-003 | CD1102 | Plan Manpower | 117 | 12 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| MKH2-02-003 | AF1102 | Last Invoice Period | 26-Oct-2026 | 25-Nov-2026 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!CN4 |
| MKH2-02-003 | BF1102 | Original Baseline Plan % | 67.17% | 67.97% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-003 | CO1102 | Original Physical Plan % | 63.41% | 64.85% | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-003 | AD1102 | Total FIR Approved Value | 46,210,366.35 | 41,808,665.00 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (46,210,366.35 → 41,808,665.00): not normal, please check |
| MKH2-02-003 | BC1102 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MKH2-02-004 | BG1105 | Revised Plan % | 51.92% | 56.00% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AD4 |
| MKH2-02-004 | BH1105 | Actual % | 61.46% | 64.12% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AE4 |
| MKH2-02-004 | CP1105 | Revised Physical Plan % | 61.41% | 68.79% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AF4 |
| MKH2-02-004 | CQ1105 | Physical Actual % | 69.36% | 75.03% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AG4 |
| MKH2-02-004 | AY1105 | Forecast / IHO Date | 02-Nov-2027 | 09-Nov-2027 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!T4 |
| MKH2-02-004 | CG1105 | Total Manhours | 60,797 | 63,773 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | CH1105 | Safe Manhours | 60,797 | 63,773 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | CK1105 | Quality Score | 89.97% | 90.14% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| MKH2-02-004 | CE1105 | Actual Manpower | 146 | 138 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MKH2-02-004 | CF1105 | Saudi Manpower | 65 | 66 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!CX4 |
| MKH2-02-004 | CD1105 | Plan Manpower | 28 | 116 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| MKH2-02-004 | BF1105 | Original Baseline Plan % | 51.92% | 56.00% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-004 | CO1105 | Original Physical Plan % | 61.41% | 68.79% | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-004 | AD1105 | Total FIR Approved Value | 13,261,763.05 | 10,330,796.93 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (13,261,763.05 → 10,330,796.93): not normal, please check |
| MKH2-02-004 | BC1105 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| SUD1-05-018 | BG625 | Revised Plan % | 55.28% | 59.19% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AD4 |
| SUD1-05-018 | BH625 | Actual % | 29.04% | 29.60% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AE4 |
| SUD1-05-018 | CP625 | Revised Physical Plan % | 51.99% | 53.73% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AF4 |
| SUD1-05-018 | CQ625 | Physical Actual % | 37.52% | 37.99% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AG4 |
| SUD1-05-018 | AY625 | Forecast / IHO Date | 06-Jan-2028 | 13-Jan-2028 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!T4 |
| SUD1-05-018 | CG625 | Total Manhours | 115,850 | 119,870 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | CH625 | Safe Manhours | 115,850 | 119,870 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | BF625 | Original Baseline Plan % | 55.28% | 59.19% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-05-018 | CO625 | Original Physical Plan % | 51.99% | 53.73% | SUD1-05-018 WPR 29 -21-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-05-018 | BC625 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MLTX-02-003 | CP616 | Revised Physical Plan % | 99.68% | 82.70% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") ⚠ LOWER than last week (99.68% → 82.70%): not normal, please check |
| MLTX-02-003 | CQ616 | Physical Actual % | 89.17% | 84.31% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X4 (next to "Phys. Earn Value") ⚠ LOWER than last week (89.17% → 84.31%): not normal, please check |
| MLTX-02-003 | AY616 | Forecast / IHO Date | 07-Apr-2027 | 13-Mar-2027 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| MLTX-02-003 | CG616 | Total Manhours | 185,630 | 194,750 | MLTX-02-003-WPR 2026-Dec-20.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CH616 | Safe Manhours | 185,630 | 194,750 | MLTX-02-003-WPR 2026-Dec-20.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CI616 | Safety Score | 90.62% | 86.46% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-003 | CL616 | Quality NCRs | 32 | 36 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Quality-Stat!C5 (NCR issued) |
| MLTX-02-003 | CD616 | Plan Manpower | 32 | 42 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!T76 (under "Total Plan") |
| MLTX-02-003 | CO616 | Original Physical Plan % | 99.68% | 82.70% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") (same as CP) ⚠ LOWER than last week (99.68% → 82.70%): not normal, please check |
| MLTX-02-003 | AD616 | Total FIR Approved Value | 8,478,419.83 | 8,583,203.06 | MLTX-02-003-WPR 2026-Dec-20.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-003 | BC616 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MLTX-02-004 | BG1103 | Revised Plan % | 82.57% | 88.92% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AD4 |
| MLTX-02-004 | BH1103 | Actual % | 53.35% | 57.67% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AE4 |
| MLTX-02-004 | CP1103 | Revised Physical Plan % | 82.45% | 85.61% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AF4 |
| MLTX-02-004 | CQ1103 | Physical Actual % | 64.91% | 67.02% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AG4 |
| MLTX-02-004 | AY1103 | Forecast / IHO Date | 29-May-2027 | 05-Jun-2027 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!T4 |
| MLTX-02-004 | CG1103 | Total Manhours | 164,710 | 174,280 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-004 | CH1103 | Safe Manhours | 164,710 | 174,280 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-004 | CL1103 | Quality NCRs | 41 | 44 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!BD4 |
| MLTX-02-004 | CE1103 | Actual Manpower | 50 | 75 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-004 | CF1103 | Saudi Manpower | 8 | 14 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!CX4 |
| MLTX-02-004 | AL1103 | Value of Invoices Submitted | 6,741,120.00 | 8,337,267.84 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| MLTX-02-004 | AE1103 | Count of Invoices Submitted | 7 | 8 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!CD4 |
| MLTX-02-004 | AF1103 | Last Invoice Period | 01-Dec-2026 | 15-Dec-2026 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!CN4 |
| MLTX-02-004 | BF1103 | Original Baseline Plan % | 82.57% | 88.92% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AD4 (same as BG) |
| MLTX-02-004 | CO1103 | Original Physical Plan % | 82.45% | 85.61% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → DB!AF4 (same as CP) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 9,061,012.82 | 8,337,267.84 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (9,061,012.82 → 8,337,267.84): not normal, please check |
| MLTX-02-004 | BC1103 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MLTX-02-005 | BG872 | Revised Plan % | 84.98% | 50.88% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AD4 ⚠ LOWER than last week (84.98% → 50.88%): not normal, please check |
| MLTX-02-005 | BH872 | Actual % | 50.43% | 51.61% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AE4 |
| MLTX-02-005 | CP872 | Revised Physical Plan % | 86.06% | 72.60% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AF4 ⚠ LOWER than last week (86.06% → 72.60%): not normal, please check |
| MLTX-02-005 | CQ872 | Physical Actual % | 69.76% | 72.61% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AG4 |
| MLTX-02-005 | AY872 | Forecast / IHO Date | 19-Apr-2027 | 02-Apr-2027 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!T4 |
| MLTX-02-005 | CG872 | Total Manhours | 55,661 | 57,475 | MLTX-02-005_WPR34-21-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CH872 | Safe Manhours | 55,661 | 57,475 | MLTX-02-005_WPR34-21-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CI872 | Safety Score | 87.54% | 88.04% | MLTX-02-005_WPR34-21-12-26.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-005 | CE872 | Actual Manpower | 62 | 75 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-005 | CF872 | Saudi Manpower | 10 | 12 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!CX4 |
| MLTX-02-005 | CD872 | Plan Manpower | 109 | 74 | MLTX-02-005_WPR34-21-12-26.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| MLTX-02-005 | AL872 | Value of Invoices Submitted | 6,850,270.05 | 7,776,444.49 | MLTX-02-005_WPR34-21-12-26.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| MLTX-02-005 | AE872 | Count of Invoices Submitted | 8 | 9 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!CD4 |
| MLTX-02-005 | AF872 | Last Invoice Period | 23-Nov-2026 | 15-Dec-2026 | MLTX-02-005_WPR34-21-12-26.xlsx → DB!CN4 |
| MLTX-02-005 | BF872 | Original Baseline Plan % | 84.98% | 50.88% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AD4 (same as BG) ⚠ LOWER than last week (84.98% → 50.88%): not normal, please check |
| MLTX-02-005 | CO872 | Original Physical Plan % | 86.06% | 72.60% | MLTX-02-005_WPR34-21-12-26.xlsx → DB!AF4 (same as CP) ⚠ LOWER than last week (86.06% → 72.60%): not normal, please check |
| MLTX-02-005 | AD872 | Total FIR Approved Value | 8,475,541.67 | 8,647,851.99 | MLTX-02-005_WPR34-21-12-26.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-005 | BC872 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| RDH4-02-002 | AM547 | Value of Invoices Approved | 86,818,263.06 | 101,842,741.92 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = RDH4-02-002, column Executed_Work_Value |
| RDH4-02-002 | AN547 | Value of Invoices Paid | 71,001,360.67 | 86,818,263.06 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = RDH4-02-002, column Value_of_Invoice_Paid |
| RDH4-02-002 | AJ547 | Date Last Invoice Paid | 10-Nov-2026 | 03-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = RDH4-02-002, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid ⚠ LOWER than last week (268,959,842.42 → 268,959,840.19): not normal, please check |
| DAM2-02-009 | AM838 | Value of Invoices Approved | 74,722,891.38 | 84,733,168.97 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = DAM2-02-009, column Executed_Work_Value |
| DAM2-02-009 | AN838 | Value of Invoices Paid | 62,889,674.20 | 74,722,891.39 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = DAM2-02-009, column Value_of_Invoice_Paid |
| DAM2-02-009 | AJ838 | Date Last Invoice Paid | 26-Oct-2026 | 14-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = DAM2-02-009, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| TAB1-02-003 | AM969 | Value of Invoices Approved | 55,125,862.43 | 55,125,871.64 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = TAB1-02-003, column Executed_Work_Value |
| MLTX-02-004 | AM1103 | Value of Invoices Approved | 6,741,120.00 | 8,337,268.67 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-004, column Executed_Work_Value |
| MLTX-02-005 | AM872 | Value of Invoices Approved | 5,374,031.41 | 6,850,269.93 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-005, column Executed_Work_Value |
| MLTX-01-100 | AD274 | Total FIR Approved Value | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AL274 | Value of Invoices Submitted | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AM274 | Value of Invoices Approved | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AN274 | Value of Invoices Paid | 23,500,017.79 | 26,506,223.99 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| MLTX-01-100 | AK274 | Value of Last Invoice Paid | 1,118,864.69 | 796,259.17 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| MLTX-01-100 | AE274 | Count of Invoices Submitted | 23 | 26 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| MLTX-01-100 | AG274 | Count of Invoices Approved | 23 | 26 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| MLTX-01-100 | AH274 | Count of Invoices Paid | 22 | 25 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| MLTX-01-100 | BF274 | Original Baseline Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | BG274 | Revised Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | BH274 | Actual % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CO274 | Original Physical Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CP274 | Revised Physical Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CQ274 | Physical Actual % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | AJ274 | Date Last Invoice Paid | 24-Aug-2026 | 08-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| MLTX-01-100 | BC274 | Data Date | 17-Dec-2026 | 22-Dec-2026 | CWAR report date |
| ORG1-06-006 | AK632 | Value of Last Invoice Paid | 1,126,420.00 | 1,083,603.33 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| ORG1-06-006 | BC632 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| WAS1-02-002S | AE864 | Count of Invoices Submitted | 29 | 30 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| WAS1-02-002S | AG864 | Count of Invoices Approved | 29 | 30 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| WAS1-02-002S | AH864 | Count of Invoices Paid | 28 | 29 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice − 1 |
| WAS1-02-002S | BF864 | Original Baseline Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BG864 | Revised Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BH864 | Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CO864 | Original Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CP864 | Revised Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CQ864 | Physical Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BC864 | Data Date | 15-Dec-2026 | 22-Dec-2026 | CWAR report date |
| MLTX-07-006 | AK963 | Value of Last Invoice Paid | 6,379,716.68 | 6,074,716.67 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| MLTX-07-006 | BF963 | Original Baseline Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BG963 | Revised Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BH963 | Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CO963 | Original Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CP963 | Revised Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CQ963 | Physical Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BC963 | Data Date | 08-Dec-2026 | 22-Dec-2026 | CWAR report date |
| RDH4-02-002 | AG547 | Count of Invoices Approved | 9 | 10 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..10 add up to AM = 101,842,741.92 |
| RDH4-02-002 | AH547 | Count of Invoices Paid | 8 | 9 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AN = 86,818,263.06 |
| RDH4-02-002 | AK547 | Value of Last Invoice Paid | 15,527,945.50 | 15,816,902.00 | RDH4-02-002-WPR #56 - 21-12-2026.xlsx → Invoice Log!F17: Gross Value of invoice #9 (invoice number = AH 9) |
| DAM2-02-009 | AG838 | Count of Invoices Approved | 8 | 9 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AM = 84,733,168.97 |
| DAM2-02-009 | AH838 | Count of Invoices Paid | 7 | 8 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AN = 74,722,891.39 |
| DAM2-02-009 | AK838 | Value of Last Invoice Paid | 12,998,014.00 | 11,833,217.19 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log!F16: Gross Value of invoice #8 (invoice number = AH 8) |
| TAB1-02-003 | AG969 | Count of Invoices Approved | 16 | 17 | WPR 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| TAB1-02-003 | AH969 | Count of Invoices Paid | 14 | 15 | WPR 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| TAB1-02-003 | AK969 | Value of Last Invoice Paid | 4,647,436.40 | 4,647,428.00 | WPR 21-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| DAM3-02-008 | AK839 | Value of Last Invoice Paid | 2,969,162.27 | 2,617,105.42 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| MKH2-02-003 | AH1102 | Count of Invoices Paid | 6 | 7 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| MLTX-02-003 | AG616 | Count of Invoices Approved | 5 | 6 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 8,478,857.97 |
| MLTX-02-003 | AK616 | Value of Last Invoice Paid | 1,039,611.99 | 887,665.44 | MLTX-02-003-WPR 2026-Dec-20.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| MLTX-02-004 | AG1103 | Count of Invoices Approved | 7 | 8 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AM = 8,337,268.67 |
| MLTX-02-005 | AG872 | Count of Invoices Approved | 7 | 8 | MLTX-02-005_WPR34-21-12-26.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AM = 6,850,269.93 |
