# CWAR comparison — automated vs manual

- Automated: **CWAR-22Dec2026-automatic-R01.xlsx** (report date 22-Dec-2026)
- Manual: **CWAR-22Dec2026-manual.xlsx** (report date 22-Dec-2026)
- Checked 702 cells (27 weekly columns × 26 projects; S = supervision contract from the financial file): **606 match (86.3%)**, **96 differ**.
- Tolerance: 0.05 percentage points for %, 1 SAR for amounts, same day for dates.
- Excel: **COMPARE-22Dec2026.xlsx**, sheets Summary (by column and by project), Differences, and All cells (every checked cell, ✓ / ✗); values lower than last week are marked ⚠.

## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 7 / 26 |
| AE | Count of Invoices Submitted | 4 / 26 |
| AF | Last "Invoice Period" Date | 2 / 26 |
| AG | Count of Invoices Approved | 5 / 26 |
| AH | Count of Invoices Paid | 5 / 26 |
| AJ | Date Last Invoice Paid | 1 / 26 |
| AK | Value of Last Invoice Paid | 8 / 26 |
| AL | Value of Invoices Submitted | 1 / 26 |
| AM | Value of Invoices Approved | 1 / 26 |
| AN | Value of Invoices Paid | 1 / 26 |
| AY | Forecast / IHO Date | 2 / 26 |
| BC | Data Date | 5 / 26 |
| BF | Original Baseline Plan (%) | 5 / 26 |
| BG | Revised/Recovery Plan (%) | 6 / 26 |
| BH | Actual (%) | 5 / 26 |
| CD | Plan Manpower at Site | 2 / 26 |
| CE | Actual Total Manpower at Site | 4 / 26 |
| CF | Saudi Manpower at Site | 3 / 26 |
| CG | Total Manhours Worked | 3 / 26 |
| CH | Safe Manhours | 3 / 26 |
| CI | Safety Score | 3 / 26 |
| CK | Quality Score | 2 / 26 |
| CL | Quality NCRs Issued (Nos.) | 3 / 26 |
| CO | Original Physical  Plan % | 5 / 26 |
| CP | Revised Physical  Plan % | 5 / 26 |
| CQ | Physical Actual % | 5 / 26 |

## Differences

Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.

| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |
|---|---|---|---|---|---|---|
| 02 | JDH3-02-009 | AD | Total FIR Approved Value (SAR) | 311,611,960.19 | 320,524,046.19 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 21-Mar-2028 | 15-Mar-2028 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | BC | Data Date | 15-Dec-2026 | 22-Dec-2026 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | BG | Revised/Recovery Plan (%) | 60.02% | 60.61% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | BH | Actual (%) | 63.03% | 63.64% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CD | Plan Manpower at Site | 190 | 453 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CE | Actual Total Manpower at Site | 291 | 337 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CG | Total Manhours Worked | 2,191,696 | 2,208,856 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,191,696 | 147,980 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CI | Safety Score | 79.00% | 81.00% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CK | Quality Score | 92.86% | 88.81% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CL | Quality NCRs Issued (Nos.) | 123 | 124 | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CO | Original Physical  Plan % | 56.74% | 57.18% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CP | Revised Physical  Plan % | 56.74% | 57.18% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 02 | JDH3-02-009 | CQ | Physical Actual % | 59.67% | 60.83% | kept from CWAR-15Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet, or a progress PowerPoint) in the W13 folder |
| 05 | DAM3-02-007 | AE | Count of Invoices Submitted | 22 | 21 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → DB!CD4 |
| 05 | DAM3-02-007 | CG | Total Manhours Worked | 323,260 | 472,588 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| 05 | DAM3-02-007 | CH | Safe Manhours | 323,260 | 472,588 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (472,588 → 323,260): not normal, please check |
| 05 | DAM3-02-007 | CL | Quality NCRs Issued (Nos.) | 38 | 47 | 00.DAM3-02-007-WPR-102-22-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (47 → 38): not normal, please check |
| 06 | DAM2-02-009 | AG | Count of Invoices Approved | 9 | 8 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AM = 84,733,168.97 |
| 06 | DAM2-02-009 | AH | Count of Invoices Paid | 8 | 7 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AN = 74,722,891.39 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 11,833,217.19 | 12,998,014 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 22, 2026.xlsx → Invoice Log!F16: Gross Value of invoice #8 (invoice number = AH 8) |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 41,934,424.62 | 43,220,450.18 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (42,452,507.98 → 41,934,424.62): not normal, please check |
| 07 | SUD1-02-011 | AG | Count of Invoices Approved | 6 | 5 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 41,934,424.62 |
| 07 | SUD1-02-011 | AH | Count of Invoices Paid | 5 | 4 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AN = 34,697,865.12 |
| 07 | SUD1-02-011 | AK | Value of Last Invoice Paid | 10,122,462.65 | 7,801,589.09 | SUD1-02-011 WPR 38-21-12-2026.xlsx → Invoice Log!F13: Gross Value of invoice #5 (invoice number = AH 5) |
| 09 | TAB1-02-003 | AG | Count of Invoices Approved | 17 | 16 | WPR 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 15 | 14 | WPR 21-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| 09 | TAB1-02-003 | AK | Value of Last Invoice Paid | 4,647,428 | 4,647,436.40 | WPR 21-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| 09 | TAB1-02-003 | AY | Forecast / IHO Date | 03-Sep-2027 | 03-Sep-2026 | WPR 21-12-2026.xlsx → DB!T4 |
| 09 | TAB1-02-003 | CL | Quality NCRs Issued (Nos.) | 12 | 13 | WPR 21-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (13 → 12): not normal, please check |
| 10 | DAM3-02-008 | AG | Count of Invoices Approved | 15 | 14 | kept from CWAR-15Dec2026-manual.xlsx: no running total of the 00.DAM3-02-008-WPR 12-22-2026.xlsx Invoice Log (Gross Value, column F) equals AM = 68,456,866.38 (totals: 1: 23,377,608, 2: 24,714,990, 3: 27,462,570, 4: 33,719,944, 5: 38,917,954, 6: 43,991,719, 7: 48,805,707, 8: 57,208,983, 9: 61,047,922, 10: 66,243,255, 11: 73,215,213, 12: 79,543,167, 13: 84,027,454, 14: 86,644,559, 15: 88,518,738, 16: 91,834,474, 17: 183,668,948) |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 2,617,105.42 | 2,969,162.27 | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| 10 | DAM3-02-008 | CE | Actual Total Manpower at Site | 445 | 114 | kept from CWAR-15Dec2026-manual.xlsx: 00.DAM3-02-008-WPR 12-22-2026.xlsx has no value at DB!CSCV4 |
| 10 | DAM3-02-008 | CF | Saudi Manpower at Site | 72 | 90 | kept from CWAR-15Dec2026-manual.xlsx: 00.DAM3-02-008-WPR 12-22-2026.xlsx has no value at DB!CX4 |
| 10 | DAM3-02-008 | CK | Quality Score | 91.00% | 90.69% | 00.DAM3-02-008-WPR 12-22-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 88.96% | 90.93% | same as BG: kept |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 88.96% | 90.93% | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BH | Actual (%) | 92.41% | 93.91% | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CE | Actual Total Manpower at Site | 237 | 281 | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CF | Saudi Manpower at Site | 20 | 51 | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CG | Total Manhours Worked | 383,490 | 414,570 | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CH | Safe Manhours | 383,490 | 414,570 | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CI | Safety Score | 86.00% | 86.46% | kept from CWAR-15Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 13 | DAMT-02-001 | AE | Count of Invoices Submitted | 14 | 4 | DAMT-01-002_WPR44_22-12-2026.xlsx → DB!CD4 |
| 14 | MKH2-02-003 | AD | Total FIR Approved Value (SAR) | 41,808,665 | 46,936,586.43 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (46,210,366.35 → 41,808,665.00): not normal, please check |
| 14 | MKH2-02-003 | AF | Last "Invoice Period" Date | 25-Nov-2026 | 26-Oct-2026 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → DB!CN4 |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 7 | 6 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| 14 | MKH2-02-003 | CD | Plan Manpower at Site | 12 | 100 | 00. MKH2-02-003-ENJ-WPR-045-22-12-2026.xlsx → Weekly Progress Report!T82 (under "Total Plan") |
| 15 | MKH2-02-004 | AD | Total FIR Approved Value (SAR) | 10,330,796.93 | 13,401,307.05 | 00. MKH2-02-004-ENJ-WPR-026-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (13,261,763.05 → 10,330,796.93): not normal, please check |
| 16 | SUD1-05-018 | AD | Total FIR Approved Value (SAR) | 5,476,443.04 | 5,895,462.04 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 16 | SUD1-05-018 | AK | Value of Last Invoice Paid | 1,240,646.24 | 474,473.73 | SUD1-05-018 WPR 29 -21-12-2026.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| 17 | MLTX-02-003 | AE | Count of Invoices Submitted | 5 | 6 | kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at DB!CD4 |
| 17 | MLTX-02-003 | AF | Last "Invoice Period" Date | 28-Nov-2026 | 09-Dec-2026 | kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at DB!CN4 |
| 17 | MLTX-02-003 | BF | Original Baseline Plan (%) | 98.30% | 100.00% | same as BG: kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at Weekly Progress Report!V3 (next to "Plan Value", the contractor file shows #REF!) |
| 17 | MLTX-02-003 | BG | Revised/Recovery Plan (%) | 98.30% | 74.59% | kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at Weekly Progress Report!V3 (next to "Plan Value", the contractor file shows #REF!) |
| 17 | MLTX-02-003 | CE | Actual Total Manpower at Site | 92 | 44 | kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at DB!CSCV4 |
| 17 | MLTX-02-003 | CF | Saudi Manpower at Site | 16 | 5 | kept from CWAR-15Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-20.xlsx has no value at DB!CX4 |
| 17 | MLTX-02-003 | CO | Original Physical  Plan % | 82.70% | 100.00% | same as CP: MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") ⚠ LOWER than last week (99.68% → 82.70%): not normal, please check |
| 17 | MLTX-02-003 | CP | Revised Physical  Plan % | 82.70% | 83.68% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X3 (next to "Phys. Plan Value") ⚠ LOWER than last week (99.68% → 82.70%): not normal, please check |
| 17 | MLTX-02-003 | CQ | Physical Actual % | 84.31% | 85.31% | MLTX-02-003-WPR 2026-Dec-20.xlsx → Weekly Progress Report!X4 (next to "Phys. Earn Value") ⚠ LOWER than last week (89.17% → 84.31%): not normal, please check |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 8,337,267.84 | 11,133,567.59 | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (9,061,012.82 → 8,337,267.84): not normal, please check |
| 18 | MLTX-02-004 | CI | Safety Score | 83.75% | 77.63% | 00. MLTX-02-004-WPR-34-22-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| S | MLTX-01-100 | AD | Total FIR Approved Value (SAR) | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AE | Count of Invoices Submitted | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AG | Count of Invoices Approved | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AH | Count of Invoices Paid | 25 | 22 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| S | MLTX-01-100 | AJ | Date Last Invoice Paid | 08-Dec-2026 | 24-Aug-2026 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AK | Value of Last Invoice Paid | 796,259.17 | 1,118,864.69 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-01-100 | AL | Value of Invoices Submitted | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AM | Value of Invoices Approved | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AN | Value of Invoices Paid | 26,506,223.99 | 23,500,017.79 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| S | MLTX-01-100 | BC | Data Date | 22-Dec-2026 | 24-Dec-2026 | CWAR report date (set for every updated project) |
| S | MLTX-01-100 | BF | Original Baseline Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BG | Revised/Recovery Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BH | Actual (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CO | Original Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CP | Revised Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CQ | Physical Actual % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-113 | BC | Data Date | 15-Dec-2026 | 22-Dec-2026 | kept from CWAR-15Dec2026-manual.xlsx: nothing changed in the financial file |
| S | MLTX-07-006 | AK | Value of Last Invoice Paid | 6,074,716.67 | 6,379,716.68 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-07-006 | BC | Data Date | 22-Dec-2026 | 08-Dec-2026 | CWAR report date (set for every updated project) |
| S | MLTX-07-006 | BF | Original Baseline Plan (%) | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | BG | Revised/Recovery Plan (%) | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | BH | Actual (%) | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CO | Original Physical  Plan % | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CP | Revised Physical  Plan % | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CQ | Physical Actual % | 86.59% | 95.07% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | ORG1-06-005 | BC | Data Date | 15-Dec-2026 | 22-Dec-2026 | kept from CWAR-15Dec2026-manual.xlsx: nothing changed in the financial file |
| S | ORG1-06-006 | AK | Value of Last Invoice Paid | 1,083,603.33 | 1,126,420 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | WAS1-02-002S | BF | Original Baseline Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BG | Revised/Recovery Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BH | Actual (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CO | Original Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CP | Revised Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CQ | Physical Actual % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
