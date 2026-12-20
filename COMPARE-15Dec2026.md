# CWAR comparison — automated vs manual

- Automated: **CWAR-15Dec2026-R01.xlsx** (report date 15-Dec-2026)
- Manual: **CWAR-15Dec2026-manual.xlsx** (report date 15-Dec-2026)
- Checked 702 cells (27 weekly columns × 26 projects; S = supervision contract from the financial file): **602 match (85.8%)**, **100 differ**.
- Tolerance: 0.05 percentage points for %, 1 SAR for amounts, same day for dates.

## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 5 / 26 |
| AE | Count of Invoices Submitted | 6 / 26 |
| AF | Last "Invoice Period" Date | 5 / 26 |
| AG | Count of Invoices Approved | 5 / 26 |
| AH | Count of Invoices Paid | 4 / 26 |
| AJ | Date Last Invoice Paid | 2 / 26 |
| AK | Value of Last Invoice Paid | 6 / 26 |
| AL | Value of Invoices Submitted | 3 / 26 |
| AM | Value of Invoices Approved | 1 / 26 |
| AN | Value of Invoices Paid | 1 / 26 |
| AY | Forecast / IHO Date | 2 / 26 |
| BC | Data Date | 6 / 26 |
| BF | Original Baseline Plan (%) | 5 / 26 |
| BG | Revised/Recovery Plan (%) | 4 / 26 |
| BH | Actual (%) | 4 / 26 |
| CD | Plan Manpower at Site | 12 / 26 |
| CE | Actual Total Manpower at Site | 3 / 26 |
| CG | Total Manhours Worked | 2 / 26 |
| CH | Safe Manhours | 2 / 26 |
| CI | Safety Score | 1 / 26 |
| CJ | Safety NCRs Issued (Nos.) | 1 / 26 |
| CK | Quality Score | 1 / 26 |
| CL | Quality NCRs Issued (Nos.) | 4 / 26 |
| CO | Original Physical  Plan % | 5 / 26 |
| CP | Revised Physical  Plan % | 5 / 26 |
| CQ | Physical Actual % | 5 / 26 |

## Differences

Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.

| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |
|---|---|---|---|---|---|---|
| 01 | RDH4-02-002 | CD | Plan Manpower at Site | 440 | 44 | kept from CWAR-08Dec2026-manual.xlsx: RDH4-02-002-WPR #54 - 14-12-2026.xlsx DB!CU4 is 0 |
| 01 | RDH4-02-002 | CL | Quality NCRs Issued (Nos.) | 80 | 64 | kept from CWAR-08Dec2026-manual.xlsx: RDH4-02-002-WPR #54 - 14-12-2026.xlsx DB!BD4 = 64 is lower than the base CWAR 80, and this is a running total |
| 02 | JDH3-02-009 | AD | Total FIR Approved Value (SAR) | 289,631,541.35 | 311,611,960.19 | WPR.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 02 | JDH3-02-009 | AL | Value of Invoices Submitted | 289,631,541.35 | 280,450,762.43 | WPR.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 15-Mar-2028 | 21-Mar-2028 | WPR.xlsx → DB!T4 |
| 02 | JDH3-02-009 | BF | Original Baseline Plan (%) | 60.02% | 75.56% | same as BG: WPR.xlsx → DB!AD4 |
| 02 | JDH3-02-009 | CD | Plan Manpower at Site | 170 | 190 | kept from CWAR-08Dec2026-manual.xlsx: WPR.xlsx DB!CU4 is 0 |
| 02 | JDH3-02-009 | CE | Actual Total Manpower at Site | 794 | 291 | kept from CWAR-08Dec2026-manual.xlsx: WPR.xlsx DB!CS4 + DB!CV4 = 2,858.16 is not a whole number, so it is not a head count |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,174,956 | 2,191,696 | kept from CWAR-08Dec2026-manual.xlsx: WPR.xlsx DB!EV4 = 130,820 is lower than the base CWAR 2,174,956, and this is a running total |
| 02 | JDH3-02-009 | CJ | Safety NCRs Issued (Nos.) | 147 | 159 | kept from CWAR-08Dec2026-manual.xlsx: not in the contractor WPR: the script never changes it (manual column) |
| 03 | KHJ1-02-007 | CD | Plan Manpower at Site | 269 | 299 | KHJ1-02-007_WPR53_2026-12-14.xlsx → DB!CU4 |
| 05 | DAM3-02-007 | AE | Count of Invoices Submitted | 22 | 21 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!CD4 |
| 05 | DAM3-02-007 | CD | Plan Manpower at Site | 491 | 500 | 00.DAM3-02-007-WPR-101-15-12-2026.xlsx → DB!CU4 |
| 06 | DAM2-02-009 | AD | Total FIR Approved Value (SAR) | 105,246,990.56 | 108,202,008.51 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 21-Nov-2026 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | AY | Forecast / IHO Date | 27-Mar-2027 | 10-Mar-2027 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | BC | Data Date | 08-Dec-2026 | 15-Dec-2026 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | BF | Original Baseline Plan (%) | 96.85% | 98.38% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | BG | Revised/Recovery Plan (%) | 96.85% | 98.38% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | BH | Actual (%) | 65.89% | 67.07% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CD | Plan Manpower at Site | 624 | 626 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CE | Actual Total Manpower at Site | 631 | 632 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CL | Quality NCRs Issued (Nos.) | 53 | 64 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CO | Original Physical  Plan % | 97.90% | 99.68% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CP | Revised Physical  Plan % | 97.90% | 99.68% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 06 | DAM2-02-009 | CQ | Physical Actual % | 77.94% | 80.76% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 41,934,424.62 | 42,452,507.98 | SUD1-02-011 WPR 37-14-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 07 | SUD1-02-011 | CD | Plan Manpower at Site | 279 | 301 | SUD1-02-011 WPR 37-14-12-2026.xlsx → DB!CU4 |
| 07 | SUD1-02-011 | CK | Quality Score | 97.90% | 91.00% | SUD1-02-011 WPR 37-14-12-2026.xlsx → Weekly Progress Report!Z3 (next to "Quality Score") |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 568,690 | 585,586 | 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx → HSE-Stat !F4 |
| 08 | JDH1-02-003 | CL | Quality NCRs Issued (Nos.) | 19 | 20 | kept from CWAR-08Dec2026-manual.xlsx: 00. JDH1-02-003 -ENJ-WPR-056-15-12-2026.xlsx has no value at DB!BD4 |
| 09 | TAB1-02-003 | AG | Count of Invoices Approved | 17 | 16 | WPR 14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 15 | 14 | WPR 14-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| 09 | TAB1-02-003 | AK | Value of Last Invoice Paid | 4,647,428 | 4,647,436.40 | WPR 14-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| 09 | TAB1-02-003 | CD | Plan Manpower at Site | 149 | 177 | WPR 14-12-2026.xlsx → DB!CU4 |
| 10 | DAM3-02-008 | AF | Last "Invoice Period" Date | 30-Sep-2026 | 31-Oct-2026 | kept from CWAR-08Dec2026-manual.xlsx: 00.DAM3-02-008-WPR 12-15-202601.xlsx has no value at DB!CN4 |
| 10 | DAM3-02-008 | AG | Count of Invoices Approved | 14 | 15 | kept from CWAR-08Dec2026-manual.xlsx: no running total of the 00.DAM3-02-008-WPR 12-15-202601.xlsx Invoice Log (Gross Value, column F) equals AM = 68,456,866.38 (totals: 1: 23,377,608, 2: 24,714,990, 3: 27,462,570, 4: 33,719,944, 5: 38,917,954, 6: 43,991,719, 7: 48,805,707, 8: 57,208,983, 9: 61,047,922, 10: 66,243,255, 11: 73,215,213, 12: 79,543,167, 13: 84,027,454, 14: 86,644,559, 15: 88,518,738, 16: 91,834,474, 17: 183,668,948) |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 2,617,105.42 | 2,969,162.27 | 00.DAM3-02-008-WPR 12-15-202601.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| 11 | DAM3-05-011 | AF | Last "Invoice Period" Date | 15-Nov-2026 | 30-Nov-2026 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | BC | Data Date | 08-Dec-2026 | 15-Dec-2026 | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 86.71% | 88.96% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 86.71% | 88.96% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | BH | Actual (%) | 91.52% | 92.41% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | CO | Original Physical  Plan % | 90.24% | 92.22% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | CP | Revised Physical  Plan % | 90.24% | 92.22% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 11 | DAM3-05-011 | CQ | Physical Actual % | 92.26% | 92.79% | kept from CWAR-08Dec2026-manual.xlsx: no readable WPR (Excel with DB / Weekly Progress Report sheet) in the W12 folder |
| 13 | DAMT-02-001 | AE | Count of Invoices Submitted | 14 | 4 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!CD4 |
| 13 | DAMT-02-001 | CD | Plan Manpower at Site | 84 | 93 | DAMT-01-002_WPR44_15-12-2026.xlsx → DB!CU4 |
| 13 | DAMT-02-001 | CL | Quality NCRs Issued (Nos.) | 45 | 28 | kept from CWAR-08Dec2026-manual.xlsx: DAMT-01-002_WPR44_15-12-2026.xlsx DB!BD4 = 28 is lower than the base CWAR 45, and this is a running total |
| 14 | MKH2-02-003 | AE | Count of Invoices Submitted | 8 | 9 | kept from CWAR-08Dec2026-manual.xlsx: 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx DB!CD4 is 0 |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 7 | 6 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| 14 | MKH2-02-003 | CD | Plan Manpower at Site | 105 | 117 | 00. MKH2-02-003-ENJ-WPR-044-15-12-2026.xlsx → DB!CU4 |
| 15 | MKH2-02-004 | AE | Count of Invoices Submitted | 4 | 5 | kept from CWAR-08Dec2026-manual.xlsx: 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx DB!CD4 is 0 |
| 15 | MKH2-02-004 | AF | Last "Invoice Period" Date | 03-Nov-2026 | 01-Dec-2026 | kept from CWAR-08Dec2026-manual.xlsx: 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx has no value at DB!CN4 (datetime.time(0, 0)) |
| 15 | MKH2-02-004 | CD | Plan Manpower at Site | 15 | 28 | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!CU4 |
| 15 | MKH2-02-004 | CO | Original Physical  Plan % | 65.81% | 61.41% | same as CP: 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AF4 |
| 15 | MKH2-02-004 | CP | Revised Physical  Plan % | 65.81% | 61.41% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AF4 |
| 15 | MKH2-02-004 | CQ | Physical Actual % | 72.60% | 69.36% | 00. MKH2-02-004-ENJ-WPR-025-15-12-2026.xlsx → DB!AG4 |
| 16 | SUD1-05-018 | CE | Actual Total Manpower at Site | 86 | 67 | SUD1-05-018 WPR 28 -14-12-2026.xlsx → DB!CS4 + DB!CV4 |
| 17 | MLTX-02-003 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 28-Nov-2026 | kept from CWAR-08Dec2026-manual.xlsx: MLTX-02-003-WPR 2026-Dec-13.xlsx has no value at DB!CN4 |
| 17 | MLTX-02-003 | AG | Count of Invoices Approved | 4 | 5 | kept from CWAR-08Dec2026-manual.xlsx: no running total of the MLTX-02-003-WPR 2026-Dec-13.xlsx Invoice Log (Gross Value, column F) equals AM = 8,478,857.97 (totals: 1: 2,317,493, 2: 3,357,105, 3: 4,244,771, 4: 5,680,164, 5: 7,170,262, 6: 14,340,523) |
| 17 | MLTX-02-003 | AK | Value of Last Invoice Paid | 887,665.44 | 1,039,611.99 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| 17 | MLTX-02-003 | AL | Value of Invoices Submitted | 7,170,261.68 | 8,478,857.97 | MLTX-02-003-WPR 2026-Dec-13.xlsx → Weekly Progress Report!S4 (next to "Submitted Invoices (Gross Value)") |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 6,741,120.00 | 9,061,012.82 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) |
| 18 | MLTX-02-004 | CD | Plan Manpower at Site | 19 | 169 | 00. MLTX-02-004-WPR-33-15-12-2026.xlsx → DB!CU4 |
| 19 | MLTX-02-005 | CD | Plan Manpower at Site | 90 | 109 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!CU4 |
| 19 | MLTX-02-005 | CG | Total Manhours Worked | 56,620 | 55,661 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!EU4 |
| 19 | MLTX-02-005 | CH | Safe Manhours | 56,620 | 55,661 | MLTX-02-005_WPR33-15-12-26.xlsx → DB!EV4 |
| 19 | MLTX-02-005 | CI | Safety Score | 88.04% | 87.54% | MLTX-02-005_WPR33-15-12-26.xlsx → Weekly Progress Report!Z5 (next to "Safety Score") |
| 20 | JDH3-02-011 | AJ | Date Last Invoice Paid | 02-Sep-2026 | 05-Jul-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = JDH3-02-011, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AD | Total FIR Approved Value (SAR) | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AE | Count of Invoices Submitted | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AG | Count of Invoices Approved | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AH | Count of Invoices Paid | 25 | 22 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| S | MLTX-01-100 | AJ | Date Last Invoice Paid | 08-Dec-2026 | 24-Aug-2026 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AK | Value of Last Invoice Paid | 796,259.17 | 1,118,864.69 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-01-100 | AL | Value of Invoices Submitted | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AM | Value of Invoices Approved | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AN | Value of Invoices Paid | 26,506,223.99 | 23,500,017.79 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| S | MLTX-01-100 | BC | Data Date | 15-Dec-2026 | 17-Dec-2026 | CWAR report date (set for every updated project) |
| S | MLTX-01-100 | BF | Original Baseline Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BG | Revised/Recovery Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BH | Actual (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CO | Original Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CP | Revised Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CQ | Physical Actual % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-113 | BC | Data Date | 08-Dec-2026 | 15-Dec-2026 | kept from CWAR-08Dec2026-manual.xlsx: nothing changed in the financial file |
| S | MLTX-07-006 | AK | Value of Last Invoice Paid | 6,074,716.67 | 6,379,716.68 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-07-006 | BC | Data Date | 15-Dec-2026 | 08-Dec-2026 | CWAR report date (set for every updated project) |
| S | ORG1-06-005 | BC | Data Date | 08-Dec-2026 | 15-Dec-2026 | kept from CWAR-08Dec2026-manual.xlsx: nothing changed in the financial file |
| S | ORG1-06-006 | AK | Value of Last Invoice Paid | 1,083,603.33 | 1,126,420 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | WAS1-02-002S | AE | Count of Invoices Submitted | 30 | 29 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| S | WAS1-02-002S | AG | Count of Invoices Approved | 30 | 29 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice |
| S | WAS1-02-002S | AH | Count of Invoices Paid | 29 | 28 | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Last_invoice − 1 |
| S | WAS1-02-002S | BF | Original Baseline Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BG | Revised/Recovery Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BH | Actual (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CO | Original Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CP | Revised Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CQ | Physical Actual % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 17-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
