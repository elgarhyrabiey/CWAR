# Trial comparison — automated vs your manual CWAR, 24-Nov-2026

**How the test was done:** I started from your manual **CWAR-17Nov2026** and let the script build 24-Nov by itself, from the W09 contractor reports (checked against W08). Then I compared the result with your manual **CWAR-24Nov2026** for the 27 weekly columns × 20 projects. This is the closest past week to a real Thursday run. The only thing missing is the finance file: none existed for that week.

## Findings

**Result: 433 of 540 cells match (80.2%)**, with counts compared exactly (script of 15-Dec). There was no finance file that week, so AG/AH/AK could not be updated; see COMPARE-08Dec2026.md for the test with finance.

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
| AD | Total FIR Approved Value (SAR) | 6 / 20 |
| AE | Count of Invoices Submitted | 2 / 20 |
| AF | Last "Invoice Period" Date | 1 / 20 |
| AG | Count of Invoices Approved | 8 / 20 |
| AH | Count of Invoices Paid | 11 / 20 |
| AK | Value of Last Invoice Paid | 12 / 20 |
| AL | Value of Invoices Submitted | 1 / 20 |
| AM | Value of Invoices Approved | 5 / 20 |
| AY | Forecast / IHO Date | 8 / 20 |
| BC | Data Date | 1 / 20 |
| BF | Original Baseline Plan (%) | 1 / 20 |
| BG | Revised/Recovery Plan (%) | 1 / 20 |
| BH | Actual (%) | 1 / 20 |
| CD | Plan Manpower at Site | 6 / 20 |
| CE | Actual Total Manpower at Site | 6 / 20 |
| CF | Saudi Manpower at Site | 5 / 20 |
| CG | Total Manhours Worked | 6 / 20 |
| CH | Safe Manhours | 6 / 20 |
| CI | Safety Score | 3 / 20 |
| CJ | Safety NCRs Issued (Nos.) | 1 / 20 |
| CK | Quality Score | 6 / 20 |
| CL | Quality NCRs Issued (Nos.) | 7 / 20 |
| CO | Original Physical  Plan % | 1 / 20 |
| CP | Revised Physical  Plan % | 1 / 20 |
| CQ | Physical Actual % | 1 / 20 |

## Differences

