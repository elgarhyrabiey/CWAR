# CWAR update — 15-Dec-2026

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

## All cell changes (CWAR sheet)

| ID | Cell | Field | Before | After | Source |
|---|---|---|---|---|---|
| RDH4-02-002 | BG547 | Revised Plan % | 27.88% | 28.50% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AD4 |
| RDH4-02-002 | BH547 | Actual % | 28.12% | 28.82% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AE4 |
| RDH4-02-002 | CP547 | Revised Physical Plan % | 34.56% | 35.54% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AF4 |
| RDH4-02-002 | CQ547 | Physical Actual % | 34.88% | 35.65% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AG4 |
| RDH4-02-002 | CG547 | Total Manhours | 622,260 | 640,140 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CH547 | Safe Manhours | 622,260 | 640,140 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CI547 | Safety Score | 68.00% | 60.00% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| RDH4-02-002 | CE547 | Actual Manpower | 299 | 298 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!CS4 + DB!CV4 |
| RDH4-02-002 | CF547 | Saudi Manpower | 154 | 153 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!CX4 |
| RDH4-02-002 | CD547 | Plan Manpower | 440 | 155 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| RDH4-02-002 | AF547 | Last Invoice Period | 31-Oct-2026 | 30-Nov-2026 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!CN4 |
| RDH4-02-002 | BF547 | Original Baseline Plan % | 27.88% | 28.50% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AD4 (same as BG) |
| RDH4-02-002 | CO547 | Original Physical Plan % | 34.56% | 35.54% | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → DB!AF4 (same as CP) |
| RDH4-02-002 | AD547 | Total FIR Approved Value | 101,842,740.67 | 103,665,942.77 | RDH4-02-002-WPR #54 - 14-12-2026.xlsx → FIR Summary Block!I3 (under "Total FIR Amount") |
| RDH4-02-002 | BC547 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| JDH3-02-009 | BG962 | Revised Plan % | 59.69% | 60.02% | WPR.xlsx → DB!AD4 |
| JDH3-02-009 | BH962 | Actual % | 62.70% | 63.03% | WPR.xlsx → DB!AE4 |
| JDH3-02-009 | CP962 | Revised Physical Plan % | 56.40% | 56.74% | WPR.xlsx → DB!AF4 |
| JDH3-02-009 | CQ962 | Physical Actual % | 59.34% | 59.67% | WPR.xlsx → DB!AG4 |
| JDH3-02-009 | AY962 | Forecast / IHO Date | 19-Mar-2028 | 15-Mar-2028 | WPR.xlsx → DB!T4 |
| JDH3-02-009 | CG962 | Total Manhours | 2,174,956 | 2,191,696 | WPR.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| JDH3-02-009 | CH962 | Safe Manhours | 2,174,956 | 130,820 | WPR.xlsx → DB!EV4 (safe manhours since the last accident; DB!EU4 total = 2,191,696) ⚠ LOWER than last week (2,174,956 → 130,820): not normal, please check |
| JDH3-02-009 | CI962 | Safety Score | 83.00% | 79.00% | WPR.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| JDH3-02-009 | CD962 | Plan Manpower | 170 | 1,972 | WPR.xlsx → Weekly Progress Report!T90 (under "Total Plan") |
| JDH3-02-009 | AL962 | Value of Invoices Submitted | 280,450,762.43 | 289,631,541.35 | WPR.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| JDH3-02-009 | BF962 | Original Baseline Plan % | 59.69% | 60.02% | WPR.xlsx → DB!AD4 (same as BG) |
| JDH3-02-009 | CO962 | Original Physical Plan % | 56.40% | 56.74% | WPR.xlsx → DB!AF4 (same as CP) |
| JDH3-02-009 | AD962 | Total FIR Approved Value | 304,899,123.89 | 289,631,541.35 | WPR.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (304,899,123.89 → 289,631,541.35): not normal, please check |
| JDH3-02-009 | BC962 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| KHJ1-02-007 | BG621 | Revised Plan % | 40.80% | 41.46% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AD4 |
| KHJ1-02-007 | BH621 | Actual % | 40.66% | 41.31% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AE4 |
| KHJ1-02-007 | CP621 | Revised Physical Plan % | 53.75% | 54.36% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AF4 |
| KHJ1-02-007 | CQ621 | Physical Actual % | 54.01% | 54.68% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AG4 |
| KHJ1-02-007 | AY621 | Forecast / IHO Date | 02-Dec-2027 | 30-Nov-2027 | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!T4 |
| KHJ1-02-007 | CG621 | Total Manhours | 1,362,575 | 1,403,015 | KHJ1-02-007_WPR53_2026-12-14.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CH621 | Safe Manhours | 1,362,575 | 1,403,015 | KHJ1-02-007_WPR53_2026-12-14.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CI621 | Safety Score | 92.00% | 90.00% | KHJ1-02-007_WPR53_2026-12-14.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| KHJ1-02-007 | CK621 | Quality Score | 92.90% | 93.05% | KHJ1-02-007_WPR53_2026-12-14.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| KHJ1-02-007 | CD621 | Plan Manpower | 321 | 299 | KHJ1-02-007_WPR53_2026-12-14.xlsx → Weekly Progress Report!T83 (under "Total Plan") |
| KHJ1-02-007 | BF621 | Original Baseline Plan % | 40.80% | 41.46% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AD4 (same as BG) |
| KHJ1-02-007 | CO621 | Original Physical Plan % | 53.75% | 54.36% | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!AF4 (same as CP) |
| KHJ1-02-007 | AD621 | Total FIR Approved Value | 71,968,475.89 | 73,162,981.33 | KHJ1-02-007_WPR53_2026-12-14.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| KHJ1-02-007 | BC621 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DAM3-02-007 | BG835 | Revised Plan % | 99.64% | 99.94% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AD4 |
| DAM3-02-007 | BH835 | Actual % | 78.83% | 79.42% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AE4 |
| DAM3-02-007 | CP835 | Revised Physical Plan % | 91.69% | 92.19% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AF4 |
| DAM3-02-007 | CQ835 | Physical Actual % | 83.36% | 84.17% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AG4 |
| DAM3-02-007 | CG835 | Total Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| DAM3-02-007 | CH835 | Safe Manhours | 472,588 | 323,260 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 38 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (47 → 38): not normal, please check |
| DAM3-02-007 | CF835 | Saudi Manpower | 107 | 118 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!CX4 |
| DAM3-02-007 | AE835 | Count of Invoices Submitted | 21 | 22 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!CD4 |
| DAM3-02-007 | AF835 | Last Invoice Period | 30-Sep-2026 | 15-Oct-2026 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!CN4 |
| DAM3-02-007 | BF835 | Original Baseline Plan % | 99.64% | 99.94% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AD4 (same as BG) |
| DAM3-02-007 | CO835 | Original Physical Plan % | 91.69% | 92.19% | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!AF4 (same as CP) |
| DAM3-02-007 | BC835 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DAM2-02-009 | BG838 | Revised Plan % | 96.85% | 98.38% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AD4 |
| DAM2-02-009 | BH838 | Actual % | 65.89% | 67.07% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AE4 |
| DAM2-02-009 | CP838 | Revised Physical Plan % | 97.90% | 99.68% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AF4 |
| DAM2-02-009 | CQ838 | Physical Actual % | 77.94% | 80.76% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AG4 |
| DAM2-02-009 | AY838 | Forecast / IHO Date | 27-Mar-2027 | 10-Mar-2027 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!T4 |
| DAM2-02-009 | CL838 | Quality NCRs | 53 | 64 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAM2-02-009 | CE838 | Actual Manpower | 631 | 632 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!CS4 + DB!CV4 |
| DAM2-02-009 | CD838 | Plan Manpower | 624 | 626 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → Weekly Progress Report!T84 (under "Total Plan") |
| DAM2-02-009 | AF838 | Last Invoice Period | 31-Oct-2026 | 21-Nov-2026 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!CN4 |
| DAM2-02-009 | BF838 | Original Baseline Plan % | 96.85% | 98.38% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AD4 (same as BG) |
| DAM2-02-009 | CO838 | Original Physical Plan % | 97.90% | 99.68% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → DB!AF4 (same as CP) |
| DAM2-02-009 | AD838 | Total FIR Approved Value | 105,246,990.56 | 108,202,008.51 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| DAM2-02-009 | BC838 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| SUD1-02-011 | BG598 | Revised Plan % | 67.51% | 70.43% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AD4 |
| SUD1-02-011 | BH598 | Actual % | 62.28% | 66.88% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AE4 |
| SUD1-02-011 | CP598 | Revised Physical Plan % | 53.71% | 55.32% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AF4 |
| SUD1-02-011 | CQ598 | Physical Actual % | 58.19% | 61.26% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AG4 |
| SUD1-02-011 | AY598 | Forecast / IHO Date | 14-Dec-2027 | 11-Sep-2027 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!T4 |
| SUD1-02-011 | CG598 | Total Manhours | 1,115,426 | 1,136,906 | SUD1-02-011 WPR 37-14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CH598 | Safe Manhours | 1,115,426 | 1,136,906 | SUD1-02-011 WPR 37-14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CK598 | Quality Score | 91.00% | 97.90% | SUD1-02-011 WPR 37-14-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| SUD1-02-011 | CF598 | Saudi Manpower | 332 | 261 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!CX4 |
| SUD1-02-011 | AL598 | Value of Invoices Submitted | 34,697,865.12 | 41,934,424.62 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| SUD1-02-011 | AE598 | Count of Invoices Submitted | 5 | 6 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!CD4 |
| SUD1-02-011 | AF598 | Last Invoice Period | 28-Oct-2026 | 05-Dec-2026 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!CN4 |
| SUD1-02-011 | BF598 | Original Baseline Plan % | 67.51% | 70.43% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-02-011 | CO598 | Original Physical Plan % | 53.71% | 55.32% | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-02-011 | AD598 | Total FIR Approved Value | 39,264,688.85 | 41,934,424.62 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| SUD1-02-011 | BC598 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| JDH1-02-003 | BG964 | Revised Plan % | 62.88% | 63.87% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!V3 |
| JDH1-02-003 | BH964 | Actual % | 85.11% | 86.00% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!V4 |
| JDH1-02-003 | CP964 | Revised Physical Plan % | 54.76% | 59.24% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!X3 |
| JDH1-02-003 | CQ964 | Physical Actual % | 81.03% | 83.24% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!X4 |
| JDH1-02-003 | AY964 | Forecast / IHO Date | 18-Nov-2027 | 29-Apr-2028 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| JDH1-02-003 | CG964 | Total Manhours | 568,690 | 585,586 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → HSE-Stat !G4 (Total Hours Worked, Cumulative) |
| JDH1-02-003 | CH964 | Safe Manhours | 568,690 | 585,586 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → HSE-Stat !G4 (Total Hours Worked, Cumulative) |
| JDH1-02-003 | BF964 | Original Baseline Plan % | 62.88% | 63.87% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!V3 (same as BG) |
| JDH1-02-003 | CO964 | Original Physical Plan % | 54.76% | 59.24% | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!X3 (same as CP) |
| JDH1-02-003 | AD964 | Total FIR Approved Value | 63,431,784.67 | 64,341,412.09 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| JDH1-02-003 | BC964 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| TAB1-02-003 | BG969 | Revised Plan % | 41.25% | 41.96% | WPR 14-12-2026.xlsx → DB!AD4 |
| TAB1-02-003 | BH969 | Actual % | 54.37% | 55.60% | WPR 14-12-2026.xlsx → DB!AE4 |
| TAB1-02-003 | CP969 | Revised Physical Plan % | 41.74% | 42.86% | WPR 14-12-2026.xlsx → DB!AF4 |
| TAB1-02-003 | CQ969 | Physical Actual % | 60.26% | 61.78% | WPR 14-12-2026.xlsx → DB!AG4 |
| TAB1-02-003 | AY969 | Forecast / IHO Date | 25-Oct-2027 | 16-Oct-2027 | WPR 14-12-2026.xlsx → DB!T4 |
| TAB1-02-003 | CG969 | Total Manhours | 435,854 | 447,434 | WPR 14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CH969 | Safe Manhours | 435,854 | 447,434 | WPR 14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CI969 | Safety Score | 94.57% | 90.22% | WPR 14-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 14-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (13 → 12): not normal, please check |
| TAB1-02-003 | CE969 | Actual Manpower | 451 | 413 | WPR 14-12-2026.xlsx → DB!CS4 + DB!CV4 |
| TAB1-02-003 | CO969 | Original Physical Plan % | 41.74% | 42.86% | WPR 14-12-2026.xlsx → DB!AF4 (same as CP) |
| TAB1-02-003 | AD969 | Total FIR Approved Value | 64,080,626.41 | 65,468,584.28 | WPR 14-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| TAB1-02-003 | BC969 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DAM3-02-008 | BG839 | Revised Plan % | 92.54% | 92.96% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!V3 |
| DAM3-02-008 | BH839 | Actual % | 78.75% | 76.63% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!V4 ⚠ LOWER than last week (78.75% → 76.63%): not normal, please check |
| DAM3-02-008 | CP839 | Revised Physical Plan % | 97.17% | 96.07% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X3 ⚠ LOWER than last week (97.17% → 96.07%): not normal, please check |
| DAM3-02-008 | CQ839 | Physical Actual % | 77.95% | 77.18% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X4 ⚠ LOWER than last week (77.95% → 77.18%): not normal, please check |
| DAM3-02-008 | CG839 | Total Manhours | 1,678,896 | 1,702,776 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | CH839 | Safe Manhours | 1,678,896 | 1,702,776 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | AL839 | Value of Invoices Submitted | 68,456,866.38 | 68,456,866.26 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| DAM3-02-008 | BF839 | Original Baseline Plan % | 92.54% | 92.96% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!V3 (same as BG) |
| DAM3-02-008 | CO839 | Original Physical Plan % | 97.17% | 96.07% | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Weekly Progress Report!X3 (same as CP) ⚠ LOWER than last week (97.17% → 96.07%): not normal, please check |
| DAM3-02-008 | AD839 | Total FIR Approved Value | 68,456,866.38 | 93,352,558.51 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → FIR Summary!H3 (under "Total FIR Amount") |
| DAM3-02-008 | BC839 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DAM3-05-011 | BG870 | Revised Plan % | 86.71% | 88.96% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AD4 |
| DAM3-05-011 | BH870 | Actual % | 91.52% | 92.41% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AE4 |
| DAM3-05-011 | CP870 | Revised Physical Plan % | 90.24% | 92.22% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AF4 |
| DAM3-05-011 | CQ870 | Physical Actual % | 92.26% | 92.79% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AG4 |
| DAM3-05-011 | CG870 | Total Manhours | 383,490 | 397,710 | DAM3-05-11_WPR43_2026-12-15.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-05-011 | CH870 | Safe Manhours | 383,490 | 397,710 | DAM3-05-11_WPR43_2026-12-15.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-05-011 | CK870 | Quality Score | 93.20% | 93.22% | DAM3-05-11_WPR43_2026-12-15.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| DAM3-05-011 | AL870 | Value of Invoices Submitted | 64,384,708.65 | 64,384,708.54 | DAM3-05-11_WPR43_2026-12-15.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| DAM3-05-011 | AF870 | Last Invoice Period | 15-Nov-2026 | 30-Nov-2026 | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!CN4 |
| DAM3-05-011 | BF870 | Original Baseline Plan % | 86.71% | 88.96% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AD4 (same as BG) |
| DAM3-05-011 | CO870 | Original Physical Plan % | 90.24% | 92.22% | DAM3-05-11_WPR43_2026-12-15.xlsx → DB!AF4 (same as CP) |
| DAM3-05-011 | BC870 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DHRT-02-001 | BG871 | Revised Plan % | 55.29% | 60.47% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AD4 |
| DHRT-02-001 | BH871 | Actual % | 30.69% | 31.92% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AE4 |
| DHRT-02-001 | CP871 | Revised Physical Plan % | 60.12% | 63.24% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AF4 |
| DHRT-02-001 | CQ871 | Physical Actual % | 28.09% | 28.84% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AG4 |
| DHRT-02-001 | AY871 | Forecast / IHO Date | 13-Jun-2027 | 06-Jun-2027 | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!T4 |
| DHRT-02-001 | CG871 | Total Manhours | 157,530 | 160,530 | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DHRT-02-001 | CH871 | Safe Manhours | 157,530 | 160,530 | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DHRT-02-001 | CD871 | Plan Manpower | 128 | 151 | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| DHRT-02-001 | BF871 | Original Baseline Plan % | 55.29% | 60.47% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AD4 (same as BG) |
| DHRT-02-001 | CO871 | Original Physical Plan % | 60.12% | 63.24% | DHRT-01-001_WPR_-43- 14-12Rev.2026.1_.xlsx → DB!AF4 (same as CP) |
| DHRT-02-001 | BC871 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| DAMT-02-001 | BG869 | Revised Plan % | 61.60% | 66.66% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AD4 |
| DAMT-02-001 | BH869 | Actual % | 43.74% | 44.31% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AE4 |
| DAMT-02-001 | CP869 | Revised Physical Plan % | 70.54% | 73.38% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AF4 |
| DAMT-02-001 | CQ869 | Physical Actual % | 43.40% | 43.72% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AG4 |
| DAMT-02-001 | AY869 | Forecast / IHO Date | 15-Jul-2027 | 22-Jul-2027 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!T4 |
| DAMT-02-001 | CG869 | Total Manhours | 299,204 | 318,884 | DAMT-01-002_WPR44_15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAMT-02-001 | CH869 | Safe Manhours | 299,204 | 318,884 | DAMT-01-002_WPR44_15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAMT-02-001 | CL869 | Quality NCRs | 45 | 28 | DAMT-01-002_WPR44_15-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (45 → 28): not normal, please check |
| DAMT-02-001 | CE869 | Actual Manpower | 132 | 121 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!CS4 + DB!CV4 |
| DAMT-02-001 | CF869 | Saudi Manpower | 27 | 25 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!CX4 |
| DAMT-02-001 | AE869 | Count of Invoices Submitted | 4 | 14 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!CD4 |
| DAMT-02-001 | BF869 | Original Baseline Plan % | 61.60% | 66.66% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AD4 (same as BG) |
| DAMT-02-001 | CO869 | Original Physical Plan % | 70.54% | 73.38% | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!AF4 (same as CP) |
| DAMT-02-001 | BC869 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MKH2-02-003 | BG1102 | Revised Plan % | 65.56% | 67.17% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AD4 |
| MKH2-02-003 | BH1102 | Actual % | 91.47% | 93.85% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AE4 |
| MKH2-02-003 | CP1102 | Revised Physical Plan % | 61.58% | 63.41% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AF4 |
| MKH2-02-003 | CQ1102 | Physical Actual % | 92.73% | 94.31% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AG4 |
| MKH2-02-003 | AY1102 | Forecast / IHO Date | 16-Jun-2027 | 03-May-2027 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!T4 |
| MKH2-02-003 | CG1102 | Total Manhours | 228,580 | 233,140 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CH1102 | Safe Manhours | 228,580 | 233,140 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CL1102 | Quality NCRs | 2 | 3 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!BD4 |
| MKH2-02-003 | CE1102 | Actual Manpower | 144 | 152 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MKH2-02-003 | CF1102 | Saudi Manpower | 57 | 65 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!CX4 |
| MKH2-02-003 | AL1102 | Value of Invoices Submitted | 38,305,734.47 | 41,808,665.00 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Weekly Progress Report!R4 (next to "Submitted Invoices (Gross Value)") |
| MKH2-02-003 | BF1102 | Original Baseline Plan % | 65.56% | 67.17% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-003 | CO1102 | Original Physical Plan % | 61.58% | 63.41% | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-003 | AD1102 | Total FIR Approved Value | 45,450,081.27 | 46,210,366.35 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Weekly Progress Report!R6 (FIR Value (Todate)) |
| MKH2-02-003 | BC1102 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MKH2-02-004 | BG1105 | Revised Plan % | 47.84% | 51.92% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AD4 |
| MKH2-02-004 | BH1105 | Actual % | 57.86% | 61.46% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AE4 |
| MKH2-02-004 | CP1105 | Revised Physical Plan % | 61.41% | 65.81% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AF4 |
| MKH2-02-004 | CQ1105 | Physical Actual % | 69.36% | 72.60% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AG4 |
| MKH2-02-004 | AY1105 | Forecast / IHO Date | 26-Oct-2027 | 02-Nov-2027 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!T4 |
| MKH2-02-004 | CG1105 | Total Manhours | 57,821 | 60,797 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | CH1105 | Safe Manhours | 57,821 | 60,797 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | CL1105 | Quality NCRs | 1 | 4 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!BD4 |
| MKH2-02-004 | AL1105 | Value of Invoices Submitted | 8,268,182.58 | 10,330,796.93 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → Weekly Progress Report!R4 (next to "Submitted Invoices (Gross Value)") |
| MKH2-02-004 | BF1105 | Original Baseline Plan % | 47.84% | 51.92% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-004 | CO1105 | Original Physical Plan % | 61.41% | 65.81% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-004 | AD1105 | Total FIR Approved Value | 13,106,028.14 | 13,261,763.05 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → Weekly Progress Report!R6 (FIR Value (Todate)) |
| MKH2-02-004 | BC1105 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| SUD1-05-018 | BG625 | Revised Plan % | 50.81% | 55.28% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AD4 |
| SUD1-05-018 | BH625 | Actual % | 28.20% | 29.04% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AE4 |
| SUD1-05-018 | CP625 | Revised Physical Plan % | 49.81% | 51.99% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AF4 |
| SUD1-05-018 | CQ625 | Physical Actual % | 35.53% | 37.52% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AG4 |
| SUD1-05-018 | AY625 | Forecast / IHO Date | 12-Jan-2028 | 06-Jan-2028 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!T4 |
| SUD1-05-018 | CG625 | Total Manhours | 111,830 | 115,850 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | CH625 | Safe Manhours | 111,830 | 115,850 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | CE625 | Actual Manpower | 67 | 86 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!CS4 + DB!CV4 |
| SUD1-05-018 | CD625 | Plan Manpower | 263 | 295 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| SUD1-05-018 | AL625 | Value of Invoices Submitted | 4,289,045.57 | 5,476,443.04 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| SUD1-05-018 | AE625 | Count of Invoices Submitted | 3 | 4 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!CD4 |
| SUD1-05-018 | AF625 | Last Invoice Period | 28-Oct-2026 | 05-Dec-2026 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!CN4 |
| SUD1-05-018 | BF625 | Original Baseline Plan % | 50.81% | 55.28% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-05-018 | CO625 | Original Physical Plan % | 49.81% | 51.99% | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-05-018 | AD625 | Total FIR Approved Value | 4,849,700.63 | 5,476,443.04 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| SUD1-05-018 | BC625 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MLTX-02-003 | BG616 | Revised Plan % | 95.80% | 98.30% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!V3 |
| MLTX-02-003 | BH616 | Actual % | 74.38% | 74.76% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!V4 |
| MLTX-02-003 | CP616 | Revised Physical Plan % | 97.17% | 99.68% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!X3 |
| MLTX-02-003 | CQ616 | Physical Actual % | 88.16% | 89.17% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!X4 |
| MLTX-02-003 | AY616 | Forecast / IHO Date | 29-Mar-2027 | 07-Apr-2027 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| MLTX-02-003 | CG616 | Total Manhours | 175,190 | 185,630 | MLTX-02-003-WPR 2026-Dec-13.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CH616 | Safe Manhours | 175,190 | 185,630 | MLTX-02-003-WPR 2026-Dec-13.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CI616 | Safety Score | 94.80% | 90.60% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-003 | CL616 | Quality NCRs | 32 | 35 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Quality-Stat!C5 (NCR issued) |
| MLTX-02-003 | BF616 | Original Baseline Plan % | 95.80% | 98.30% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!V3 (same as BG) |
| MLTX-02-003 | CO616 | Original Physical Plan % | 97.17% | 99.68% | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!X3 (same as CP) |
| MLTX-02-003 | AD616 | Total FIR Approved Value | 7,170,261.68 | 8,478,419.83 | MLTX-02-003-WPR 2026-Dec-13.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-003 | BC616 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MLTX-02-004 | BG1103 | Revised Plan % | 75.26% | 82.57% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AD4 |
| MLTX-02-004 | BH1103 | Actual % | 49.29% | 53.35% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AE4 |
| MLTX-02-004 | CP1103 | Revised Physical Plan % | 77.19% | 82.45% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AF4 |
| MLTX-02-004 | CQ1103 | Physical Actual % | 59.60% | 64.91% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AG4 |
| MLTX-02-004 | AY1103 | Forecast / IHO Date | 30-May-2027 | 29-May-2027 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!T4 |
| MLTX-02-004 | CI1103 | Safety Score | 77.63% | 83.75% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-004 | CE1103 | Actual Manpower | 35 | 50 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-004 | CF1103 | Saudi Manpower | 4 | 8 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!CX4 |
| MLTX-02-004 | BF1103 | Original Baseline Plan % | 75.26% | 82.57% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AD4 (same as BG) |
| MLTX-02-004 | CO1103 | Original Physical Plan % | 77.19% | 82.45% | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!AF4 (same as CP) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 8,931,779.01 | 6,741,120.00 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (8,931,779.01 → 6,741,120.00): not normal, please check |
| MLTX-02-004 | BC1103 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MLTX-02-005 | BG872 | Revised Plan % | 71.53% | 84.98% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AD4 |
| MLTX-02-005 | BH872 | Actual % | 49.41% | 50.43% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AE4 |
| MLTX-02-005 | CP872 | Revised Physical Plan % | 78.07% | 86.06% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AF4 |
| MLTX-02-005 | CQ872 | Physical Actual % | 68.53% | 69.76% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AG4 |
| MLTX-02-005 | AY872 | Forecast / IHO Date | 12-Apr-2027 | 19-Apr-2027 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!T4 |
| MLTX-02-005 | CG872 | Total Manhours | 55,661 | 56,620 | MLTX-02-005_WPR33-15-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CH872 | Safe Manhours | 55,661 | 56,620 | MLTX-02-005_WPR33-15-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CI872 | Safety Score | 87.54% | 88.04% | MLTX-02-005_WPR33-15-12-26.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-005 | CE872 | Actual Manpower | 89 | 62 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-005 | CF872 | Saudi Manpower | 14 | 10 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!CX4 |
| MLTX-02-005 | AL872 | Value of Invoices Submitted | 5,374,031.41 | 6,850,270.05 | MLTX-02-005_WPR33-15-12-26.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| MLTX-02-005 | AE872 | Count of Invoices Submitted | 7 | 8 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!CD4 |
| MLTX-02-005 | AF872 | Last Invoice Period | 04-Nov-2026 | 23-Nov-2026 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!CN4 |
| MLTX-02-005 | BF872 | Original Baseline Plan % | 71.53% | 84.98% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AD4 (same as BG) |
| MLTX-02-005 | CO872 | Original Physical Plan % | 78.07% | 86.06% | MLTX-02-005_WPR33-15-12-26.xlsx → DB!AF4 (same as CP) |
| MLTX-02-005 | AD872 | Total FIR Approved Value | 8,276,456.35 | 8,475,541.67 | MLTX-02-005_WPR33-15-12-26.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-005 | BC872 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid ⚠ LOWER than last week (268,959,842.42 → 268,959,840.19): not normal, please check |
| SUD1-02-011 | AM598 | Value of Invoices Approved | 34,697,865.12 | 41,934,424.68 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-02-011, column Executed_Work_Value |
| SUD1-02-011 | AN598 | Value of Invoices Paid | 24,575,402.47 | 34,697,865.08 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-02-011, column Value_of_Invoice_Paid |
| SUD1-02-011 | AJ598 | Date Last Invoice Paid | 26-Oct-2026 | 08-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-02-011, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| JDH1-02-003 | AM964 | Value of Invoices Approved | 49,767,172.94 | 52,538,810.92 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH1-02-003, column Executed_Work_Value |
| JDH1-02-003 | AN964 | Value of Invoices Paid | 44,851,849.33 | 49,767,172.91 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH1-02-003, column Value_of_Invoice_Paid |
| JDH1-02-003 | AJ964 | Date Last Invoice Paid | 22-Oct-2026 | 08-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH1-02-003, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| TAB1-02-003 | AM969 | Value of Invoices Approved | 55,125,862.43 | 55,125,871.64 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = TAB1-02-003, column Executed_Work_Value |
| DAM3-02-008 | AM839 | Value of Invoices Approved | 65,141,130.55 | 68,456,866.38 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = DAM3-02-008, column Executed_Work_Value |
| MKH2-02-003 | AM1102 | Value of Invoices Approved | 29,797,667.10 | 38,305,734.47 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-003, column Executed_Work_Value |
| MKH2-02-003 | AN1102 | Value of Invoices Paid | 27,354,535.05 | 29,797,667.10 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-003, column Value_of_Invoice_Paid |
| MKH2-02-003 | AJ1102 | Date Last Invoice Paid | 46,299 | 25-Oct-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-003, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| MKH2-02-004 | AM1105 | Value of Invoices Approved | 6,754,935.10 | 10,330,796.93 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-004, column Executed_Work_Value |
| MKH2-02-004 | AN1105 | Value of Invoices Paid | 3,284,160.76 | 6,754,935.10 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-004, column Value_of_Invoice_Paid |
| MKH2-02-004 | AJ1105 | Date Last Invoice Paid | 46,289 | 22-Oct-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MKH2-02-004, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| SUD1-05-018 | AM625 | Value of Invoices Approved | 4,289,045.57 | 5,476,443.04 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-05-018, column Executed_Work_Value |
| SUD1-05-018 | AN625 | Value of Invoices Paid | 3,048,399.33 | 4,289,045.57 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-05-018, column Value_of_Invoice_Paid |
| SUD1-05-018 | AJ625 | Date Last Invoice Paid | 04-Oct-2026 | 14-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = SUD1-05-018, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| MLTX-02-003 | AM616 | Value of Invoices Approved | 5,680,164.15 | 8,478,857.97 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-003, column Executed_Work_Value |
| MLTX-02-003 | AN616 | Value of Invoices Paid | 3,357,105.30 | 4,244,770.74 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-003, column Value_of_Invoice_Paid |
| MLTX-02-003 | AJ616 | Date Last Invoice Paid | 04-Nov-2026 | 08-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-003, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| MLTX-02-004 | AM1103 | Value of Invoices Approved | 5,722,493.62 | 6,741,120.81 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-02-004, column Executed_Work_Value |
| MLTX-01-100 | AD274 | Total FIR Approved Value | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AL274 | Value of Invoices Submitted | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AM274 | Value of Invoices Approved | 24,618,882.51 | 27,302,483.16 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| MLTX-01-100 | AN274 | Value of Invoices Paid | 23,500,017.79 | 26,506,223.99 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| MLTX-01-100 | AK274 | Value of Last Invoice Paid | 1,118,864.69 | 796,259.17 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| MLTX-01-100 | AE274 | Count of Invoices Submitted | 23 | 26 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| MLTX-01-100 | AG274 | Count of Invoices Approved | 23 | 26 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| MLTX-01-100 | AH274 | Count of Invoices Paid | 22 | 25 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| MLTX-01-100 | BF274 | Original Baseline Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | BG274 | Revised Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | BH274 | Actual % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CO274 | Original Physical Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CP274 | Revised Physical Plan % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | CQ274 | Physical Actual % | 39.17% | 45.50% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| MLTX-01-100 | AJ274 | Date Last Invoice Paid | 24-Aug-2026 | 08-Dec-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| MLTX-01-100 | BC274 | Data Date | 10-Dec-2026 | 15-Dec-2026 | CWAR report date |
| ORG1-06-006 | AK632 | Value of Last Invoice Paid | 1,126,420.00 | 1,083,603.33 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| ORG1-06-006 | BC632 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| WAS1-02-002S | AE864 | Count of Invoices Submitted | 29 | 30 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| WAS1-02-002S | AG864 | Count of Invoices Approved | 29 | 30 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| WAS1-02-002S | AH864 | Count of Invoices Paid | 28 | 29 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice − 1 |
| WAS1-02-002S | BF864 | Original Baseline Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BG864 | Revised Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BH864 | Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CO864 | Original Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CP864 | Revised Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CQ864 | Physical Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BC864 | Data Date | 01-Dec-2026 | 15-Dec-2026 | CWAR report date |
| MLTX-07-006 | AK963 | Value of Last Invoice Paid | 6,379,716.68 | 6,074,716.67 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| MLTX-07-006 | BC963 | Data Date | 08-Dec-2026 | 15-Dec-2026 | CWAR report date |
| JDH3-02-009 | AK962 | Value of Last Invoice Paid | 5,033,041.45 | 5,033,039.24 | WPR.xlsx → Invoice Log!F26: Gross Value of invoice #18 (invoice number = AH 18) |
| DAM2-02-009 | AK838 | Value of Last Invoice Paid | 12,998,014.00 | 12,727,534.48 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 15, 2026.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| SUD1-02-011 | AG598 | Count of Invoices Approved | 5 | 6 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 41,934,424.68 |
| SUD1-02-011 | AH598 | Count of Invoices Paid | 4 | 5 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AN = 34,697,865.08 |
| SUD1-02-011 | AK598 | Value of Last Invoice Paid | 7,801,589.09 | 10,122,462.60 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Invoice Log!F13: Gross Value of invoice #5 (invoice number = AH 5) |
| JDH1-02-003 | AG964 | Count of Invoices Approved | 8 | 9 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AM = 52,538,810.92 |
| JDH1-02-003 | AH964 | Count of Invoices Paid | 7 | 8 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AN = 49,767,172.91 |
| JDH1-02-003 | AK964 | Value of Last Invoice Paid | 3,058,957.73 | 4,915,323.57 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → Invoice Log!F16: Gross Value of invoice #8 (invoice number = AH 8) |
| TAB1-02-003 | AG969 | Count of Invoices Approved | 16 | 17 | WPR 14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| TAB1-02-003 | AH969 | Count of Invoices Paid | 14 | 15 | WPR 14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| TAB1-02-003 | AK969 | Value of Last Invoice Paid | 4,647,436.40 | 4,647,428.00 | WPR 14-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| DAM3-02-008 | AK839 | Value of Last Invoice Paid | 2,969,162.27 | 2,617,105.42 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| MKH2-02-003 | AG1102 | Count of Invoices Approved | 7 | 8 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AM = 38,305,734.47 |
| MKH2-02-003 | AH1102 | Count of Invoices Paid | 5 | 7 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| MKH2-02-003 | AK1102 | Value of Last Invoice Paid | 4,265,230.58 | 2,443,132.05 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| MKH2-02-004 | AG1105 | Count of Invoices Approved | 3 | 5 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AM = 10,330,796.93 |
| MKH2-02-004 | AH1105 | Count of Invoices Paid | 2 | 3 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..3 add up to AN = 6,754,935.10 |
| MKH2-02-004 | AK1105 | Value of Last Invoice Paid | 2,131,734.16 | 3,470,774.34 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| SUD1-05-018 | AG625 | Count of Invoices Approved | 3 | 4 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..4 add up to AM = 5,476,443.04 |
| SUD1-05-018 | AH625 | Count of Invoices Paid | 2 | 3 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..3 add up to AN = 4,289,045.57 |
| SUD1-05-018 | AK625 | Value of Last Invoice Paid | 474,473.73 | 1,240,646.24 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| MLTX-02-003 | AH616 | Count of Invoices Paid | 2 | 3 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Invoice Log (Gross Value, column F): invoices 1..3 add up to AN = 4,244,770.74 |
| MLTX-02-003 | AK616 | Value of Last Invoice Paid | 1,039,611.99 | 887,665.44 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| MLTX-02-004 | AG1103 | Count of Invoices Approved | 6 | 7 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AM = 6,741,120.81 |
