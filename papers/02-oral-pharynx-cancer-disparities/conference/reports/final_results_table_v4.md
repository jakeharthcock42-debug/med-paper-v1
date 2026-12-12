# Paper 02: final validated results table (v4)

Prepared 2026-12-12. No number changed from v3. Values come from the committed outputs of `scripts/c04_wonder_mortality.py` (`processed/wonder_mortality_2019_2023.csv`, from the 9-decimal CDC WONDER exports in `raw/wonder/`) and `scripts/c02_conference_analysis.py` (`processed/conference_results.csv`, from State Cancer Profiles and U.S. Cancer Statistics). Paths are relative to `papers/02-oral-pharynx-cancer-disparities/conference/`. The independent reviewer recomputed every mortality ratio, CI, P and Holm value from the raw files with separate code and matched all of them to the printed digits (`AAO-HNSF_v3_validated_package.md`, section 4, on the box at /workspace/review-p02-share/).

Methods: SE of log RR = sqrt((se_B/r_B)^2 + (se_W/r_W)^2) from exported standard errors; ratio of RRs adds variances; log-normal CIs (approximate); Holm across the 4 states; Bonferroni-20 = min(1, 20p) for transparency against the earlier 20-test analysis. Incidence and stage CIs are approximate (from published rounded CIs). The comparison hierarchy was set after reviewing preliminary results.

Data checks: MS + US excl. MS deaths = US deaths (Black 227 + 5,227 = 5,454; White 420 + 44,168 = 44,588). The 9-decimal pull and the independent 1-decimal pull agree on all 14 Black/White rows. No suppressed or unreliable cell among the rows used (smallest: AR Black, 79 deaths).

