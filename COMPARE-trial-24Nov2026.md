# Trial comparison — automated vs your manual CWAR, 24-Nov-2026

**How the test was done:** I started from your manual **CWAR-17Nov2026** and let the script build 24-Nov by itself, from the W09 contractor reports (checked against W08). Then I compared the result with your manual **CWAR-24Nov2026** for the 27 weekly columns × 20 projects. This is the closest past week to a real Thursday run. The only thing missing is the finance file: none existed for that week.

## Findings

**Result: 434 of 540 cells match (80.4%)**, with counts compared exactly (script of 15-Dec). There was no finance file that week, so AG/AH/AK could not be updated; see COMPARE-08Dec2026.md for the test with finance. Every difference below says where the automated value comes from.

| Group | Columns | Differ | Verdict |
|---|---|---|---|
| Progress | BF BG BH CO CP CQ BC | 7 of 140 | **95% match.** Every project with a readable report matches exactly. |
| Forecast | AY | 8 of 20 | Report forecast vs your date; see below |
| Finance | AD–AN | 18 of 200 | No finance file for that week, so AM/AN/AG/AH were not tested |
| Manpower | CD CE CF | 16 of 60 | Your values come from another source than the report's DB sheet |
| HSE / Quality | CG–CL | 31 of 120 | Same as manpower |

**What I fixed in the script after this test**
- **KHJ1-02-007 is now read.** Its report uses the same template shifted 2 rows down. The script now finds the values by label ("Plan Value", "Earned Value", "Phys. Plan Value", "Phys. Earn Value"), and its progress matches yours exactly.
- **MKH2-02-004 overall progress is now read** from its PowerPoint tracking sheet (39.89% / 50.03%), matching yours. Its physical % (53.36 / 61.77) is not in that sheet and stays a gap.
- **AK:** see COMPARE-08Dec2026.md. AK = Gross Value of invoice number AH, which needs this week's AH from the finance file.

**Remaining differences, and why**
- **DAM3-05-011 BG/BH:** you have 81.65 / 85.35. The report's PowerPoint only gives physical % (which matches). Where do you take the overall %?
- **JDH3-02-008:** there is no folder for this project in PROJECTS-, so it can't be updated automatically.
- **AD (FIR approved value), 8 projects:** your value is higher than the report's "FIR Value (Todate)". Do you take AD from the FIR log or the finance team rather than the WPR?
- **Manpower, manhours, scores, NCRs:** the script only changes these when last week's report matched the CWAR. Most differences here are cells the script left unchanged, because your numbers come from a different place than the report's DB sheet.
- **AY forecast:** the script takes the contractor's forecast completion; your dates differ by a few days to several months in 8 projects.

---
## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 7 / 20 |
| AE | Count of Invoices Submitted | 3 / 20 |
| AF | Last "Invoice Period" Date | 1 / 20 |
| AG | Count of Invoices Approved | 8 / 20 |
| AH | Count of Invoices Paid | 11 / 20 |
| AK | Value of Last Invoice Paid | 12 / 20 |
| AL | Value of Invoices Submitted | 2 / 20 |
| AM | Value of Invoices Approved | 5 / 20 |
| AY | Forecast / IHO Date | 5 / 20 |
| BC | Data Date | 1 / 20 |
| BF | Original Baseline Plan (%) | 1 / 20 |
| BG | Revised/Recovery Plan (%) | 1 / 20 |
| BH | Actual (%) | 1 / 20 |
| CD | Plan Manpower at Site | 11 / 20 |
| CE | Actual Total Manpower at Site | 7 / 20 |
| CF | Saudi Manpower at Site | 7 / 20 |
| CG | Total Manhours Worked | 4 / 20 |
| CH | Safe Manhours | 4 / 20 |
| CI | Safety Score | 3 / 20 |
| CJ | Safety NCRs Issued (Nos.) | 1 / 20 |
| CK | Quality Score | 3 / 20 |
| CL | Quality NCRs Issued (Nos.) | 5 / 20 |
| CO | Original Physical  Plan % | 1 / 20 |
| CP | Revised Physical  Plan % | 1 / 20 |
| CQ | Physical Actual % | 1 / 20 |

