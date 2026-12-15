# Comparison — automated vs your manual CWAR, 08-Dec-2026

- **Automated:** CWAR-08Dec2026-R01.xlsx, built by the script from CWAR-24Nov2026 (the 01-Dec CWAR is not in the folders), the W11 contractor reports, and PORTFOLIO_FINANCIAL_PERFORMANCE_10-12-2026.
- **Manual:** your CWAR-08Dec2026-R00.xlsx.
- **Scope:** 27 weekly columns × 20 projects.

## Findings

**Result: 434 of 540 cells match (80.4%).** Counts (AE, AG, AH, manpower, NCRs) are now compared exactly; before, a difference of 1 was wrongly accepted.

| Group | Columns | Differ | Verdict |
|---|---|---|---|
| Progress | BF BG BH CO CP CQ BC | 16 of 140 | **15 of the 17 projects with a readable report match exactly** |
| Finance file | AM AN AJ | 2 of 60 | **97% match** with the Portfolio Financial Performance file |
| Forecast | AY | 6 of 20 | Contractor's forecast vs your date |
| Invoices / FIR | AD AE AF AG AH AK AL | see the table below | AK now matches when AH matches |
| Manpower | CD CE CF | 19 of 60 | **CD (plan manpower) differs in 13 projects**: your value is not the report's DB "planned labour" |
| HSE / Quality | CG–CL | 21 of 120 | Mostly 1–3 NCRs or a few manhours |

**What I changed in the script after this comparison**
- **Scores:** Safety Score and Quality Score now come from the report header (where yours come from), not the DB sheet.
- **Submitted invoices (AL):** now taken from the header's "Submitted Invoices (Gross Value)".
- **AD (FIR approved value):** now taken from the FIR Summary sheet, "Cum up To Date FIR" or "Total FIR Amount" (never the project budget). It now matches yours for KHJ1, DHRT, MLTX-02-005, MKH2-02-003 and MKH2-02-004.
- **AD is never below submitted invoices:** the approved FIR value can't be less than the invoiced value, so AD is now at least the "Submitted Invoices (Gross Value)". This fixed RDH4-02-002 (101,842,740.67) and MLTX-02-003.
- **New report layouts:** when last week's report doesn't contain a field, the script now takes this week's value as reported, instead of skipping it. It had wrongly skipped 13 correct values (KHJ1, MKH2-02-004, MLTX-02-004).

- **AK (value of last invoice paid) is back on:** it is the **Gross Value of invoice number AH** in the contractor's Invoice Log, using the "Invoice No." column. It now matches yours for RDH4, KHJ1, DAM3-02-007, SUD1-02-011, DHRT, DAMT, MKH2-02-004, SUD1-05-018, MLTX-02-003, MLTX-02-004 and MLTX-02-005.
  - It differs only where AH differs (JDH3-02-009, TAB1-02-003, DAM3-02-008, DAM3-05-011, MKH2-02-003), plus two cases:
  - **DAM2-02-009:** your AH is 7, but your AK (12,998,014) is invoice #4. Invoice #7 is 12,727,534.48. Please check.
  - **JDH1-02-003:** your AK (3,058,957.73) is not in the Invoice Log. Invoice #7 is 3,064,060.14.
- **AH can now go down** when the Invoice Log total matches the paid value at a lower invoice. DAMT-02-001 went 3 → 2, the same as yours, and it is listed under "Points to check".

**Progress differences**
- **JDH3-02-009:** the W11 schedule is only a .rar of .xer files, so there is no readable report. You have 59.69 / 62.70.
- **JDH3-02-008:** there is no folder in PROJECTS-. You have 100% complete.
- **DAM3-02-008 physical:** the W11 report says 95.75 / 76.71; you have 97.17 / 77.95.
- **DAM3-05-011 overall:** the report has no overall %. You have 86.71 / 91.52.

**Still manual or unclear:** CD (plan manpower), CJ (safety NCRs), and AD for DAM3-02-007, SUD1-02-011, JDH1, DAM3-02-008, DAM3-05-011, SUD1-05-018 and MLTX-02-004.

---
## By column

