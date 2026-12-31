# CWAR comparison — automated vs manual

- Automated: **CWAR-29Dec2026-automatic-R02.xlsx** (report date 29-Dec-2026)
- Manual: **CWAR-29Dec2026-manual.xlsx** (report date 29-Dec-2026)
- Checked 702 cells (27 weekly columns × 26 projects; S = supervision contract from the financial file): **633 match (90.2%)**, **69 differ**.
- Tolerance: 0.05 percentage points for %, 1 SAR for amounts, same day for dates.
- Excel: **COMPARE-29Dec2026.xlsx**, sheets Summary (by column and by project), Differences, and All cells (every checked cell, ✓ / ✗); values lower than last week are marked ⚠.

## Findings

**633 of 702 cells match (90.2%).** No W14 finance file was in `main files/2-Portfolio financial performance/W14 - 31-Dec-2026/`, so the automated file used the latest one (23-12-2026).

| Cause | Cells | Projects |
|---|---|---|
| Supervision: the automated file has the 23-12-2026 finance values, the manual has older values (no W14 finance file) | 31 | MLTX-01-100 (16), MLTX-07-006 (8), WAS1-02-002S (6), ORG1-06-006 AK (1) |
| Invoice count / last invoice (AE, AF, AG, AH, AK): the manual counts differ from the WPR Invoice Log by 1, or uses another invoice | 15 | DAM2-02-009, SUD1-02-011, TAB1-02-003, DAM3-02-008, MKH2-02-003, SUD1-05-018 |
| AD (FIR approved): the automated file uses the WPR "Submitted Invoices"; the manual has a higher FIR value from a source not in the WPR | 6 | JDH3-02-009, SUD1-02-011, MKH2-02-003, MKH2-02-004, SUD1-05-018, MLTX-02-004 |
| DAM3-05-011: BG/BH 93.20/95.15, forecast, manpower are not in the W14 files (the PowerPoint gives 95.46/95.88, which match CP/CQ) | 6 | DAM3-05-011 |
| A cumulative value went down in the WPR; the manual kept a higher value | 5 | DAM3-02-007 CL, JDH1-02-003 CG/CH, TAB1-02-003 CL, DAM3-02-008 CL |
| JDH3-02-009 manpower table in decimals (4,621.82 / 3,704.05 / 216.84): not head counts, kept | 3 | JDH3-02-009 CD/CE/CF |
| AL (submitted invoices): the manual has another value | 2 | JDH3-02-009, MLTX-02-005 |
| Manual typo: forecast year 2026 instead of 2027 (WPR DB!T4 = 03-Sep-2027) | 1 | TAB1-02-003 AY |

Script changes this week (W12 and W13 re-checked: W12 626 → 628, W13 606 → 621, no week got worse):
- DAM3-05-011: total and safe manhours (CG/CH) from the PowerPoint safety slide "عدد ساعات العمل بدون إصابة".
- Supervision contracts: BC is set to the report date every week, as in the manual, even when the finance row did not change.
- Plan manpower (CD) is not written when the WPR manpower table is in decimals (JDH3-02-009: 4,621.82 was written as 4,622; your CWAR has 462).

## 3-week trial (automated vs manual, same base each week)

| Week | Report date | Match |
|---|---|---|
| W12 | 15-Dec-2026 | 628 / 702 (89.5%) |
| W13 | 22-Dec-2026 | 621 / 702 (88.5%) |
| W14 | 29-Dec-2026 | 633 / 702 (90.2%) |

The progress %, manpower, safety and quality columns match almost everywhere. Most differences are values whose source is not in the contractor files: the FIR value (AD), the invoice counts and last invoice (AE/AG/AH/AK), and the finance values when the week's finance file is missing.

## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 7 / 26 |
| AE | Count of Invoices Submitted | 2 / 26 |
| AF | Last "Invoice Period" Date | 3 / 26 |
| AG | Count of Invoices Approved | 4 / 26 |
| AH | Count of Invoices Paid | 5 / 26 |
| AJ | Date Last Invoice Paid | 1 / 26 |
| AK | Value of Last Invoice Paid | 8 / 26 |
| AL | Value of Invoices Submitted | 3 / 26 |
| AM | Value of Invoices Approved | 1 / 26 |
| AN | Value of Invoices Paid | 1 / 26 |
| AY | Forecast / IHO Date | 2 / 26 |
| BC | Data Date | 1 / 26 |
| BF | Original Baseline Plan (%) | 4 / 26 |
| BG | Revised/Recovery Plan (%) | 4 / 26 |
| BH | Actual (%) | 4 / 26 |
| CD | Plan Manpower at Site | 1 / 26 |
| CE | Actual Total Manpower at Site | 2 / 26 |
| CF | Saudi Manpower at Site | 2 / 26 |
| CG | Total Manhours Worked | 1 / 26 |
| CH | Safe Manhours | 1 / 26 |
| CL | Quality NCRs Issued (Nos.) | 3 / 26 |
| CO | Original Physical  Plan % | 3 / 26 |
| CP | Revised Physical  Plan % | 3 / 26 |
| CQ | Physical Actual % | 3 / 26 |

## Differences

Every difference with **where the automated value comes from** (file → sheet!cell), or why the script kept the value of the base CWAR.

