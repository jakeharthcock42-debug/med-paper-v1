# c04: WONDER 2019-2023 mortality (Paper 02 conference)

Run 2026-12-12T15:25:28-06:00. Inputs (SHA-256):
- `raw/wonder/q1_states_precise.txt` ebd265282322acb1dc545e9426ae00d56bf3f1ad90b658f7f316b048070a2bf0
- `raw/wonder/q2_us_precise.txt` 67e4069b8d458394f9b1e13561bac659dd8b6c1cc8e91ff86bf41e1a26ed8ef6
- `raw/wonder/q3_us_excl_ms_precise.txt` 159e6df7c33c8fbb5d26c77554ce07c72fa3622464a9499d34c0822b508751f2
- check `raw/wonder/wonder_A_states.txt` 86f1ee5994f89250ab0049c55cd577900de9de45c72c64f7c10cc13e1cbd08b1
- check `raw/wonder/wonder_B_us.txt` 061d0504c6d311915a70920294903bc8a35db71465573ff9512a8a551fb889e6
- check `raw/wonder/wonder_C_us_ex_ms.txt` 378a66b5ba716bc0050eca62a4a8dfbf85f2292032790663c518be56284d60cb

Deaths add up: MS + US excluding MS = US for Black (227 + 5227 = 5454) and White (420 + 44168 = 44588).
Cross-check against the 1-decimal pull: 14 rows compared, all agree.

| Line | id | Quantity | Value | 95% CI | p | Holm p | Bonferroni-20 p | Note |
|---|---|---|---|---|---|---|---|---|
| 2 | MS_mort_B | MS mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 227 | 3.8187 | 3.321-4.379 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 3 | MS_mort_W | MS mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 420 | 3.4106 | 3.083-3.773 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 4 | MS_mort_RR | MS Black/White mortality RR, 2019-2023 | 1.1197 | 0.947-1.323 | 0.1846 |  |  | approximate (log-normal, delta method from exported SEs) |
| 5 | AL_mort_B | AL mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 176 | 2.3608 | 2.014-2.757 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 6 | AL_mort_W | AL mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 838 | 3.3813 | 3.150-3.630 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 7 | AL_mort_RR | AL Black/White mortality RR, 2019-2023 | 0.6982 | 0.590-0.826 | 0.0000 |  |  | approximate (log-normal, delta method from exported SEs) |
| 8 | AR_mort_B | AR mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 79 | 3.3090 | 2.594-4.182 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 9 | AR_mort_W | AR mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 531 | 3.2478 | 2.970-3.552 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 10 | AR_mort_RR | AR Black/White mortality RR, 2019-2023 | 1.0189 | 0.797-1.302 | 0.8814 |  |  | approximate (log-normal, delta method from exported SEs) |
| 11 | LA_mort_B | LA mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 272 | 3.4469 | 3.037-3.902 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 12 | LA_mort_W | LA mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 664 | 3.4455 | 3.182-3.731 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 13 | LA_mort_RR | LA Black/White mortality RR, 2019-2023 | 1.0004 | 0.865-1.157 | 0.9956 |  |  | approximate (log-normal, delta method from exported SEs) |
| 14 | TN_mort_B | TN mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 154 | 2.5805 | 2.172-3.054 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 15 | TN_mort_W | TN mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 1229 | 3.3268 | 3.138-3.527 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 16 | TN_mort_RR | TN Black/White mortality RR, 2019-2023 | 0.7757 | 0.651-0.924 | 0.0044 |  |  | approximate (log-normal, delta method from exported SEs) |
| 17 | US_mort_B | US mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 5454 | 2.4292 | 2.363-2.497 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 18 | US_mort_W | US mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 44588 | 2.9070 | 2.879-2.935 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 19 | US_mort_RR | US Black/White mortality RR, 2019-2023 | 0.8357 | 0.812-0.860 | 0.0000 |  |  | approximate (log-normal, delta method from exported SEs) |
| 20 | US_ex_MS_mort_B | US_ex_MS mortality, Black NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 5227 | 2.3959 | 2.329-2.464 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 21 | US_ex_MS_mort_W | US_ex_MS mortality, White NH, age-adjusted per 100,000, 2019-2023 (WONDER); deaths 44168 | 2.8983 | 2.870-2.926 |  |  |  | WONDER age-adjusted rate and published 95% CI |
| 22 | US_ex_MS_mort_RR | US_ex_MS Black/White mortality RR, 2019-2023 | 0.8267 | 0.802-0.852 | 0.0000 |  |  | approximate (log-normal, delta method from exported SEs) |
| 23 | ROR_US_ex_MS | PRIMARY: MS/US_ex_MS ratio of Black/White mortality RRs, 2019-2023 | 1.3544 | 1.143-1.605 | 0.0005 |  | 0.0091 | approximate CI; independent populations |
| 24 | ROR_US_ex_MS_ciwidth | Check: same ratio using SEs implied by WONDER CI widths | 1.3544 | 1.138-1.612 | 0.0006 |  |  | check only |
| 25 | ROR_US | Sensitivity (all US): MS/US ratio of Black/White mortality RRs, 2019-2023 | 1.3399 | 1.131-1.587 | 0.0007 |  | 0.0143 | approximate CI; MS is part of the US, dependence ignored, conservative |
| 26 | ROR_US_ciwidth | Check: same ratio using SEs implied by WONDER CI widths | 1.3399 | 1.126-1.594 | 0.0010 |  |  | check only |
| 27 | ROR_AL | Secondary: MS/AL ratio of Black/White mortality RRs, 2019-2023 | 1.6037 | 1.265-2.032 | 0.0001 | 0.0004 | 0.0019 | approximate CI; Holm across 4 states; Bonferroni-20 = min(1, 20p) |
| 28 | ROR_AR | Secondary: MS/AR ratio of Black/White mortality RRs, 2019-2023 | 1.0989 | 0.817-1.479 | 0.5332 | 0.6376 | 1.0000 | approximate CI; Holm across 4 states; Bonferroni-20 = min(1, 20p) |
| 29 | ROR_LA | Secondary: MS/LA ratio of Black/White mortality RRs, 2019-2023 | 1.1192 | 0.897-1.397 | 0.3188 | 0.6376 | 1.0000 | approximate CI; Holm across 4 states; Bonferroni-20 = min(1, 20p) |
| 30 | ROR_TN | Secondary: MS/TN ratio of Black/White mortality RRs, 2019-2023 | 1.4435 | 1.133-1.838 | 0.0029 | 0.0088 | 0.0585 | approximate CI; Holm across 4 states; Bonferroni-20 = min(1, 20p) |