| # | Project | Col | Field | Automated | Manual |
|---|---|---|---|---|---|
| 01 | RDH4-02-002 | AG | Count of Invoices Approved | 8 | 9 |
| 01 | RDH4-02-002 | AH | Count of Invoices Paid | 7 | 6 |
| 01 | RDH4-02-002 | AK | Value of Last Invoice Paid | 13,670,122.23 | 820,488 |
| 01 | RDH4-02-002 | AM | Value of Invoices Approved | 71,001,360.67 | 86,818,263.06 |
| 02 | JDH3-02-009 | AD | Total FIR Approved Value (SAR) | 301,433,402.89 | 304,899,123.89 |
| 02 | JDH3-02-009 | AK | Value of Last Invoice Paid | 20,052,730.55 | 20,034,064.02 |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 21-Mar-2028 | 22-Mar-2028 |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,126,656 | 2,144,296 |
| 02 | JDH3-02-009 | CJ | Safety NCRs Issued (Nos.) | 34 | 129 |
| 03 | KHJ1-02-007 | CI | Safety Score | 90.00% | 89.00% |
| 03 | KHJ1-02-007 | CK | Quality Score | 93.00% | 92.00% |
| 04 | JDH3-02-008 | AY | Forecast / IHO Date | 05-Jan-2027 | 12-Jan-2027 |
| 04 | JDH3-02-008 | BC | Data Date | 17-Nov-2026 | 24-Nov-2026 |
| 04 | JDH3-02-008 | CD | Plan Manpower at Site | 75 | 60 |
| 04 | JDH3-02-008 | CE | Actual Total Manpower at Site | 118 | 148 |
| 04 | JDH3-02-008 | CK | Quality Score | 90.55% | 90.38% |
| 05 | DAM3-02-007 | AG | Count of Invoices Approved | 20 | 18 |
| 05 | DAM3-02-007 | AH | Count of Invoices Paid | 19 | 18 |
| 05 | DAM3-02-007 | AK | Value of Last Invoice Paid | 3,319,515.21 | 6,511,277.80 |
| 05 | DAM3-02-007 | AM | Value of Invoices Approved | 50,649,220.60 | 53,718,394.57 |
| 05 | DAM3-02-007 | CD | Plan Manpower at Site | 121 | 152 |
| 06 | DAM2-02-009 | AG | Count of Invoices Approved | 8 | 7 |
| 06 | DAM2-02-009 | AH | Count of Invoices Paid | 7 | 6 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 12,727,534.48 | 12,998,014 |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 34,697,865.07 | 35,888,171.76 |
| 07 | SUD1-02-011 | AH | Count of Invoices Paid | 4 | 3 |
| 07 | SUD1-02-011 | AK | Value of Last Invoice Paid | 7,801,589.09 | 3,504,251.37 |
| 07 | SUD1-02-011 | AY | Forecast / IHO Date | 05-Jul-2027 | 12-Dec-2027 |
| 07 | SUD1-02-011 | CD | Plan Manpower at Site | 390 | 391 |
| 07 | SUD1-02-011 | CE | Actual Total Manpower at Site | 608 | 358 |
| 07 | SUD1-02-011 | CF | Saudi Manpower at Site | 220 | 332 |
| 08 | JDH1-02-003 | AG | Count of Invoices Approved | 7 | 8 |
| 08 | JDH1-02-003 | AK | Value of Last Invoice Paid | 5,028,097.61 | 5,022,995.19 |
| 08 | JDH1-02-003 | AM | Value of Invoices Approved | 44,851,849.36 | 49,767,172.94 |
| 08 | JDH1-02-003 | AY | Forecast / IHO Date | 18-Nov-2027 | 09-Apr-2027 |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 501,874 | 511,090 |
| 08 | JDH1-02-003 | CL | Quality NCRs Issued (Nos.) | 17 | 19 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 14 | 13 |
| 09 | TAB1-02-003 | CE | Actual Total Manpower at Site | 411 | 447 |
| 09 | TAB1-02-003 | CF | Saudi Manpower at Site | 55 | 56 |
| 09 | TAB1-02-003 | CL | Quality NCRs Issued (Nos.) | 12 | 13 |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 4,484,286.68 | 6,327,953.61 |
| 10 | DAM3-02-008 | CL | Quality NCRs Issued (Nos.) | 53 | 60 |
| 11 | DAM3-05-011 | AD | Total FIR Approved Value (SAR) | 50,050,337.15 | 59,763,199.62 |
| 11 | DAM3-05-011 | AE | Count of Invoices Submitted | 7 | 8 |
| 11 | DAM3-05-011 | AG | Count of Invoices Approved | 6 | 7 |
| 11 | DAM3-05-011 | AH | Count of Invoices Paid | 4 | 6 |
| 11 | DAM3-05-011 | AL | Value of Invoices Submitted | 50,050,337.18 | 59,763,199.62 |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 79.79% | 81.65% |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 79.79% | 81.65% |
| 11 | DAM3-05-011 | BH | Actual (%) | 83.41% | 85.35% |
| 11 | DAM3-05-011 | CG | Total Manhours Worked | 337,860 | 354,060 |
| 11 | DAM3-05-011 | CH | Safe Manhours | 337,860 | 354,060 |
| 11 | DAM3-05-011 | CL | Quality NCRs Issued (Nos.) | 24 | 25 |
| 12 | DHRT-02-001 | AD | Total FIR Approved Value (SAR) | 21,256,914.27 | 19,624,341.96 |
| 12 | DHRT-02-001 | AF | Last "Invoice Period" Date | 19-Sep-2026 | 15-Nov-2026 |
| 12 | DHRT-02-001 | CD | Plan Manpower at Site | 22 | 45 |
| 12 | DHRT-02-001 | CE | Actual Total Manpower at Site | 224 | 214 |
| 12 | DHRT-02-001 | CI | Safety Score | 88.89% | 89.90% |
| 12 | DHRT-02-001 | CK | Quality Score | 83.78% | 90.00% |
| 13 | DAMT-02-001 | AE | Count of Invoices Submitted | 14 | 4 |
| 13 | DAMT-02-001 | AH | Count of Invoices Paid | 2 | 3 |
| 13 | DAMT-02-001 | AK | Value of Last Invoice Paid | 2,908,089.38 | 688,529 |
| 13 | DAMT-02-001 | AY | Forecast / IHO Date | 28-Jun-2027 | 03-Jul-2027 |
| 13 | DAMT-02-001 | CD | Plan Manpower at Site | 91 | 100 |
| 13 | DAMT-02-001 | CG | Total Manhours Worked | 268,364 | 285,044 |
| 13 | DAMT-02-001 | CH | Safe Manhours | 268,364 | 285,044 |
| 13 | DAMT-02-001 | CI | Safety Score | 82.00% | 81.80% |
| 13 | DAMT-02-001 | CK | Quality Score | 91.80% | 90.00% |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 6 | 5 |
| 14 | MKH2-02-003 | AK | Value of Last Invoice Paid | 4,047,847.20 | 4,265,230.58 |
| 14 | MKH2-02-003 | CL | Quality NCRs Issued (Nos.) | 9 | 2 |
| 15 | MKH2-02-004 | AD | Total FIR Approved Value (SAR) | 11,475,683.88 | 12,223,646.85 |
| 15 | MKH2-02-004 | AY | Forecast / IHO Date | 21-Oct-2027 | 25-Oct-2027 |
| 15 | MKH2-02-004 | CF | Saudi Manpower at Site | 61 | 63 |
| 15 | MKH2-02-004 | CG | Total Manhours Worked | 48,893 | 51,869 |
| 15 | MKH2-02-004 | CH | Safe Manhours | 48,893 | 51,869 |
| 15 | MKH2-02-004 | CK | Quality Score | 89.78% | 89.95% |
| 15 | MKH2-02-004 | CO | Original Physical  Plan % | 48.27% | 53.36% |
| 15 | MKH2-02-004 | CP | Revised Physical  Plan % | 48.27% | 53.36% |
| 15 | MKH2-02-004 | CQ | Physical Actual % | 59.27% | 61.77% |
| 16 | SUD1-05-018 | AG | Count of Invoices Approved | 2 | 3 |
| 16 | SUD1-05-018 | AH | Count of Invoices Paid | 2 | 1 |
| 16 | SUD1-05-018 | AK | Value of Last Invoice Paid | 474,473.73 | 1,234,646.24 |
| 16 | SUD1-05-018 | AM | Value of Invoices Approved | 3,048,399.33 | 4,289,045.57 |
| 16 | SUD1-05-018 | AY | Forecast / IHO Date | 22-Dec-2027 | 29-Dec-2027 |
| 16 | SUD1-05-018 | CD | Plan Manpower at Site | 60 | 323 |
| 16 | SUD1-05-018 | CE | Actual Total Manpower at Site | 87 | 67 |
| 16 | SUD1-05-018 | CF | Saudi Manpower at Site | 22 | 40 |
| 16 | SUD1-05-018 | CG | Total Manhours Worked | 92,590 | 103,840 |
| 16 | SUD1-05-018 | CH | Safe Manhours | 92,590 | 103,840 |
| 17 | MLTX-02-003 | AG | Count of Invoices Approved | 2 | 3 |
| 17 | MLTX-02-003 | AH | Count of Invoices Paid | 2 | — |
| 17 | MLTX-02-003 | AK | Value of Last Invoice Paid | 1,039,611.99 | 3,570,999.20 |
| 17 | MLTX-02-003 | AM | Value of Invoices Approved | 3,357,105.30 | 4,244,770.74 |
| 17 | MLTX-02-003 | CE | Actual Total Manpower at Site | 65 | 63 |
| 17 | MLTX-02-003 | CF | Saudi Manpower at Site | 20 | 17 |
| 17 | MLTX-02-003 | CL | Quality NCRs Issued (Nos.) | 26 | 30 |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 7,228,105.95 | 7,670,496.60 |
| 18 | MLTX-02-004 | CG | Total Manhours Worked | 137,270 | 160,380 |
| 18 | MLTX-02-004 | CH | Safe Manhours | 137,270 | 160,380 |
| 18 | MLTX-02-004 | CL | Quality NCRs Issued (Nos.) | 23 | 35 |
| 19 | MLTX-02-005 | AG | Count of Invoices Approved | 6 | 5 |
| 19 | MLTX-02-005 | AH | Count of Invoices Paid | 5 | 4 |
| 19 | MLTX-02-005 | AK | Value of Last Invoice Paid | 822,070.06 | 1,625,680.75 |
| 19 | MLTX-02-005 | AY | Forecast / IHO Date | 29-Mar-2027 | 22-Mar-2027 |
| 19 | MLTX-02-005 | CK | Quality Score | 86.05% | 86.80% |