| # | Project | Col | Field | Automated | Manual | Where the automated value comes from |
|---|---|---|---|---|---|---|
| 02 | JDH3-02-009 | AD | Total FIR Approved Value (SAR) | 289,631,541.35 | 324,160,412.86 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (320,524,046.19 → 289,631,541.35): not normal, please check |
| 02 | JDH3-02-009 | AL | Value of Invoices Submitted | 289,631,541.35 | 280,450,762.43 | JDH3-02-009-WPR.87 28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| 02 | JDH3-02-009 | CD | Plan Manpower at Site | 453 | 462 | kept from CWAR-22Dec2026-manual.xlsx: JDH3-02-009-WPR.87 28-12-2026.xlsx Weekly Progress Report!T90 (under "Total Plan") = 4,621.82 and the actual manpower are not whole numbers, so they are not head counts |
| 02 | JDH3-02-009 | CE | Actual Total Manpower at Site | 337 | 370 | kept from CWAR-22Dec2026-manual.xlsx: JDH3-02-009-WPR.87 28-12-2026.xlsx DB!CS4 + DB!CV4 = 3,704.05 is not a whole number, so it is not a head count |
| 02 | JDH3-02-009 | CF | Saudi Manpower at Site | 108 | 216 | kept from CWAR-22Dec2026-manual.xlsx: JDH3-02-009-WPR.87 28-12-2026.xlsx DB!CX4 = 216.84 is not a whole number, so it is not a head count |
| 05 | DAM3-02-007 | CL | Quality NCRs Issued (Nos.) | 39 | 47 | 00.DAM3-02-007-WPR-103-29-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (47 → 39): not normal, please check |
| 06 | DAM2-02-009 | AG | Count of Invoices Approved | 9 | 8 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..9 add up to AM = 84,733,168.97 |
| 06 | DAM2-02-009 | AH | Count of Invoices Paid | 8 | 7 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..8 add up to AN = 74,722,891.39 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 11,833,217.19 | 12,998,014 | 1. DAM2-02-09-SAJ-TS9-1-DCM-WPR Dec. 29, 2026.xlsx → Invoice Log!F16: Gross Value of invoice #8 (invoice number = AH 8) |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 41,934,424.62 | 43,915,181.94 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (43,220,450.18 → 41,934,424.62): not normal, please check |
| 07 | SUD1-02-011 | AG | Count of Invoices Approved | 6 | 5 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..6 add up to AM = 41,934,424.68 |
| 07 | SUD1-02-011 | AH | Count of Invoices Paid | 5 | 4 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..5 add up to AN = 34,697,865.08 |
| 07 | SUD1-02-011 | AK | Value of Last Invoice Paid | 10,122,462.60 | 7,801,589.09 | SUD1-02-011 WPR 39-28-12-2026.xlsx → Invoice Log!F13: Gross Value of invoice #5 (invoice number = AH 5) |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 594,034 | 602,482 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (602,482 → 594,034): not normal, please check |
| 08 | JDH1-02-003 | CH | Safe Manhours | 594,034 | 602,482 | 00. JDH1-02-003 -ENJ-WPR-058-29-12-2026.xlsx → HSE-Stat!G4 (Total Hours Worked, Cumulative) ⚠ LOWER than last week (602,482 → 594,034): not normal, please check |
| 09 | TAB1-02-003 | AG | Count of Invoices Approved | 17 | 16 | WPR 28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..17 add up to AM = 55,125,871.64 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 15 | 14 | WPR 28-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..15 add up to AN = 50,860,096.83 |
| 09 | TAB1-02-003 | AK | Value of Last Invoice Paid | 4,647,428 | 4,647,436.40 | WPR 28-12-2026.xlsx → Invoice Log!F23: Gross Value of invoice #15 (invoice number = AH 15) |
| 09 | TAB1-02-003 | AY | Forecast / IHO Date | 03-Sep-2027 | 03-Sep-2026 | WPR 28-12-2026.xlsx → DB!T4 |
| 09 | TAB1-02-003 | CL | Quality NCRs Issued (Nos.) | 12 | 13 | WPR 28-12-2026.xlsx → Quality-Stat!C5 (NCR issued) ⚠ LOWER than last week (13 → 12): not normal, please check |
| 10 | DAM3-02-008 | AE | Count of Invoices Submitted | 15 | 16 | kept from CWAR-22Dec2026-manual.xlsx: 00.DAM3-02-008-WPR 12-27-2026.xlsx has no value at DB!CD4 |
| 10 | DAM3-02-008 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 30-Nov-2026 | kept from CWAR-22Dec2026-manual.xlsx: 00.DAM3-02-008-WPR 12-27-2026.xlsx has no value at DB!CN4 |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 2,617,105.42 | 2,969,162.27 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Invoice Log!F22: Gross Value of invoice #14 (invoice number = AH 14) |
| 10 | DAM3-02-008 | CL | Quality NCRs Issued (Nos.) | 64 | 63 | 00.DAM3-02-008-WPR 12-27-2026.xlsx → Quality-Stat!C5 (NCR issued) |
| 11 | DAM3-05-011 | AY | Forecast / IHO Date | 18-Feb-2027 | 09-Feb-2027 | kept from CWAR-22Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 90.93% | 93.20% | same as BG: kept |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 90.93% | 93.20% | kept from CWAR-22Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | BH | Actual (%) | 93.91% | 95.15% | kept from CWAR-22Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CE | Actual Total Manpower at Site | 281 | 272 | kept from CWAR-22Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 11 | DAM3-05-011 | CF | Saudi Manpower at Site | 51 | 45 | kept from CWAR-22Dec2026-manual.xlsx: this column was not read from the WPR for this project |
| 14 | MKH2-02-003 | AD | Total FIR Approved Value (SAR) | 41,808,665 | 47,950,443.81 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (46,936,586.43 → 41,808,665.00): not normal, please check |
| 14 | MKH2-02-003 | AF | Last "Invoice Period" Date | 25-Nov-2026 | 26-Oct-2026 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → DB!CN4 |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 7 | 6 | 00. MKH2-02-003-ENJ-WPR-046-29-12-2026.xlsx → Invoice Log (Gross Value, column F): invoices 1..7 add up to AN = 29,797,667.10 |
| 15 | MKH2-02-004 | AD | Total FIR Approved Value (SAR) | 10,330,796.93 | 14,272,907.05 | 00. MKH2-02-004-ENJ-WPR-027-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (13,401,307.05 → 10,330,796.93): not normal, please check |
| 16 | SUD1-05-018 | AD | Total FIR Approved Value (SAR) | 5,476,443.04 | 6,285,220.74 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (5,895,462.04 → 5,476,443.04): not normal, please check |
| 16 | SUD1-05-018 | AK | Value of Last Invoice Paid | 1,240,646.24 | 474,473.73 | SUD1-05-018 WPR 30 -28-12-2026.xlsx → Invoice Log!F11: Gross Value of invoice #3 (invoice number = AH 3) |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 9,183,670.21 | 11,977,213.64 | 00. MLTX-02-004-WPR-35-29-12-2026.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") = Submitted Invoices (AD can not be lower than invoiced value) ⚠ LOWER than last week (11,133,567.59 → 9,183,670.21): not normal, please check |
| 19 | MLTX-02-005 | AL | Value of Invoices Submitted | 9,632,525.15 | 7,776,444.49 | MLTX-02-005_WPR35-28-12-26.xlsx → Weekly Progress Report!S5 (next to "Submitted Invoices (Gross Value)") |
| S | MLTX-01-100 | AD | Total FIR Approved Value (SAR) | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AE | Count of Invoices Submitted | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AG | Count of Invoices Approved | 26 | 23 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice |
| S | MLTX-01-100 | AH | Count of Invoices Paid | 25 | 22 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Last_invoice − 1 |
| S | MLTX-01-100 | AJ | Date Last Invoice Paid | 08-Dec-2026 | 24-Aug-2026 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Date_Last_Invoice_Paid (dd-mm-yyyy; day/month corrected) |
| S | MLTX-01-100 | AK | Value of Last Invoice Paid | 796,259.17 | 1,118,864.69 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-01-100 | AL | Value of Invoices Submitted | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AM | Value of Invoices Approved | 27,302,483.16 | 24,618,882.51 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Executed_Work_Value |
| S | MLTX-01-100 | AN | Value of Invoices Paid | 26,506,223.99 | 23,500,017.79 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Value_of_Invoice_Paid |
| S | MLTX-01-100 | BC | Data Date | 29-Dec-2026 | 31-Dec-2026 | CWAR report date (set for every supervision contract) |
| S | MLTX-01-100 | BF | Original Baseline Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BG | Revised/Recovery Plan (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | BH | Actual (%) | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CO | Original Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CP | Revised Physical  Plan % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-01-100 | CQ | Physical Actual % | 45.50% | 39.17% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-01-100, column Financial_Progress_% |
| S | MLTX-07-006 | AF | Last "Invoice Period" Date | 30-Jun-2026 | 30-Nov-2026 | kept from CWAR-22Dec2026-manual.xlsx: supervision contract, this column is not in the financial file |
| S | MLTX-07-006 | AK | Value of Last Invoice Paid | 6,074,716.67 | 6,379,716.68 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | MLTX-07-006 | BF | Original Baseline Plan (%) | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | BG | Revised/Recovery Plan (%) | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | BH | Actual (%) | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CO | Original Physical  Plan % | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CP | Revised Physical  Plan % | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | MLTX-07-006 | CQ | Physical Actual % | 86.59% | 85.44% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = MLTX-07-006, column Financial_Progress_% ⚠ LOWER than last week (95.07% → 86.59%): not normal, please check |
| S | ORG1-06-006 | AK | Value of Last Invoice Paid | 1,083,603.33 | 1,126,420 | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = ORG1-06-006, column Executed_Work_Value − Value_of_Invoice_Paid |
| S | WAS1-02-002S | BF | Original Baseline Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BG | Revised/Recovery Plan (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | BH | Actual (%) | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CO | Original Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CP | Revised Physical  Plan % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
| S | WAS1-02-002S | CQ | Physical Actual % | 59.36% | 57.27% | PORTFOLIO FINANCIAL PERFORMANCE 23-12-2026.xlsx → Master Data, row Project_Code = WAS1-02-002S, column Financial_Progress_% |