| Col | Field | Differ / checked |
|---|---|---|
| AD | Total FIR Approved Value (SAR) | 7 / 20 |
| AE | Count of Invoices Submitted | 6 / 20 |
| AF | Last "Invoice Period" Date | 5 / 20 |
| AG | Count of Invoices Approved | 4 / 20 |
| AH | Count of Invoices Paid | 5 / 20 |
| AJ | Date Last Invoice Paid | 1 / 20 |
| AK | Value of Last Invoice Paid | 7 / 20 |
| AL | Value of Invoices Submitted | 4 / 20 |
| AM | Value of Invoices Approved | 1 / 20 |
| AY | Forecast / IHO Date | 6 / 20 |
| BC | Data Date | 2 / 20 |
| BF | Original Baseline Plan (%) | 2 / 20 |
| BG | Revised/Recovery Plan (%) | 2 / 20 |
| BH | Actual (%) | 3 / 20 |
| CD | Plan Manpower at Site | 13 / 20 |
| CE | Actual Total Manpower at Site | 5 / 20 |
| CF | Saudi Manpower at Site | 4 / 20 |
| CG | Total Manhours Worked | 4 / 20 |
| CH | Safe Manhours | 4 / 20 |
| CI | Safety Score | 5 / 20 |
| CJ | Safety NCRs Issued (Nos.) | 1 / 20 |
| CK | Quality Score | 2 / 20 |
| CL | Quality NCRs Issued (Nos.) | 6 / 20 |
| CO | Original Physical  Plan % | 2 / 20 |
| CP | Revised Physical  Plan % | 2 / 20 |
| CQ | Physical Actual % | 3 / 20 |

## Differences

