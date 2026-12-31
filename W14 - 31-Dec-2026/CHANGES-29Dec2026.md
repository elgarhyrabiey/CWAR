# CWAR update — 29-Dec-2026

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

## All cell changes (CWAR sheet)

| ID | Cell | Field | Before | After | Source |
|---|---|---|---|---|---|
| RDH4-02-002 | BG547 | Revised Plan % | 29.13% | 29.69% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AD4 |
| RDH4-02-002 | BH547 | Actual % | 29.54% | 30.18% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AE4 |
| RDH4-02-002 | CP547 | Revised Physical Plan % | 36.56% | 37.57% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AF4 |
| RDH4-02-002 | CQ547 | Physical Actual % | 37.00% | 38.10% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AG4 |
| RDH4-02-002 | CG547 | Total Manhours | 656,020 | 671,900 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CH547 | Safe Manhours | 656,020 | 671,900 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| RDH4-02-002 | CE547 | Actual Manpower | 298 | 265 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!CS4 + DB!CV4 |
| RDH4-02-002 | CF547 | Saudi Manpower | 153 | 150 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!CX4 |
| RDH4-02-002 | CD547 | Plan Manpower | 157 | 159 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| RDH4-02-002 | AL547 | Value of Invoices Submitted | 101,842,741.92 | 101,842,740.67 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") ⚠ LOWER than last week (101,842,741.92 → 101,842,740.67): not normal, please check |
| RDH4-02-002 | BF547 | Original Baseline Plan % | 29.13% | 29.69% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AD4 (same as BG) |
| RDH4-02-002 | CO547 | Original Physical Plan % | 36.56% | 37.57% | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → DB!AF4 (same as CP) |
| RDH4-02-002 | AD547 | Total FIR Approved Value | 107,559,896.89 | 116,137,148.93 | RDH4-02-002-WPR #57 - 28-12-2026.xlsx → FIR Summary Block!I3 (under "Total FIR Amount") |
| RDH4-02-002 | BC547 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| JDH3-02-009 | BG962 | Revised Plan % | 60.61% | 61.17% | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AD4 |
| JDH3-02-009 | BH962 | Actual % | 63.64% | 64.70% | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AE4 |
| JDH3-02-009 | CP962 | Revised Physical Plan % | 57.18% | 57.52% | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AF4 |
| JDH3-02-009 | CQ962 | Physical Actual % | 60.83% | 62.10% | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AG4 |
| JDH3-02-009 | CG962 | Total Manhours | 2,208,856 | 2,214,076 | JDH3-02-009-WPR.87 28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| JDH3-02-009 | CH962 | Safe Manhours | 147,980 | 153,200 | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!EV4 (safe manhours since the last accident; DB!EU4 total = 2,214,076) |
| JDH3-02-009 | CI962 | Safety Score | 81.00% | 78.00% | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| JDH3-02-009 | CK962 | Quality Score | 88.81% | 88.86% | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| JDH3-02-009 | CL962 | Quality NCRs | 124 | 125 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| JDH3-02-009 | AL962 | Value of Invoices Submitted | 280,450,762.43 | 289,631,541.35 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| JDH3-02-009 | CO962 | Original Physical Plan % | 57.18% | 57.52% | JDH3-02-009-WPR.87 28-12-2026.xlsx → DB!AF4 (same as CP) |
| JDH3-02-009 | AD962 | Total FIR Approved Value | 320,524,046.19 | 289,631,541.35 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (320,524,046.19 → 289,631,541.35): not normal, please check |
| JDH3-02-009 | BC962 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| KHJ1-02-007 | BG621 | Revised Plan % | 41.95% | 42.28% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AD4 |
| KHJ1-02-007 | BH621 | Actual % | 41.93% | 42.42% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AE4 |
| KHJ1-02-007 | CP621 | Revised Physical Plan % | 54.81% | 55.14% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AF4 |
| KHJ1-02-007 | CQ621 | Physical Actual % | 55.29% | 56.00% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AG4 |
| KHJ1-02-007 | AY621 | Forecast / IHO Date | 29-Nov-2027 | 02-Dec-2027 | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!T4 |
| KHJ1-02-007 | CG621 | Total Manhours | 1,443,415 | 1,483,955 | KHJ1-02-007_WPR55_2026-12-28.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CH621 | Safe Manhours | 1,443,415 | 1,483,955 | KHJ1-02-007_WPR55_2026-12-28.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| KHJ1-02-007 | CI621 | Safety Score | 91.00% | 89.00% | KHJ1-02-007_WPR55_2026-12-28.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| KHJ1-02-007 | CK621 | Quality Score | 93.43% | 93.07% | KHJ1-02-007_WPR55_2026-12-28.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| KHJ1-02-007 | CD621 | Plan Manpower | 196 | 131 | KHJ1-02-007_WPR55_2026-12-28.xlsx → Weekly Progress Report!T83 (under "Total Plan") |
| KHJ1-02-007 | BF621 | Original Baseline Plan % | 41.95% | 42.28% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AD4 (same as BG) |
| KHJ1-02-007 | CO621 | Original Physical Plan % | 54.81% | 55.14% | KHJ1-02-007_WPR55_2026-12-28.xlsx → DB!AF4 (same as CP) |
| KHJ1-02-007 | AD621 | Total FIR Approved Value | 75,118,574.03 | 78,149,078.10 | KHJ1-02-007_WPR55_2026-12-28.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| KHJ1-02-007 | BC621 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| DAM3-02-007 | BG835 | Revised Plan % | 99.99% | 100.00% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AD4 |
| DAM3-02-007 | BH835 | Actual % | 79.91% | 81.30% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AE4 |
| DAM3-02-007 | CP835 | Revised Physical Plan % | 93.54% | 96.88% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AF4 |
| DAM3-02-007 | CQ835 | Physical Actual % | 85.29% | 86.56% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AG4 |
| DAM3-02-007 | AY835 | Forecast / IHO Date | 28-Sep-2027 | 05-Oct-2027 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!T4 |
| DAM3-02-007 | CG835 | Total Manhours | 472,588 | 510,178 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CH835 | Safe Manhours | 472,588 | 510,178 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-007 | CL835 | Quality NCRs | 47 | 39 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (47 → 39): not normal, please check |
| DAM3-02-007 | CE835 | Actual Manpower | 226 | 308 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!CS4 + DB!CV4 |
| DAM3-02-007 | CF835 | Saudi Manpower | 118 | 163 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!CX4 |
| DAM3-02-007 | BF835 | Original Baseline Plan % | 99.99% | 100.00% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AD4 (same as BG) |
| DAM3-02-007 | CO835 | Original Physical Plan % | 93.54% | 96.88% | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → DB!AF4 (same as CP) |
| DAM3-02-007 | BC835 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| DAM2-02-009 | BH838 | Actual % | 68.33% | 71.02% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!AE4 |
| DAM2-02-009 | CQ838 | Physical Actual % | 82.35% | 83.95% | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!AG4 |
| DAM2-02-009 | AY838 | Forecast / IHO Date | 17-Mar-2027 | 23-Mar-2027 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!T4 |
| DAM2-02-009 | CG838 | Total Manhours | 1,172,845 | 1,212,085 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM2-02-009 | CH838 | Safe Manhours | 1,172,845 | 1,212,085 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM2-02-009 | CL838 | Quality NCRs | 64 | 67 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAM2-02-009 | CE838 | Actual Manpower | 632 | 602 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!CS4 + DB!CV4 |
| DAM2-02-009 | CF838 | Saudi Manpower | 337 | 326 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → DB!CX4 |
| DAM2-02-009 | CD838 | Plan Manpower | 626 | 649 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Weekly Progress Report!T84 (under "Total Plan") |
| DAM2-02-009 | AL838 | Value of Invoices Submitted | 84,733,168.97 | 84,733,168.99 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Weekly Progress Report!S4 (next to "Submitted Invoices (Gross Value)") |
| DAM2-02-009 | AD838 | Total FIR Approved Value | 110,875,619.73 | 114,618,660.82 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| DAM2-02-009 | BC838 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| SUD1-02-011 | BG598 | Revised Plan % | 73.71% | 76.26% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AD4 |
| SUD1-02-011 | BH598 | Actual % | 67.79% | 68.80% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AE4 |
| SUD1-02-011 | CP598 | Revised Physical Plan % | 57.16% | 59.10% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AF4 |
| SUD1-02-011 | CQ598 | Physical Actual % | 62.03% | 62.89% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AG4 |
| SUD1-02-011 | AY598 | Forecast / IHO Date | 18-Sep-2027 | 25-Aug-2027 | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!T4 |
| SUD1-02-011 | CG598 | Total Manhours | 1,158,386 | 1,179,866 | SUD1-02-011 WPR 39-28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CH598 | Safe Manhours | 1,158,386 | 1,179,866 | SUD1-02-011 WPR 39-28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-02-011 | CK598 | Quality Score | 97.90% | 91.47% | SUD1-02-011 WPR 39-28-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| SUD1-02-011 | BF598 | Original Baseline Plan % | 73.71% | 76.26% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-02-011 | CO598 | Original Physical Plan % | 57.16% | 59.10% | SUD1-02-011 WPR 39-28-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-02-011 | AD598 | Total FIR Approved Value | 43,220,450.18 | 41,934,424.62 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (43,220,450.18 → 41,934,424.62): not normal, please check |
| SUD1-02-011 | BC598 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| JDH1-02-003 | BG964 | Revised Plan % | 64.85% | 65.58% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AD4 |
| JDH1-02-003 | BH964 | Actual % | 86.71% | 87.01% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AE4 |
| JDH1-02-003 | CP964 | Revised Physical Plan % | 60.70% | 62.28% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AF4 |
| JDH1-02-003 | CQ964 | Physical Actual % | 83.94% | 84.17% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AG4 |
| JDH1-02-003 | AY964 | Forecast / IHO Date | 06-May-2028 | 13-May-2028 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!T4 |
| JDH1-02-003 | CG964 | Total Manhours | 602,482 | 594,034 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (602,482 → 594,034): not normal, please check |
| JDH1-02-003 | CH964 | Safe Manhours | 602,482 | 594,034 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (602,482 → 594,034): not normal, please check |
| JDH1-02-003 | CI964 | Safety Score | 77.00% | 89.00% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| JDH1-02-003 | CF964 | Saudi Manpower | 24 | 47 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!CX4 |
| JDH1-02-003 | BF964 | Original Baseline Plan % | 64.85% | 65.58% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AD4 (same as BG) |
| JDH1-02-003 | CO964 | Original Physical Plan % | 60.70% | 62.28% | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → DB!AF4 (same as CP) |
| JDH1-02-003 | AD964 | Total FIR Approved Value | 65,473,270.33 | 66,616,957.72 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| JDH1-02-003 | BC964 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| TAB1-02-003 | BG969 | Revised Plan % | 42.40% | 42.89% | WPR 28-12-2026.xlsx → DB!AD4 |
| TAB1-02-003 | BH969 | Actual % | 56.76% | 57.12% | WPR 28-12-2026.xlsx → DB!AE4 |
| TAB1-02-003 | CP969 | Revised Physical Plan % | 43.79% | 44.79% | WPR 28-12-2026.xlsx → DB!AF4 |
| TAB1-02-003 | CQ969 | Physical Actual % | 63.92% | 64.73% | WPR 28-12-2026.xlsx → DB!AG4 |
| TAB1-02-003 | AY969 | Forecast / IHO Date | 03-Sep-2026 | 03-Sep-2027 | WPR 28-12-2026.xlsx → DB!T4 |
| TAB1-02-003 | CG969 | Total Manhours | 458,354 | 469,274 | WPR 28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CH969 | Safe Manhours | 458,354 | 469,274 | WPR 28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| TAB1-02-003 | CI969 | Safety Score | 91.30% | 94.57% | WPR 28-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| TAB1-02-003 | CL969 | Quality NCRs | 13 | 12 | WPR 28-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (13 → 12): not normal, please check |
| TAB1-02-003 | CE969 | Actual Manpower | 426 | 424 | WPR 28-12-2026.xlsx → DB!CS4 + DB!CV4 |
| TAB1-02-003 | CO969 | Original Physical Plan % | 43.79% | 44.79% | WPR 28-12-2026.xlsx → DB!AF4 (same as CP) |
| TAB1-02-003 | AD969 | Total FIR Approved Value | 67,040,962.60 | 68,846,440.45 | WPR 28-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| TAB1-02-003 | BC969 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| DAM3-02-008 | BG839 | Revised Plan % | 93.17% | 93.36% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!V3 |
| DAM3-02-008 | BH839 | Actual % | 78.94% | 79.06% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!V4 |
| DAM3-02-008 | CP839 | Revised Physical Plan % | 96.39% | 96.54% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!X3 |
| DAM3-02-008 | CQ839 | Physical Actual % | 79.15% | 79.20% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!X4 |
| DAM3-02-008 | CG839 | Total Manhours | 1,726,716 | 1,750,776 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | CH839 | Safe Manhours | 1,726,716 | 1,750,776 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DAM3-02-008 | CL839 | Quality NCRs | 63 | 64 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| DAM3-02-008 | AL839 | Value of Invoices Submitted | 68,456,866.38 | 76,400,966.21 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| DAM3-02-008 | BF839 | Original Baseline Plan % | 93.17% | 93.36% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!V3 (same as BG) |
| DAM3-02-008 | CO839 | Original Physical Plan % | 96.39% | 96.54% | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Weekly Progress Report!X3 (same as CP) |
| DAM3-02-008 | AD839 | Total FIR Approved Value | 95,532,667.49 | 97,955,762.63 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → FIR Summary!H3 (under "Total FIR Amount") |
| DAM3-02-008 | BC839 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| DAM3-05-011 | CP870 | Revised Physical Plan % | 93.87% | 95.46% | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint: نسبة الإنجاز المخطط له |
| DAM3-05-011 | CQ870 | Physical Actual % | 94.31% | 95.88% | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint: نسبة الإنجاز الفعلي |
| DAM3-05-011 | CG870 | Total Manhours | 414,570 | 431,430 | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint safety slide: عدد ساعات العمل بدون إصابة |
| DAM3-05-011 | CH870 | Safe Manhours | 414,570 | 431,430 | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint safety slide: عدد ساعات العمل بدون إصابة |
| DAM3-05-011 | CO870 | Original Physical Plan % | 93.87% | 95.46% | DAM3-05-11_WPR45_2026-12-29.pptx.md → PowerPoint: نسبة الإنجاز المخطط له (same as CP) |
| DAM3-05-011 | BC870 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| DHRT-02-001 | BG871 | Revised Plan % | 65.51% | 70.52% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AD4 |
| DHRT-02-001 | BH871 | Actual % | 31.92% | 32.94% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AE4 |
| DHRT-02-001 | CP871 | Revised Physical Plan % | 66.88% | 72.27% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AF4 |
| DHRT-02-001 | CQ871 | Physical Actual % | 28.84% | 29.72% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AG4 |
| DHRT-02-001 | AY871 | Forecast / IHO Date | 13-Jun-2027 | 16-Jun-2027 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!T4 |
| DHRT-02-001 | CG871 | Total Manhours | 160,530 | 170,330 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DHRT-02-001 | CH871 | Safe Manhours | 160,530 | 170,330 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| DHRT-02-001 | CE871 | Actual Manpower | 224 | 158 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!CS4 + DB!CV4 |
| DHRT-02-001 | CF871 | Saudi Manpower | 142 | 124 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!CX4 |
| DHRT-02-001 | CD871 | Plan Manpower | 204 | 294 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| DHRT-02-001 | BF871 | Original Baseline Plan % | 65.51% | 70.52% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AD4 (same as BG) |
| DHRT-02-001 | CO871 | Original Physical Plan % | 66.88% | 72.27% | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → DB!AF4 (same as CP) |
| DHRT-02-001 | AD871 | Total FIR Approved Value | 22,003,949.82 | 25,326,840.20 | DHRT-01-001_WPR_-45- 28-12Rev.2026 (version 1).xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| DHRT-02-001 | BC871 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MKH2-02-003 | BG1102 | Revised Plan % | 67.97% | 68.80% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AD4 |
| MKH2-02-003 | BH1102 | Actual % | 95.16% | 96.27% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AE4 |
| MKH2-02-003 | CP1102 | Revised Physical Plan % | 64.85% | 66.12% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AF4 |
| MKH2-02-003 | CQ1102 | Physical Actual % | 95.52% | 96.12% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AG4 |
| MKH2-02-003 | AY1102 | Forecast / IHO Date | 10-May-2027 | 28-Apr-2027 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!T4 |
| MKH2-02-003 | CG1102 | Total Manhours | 237,700 | 242,260 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CH1102 | Safe Manhours | 237,700 | 242,260 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-003 | CE1102 | Actual Manpower | 124 | 131 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MKH2-02-003 | CD1102 | Plan Manpower | 100 | 115 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| MKH2-02-003 | AF1102 | Last Invoice Period | 26-Oct-2026 | 25-Nov-2026 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!CN4 |
| MKH2-02-003 | BF1102 | Original Baseline Plan % | 67.97% | 68.80% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-003 | CO1102 | Original Physical Plan % | 64.85% | 66.12% | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-003 | AD1102 | Total FIR Approved Value | 46,936,586.43 | 41,808,665.00 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (46,936,586.43 → 41,808,665.00): not normal, please check |
| MKH2-02-003 | BC1102 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MKH2-02-004 | BG1105 | Revised Plan % | 56.00% | 60.11% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AD4 |
| MKH2-02-004 | BH1105 | Actual % | 64.12% | 68.34% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AE4 |
| MKH2-02-004 | CP1105 | Revised Physical Plan % | 68.79% | 71.60% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AF4 |
| MKH2-02-004 | CQ1105 | Physical Actual % | 75.03% | 78.88% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AG4 |
| MKH2-02-004 | AY1105 | Forecast / IHO Date | 09-Nov-2027 | 16-Nov-2027 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!T4 |
| MKH2-02-004 | CG1105 | Total Manhours | 63,773 | 66,749 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | CH1105 | Safe Manhours | 63,773 | 66,749 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MKH2-02-004 | BF1105 | Original Baseline Plan % | 56.00% | 60.11% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AD4 (same as BG) |
| MKH2-02-004 | CO1105 | Original Physical Plan % | 68.79% | 71.60% | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → DB!AF4 (same as CP) |
| MKH2-02-004 | AD1105 | Total FIR Approved Value | 13,401,307.05 | 10,330,796.93 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (13,401,307.05 → 10,330,796.93): not normal, please check |
| MKH2-02-004 | BC1105 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| SUD1-05-018 | BG625 | Revised Plan % | 59.19% | 61.69% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AD4 |
| SUD1-05-018 | BH625 | Actual % | 29.60% | 30.04% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AE4 |
| SUD1-05-018 | CP625 | Revised Physical Plan % | 53.73% | 55.17% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AF4 |
| SUD1-05-018 | CQ625 | Physical Actual % | 37.99% | 38.68% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AG4 |
| SUD1-05-018 | AY625 | Forecast / IHO Date | 13-Jan-2028 | 20-Jan-2028 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!T4 |
| SUD1-05-018 | CG625 | Total Manhours | 119,870 | 123,890 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | CH625 | Safe Manhours | 119,870 | 123,890 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| SUD1-05-018 | BF625 | Original Baseline Plan % | 59.19% | 61.69% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AD4 (same as BG) |
| SUD1-05-018 | CO625 | Original Physical Plan % | 53.73% | 55.17% | SUD1-05-018 WPR 30 -28-12-2026.xlsx → DB!AF4 (same as CP) |
| SUD1-05-018 | AD625 | Total FIR Approved Value | 5,895,462.04 | 5,476,443.04 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (5,895,462.04 → 5,476,443.04): not normal, please check |
| SUD1-05-018 | BC625 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MLTX-02-003 | BG616 | Revised Plan % | 74.59% | 76.19% | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!V3 |
| MLTX-02-003 | BH616 | Actual % | 74.74% | 76.31% | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!V4 |
| MLTX-02-003 | CP616 | Revised Physical Plan % | 83.68% | 84.20% | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!X3 |
| MLTX-02-003 | CQ616 | Physical Actual % | 85.31% | 85.41% | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!X4 |
| MLTX-02-003 | CG616 | Total Manhours | 194,750 | 203,810 | MLTX-02-003-WPR 2026-Dec-27.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CH616 | Safe Manhours | 194,750 | 203,810 | MLTX-02-003-WPR 2026-Dec-27.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-003 | CI616 | Safety Score | 86.46% | 92.71% | MLTX-02-003-WPR 2026-Dec-27.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-003 | AD616 | Total FIR Approved Value | 8,583,203.06 | 8,597,503.06 | MLTX-02-003-WPR 2026-Dec-27.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-003 | BC616 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MLTX-02-004 | BG1103 | Revised Plan % | 88.92% | 93.46% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AD4 |
| MLTX-02-004 | BH1103 | Actual % | 57.67% | 60.10% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AE4 |
| MLTX-02-004 | CP1103 | Revised Physical Plan % | 85.61% | 88.84% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AF4 |
| MLTX-02-004 | CQ1103 | Physical Actual % | 67.02% | 68.35% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AG4 |
| MLTX-02-004 | AY1103 | Forecast / IHO Date | 05-Jun-2027 | 23-Jun-2027 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!T4 |
| MLTX-02-004 | CG1103 | Total Manhours | 174,280 | 188,950 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-004 | CH1103 | Safe Manhours | 174,280 | 188,950 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-004 | CI1103 | Safety Score | 77.63% | 83.75% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| MLTX-02-004 | CL1103 | Quality NCRs | 44 | 48 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!BD4 |
| MLTX-02-004 | CE1103 | Actual Manpower | 75 | 95 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-004 | AL1103 | Value of Invoices Submitted | 8,337,267.84 | 9,183,670.21 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| MLTX-02-004 | AE1103 | Count of Invoices Submitted | 8 | 9 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!CD4 |
| MLTX-02-004 | AF1103 | Last Invoice Period | 15-Dec-2026 | 24-Dec-2026 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!CN4 |
| MLTX-02-004 | BF1103 | Original Baseline Plan % | 88.92% | 93.46% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AD4 (same as BG) |
| MLTX-02-004 | CO1103 | Original Physical Plan % | 85.61% | 88.84% | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → DB!AF4 (same as CP) |
| MLTX-02-004 | AD1103 | Total FIR Approved Value | 11,133,567.59 | 9,183,670.21 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (11,133,567.59 → 9,183,670.21): not normal, please check |
| MLTX-02-004 | BC1103 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MLTX-02-005 | BG872 | Revised Plan % | 50.88% | 51.64% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AD4 |
| MLTX-02-005 | BH872 | Actual % | 51.61% | 51.72% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AE4 |
| MLTX-02-005 | CP872 | Revised Physical Plan % | 72.60% | 72.68% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AF4 |
| MLTX-02-005 | CQ872 | Physical Actual % | 72.61% | 72.75% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AG4 |
| MLTX-02-005 | CG872 | Total Manhours | 57,475 | 58,276 | MLTX-02-005_WPR35-28-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CH872 | Safe Manhours | 57,475 | 58,276 | MLTX-02-005_WPR35-28-12-26.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) |
| MLTX-02-005 | CE872 | Actual Manpower | 75 | 61 | MLTX-02-005_WPR35-28-12-26.xlsx → DB!CS4 + DB!CV4 |
| MLTX-02-005 | CF872 | Saudi Manpower | 12 | 9 | MLTX-02-005_WPR35-28-12-26.xlsx → DB!CX4 |
| MLTX-02-005 | CD872 | Plan Manpower | 74 | 70 | MLTX-02-005_WPR35-28-12-26.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| MLTX-02-005 | AL872 | Value of Invoices Submitted | 7,776,444.49 | 9,632,525.15 | MLTX-02-005_WPR35-28-12-26.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| MLTX-02-005 | AE872 | Count of Invoices Submitted | 9 | 10 | MLTX-02-005_WPR35-28-12-26.xlsx → DB!CD4 |
| MLTX-02-005 | AF872 | Last Invoice Period | 15-Dec-2026 | 24-Dec-2026 | MLTX-02-005_WPR35-28-12-26.xlsx → DB!CN4 |
| MLTX-02-005 | BF872 | Original Baseline Plan % | 50.88% | 51.64% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AD4 (same as BG) |
| MLTX-02-005 | CO872 | Original Physical Plan % | 72.60% | 72.68% | MLTX-02-005_WPR35-28-12-26.xlsx → DB!AF4 (same as CP) |
| MLTX-02-005 | AD872 | Total FIR Approved Value | 8,647,851.99 | 11,212,872.25 | MLTX-02-005_WPR35-28-12-26.xlsx → FIR Summary!I3 (under "Total FIR Amount") |
| MLTX-02-005 | BC872 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| JDH3-02-009 | AN962 | Value of Invoices Paid | 268,959,842.42 | 268,959,840.19 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-009, column Value_of_Invoice_Paid ⚠ LOWER than last week (268,959,842.42 → 268,959,840.19): not normal, please check |
| TAB1-02-003 | AM969 | Value of Invoices Approved | 55,125,862.43 | 55,125,871.64 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = TAB1-02-003, column Executed_Work_Value |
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
| MLTX-01-100 | BC274 | Data Date | 24-Dec-2026 | 29-Dec-2026 | CWAR report date |
| ORG1-06-005 | BC630 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| ORG1-06-006 | AK632 | Value of Last Invoice Paid | 1,126,420.00 | 1,083,603.33 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| ORG1-06-006 | BC632 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MLTX-01-113 | BC633 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| WAS1-02-002S | BF864 | Original Baseline Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BG864 | Revised Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BH864 | Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CO864 | Original Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CP864 | Revised Physical Plan % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | CQ864 | Physical Actual % | 57.27% | 59.36% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| WAS1-02-002S | BC864 | Data Date | 22-Dec-2026 | 29-Dec-2026 | CWAR report date |
| MLTX-07-006 | AK963 | Value of Last Invoice Paid | 6,379,716.68 | 6,074,716.67 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| MLTX-07-006 | BF963 | Original Baseline Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BG963 | Revised Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BH963 | Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CO963 | Original Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CP963 | Revised Physical Plan % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | CQ963 | Physical Actual % | 95.07% | 86.59% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| MLTX-07-006 | BC963 | Data Date | 08-Dec-2026 | 29-Dec-2026 | CWAR report date |
| JDH3-02-009 | AK962 | Value of Last Invoice Paid | 5,033,041.45 | 5,033,039.24 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Invoice Log!F26: Gross Value of invoice #18 (invoice number = AH 18) |
| DAM2-02-009 | AG838 | Count of Invoices Approved | 8 | 9 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AM = 84,733,168.97 |
| DAM2-02-009 | AH838 | Count of Invoices Paid | 7 | 8 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AN = 74,722,891.39 |
| DAM2-02-009 | AK838 | Value of Last Invoice Paid | 12,998,014.00 | 11,833,217.19 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log!F16: Gross Value of invoice #8 (invoice number = AH 8) |
| SUD1-02-011 | AG598 | Count of Invoices Approved | 5 | 6 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 41,934,424.68 |
| SUD1-02-011 | AH598 | Count of Invoices Paid | 4 | 5 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AN = 34,697,865.08 |
| SUD1-02-011 | AK598 | Value of Last Invoice Paid | 7,801,589.09 | 10,122,462.60 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log!F13: Gross Value of invoice #5 (invoice number = AH 5) |
| TAB1-02-003 | AG969 | Count of Invoices Approved | 16 | 17 | WPR 28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| TAB1-02-003 | AH969 | Count of Invoices Paid | 14 | 15 | WPR 28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| TAB1-02-003 | AK969 | Value of Last Invoice Paid | 4,647,436.40 | 4,647,428.00 | WPR 28-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| DAM3-02-008 | AK839 | Value of Last Invoice Paid | 2,969,162.27 | 2,617,105.42 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| MKH2-02-003 | AH1102 | Count of Invoices Paid | 6 | 7 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| SUD1-05-018 | AK625 | Value of Last Invoice Paid | 474,473.73 | 1,240,646.24 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