| Quantity | Value | 95% CI | P (unadjusted) | Holm P | Bonferroni-20 P | As shown in the abstracts | Source file:line |
|---|---|---|---|---|---|---|---|
| MS mortality, Black NH (227 deaths), per 100,000 | 3.8187 | 3.321–4.379 |  |  |  | 3.8 (backup) | processed/wonder_mortality_2019_2023.csv:2 ; raw/wonder/q1_states_precise.txt:50 |
| MS mortality, White NH (420 deaths), per 100,000 | 3.4106 | 3.083–3.773 |  |  |  | 3.4 (backup) | processed/wonder_mortality_2019_2023.csv:3 ; raw/wonder/q1_states_precise.txt:51 |
| MS Black/White mortality RR | 1.1197 | 0.947–1.323 | 0.18 |  |  | 1.12 (0.95–1.32) | processed/wonder_mortality_2019_2023.csv:4 |
| US excl. MS mortality, Black NH (5,227 deaths) | 2.3959 | 2.329–2.464 |  |  |  | not shown | processed/wonder_mortality_2019_2023.csv:20 ; raw/wonder/q3_us_excl_ms_precise.txt:2 |
| US excl. MS mortality, White NH (44,168 deaths) | 2.8983 | 2.870–2.926 |  |  |  | not shown | processed/wonder_mortality_2019_2023.csv:21 ; raw/wonder/q3_us_excl_ms_precise.txt:3 |
| US excl. MS Black/White mortality RR | 0.8267 | 0.802–0.852 | <0.000001 |  |  | 0.83 (0.80–0.85) | processed/wonder_mortality_2019_2023.csv:22 |
| US Black/White mortality RR (5,454 / 44,588 deaths) | 0.8357 | 0.812–0.860 | <0.000001 |  |  | not shown | processed/wonder_mortality_2019_2023.csv:19 |
| **PRIMARY: MS / US excl. MS ratio of RRs** | 1.3544 | 1.143–1.605 | 0.00045 |  | 0.0091 | 1.35 (1.14–1.60); P<.001; Bonferroni-20 P=.009 | processed/wonder_mortality_2019_2023.csv:23 |
| Check: primary with SEs from WONDER CI widths | 1.3544 | 1.138–1.612 | 0.00063 |  |  | not shown | processed/wonder_mortality_2019_2023.csv:24 |
| Sensitivity: MS / all-US ratio of RRs | 1.3399 | 1.131–1.587 | 0.00072 |  | 0.0143 | 1.34 (1.13–1.59), backup only (dropped from AAO v4 after the final-check trim) | processed/wonder_mortality_2019_2023.csv:25 |
| AL Black/White mortality RR | 0.6982 | 0.590–0.826 | 2.8e-05 |  |  | 0.70 | processed/wonder_mortality_2019_2023.csv:7 |
| MS / AL ratio of RRs | 1.6037 | 1.265–2.032 | 9.3e-05 | 0.0004 | 0.0019 | 1.60 (1.27–2.03 backup); Holm P<.001 | processed/wonder_mortality_2019_2023.csv:27 |
| TN Black/White mortality RR | 0.7757 | 0.651–0.924 | 0.0044 |  |  | 0.78 | processed/wonder_mortality_2019_2023.csv:16 |
| MS / TN ratio of RRs | 1.4435 | 1.133–1.838 | 0.0029 | 0.0088 | 0.0585 | 1.44 (1.13–1.84 backup); Holm P=.009; Bonferroni-20 P=.06 | processed/wonder_mortality_2019_2023.csv:30 |
| LA Black/White mortality RR | 1.0004 | 0.865–1.157 | 1 |  |  | 1.00 (backup) | processed/wonder_mortality_2019_2023.csv:13 |
| MS / LA ratio of RRs | 1.1192 | 0.897–1.397 | 0.32 | 0.6376 | 1.0000 | 1.12 (0.90–1.40 backup); Holm P=.64; not significant | processed/wonder_mortality_2019_2023.csv:29 |
| AR Black/White mortality RR | 1.0189 | 0.797–1.302 | 0.88 |  |  | 1.02 (backup) | processed/wonder_mortality_2019_2023.csv:10 |
| MS / AR ratio of RRs | 1.0989 | 0.817–1.479 | 0.53 | 0.6376 | 1.0000 | 1.10 (0.82–1.48 backup); Holm P=.64; not significant | processed/wonder_mortality_2019_2023.csv:28 |
| MS incidence, Black NH, per 100,000 (SCP) | 9.5000 | 8.800–10.400 |  |  |  | 9.5 | processed/conference_results.csv:2 |
| MS incidence, White NH, per 100,000 (SCP) | 15.6000 | 14.900–16.400 |  |  |  | 15.6 | processed/conference_results.csv:3 |
| MS incidence RR, Black/White | 0.6090 | 0.553–0.670 |  |  |  | 0.61 (0.55–0.67) | processed/conference_results.csv:4 |
| MS / US ratio of incidence RRs | 0.9887 | 0.897–1.089 | 0.82 |  |  | 0.99 (0.90–1.09) | processed/conference_results.csv:38 |
| MS late-stage incidence, Black NH (SCP) | 6.9000 | 6.300–7.600 |  |  |  | 6.9 (backup) | processed/conference_results.csv:5 |
| MS late-stage incidence, White NH (SCP) | 10.0000 | 9.500–10.700 |  |  |  | 10.0 (backup) | processed/conference_results.csv:6 |
| MS late-stage incidence RR | 0.6900 | 0.618–0.771 |  |  |  | 0.69 (0.62–0.77) | processed/conference_results.csv:7 |
| MS late-stage share of all cases incl. unstaged, Black NH (%) | 73.1000 |  |  |  |  | 73.1 | processed/conference_results.csv:11 |
| MS late-stage share of all cases incl. unstaged, White NH (%) | 64.8000 |  |  |  |  | 64.8 | processed/conference_results.csv:12 |
| Ratio of late-stage shares | 1.1281 | 1.063–1.197 |  |  |  | 1.13 (1.06–1.20), backup only (not in AAO, per Jake) | processed/conference_results.csv:13 |
| MS single-year incidence RR, 2020 (USCS) | 0.5419 | 0.431–0.681 |  |  |  | "2020 COVID-19 disruption" limitation | processed/conference_results.csv:44 |

Not used in v4: rows at lines 8–10, 14–37, 39–41 and 52–57 of `processed/conference_results.csv` (earlier mortality versions, crude ratios and other secondary ratios); they are superseded by `processed/wonder_mortality_2019_2023.csv`. Mortality-to-incidence ratios and county analyses are excluded by Jake's rule.
