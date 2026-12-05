# Inputs and provenance

## Labour Force Survey 2025

National Statistics Office of Mongolia. The file supplied for this project is lfs_2025_mon(1).dta. Its 203 columns form a narrower extract than the 244 variables listed in the Mongolian catalogue. The person-interview count and the unweighted F02 count, mean, minimum and maximum agree with the official dictionary. The annual weight in the supplied file is weight_cal_y. Its quarterly sums are approximately equal across the four adult samples. All survey estimates use ratios within the indicated sample, without multiplying the annual weights by four.

[Official catalogue](https://nada.nso.mn/mn/index.php/catalog/126) · [2025 data dictionary](https://nada.nso.mn/mn/index.php/catalog/126/data-dictionary/F1?file_name=lfs2025_mn) · [Official F02 metadata](https://nada.nso.mn/mn/index.php/catalog/126/variable/F1/V135?name=f02) · [English study description](https://nada.nso.mn/en/catalog/62) · [NSO questionnaire, F02 unit and inclusions, p. 10](https://www.1212.mn/uploads/1616558673556.pdf#page=10) · [ISIC mining divisions](https://unstats.un.org/unsd/classifications/Econ/Detail/EN/27/B)

The older questionnaire explicitly instructs recording F02 in thousand MNT. The 2025 F02 catalogue entry matches the supplied numeric field and asks for the last amount received. It does not specify a pre-tax or post-tax convention. Cash, one-month payment coverage, and paid-employee status come from value labels in the actual Stata file. E27a and E27b refer to the current employer start year and month. E19 asks whether the employer pays social insurance. The relevant 2025 pay outcome is main-job monthly cash pay among the specified wage employees. Hours, secondary income, self-employment proceeds and noncash benefits do not enter this wage measure.

The official 2024 household survey and its [authenticated access page](https://nada.nso.mn/en/catalog/35/get-microdata) were also verified. The present household analysis uses the supplied 2025 file.

## Wage publications for 2024

NSO calculates payroll wages from reports of social insurance premium payments. “Thousand employees” is a rounded count, and “thousand MNT” is a unit of currency. The CSV uses thousands of employees and millions of MNT for the mean and median. Counts were read against the original chart images. The period total is retained for audit. Use the eight reported cell counts as the denominator in the group estimator. Q1 has a one-decimal-place discrepancy of 0.1 thousand between their sum and the headline.

| Period | Brackets | Other quantities and official publication |
| --- | --- | --- |
| 2024 Q1 | Figure 6, p. 5 | Figure 2 for national pay. [NSO Q1](https://downloads.1212.mn/N_e_928K7l-_2CH0TPyF6CFvpqMEKP-NjipR_4tw.pdf) |
| 2024 Q2 | Figure 6, p. 5 | Figure 2 for national pay. Figure 4, p. 3, labels mining at 5,095.2 thousand MNT. [NSO Q2](https://downloads.1212.mn/deQ5V_3DthgR_pX0DN-r-5JdIWHqoh-ge9SU5l80.pdf) |
| 2024 Q3 | Figure 6, p. 5 | Figure 2 and adjacent text give the national mean and median. [NSO Q3](https://downloads.1212.mn/n--I5ERuMiBrbuyLDD-z_Pa3SbMxxx-unWB6VLfU.pdf) |
| 2024 Q4 | Figure 3, p. 4 | Figure 1 and Table 2 report the national pay measures. [NSO Q4](https://downloads.1212.mn/qiklc6_BYL_EsS-_NO2rlqTdI8qeOsUqNa0bQ23e.pdf) |

[Quarterly wage series and the 2025 methodology break](https://data.1212.mn/pxweb/en/NSO/NSO__Labour,%20business__Wages__MONTHLY%20AVERAGE%20NOMINAL%20WAGES%20,%20by%20legal%20status%20and%20gender/DT_NSO_0400_024V2.px/) · [NSO source for the 2024 monthly minimum wage of 660,000 MNT](https://data.1212.mn/pxweb/en/NSO/NSO__Labour,%20business__Wages__EMPLOYEES,%20by%20group%20of%20wages,and%20share%20to%20total/DT_NSO_0400_069V1-2.px/)

The public payroll tables provide no individual durations, offer histories or exact within-bracket wages. The grouped analysis never creates pseudo employees. Numerical observations in simulated_wages.csv.gz are generated independently from the fitted model.

The 2024 questionnaire's labour-income section also specifies F02 in thousand MNT and asks for the last amount including bonuses and additional payments. F01=1 denotes monetary pay and can include a bank transfer. This verifies the unit without assuming a common net/gross convention. [NSO 2024 questionnaire](https://www.1212.mn/uploads/1758769256353-2024_questionnaire_mon.pdf.pdf#page=11)

The national Q4 2025 labour force totals and published unemployment rate in `unemployment_q4_2025.csv` are on p. 11 of the Ministry of Family, Labour and Social Protection’s February 2026 report citing NSO. They describe the national labour force. [Ministry report](https://mlsp.gov.mn/uploads/files/2026%2002%20sariin%20tanilcuulga.pdf#page=11)