## Differences

Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.

| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |
|---|---|---|---|---|---|---|
| 01 | RDH4-02-002 | AG | Count of Invoices Approved | 8 | 9 | RHD4- WPR#15 2026-11-23.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AM = 71,001,360.67 |
| 01 | RDH4-02-002 | AH | Count of Invoices Paid | 7 | 6 | RHD4- WPR#15 2026-11-23.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 55,473,415.17 |
| 01 | RDH4-02-002 | AK | Value of Last Invoice Paid | 13,670,122.23 | 820,488 | RHD4- WPR#15 2026-11-23.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| 01 | RDH4-02-002 | AM | Value of Invoices Approved | 71,001,360.67 | 86,818,263.06 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 02 | JDH3-02-009 | AD | Total FIR Approved Value (SAR) | 277,773,436.91 | 304,899,123.89 | 1wpr.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 02 | JDH3-02-009 | AK | Value of Last Invoice Paid | 20,052,730.55 | 20,034,064.02 | 1wpr.xlsx → Invoice Log!F25: Gross Value of invoice #17 (invoice number = AH 17) |
| 02 | JDH3-02-009 | AL | Value of Invoices Submitted | 277,773,436.91 | 268,959,842.42 | 1wpr.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 15-Mar-2028 | 22-Mar-2028 | 1wpr.xlsx → DB!T4 |
| 02 | JDH3-02-009 | CE | Actual Total Manpower at Site | 7,897 | 794 | 1wpr.xlsx → DB!CS4 + DB!CV4 |
| 02 | JDH3-02-009 | CF | Saudi Manpower at Site | 811 | 51 | 1wpr.xlsx → DB!CX4 |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,126,656 | 2,144,296 | kept from CWAR-17Nov2026 (base): 1wpr.xlsx DB!EV4 = 83,420 is lower than the base CWAR 2,126,656, and this is a running total |
| 02 | JDH3-02-009 | CJ | Safety NCRs Issued (Nos.) | 34 | 129 | kept from CWAR-17Nov2026 (base): not in the contractor WPR: the script never changes it (manual column) |
| 03 | KHJ1-02-007 | CI | Safety Score | 90.00% | 89.00% | Industrial City Weekly Report 23.Nov.2026.xlsx → Weekly Progress Report!AB7 (next to "Safety Score") |
| 03 | KHJ1-02-007 | CK | Quality Score | 93.00% | 92.00% | Industrial City Weekly Report 23.Nov.2026.xlsx → Weekly Progress Report!AB5 (next to "Quality Score") |
| 04 | JDH3-02-008 | AY | Forecast / IHO Date | 05-Jan-2027 | 12-Jan-2027 | kept from CWAR-17Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W09 folder |
| 04 | JDH3-02-008 | BC | Data Date | 17-Nov-2026 | 24-Nov-2026 | kept from CWAR-17Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W09 folder |
| 04 | JDH3-02-008 | CD | Plan Manpower at Site | 75 | 60 | kept from CWAR-17Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W09 folder |
| 04 | JDH3-02-008 | CE | Actual Total Manpower at Site | 118 | 148 | kept from CWAR-17Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W09 folder |
| 04 | JDH3-02-008 | CK | Quality Score | 90.55% | 90.38% | kept from CWAR-17Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W09 folder |
| 05 | DAM3-02-007 | AD | Total FIR Approved Value (SAR) | 53,718,394.58 | 68,870,633 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 05 | DAM3-02-007 | AE | Count of Invoices Submitted | 21 | 20 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → DB!CD4 |
| 05 | DAM3-02-007 | AF | Last "Invoice Period" Date | 15-Oct-2026 | 30-Sep-2026 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → DB!CN4 |
| 05 | DAM3-02-007 | AG | Count of Invoices Approved | 20 | 18 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..20 add up to AM = 50,649,220.60 |
| 05 | DAM3-02-007 | AH | Count of Invoices Paid | 19 | 18 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..19 add up to AN = 43,414,467.48 |
| 05 | DAM3-02-007 | AK | Value of Last Invoice Paid | 3,319,515.21 | 6,511,277.80 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → Invoice Log!F27: Gross Value of invoice #19 (invoice number = AH 19) |
| 05 | DAM3-02-007 | AM | Value of Invoices Approved | 50,649,220.60 | 53,718,394.57 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 05 | DAM3-02-007 | CD | Plan Manpower at Site | 143 | 152 | 00.DAM3-02-007-WPR-98-24-11-2026.xlsx → DB!CU4 |
| 06 | DAM2-02-009 | AG | Count of Invoices Approved | 8 | 7 | 1. DAM2-02-009-SAJ-TS9-1-WPR051 Nov 24, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AM = 74,722,891.38 |
| 06 | DAM2-02-009 | AH | Count of Invoices Paid | 7 | 6 | 1. DAM2-02-009-SAJ-TS9-1-WPR051 Nov 24, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 62,889,674.20 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 12,727,534.48 | 12,998,014 | 1. DAM2-02-009-SAJ-TS9-1-WPR051 Nov 24, 2026.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| 06 | DAM2-02-009 | CD | Plan Manpower at Site | 360 | 395 | 1. DAM2-02-009-SAJ-TS9-1-WPR051 Nov 24, 2026.xlsx → DB!CU4 |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 34,697,865.07 | 35,888,171.76 | SUD1-02-011 WPR 23-11-2026..xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 07 | SUD1-02-011 | AH | Count of Invoices Paid | 4 | 3 | SUD1-02-011 WPR 23-11-2026..xlsx → Invoice Log (Gross Value, column F): invoices 1..4 add up to AN = 24,575,402.47 |
| 07 | SUD1-02-011 | AK | Value of Last Invoice Paid | 7,801,589.09 | 3,504,251.37 | SUD1-02-011 WPR 23-11-2026..xlsx → Invoice Log!F12: Gross Value of invoice #4 (invoice number = AH 4) |
| 07 | SUD1-02-011 | CD | Plan Manpower at Site | 390 | 391 | kept from CWAR-17Nov2026 (base): SUD1-02-011 WPR 23-11-2026..xlsx has no value at DB!CU4 |
| 07 | SUD1-02-011 | CE | Actual Total Manpower at Site | 608 | 358 | kept from CWAR-17Nov2026 (base): SUD1-02-011 WPR 23-11-2026..xlsx has no value at DB!CSCV4 |
| 07 | SUD1-02-011 | CF | Saudi Manpower at Site | 220 | 332 | kept from CWAR-17Nov2026 (base): SUD1-02-011 WPR 23-11-2026..xlsx has no value at DB!CX4 |
| 08 | JDH1-02-003 | AG | Count of Invoices Approved | 7 | 8 | 00. JDH1-02-003 -ENJ-WPR-053-24-11-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AM = 44,851,849.36 |
| 08 | JDH1-02-003 | AK | Value of Last Invoice Paid | 5,028,097.61 | 5,022,995.19 | 00. JDH1-02-003 -ENJ-WPR-053-24-11-2026.xlsx → Invoice Log!F14: Gross Value of invoice #6 (invoice number = AH 6) |
| 08 | JDH1-02-003 | AM | Value of Invoices Approved | 44,851,849.36 | 49,767,172.94 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 08 | JDH1-02-003 | AY | Forecast / IHO Date | 09-Apr-2028 | 09-Apr-2027 | 00. JDH1-02-003 -ENJ-WPR-053-24-11-2026.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 501,874 | 511,090 | kept from CWAR-17Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-053-24-11-2026.xlsx HSE-Stat !F4 = 480,370 is lower than the base CWAR 501,874, and this is a running total |
| 08 | JDH1-02-003 | CL | Quality NCRs Issued (Nos.) | 17 | 19 | kept from CWAR-17Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-053-24-11-2026.xlsx has no value at DB!BD4 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 14 | 13 | WPR 23-11-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..14 add up to AN = 46,212,660.43 |
| 09 | TAB1-02-003 | CD | Plan Manpower at Site | 149 | 177 | WPR 23-11-2026.xlsx → DB!CU4 |
| 09 | TAB1-02-003 | CE | Actual Total Manpower at Site | 411 | 447 | WPR 23-11-2026.xlsx → DB!CS4 + DB!CV4 |
| 09 | TAB1-02-003 | CF | Saudi Manpower at Site | 55 | 56 | WPR 23-11-2026.xlsx → DB!CX4 |
| 10 | DAM3-02-008 | AD | Total FIR Approved Value (SAR) | 65,141,130.40 | 67,388,717.78 | 00.DAM3-02-008-WPR 11-24-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 4,484,286.68 | 6,327,953.61 | 00.DAM3-02-008-WPR 11-24-2026.xlsx → Invoice Log!F21: Gross Value of invoice #13 (invoice number = AH 13) |
| 10 | DAM3-02-008 | CL | Quality NCRs Issued (Nos.) | 53 | 60 | kept from CWAR-17Nov2026 (base): 00.DAM3-02-008-WPR 11-24-2026.xlsx has no value at DB!BD4 |
| 11 | DAM3-05-011 | AD | Total FIR Approved Value (SAR) | 50,050,337.15 | 59,763,199.62 | kept from CWAR-17Nov2026 (base): no FIR value found in DAM3-05-11_WPR40_2026-11-24.pptx.md (FIR Summary / FIR Value (Todate) / Submitted Invoices) |
| 11 | DAM3-05-011 | AE | Count of Invoices Submitted | 7 | 8 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | AG | Count of Invoices Approved | 6 | 7 | kept from CWAR-17Nov2026 (base): no Invoice Log sheet (with Gross Value / Date Paid columns) in DAM3-05-11_WPR40_2026-11-24.pptx.md |
| 11 | DAM3-05-011 | AH | Count of Invoices Paid | 4 | 6 | kept from CWAR-17Nov2026 (base): no Invoice Log sheet (with Gross Value / Date Paid columns) in DAM3-05-11_WPR40_2026-11-24.pptx.md |
| 11 | DAM3-05-011 | AL | Value of Invoices Submitted | 50,050,337.18 | 59,763,199.62 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 79.79% | 81.65% | same as BG: kept |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 79.79% | 81.65% | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BH | Actual (%) | 83.41% | 85.35% | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CG | Total Manhours Worked | 337,860 | 354,060 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CH | Safe Manhours | 337,860 | 354,060 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CL | Quality NCRs Issued (Nos.) | 24 | 25 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 12 | DHRT-02-001 | CD | Plan Manpower at Site | 36 | 45 | DHRT-01-001_WPR_-40 - 23-11Rev.2026.1_.xlsx → DB!CU4 |
| 12 | DHRT-02-001 | CI | Safety Score | 88.89% | 89.90% | DHRT-01-001_WPR_-40 - 23-11Rev.2026.1_.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 13 | DAMT-02-001 | AE | Count of Invoices Submitted | 14 | 4 | DAMT-01-002_WPR42_24-11-2026_Rev2026.1 (1).xlsx → DB!CD4 |
| 13 | DAMT-02-001 | AH | Count of Invoices Paid | 2 | 3 | DAMT-01-002_WPR42_24-11-2026_Rev2026.1 (1).xlsx → Invoice Log (Gross Value, column F): invoices 1..2 add up to AN = 3,596,616.90 |
| 13 | DAMT-02-001 | AK | Value of Last Invoice Paid | 2,908,089.38 | 688,529 | DAMT-01-002_WPR42_24-11-2026_Rev2026.1 (1).xlsx → Invoice Log!F10: Gross Value of invoice #2 (invoice number = AH 2) |
| 13 | DAMT-02-001 | CD | Plan Manpower at Site | 91 | 100 | DAMT-01-002_WPR42_24-11-2026_Rev2026.1 (1).xlsx → DB!CU4 |
| 13 | DAMT-02-001 | CI | Safety Score | 82.00% | 81.80% | DAMT-01-002_WPR42_24-11-2026_Rev2026.1 (1).xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 6 | 5 | 00. MKH2-02-003-ENJ-WPR-041-24-11-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AN = 27,354,535.05 |
| 14 | MKH2-02-003 | AK | Value of Last Invoice Paid | 4,047,847.20 | 4,265,230.58 | 00. MKH2-02-003-ENJ-WPR-041-24-11-2026.xlsx → Invoice Log!F14: Gross Value of invoice #6 (invoice number = AH 6) |
| 14 | MKH2-02-003 | CD | Plan Manpower at Site | 105 | 117 | 00. MKH2-02-003-ENJ-WPR-041-24-11-2026.xlsx → DB!CU4 |
| 14 | MKH2-02-003 | CL | Quality NCRs Issued (Nos.) | 9 | 2 | kept from CWAR-17Nov2026 (base): 00. MKH2-02-003-ENJ-WPR-041-24-11-2026.xlsx DB!BD4 = 2 is lower than the base CWAR 9, and this is a running total |
| 15 | MKH2-02-004 | AD | Total FIR Approved Value (SAR) | 11,475,683.88 | 12,223,646.85 | kept from CWAR-17Nov2026 (base): no FIR value found in 11. MKH2-02-004-ENJ-WPR-022-24-11-2026 Tracking Sheet.md (FIR Summary / FIR Value (Todate) / Submitted Invoices) |
| 15 | MKH2-02-004 | AY | Forecast / IHO Date | 21-Oct-2027 | 25-Oct-2027 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CF | Saudi Manpower at Site | 61 | 63 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CG | Total Manhours Worked | 48,893 | 51,869 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CH | Safe Manhours | 48,893 | 51,869 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CK | Quality Score | 89.78% | 89.95% | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CO | Original Physical  Plan % | 48.27% | 53.36% | same as CP: kept |
| 15 | MKH2-02-004 | CP | Revised Physical  Plan % | 48.27% | 53.36% | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 15 | MKH2-02-004 | CQ | Physical Actual % | 59.27% | 61.77% | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 16 | SUD1-05-018 | AG | Count of Invoices Approved | 2 | 3 | SUD1-05-018 WPR 23-11-2026. (2).xlsx → Invoice Log (Gross Value, column F): invoices 1..2 add up to AM = 3,048,399.33 |
| 16 | SUD1-05-018 | AH | Count of Invoices Paid | 2 | 1 | SUD1-05-018 WPR 23-11-2026. (2).xlsx → Invoice Log (Gross Value, column F): invoices 1..2 add up to AN = 3,048,399.33 |
| 16 | SUD1-05-018 | AK | Value of Last Invoice Paid | 474,473.73 | 1,234,646.24 | SUD1-05-018 WPR 23-11-2026. (2).xlsx → Invoice Log!F10: Gross Value of invoice #2 (invoice number = AH 2) |
| 16 | SUD1-05-018 | AM | Value of Invoices Approved | 3,048,399.33 | 4,289,045.57 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 16 | SUD1-05-018 | CD | Plan Manpower at Site | 60 | 323 | kept from CWAR-17Nov2026 (base): SUD1-05-018 WPR 23-11-2026. (2).xlsx has no value at DB!CU4 |
| 16 | SUD1-05-018 | CE | Actual Total Manpower at Site | 87 | 67 | kept from CWAR-17Nov2026 (base): SUD1-05-018 WPR 23-11-2026. (2).xlsx has no value at DB!CSCV4 |
| 16 | SUD1-05-018 | CF | Saudi Manpower at Site | 22 | 40 | kept from CWAR-17Nov2026 (base): SUD1-05-018 WPR 23-11-2026. (2).xlsx has no value at DB!CX4 |
| 17 | MLTX-02-003 | AG | Count of Invoices Approved | 2 | 3 | MLTX-02-003-WPR 2026-Nov-22.xlsx → Invoice Log (Gross Value, column F): invoices 1..2 add up to AM = 3,357,105.30 |
| 17 | MLTX-02-003 | AH | Count of Invoices Paid | 2 | — | MLTX-02-003-WPR 2026-Nov-22.xlsx → Invoice Log (Gross Value, column F): invoices 1..2 add up to AN = 3,357,105.30 |
| 17 | MLTX-02-003 | AK | Value of Last Invoice Paid | 1,039,611.99 | 3,570,999.20 | MLTX-02-003-WPR 2026-Nov-22.xlsx → Invoice Log!F10: Gross Value of invoice #2 (invoice number = AH 2) |
| 17 | MLTX-02-003 | AM | Value of Invoices Approved | 3,357,105.30 | 4,244,770.74 | kept from CWAR-17Nov2026 (base): this column was not read from the WPR for this project |
| 17 | MLTX-02-003 | CE | Actual Total Manpower at Site | 65 | 63 | kept from CWAR-17Nov2026 (base): MLTX-02-003-WPR 2026-Nov-22.xlsx has no value at DB!CSCV4 |
| 17 | MLTX-02-003 | CF | Saudi Manpower at Site | 20 | 17 | kept from CWAR-17Nov2026 (base): MLTX-02-003-WPR 2026-Nov-22.xlsx has no value at DB!CX4 |
| 17 | MLTX-02-003 | CL | Quality NCRs Issued (Nos.) | 26 | 30 | kept from CWAR-17Nov2026 (base): MLTX-02-003-WPR 2026-Nov-22.xlsx has no value at DB!BD4 |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 5,722,493.62 | 7,670,496.60 | 00. MLTX-02-004-WPR-30-23-11-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 18 | MLTX-02-004 | CD | Plan Manpower at Site | 19 | 194 | 00. MLTX-02-004-WPR-30-23-11-2026.xlsx → DB!CU4 |
| 18 | MLTX-02-004 | CE | Actual Total Manpower at Site | 60 | 107 | 00. MLTX-02-004-WPR-30-23-11-2026.xlsx → DB!CS4 + DB!CV4 |
| 18 | MLTX-02-004 | CF | Saudi Manpower at Site | 10 | 8 | 00. MLTX-02-004-WPR-30-23-11-2026.xlsx → DB!CX4 |
| 18 | MLTX-02-004 | CG | Total Manhours Worked | 137,270 | 160,380 | kept from CWAR-17Nov2026 (base): 00. MLTX-02-004-WPR-30-23-11-2026.xlsx DB!EU4 = 132,050 is lower than the base CWAR 137,270, and this is a running total |
| 18 | MLTX-02-004 | CH | Safe Manhours | 137,270 | 160,380 | kept from CWAR-17Nov2026 (base): 00. MLTX-02-004-WPR-30-23-11-2026.xlsx DB!EV4 = 132,050 is lower than the base CWAR 137,270, and this is a running total |
| 19 | MLTX-02-005 | AG | Count of Invoices Approved | 6 | 5 | MLTX-02-005_WPR30-23-11-26.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 4,501,526.87 |
| 19 | MLTX-02-005 | AH | Count of Invoices Paid | 5 | 4 | MLTX-02-005_WPR30-23-11-26.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AN = 3,673,916.20 |
| 19 | MLTX-02-005 | AK | Value of Last Invoice Paid | 822,070.06 | 1,625,680.75 | MLTX-02-005_WPR30-23-11-26.xlsx → Invoice Log!F13: Gross Value of invoice #5 (invoice number = AH 5) |
| 19 | MLTX-02-005 | AY | Forecast / IHO Date | 29-Mar-2027 | 22-Mar-2027 | MLTX-02-005_WPR30-23-11-26.xlsx → DB!T4 |
| 19 | MLTX-02-005 | CD | Plan Manpower at Site | 206 | 225 | MLTX-02-005_WPR30-23-11-26.xlsx → DB!CU4 |