| # | Project | Col | Field | Automated | Manual |
|---|---|---|---|---|---|
| 01 | RDH4-02-002 | AF | Last "Invoice Period" Date | 30-Nov-2026 | 31-Oct-2026 |
| 02 | JDH3-02-009 | AE | Count of Invoices Submitted | 18 | 19 |
| 02 | JDH3-02-009 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 30-Nov-2026 |
| 02 | JDH3-02-009 | AG | Count of Invoices Approved | 18 | 19 |
| 02 | JDH3-02-009 | AH | Count of Invoices Paid | 17 | 18 |
| 02 | JDH3-02-009 | AK | Value of Last Invoice Paid | 20,034,064.02 | 5,033,041.45 |
| 02 | JDH3-02-009 | AL | Value of Invoices Submitted | 268,959,842.42 | 280,450,762.43 |
| 02 | JDH3-02-009 | AY | Forecast / IHO Date | 22-Mar-2028 | 19-Mar-2028 |
| 02 | JDH3-02-009 | BC | Data Date | 24-Nov-2026 | 08-Dec-2026 |
| 02 | JDH3-02-009 | BF | Original Baseline Plan (%) | 65.83% | 59.69% |
| 02 | JDH3-02-009 | BG | Revised/Recovery Plan (%) | 58.89% | 59.69% |
| 02 | JDH3-02-009 | BH | Actual (%) | 61.70% | 62.70% |
| 02 | JDH3-02-009 | CF | Saudi Manpower at Site | 51 | 108 |
| 02 | JDH3-02-009 | CG | Total Manhours Worked | 2,144,296 | 2,174,956 |
| 02 | JDH3-02-009 | CH | Safe Manhours | 2,144,296 | 2,174,956 |
| 02 | JDH3-02-009 | CI | Safety Score | 73.00% | 83.00% |
| 02 | JDH3-02-009 | CJ | Safety NCRs Issued (Nos.) | 129 | 147 |
| 02 | JDH3-02-009 | CK | Quality Score | 92.67% | 92.86% |
| 02 | JDH3-02-009 | CL | Quality NCRs Issued (Nos.) | 121 | 123 |
| 02 | JDH3-02-009 | CO | Original Physical  Plan % | 55.56% | 56.40% |
| 02 | JDH3-02-009 | CP | Revised Physical  Plan % | 55.56% | 56.40% |
| 02 | JDH3-02-009 | CQ | Physical Actual % | 58.22% | 59.34% |
| 03 | KHJ1-02-007 | AL | Value of Invoices Submitted | 58,434,343.60 | 64,382,037.96 |
| 03 | KHJ1-02-007 | AY | Forecast / IHO Date | 23-Nov-2027 | 02-Dec-2027 |
| 03 | KHJ1-02-007 | CD | Plan Manpower at Site | 291 | 321 |
| 03 | KHJ1-02-007 | CI | Safety Score | 89.00% | 92.00% |
| 03 | KHJ1-02-007 | CK | Quality Score | 92.00% | 92.90% |
| 04 | JDH3-02-008 | AY | Forecast / IHO Date | 12-Jan-2027 | 30-Nov-2026 |
| 04 | JDH3-02-008 | BC | Data Date | 24-Nov-2026 | 08-Dec-2026 |
| 04 | JDH3-02-008 | BH | Actual (%) | 99.28% | 100.00% |
| 04 | JDH3-02-008 | CQ | Physical Actual % | 99.23% | 100.00% |
| 05 | DAM3-02-007 | AD | Total FIR Approved Value (SAR) | 68,870,633 | 53,718,394.58 |
| 05 | DAM3-02-007 | AE | Count of Invoices Submitted | 20 | 21 |
| 05 | DAM3-02-007 | CD | Plan Manpower at Site | 152 | 500 |
| 06 | DAM2-02-009 | AF | Last "Invoice Period" Date | 21-Nov-2026 | 31-Oct-2026 |
| 06 | DAM2-02-009 | AK | Value of Last Invoice Paid | 12,727,534.48 | 12,998,014 |
| 06 | DAM2-02-009 | CD | Plan Manpower at Site | 395 | 624 |
| 07 | SUD1-02-011 | AD | Total FIR Approved Value (SAR) | 35,888,171.76 | 39,264,688.85 |
| 07 | SUD1-02-011 | CD | Plan Manpower at Site | 391 | 301 |
| 07 | SUD1-02-011 | CL | Quality NCRs Issued (Nos.) | 25 | 27 |
| 08 | JDH1-02-003 | AD | Total FIR Approved Value (SAR) | 62,993,593.75 | 63,431,784.67 |
| 08 | JDH1-02-003 | AE | Count of Invoices Submitted | 8 | 9 |
| 08 | JDH1-02-003 | AF | Last "Invoice Period" Date | 29-Oct-2026 | 28-Nov-2026 |
| 08 | JDH1-02-003 | AK | Value of Last Invoice Paid | 3,064,060.14 | 3,058,957.73 |
| 08 | JDH1-02-003 | AY | Forecast / IHO Date | 09-Apr-2027 | 18-Nov-2027 |
| 08 | JDH1-02-003 | CD | Plan Manpower at Site | 208 | 238 |
| 08 | JDH1-02-003 | CE | Actual Total Manpower at Site | 165 | 166 |
| 08 | JDH1-02-003 | CG | Total Manhours Worked | 511,090 | 568,690 |
| 09 | TAB1-02-003 | AG | Count of Invoices Approved | 17 | 16 |
| 09 | TAB1-02-003 | AH | Count of Invoices Paid | 15 | 14 |
| 09 | TAB1-02-003 | AK | Value of Last Invoice Paid | 4,647,428 | 4,647,436.40 |
| 09 | TAB1-02-003 | CE | Actual Total Manpower at Site | 447 | 451 |
| 09 | TAB1-02-003 | CF | Saudi Manpower at Site | 56 | 55 |
| 10 | DAM3-02-008 | AD | Total FIR Approved Value (SAR) | 67,388,717.78 | 68,456,866.38 |
| 10 | DAM3-02-008 | AE | Count of Invoices Submitted | 14 | 15 |
| 10 | DAM3-02-008 | AG | Count of Invoices Approved | 13 | 14 |
| 10 | DAM3-02-008 | AH | Count of Invoices Paid | 13 | 14 |
| 10 | DAM3-02-008 | AK | Value of Last Invoice Paid | 4,484,286.68 | 2,969,162.27 |
| 10 | DAM3-02-008 | AL | Value of Invoices Submitted | 65,141,130.55 | 68,456,866.38 |
| 10 | DAM3-02-008 | AM | Value of Invoices Approved | 68,456,866.38 | 65,141,130.55 |
| 10 | DAM3-02-008 | CD | Plan Manpower at Site | 42 | 68 |
| 10 | DAM3-02-008 | CL | Quality NCRs Issued (Nos.) | 60 | 62 |
| 10 | DAM3-02-008 | CO | Original Physical  Plan % | 95.75% | 97.17% |
| 10 | DAM3-02-008 | CP | Revised Physical  Plan % | 95.75% | 97.17% |
| 10 | DAM3-02-008 | CQ | Physical Actual % | 76.71% | 77.95% |
| 11 | DAM3-05-011 | AD | Total FIR Approved Value (SAR) | 59,763,199.62 | 64,384,708.54 |
| 11 | DAM3-05-011 | AE | Count of Invoices Submitted | 8 | 9 |
| 11 | DAM3-05-011 | AF | Last "Invoice Period" Date | 31-Oct-2026 | 15-Nov-2026 |
| 11 | DAM3-05-011 | AG | Count of Invoices Approved | 7 | 9 |
| 11 | DAM3-05-011 | AH | Count of Invoices Paid | 6 | 7 |
| 11 | DAM3-05-011 | AK | Value of Last Invoice Paid | 9,215,299.77 | 8,854,529.23 |
| 11 | DAM3-05-011 | AL | Value of Invoices Submitted | 59,763,199.62 | 64,384,708.65 |
| 11 | DAM3-05-011 | AY | Forecast / IHO Date | 25-Feb-2027 | 18-Feb-2027 |
| 11 | DAM3-05-011 | BF | Original Baseline Plan (%) | 81.65% | 86.71% |
| 11 | DAM3-05-011 | BG | Revised/Recovery Plan (%) | 81.65% | 86.71% |
| 11 | DAM3-05-011 | BH | Actual (%) | 85.35% | 91.52% |
| 11 | DAM3-05-011 | CD | Plan Manpower at Site | 99 | 94 |
| 11 | DAM3-05-011 | CE | Actual Total Manpower at Site | 289 | 237 |
| 11 | DAM3-05-011 | CG | Total Manhours Worked | 354,060 | 383,490 |
| 11 | DAM3-05-011 | CH | Safe Manhours | 354,060 | 383,490 |
| 11 | DAM3-05-011 | CI | Safety Score | 85.00% | 86.00% |
| 11 | DAM3-05-011 | CL | Quality NCRs Issued (Nos.) | 25 | 28 |
| 12 | DHRT-02-001 | CD | Plan Manpower at Site | 45 | 128 |
| 12 | DHRT-02-001 | CI | Safety Score | 89.90% | 88.89% |
| 13 | DAMT-02-001 | CD | Plan Manpower at Site | 100 | 93 |
| 13 | DAMT-02-001 | CH | Safe Manhours | 313,364 | 299,204 |
| 14 | MKH2-02-003 | AH | Count of Invoices Paid | 6 | 5 |
| 14 | MKH2-02-003 | AK | Value of Last Invoice Paid | 4,047,847.20 | 4,265,230.58 |
| 15 | MKH2-02-004 | CD | Plan Manpower at Site | 15 | 28 |
| 15 | MKH2-02-004 | CL | Quality NCRs Issued (Nos.) | 0 | 1 |
| 16 | SUD1-05-018 | AD | Total FIR Approved Value (SAR) | 4,289,045.57 | 4,849,700.63 |
| 16 | SUD1-05-018 | CD | Plan Manpower at Site | 323 | 263 |
| 17 | MLTX-02-003 | AE | Count of Invoices Submitted | 3 | 5 |
| 17 | MLTX-02-003 | CE | Actual Total Manpower at Site | 63 | 92 |
| 17 | MLTX-02-003 | CF | Saudi Manpower at Site | 17 | 16 |
| 17 | MLTX-02-003 | CL | Quality NCRs Issued (Nos.) | 30 | 32 |
| 18 | MLTX-02-004 | AD | Total FIR Approved Value (SAR) | 7,670,496.60 | 8,931,779.01 |
| 18 | MLTX-02-004 | CD | Plan Manpower at Site | 194 | 169 |
| 18 | MLTX-02-004 | CE | Actual Total Manpower at Site | 107 | 35 |
| 18 | MLTX-02-004 | CF | Saudi Manpower at Site | 8 | 4 |
| 18 | MLTX-02-004 | CG | Total Manhours Worked | 160,380 | 164,710 |
| 18 | MLTX-02-004 | CH | Safe Manhours | 160,380 | 164,710 |
| 18 | MLTX-02-004 | CI | Safety Score | 83.75% | 77.63% |
| 19 | MLTX-02-005 | AY | Forecast / IHO Date | 22-Mar-2027 | 12-Apr-2027 |
| 19 | MLTX-02-005 | CD | Plan Manpower at Site | 225 | 109 |
| 20 | JDH3-02-011 | AJ | Date Last Invoice Paid | 02-Sep-2026 | 05-Jul-2026 |
