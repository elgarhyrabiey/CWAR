# Comparison — automated vs your manual CWAR, 08-Dec-2026

- **Automated:** CWAR-08Dec2026-automatic-R01.xlsx, built by the script from CWAR-24Nov2026 (the 01-Dec CWAR is not in the folders), the W11 contractor reports, and PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.
- **Manual:** your CWAR-08Dec2026-R00.xlsx.
- **Every difference** below says where the automated value comes from (file → sheet!cell), or why the script kept the old value.
- **Excel version:** [COMPARE-08Dec2026.xlsx](https://github.com/elgarhyrabiey/CWAR/raw/main/W11%20-%2010-Dec-2026/COMPARE-08Dec2026.xlsx), with an empty "Your comment" column for your notes.

## Findings

**Result: 571 of 702 cells match (81.3%)**: 20 construction projects (438 of 540) plus 6 supervision contracts (133 of 162). Counts are compared exactly. The 102 construction differences, grouped by cause:

| Cause | Cells | What it means |
|---|---|---|
| No readable report: JDH3-02-009 (.rar only), JDH3-02-008 (no folder) | 25 | Old values kept; nothing can be read |
| DAM3-05-011: only a PowerPoint, no WPR Excel | 16 | Only physical % can be read |
| The report cell is empty (DB sheet) | 14 | JDH1, DAM3-02-008, SUD1-02-011, MLTX-02-003: their DB sheet has blanks |
| The report value is lower than the base CWAR | 8 | Running totals and AD are not lowered |
| Invoice Log counts and last invoice (AG/AH/AK) | 8 | See each row; the AK comment shows the exact invoice cell |
| Finance file | 2 | DAM3-02-008 AM, JDH3-02-011 AJ |
| **The script took a report cell, but you have another value** | **27** | **Please tell me where your value comes from** (mostly CD plan manpower, forecast AY, scores) |


**Supervision contracts (rows marked "S"): every weekly field comes from the financial file**

The rows are those where CWAR column D = Supervision and the project is in PORTFOLIO FINANCIAL PERFORMANCE → Master Data: MLTX-01-100, ORG1-06-005, ORG1-06-006, MLTX-01-113, WAS1-02-002S and MLTX-07-006.

| CWAR | From the financial file |
|---|---|
| AD, AL, AM | Executed_Work_Value |
| AN | Value_of_Invoice_Paid |
| AJ | Date_Last_Invoice_Paid |
| AE, AG | Last_invoice |
| AH | Last_invoice − 1 |
| AK | Executed_Work_Value − Value_of_Invoice_Paid |
| BF BG BH CO CP CQ | Financial_Progress_% |
| BC | report date |

- **ORG1-06-005 and MLTX-01-113 match yours in every cell.**
- **ORG1-06-006 and MLTX-07-006:** only AK differs. The file gives 1,083,603.33 and 6,074,716.67; you have 1,126,420 and 6,379,716.68.
- **WAS1-02-002S:** the file says 30 invoices and 59.36%; you have 29 and 57.27%. Your AK (470,000) matches the file, so you may have used an older finance file for the rest.
- **MLTX-01-100:** your 08-Dec values are the same as on 24-Nov (not updated). The file has 27,302,483.16 executed, 26 invoices and 45.50%.

**Script changes made from this comparison**
- **Report values are now taken every time.** Before, a value was skipped when last week's report didn't match the old CWAR. That check wrongly blocked correct values, such as DHRT safety 88.89%, MLTX-02-004 manpower 35/4, MLTX-02-005 forecast 12-Apr-2027 and KHJ1 submitted invoices.
- **Running totals (quality NCRs, manhours, invoice count) never go down.** This stops wrong cells, such as DAM2 quality NCRs dropping from 53 to 4.
- **AD (FIR value) now follows the report even when it is lower.** This fixed DAM3-02-007 (53,718,394.58).

---
## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 7 / 26 |
| AE | Count of Invoices Submitted | 9 / 26 |
| AF | Last "Invoice Period" Date | 7 / 26 |
| AG | Count of Invoices Approved | 6 / 26 |
| AH | Count of Invoices Paid | 7 / 26 |
| AJ | Date Last Invoice Paid | 2 / 26 |
| AK | Value of Last Invoice Paid | 10 / 26 |
| AL | Value of Invoices Submitted | 4 / 26 |
| AM | Value of Invoices Approved | 2 / 26 |
| AN | Value of Invoices Paid | 1 / 26 |
| AY | Forecast / IHO Date | 5 / 26 |
| BC | Data Date | 4 / 26 |
| BF | Original Baseline Plan (%) | 4 / 26 |
| BG | Revised/Recovery Plan (%) | 4 / 26 |
| BH | Actual (%) | 5 / 26 |
| CD | Plan Manpower at Site | 14 / 26 |
| CE | Actual Total Manpower at Site | 4 / 26 |
| CF | Saudi Manpower at Site | 2 / 26 |
| CG | Total Manhours Worked | 4 / 26 |
| CH | Safe Manhours | 4 / 26 |
| CI | Safety Score | 5 / 26 |
| CJ | Safety NCRs Issued (Nos.) | 1 / 26 |
| CK | Quality Score | 2 / 26 |
| CL | Quality NCRs Issued (Nos.) | 5 / 26 |
| CO | Original Physical  Plan % | 4 / 26 |
| CP | Revised Physical  Plan % | 4 / 26 |
| CQ | Physical Actual % | 5 / 26 |

## Differences

Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.

| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |
|---|---|---|---|---|---|---|
| 01 | RDH4-02-002 | AF | Last "Invoice Period" Date | 30-Nov-2026 | 31-Oct-2026 | RHD4- WPR#15 2026-12-07.xlsx → DB!CN4 |
| 02 | JDH3-02-009 | AE | Count of Invoices Submitted | 18 | 19 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 30-Nov-2026 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AG | Count of Invoices Approved | 18 | 19 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AH | Count of Invoices Paid | 17 | 18 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AK | Value of Last Invoice Paid | 20,034,064.02 | 5,033,041.45 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AL | Value of Invoices Submitted | 268,959,842.42 | 280,450,762.43 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 22-Mar-2028 | 19-Mar-2028 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | BC | Data Date | 24-Nov-2026 | 08-Dec-2026 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | BF | Original Baseline Plan (%) | 65.83% | 59.69% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | BG | Revised/Recovery Plan (%) | 58.89% | 59.69% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | BH | Actual (%) | 61.70% | 62.70% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CF | Saudi Manpower at Site | 51 | 108 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CG | Total Manhours Worked | 2,144,296 | 2,174,956 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,144,296 | 2,174,956 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CI | Safety Score | 73.00% | 83.00% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CJ | Safety NCRs Issued (Nos.) | 129 | 147 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CK | Quality Score | 92.67% | 92.86% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CL | Quality NCRs Issued (Nos.) | 121 | 123 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CO | Original Physical  Plan % | 55.56% | 56.40% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CP | Revised Physical  Plan % | 55.56% | 56.40% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 02 | JDH3-02-009 | CQ | Physical Actual % | 58.22% | 59.34% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 03 | KHJ1-02-007 | AY | Forecast / IHO Date | 23-Nov-2027 | 02-Dec-2027 | KHJ1-02-007_WPR52_2026-12-07.xlsx → DB!T4 |
| 03 | KHJ1-02-007 | CD | Plan Manpower at Site | 291 | 321 | KHJ1-02-007_WPR52_2026-12-07.xlsx → DB!CU4 |
| 03 | KHJ1-02-007 | CI | Safety Score | 88.00% | 92.00% | KHJ1-02-007_WPR52_2026-12-07.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 03 | KHJ1-02-007 | CK | Quality Score | 93.05% | 92.90% | KHJ1-02-007_WPR52_2026-12-07.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| 04 | JDH3-02-008 | AY | Forecast / IHO Date | 12-Jan-2027 | 30-Nov-2026 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 04 | JDH3-02-008 | BC | Data Date | 24-Nov-2026 | 08-Dec-2026 | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 04 | JDH3-02-008 | BH | Actual (%) | 99.28% | 100.00% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 04 | JDH3-02-008 | CQ | Physical Actual % | 99.23% | 100.00% | kept from CWAR-24Nov2026 (base): no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W11 folder |
| 05 | DAM3-02-007 | AE | Count of Invoices Submitted | 22 | 21 | 00.DAM3-02-007-WPR-100-08-12-2026.xlsx → DB!CD4 |
| 05 | DAM3-02-007 | AF | Last "Invoice Period" Date | 15-Oct-2026 | 30-Sep-2026 | 00.DAM3-02-007-WPR-100-08-12-2026.xlsx → DB!CN4 |
| 05 | DAM3-02-007 | CD | Plan Manpower at Site | 491 | 500 | 00.DAM3-02-007-WPR-100-08-12-2026.xlsx → DB!CU4 |
| 06 | DAM2-02-009 | AF | Last "Invoice Period" Date | 21-Nov-2026 | 31-Oct-2026 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 08, 2026.xlsx → DB!CN4 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 12,727,534.48 | 12,998,014 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 08, 2026.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| 06 | DAM2-02-009 | CD | Plan Manpower at Site | 564 | 624 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 08, 2026.xlsx → DB!CU4 |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 34,697,865.07 | 39,264,688.85 | SUD1-02-011 WPR 07-12-2026..xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 07 | SUD1-02-011 | CD | Plan Manpower at Site | 391 | 301 | kept from CWAR-24Nov2026 (base): SUD1-02-011 WPR 07-12-2026..xlsx has no value at DB!CU4 |
| 07 | SUD1-02-011 | CL | Quality NCRs Issued (Nos.) | 25 | 27 | kept from CWAR-24Nov2026 (base): SUD1-02-011 WPR 07-12-2026..xlsx has no value at DB!BD4 |
| 08 | JDH1-02-003 | AD | Total FIR Approved Value (SAR) | 62,993,593.75 | 63,431,784.67 | 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx → Weekly Progress Report!S6 (FIR Value (Todate)) |
| 08 | JDH1-02-003 | AE | Count of Invoices Submitted | 8 | 9 | kept from CWAR-24Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx has no value at DB!CD4 |
| 08 | JDH1-02-003 | AF | Last "Invoice Period" Date | 29-Oct-2026 | 28-Nov-2026 | kept from CWAR-24Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx has no value at DB!CN4 |
| 08 | JDH1-02-003 | AK | Value of Last Invoice Paid | 3,064,060.14 | 3,058,957.73 | 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx → Invoice Log!F15: Gross Value of invoice #7 (invoice number = AH 7) |
| 08 | JDH1-02-003 | AY | Forecast / IHO Date | 22-Apr-2028 | 18-Nov-2027 | 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx → Weekly Progress Report!L5 (Forecast Completion) |
| 08 | JDH1-02-003 | CD | Plan Manpower at Site | 208 | 238 | kept from CWAR-24Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx has no value at DB!CU4 |
| 08 | JDH1-02-003 | CE | Actual Total Manpower at Site | 165 | 166 | kept from CWAR-24Nov2026 (base): 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx has no value at DB!CSCV4 |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 560,242 | 568,690 | 00. JDH1-02-003 -ENJ-WPR-055-08-12-2026.xlsx → HSE-Stat !F4 |
| 09 | TAB1-02-003 | AG | Count of Invoices Approved | 17 | 16 | WPR 7-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 15 | 14 | WPR 7-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| 09 | TAB1-02-003 | AK | Value of Last Invoice Paid | 4,647,428 | 4,647,436.40 | WPR 7-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| 09 | TAB1-02-003 | CD | Plan Manpower at Site | 149 | 177 | WPR 7-12-2026.xlsx → DB!CU4 |
| 09 | TAB1-02-003 | CE | Actual Total Manpower at Site | 413 | 451 | WPR 7-12-2026.xlsx → DB!CS4 + DB!CV4 |
| 10 | DAM3-02-008 | AD | Total FIR Approved Value (SAR) | 65,141,130.40 | 68,456,866.38 | 00.DAM3-02-008-WPR 12-06-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 10 | DAM3-02-008 | AE | Count of Invoices Submitted | 14 | 15 | kept from CWAR-24Nov2026 (base): 00.DAM3-02-008-WPR 12-06-2026.xlsx has no value at DB!CD4 |
| 10 | DAM3-02-008 | AG | Count of Invoices Approved | 13 | 14 | kept from CWAR-24Nov2026 (base): no running total of the 00.DAM3-02-008-WPR 12-06-2026.xlsx Invoice Log (Gross Value, column F) equals AM = 68,456,866.38 (totals: 1: 23,377,608, 2: 24,714,990, 3: 27,462,570, 4: 33,719,944, 5: 38,917,954, 6: 43,991,719, 7: 48,805,707, 8: 57,208,983, 9: 61,047,922, 10: 66,243,255, 11: 73,215,213, 12: 79,543,167, 13: 84,027,454, 14: 86,644,559, 15: 88,518,738, 16: 177,037,476) |
| 10 | DAM3-02-008 | AH | Count of Invoices Paid | 13 | 14 | kept from CWAR-24Nov2026 (base): no running total of the 00.DAM3-02-008-WPR 12-06-2026.xlsx Invoice Log (Gross Value, column F) equals AN = 65,141,130.53 (totals: 1: 23,377,608, 2: 24,714,990, 3: 27,462,570, 4: 33,719,944, 5: 38,917,954, 6: 43,991,719, 7: 48,805,707, 8: 57,208,983, 9: 61,047,922, 10: 66,243,255, 11: 73,215,213, 12: 79,543,167, 13: 84,027,454, 14: 86,644,559, 15: 88,518,738, 16: 177,037,476) |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 4,484,286.68 | 2,969,162.27 | 00.DAM3-02-008-WPR 12-06-2026.xlsx → Invoice Log!F21: Gross Value of invoice #13 (invoice number = AH 13) |
| 10 | DAM3-02-008 | AL | Value of Invoices Submitted | 65,141,130.40 | 68,456,866.38 | 00.DAM3-02-008-WPR 12-06-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| 10 | DAM3-02-008 | AM | Value of Invoices Approved | 68,456,866.38 | 65,141,130.55 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = DAM3-02-008, column Executed_Work_Value |
| 10 | DAM3-02-008 | CD | Plan Manpower at Site | 42 | 68 | kept from CWAR-24Nov2026 (base): 00.DAM3-02-008-WPR 12-06-2026.xlsx has no value at DB!CU4 |
| 10 | DAM3-02-008 | CL | Quality NCRs Issued (Nos.) | 60 | 62 | kept from CWAR-24Nov2026 (base): 00.DAM3-02-008-WPR 12-06-2026.xlsx has no value at DB!BD4 |
| 10 | DAM3-02-008 | CO | Original Physical  Plan % | 95.75% | 97.17% | same as CP: 00.DAM3-02-008-WPR 12-06-2026.xlsx → Weekly Progress Report!X3 |
| 10 | DAM3-02-008 | CP | Revised Physical  Plan % | 95.75% | 97.17% | 00.DAM3-02-008-WPR 12-06-2026.xlsx → Weekly Progress Report!X3 |
| 10 | DAM3-02-008 | CQ | Physical Actual % | 76.71% | 77.95% | 00.DAM3-02-008-WPR 12-06-2026.xlsx → Weekly Progress Report!X4 |
| 11 | DAM3-05-011 | AD | Total FIR Approved Value (SAR) | 59,763,199.62 | 64,384,708.54 | kept from CWAR-24Nov2026 (base): no FIR value found in DAM3-05-11_WPR42_2026-12-08.pptx.md (FIR Summary / FIR Value (Todate) / Submitted Invoices) |
| 11 | DAM3-05-011 | AE | Count of Invoices Submitted | 8 | 9 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 15-Nov-2026 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | AG | Count of Invoices Approved | 7 | 9 | kept from CWAR-24Nov2026 (base): no Invoice Log sheet (with Gross Value / Date Paid columns) in DAM3-05-11_WPR42_2026-12-08.pptx.md |
| 11 | DAM3-05-011 | AH | Count of Invoices Paid | 6 | 7 | kept from CWAR-24Nov2026 (base): no Invoice Log sheet (with Gross Value / Date Paid columns) in DAM3-05-11_WPR42_2026-12-08.pptx.md |
| 11 | DAM3-05-011 | AK | Value of Last Invoice Paid | 9,215,299.77 | 8,854,529.23 | kept from CWAR-24Nov2026 (base): no Invoice Log sheet (with Gross Value / Date Paid columns) in DAM3-05-11_WPR42_2026-12-08.pptx.md |
| 11 | DAM3-05-011 | AL | Value of Invoices Submitted | 59,763,199.62 | 64,384,708.65 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | AY | Forecast / IHO Date | 25-Feb-2027 | 18-Feb-2027 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 81.65% | 86.71% | same as BG: kept |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 81.65% | 86.71% | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BH | Actual (%) | 85.35% | 91.52% | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CD | Plan Manpower at Site | 99 | 94 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CE | Actual Total Manpower at Site | 289 | 237 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CG | Total Manhours Worked | 354,060 | 383,490 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CH | Safe Manhours | 354,060 | 383,490 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CI | Safety Score | 85.00% | 86.00% | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CL | Quality NCRs Issued (Nos.) | 25 | 28 | kept from CWAR-24Nov2026 (base): this column was not read from the WPR for this project |
| 13 | DAMT-02-001 | AE | Count of Invoices Submitted | 14 | 4 | DAMT-01-002_WPR44_08-12-2026.xlsx → DB!CD4 |
| 13 | DAMT-02-001 | CD | Plan Manpower at Site | 84 | 93 | DAMT-01-002_WPR44_08-12-2026.xlsx → DB!CU4 |
| 13 | DAMT-02-001 | CH | Safe Manhours | 313,364 | 299,204 | DAMT-01-002_WPR44_08-12-2026.xlsx → DB!EV4 |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 6 | 5 | 00. MKH2-02-003-ENJ-WPR-043-08-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AN = 27,354,535.05 |
| 14 | MKH2-02-003 | AK | Value of Last Invoice Paid | 4,047,847.20 | 4,265,230.58 | 00. MKH2-02-003-ENJ-WPR-043-08-12-2026.xlsx → Invoice Log!F14: Gross Value of invoice #6 (invoice number = AH 6) |
| 14 | MKH2-02-003 | CD | Plan Manpower at Site | 105 | 117 | 00. MKH2-02-003-ENJ-WPR-043-08-12-2026.xlsx → DB!CU4 |
| 15 | MKH2-02-004 | CD | Plan Manpower at Site | 15 | 28 | 00. MKH2-02-004-ENJ-WPR-024-08-12-2026.xlsx → DB!CU4 |
| 16 | SUD1-05-018 | AD | Total FIR Approved Value (SAR) | 4,289,045.57 | 4,849,700.63 | SUD1-05-018 WPR 07-12-2026..xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 16 | SUD1-05-018 | CD | Plan Manpower at Site | 323 | 263 | kept from CWAR-24Nov2026 (base): SUD1-05-018 WPR 07-12-2026..xlsx has no value at DB!CU4 |
| 17 | MLTX-02-003 | AE | Count of Invoices Submitted | 3 | 5 | kept from CWAR-24Nov2026 (base): MLTX-02-003-WPR 2026-Dec-06.xlsx has no value at DB!CD4 |
| 17 | MLTX-02-003 | CE | Actual Total Manpower at Site | 63 | 92 | kept from CWAR-24Nov2026 (base): MLTX-02-003-WPR 2026-Dec-06.xlsx has no value at DB!CSCV4 |
| 17 | MLTX-02-003 | CF | Saudi Manpower at Site | 17 | 16 | kept from CWAR-24Nov2026 (base): MLTX-02-003-WPR 2026-Dec-06.xlsx has no value at DB!CX4 |
| 17 | MLTX-02-003 | CL | Quality NCRs Issued (Nos.) | 30 | 32 | kept from CWAR-24Nov2026 (base): MLTX-02-003-WPR 2026-Dec-06.xlsx has no value at DB!BD4 |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 6,741,120.00 | 8,931,779.01 | 00. MLTX-02-004-WPR-32-8-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 18 | MLTX-02-004 | CD | Plan Manpower at Site | 19 | 169 | 00. MLTX-02-004-WPR-32-8-12-2026.xlsx → DB!CU4 |
| 18 | MLTX-02-004 | CG | Total Manhours Worked | 160,380 | 164,710 | kept from CWAR-24Nov2026 (base): 00. MLTX-02-004-WPR-32-8-12-2026.xlsx DB!EU4 = 132,050 is lower than the base CWAR 160,380, and this is a running total |
| 18 | MLTX-02-004 | CH | Safe Manhours | 160,380 | 164,710 | kept from CWAR-24Nov2026 (base): 00. MLTX-02-004-WPR-32-8-12-2026.xlsx DB!EV4 = 132,050 is lower than the base CWAR 160,380, and this is a running total |
| 18 | MLTX-02-004 | CI | Safety Score | 83.75% | 77.63% | 00. MLTX-02-004-WPR-32-8-12-2026.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 19 | MLTX-02-005 | CD | Plan Manpower at Site | 90 | 109 | MLTX-02-005_WPR32-07-12-26.xlsx → DB!CU4 |
| 19 | MLTX-02-005 | CI | Safety Score | 88.04% | 87.54% | MLTX-02-005_WPR32-07-12-26.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 20 | JDH3-02-011 | AJ | Date Last Invoice Paid | 02-Sep-2026 | 05-Jul-2026 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-011, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AD | Total FIR Approved Value (SAR) | 27,302,483.16 | 24,618,882.51 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AE | Count of Invoices Submitted | 26 | 23 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AG | Count of Invoices Approved | 26 | 23 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AH | Count of Invoices Paid | 25 | 22 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| S | MLTX-01-100 | AJ | Date Last Invoice Paid | 08-Dec-2026 | 24-Aug-2026 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AK | Value of Last Invoice Paid | 796,259.17 | 1,118,864.69 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-01-100 | AL | Value of Invoices Submitted | 27,302,483.16 | 24,618,882.51 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AM | Value of Invoices Approved | 27,302,483.16 | 24,618,882.51 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AN | Value of Invoices Paid | 26,506,223.99 | 23,500,017.79 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| S | MLTX-01-100 | BC | Data Date | 08-Dec-2026 | 10-Dec-2026 | CWAR report date (set for every updated project) |
| S | MLTX-01-100 | BF | Original Baseline Plan (%) | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BG | Revised/Recovery Plan (%) | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BH | Actual (%) | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CO | Original Physical  Plan % | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CP | Revised Physical  Plan % | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CQ | Physical Actual % | 45.50% | 39.17% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-07-006 | AK | Value of Last Invoice Paid | 6,074,716.67 | 6,379,716.68 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | ORG1-06-006 | AK | Value of Last Invoice Paid | 1,083,603.33 | 1,126,420 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | WAS1-02-002S | AE | Count of Invoices Submitted | 30 | 29 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| S | WAS1-02-002S | AF | Last "Invoice Period" Date | 30-Apr-2026 | 30-Nov-2026 | kept from CWAR-24Nov2026 (base): supervision contract, this column is not in the financial file |
| S | WAS1-02-002S | AG | Count of Invoices Approved | 30 | 29 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| S | WAS1-02-002S | AH | Count of Invoices Paid | 29 | 28 | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice − 1 |
| S | WAS1-02-002S | BC | Data Date | 08-Dec-2026 | 01-Dec-2026 | CWAR report date (set for every updated project) |
| S | WAS1-02-002S | BF | Original Baseline Plan (%) | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BG | Revised/Recovery Plan (%) | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BH | Actual (%) | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CO | Original Physical  Plan % | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CP | Revised Physical  Plan % | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CQ | Physical Actual % | 59.36% | 57.27% | PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
