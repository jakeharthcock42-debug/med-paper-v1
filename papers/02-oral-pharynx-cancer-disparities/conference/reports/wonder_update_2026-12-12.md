# Paper 02 conference: 2019–2023 WONDER mortality update (2026-12-12)

Supersedes the Task 1 blocker in `conference_methods_results.md` (that file is unchanged and still describes the 2020–2024 analysis). Public aggregate data only. Not submitted.

## Inputs (all in `raw/wonder/`, unchanged copies of the exports)
- 9-decimal exports (analysis inputs), supplied by GUPPI from CDC WONDER: `q1_states_precise.txt` (all states, Black and White, Not Hispanic or Latino), `q2_us_precise.txt`, `q3_us_excl_ms_precise.txt` (50 states + DC, no Mississippi). Database D158, Underlying Cause of Death 2018–2024 Single Race, restricted to 2019–2023, ICD-10 C00–C14, 2000 US standard population, query date Dec 12, 2026 (footers intact).
- 1-decimal exports (independent cross-check), pulled by Jake's browser run: `wonder_A_states.txt`, `wonder_B_us.txt`, `wonder_C_us_ex_ms.txt` (retrieved 2026-12-12 about 3:23 PM CT; the three footers give the same filters). Query URL: https://wonder.cdc.gov/controller/datarequest/D158. Settings: Not Hispanic or Latino; 2000 standard population; 95% CIs on; race selector left at All Races and grouped by Single Race 6; suppressed and zero rows hidden (default). Query A has no totals (suppression). Query C returns Population and Crude Rate as "Not Available" (multi-state selection); age-adjusted rates and CIs are present. Small Asian rows in query A were ignored.
- Both pulls were run on the same day; GUPPI's pull and this pull agree on deaths and rounded rates (below).

## Script and checks
`scripts/c04_wonder_mortality.py --states raw/wonder/q1_states_precise.txt --us raw/wonder/q2_us_precise.txt --us-ex-ms raw/wonder/q3_us_excl_ms_precise.txt --check-states raw/wonder/wonder_A_states.txt --check-us raw/wonder/wonder_B_us.txt --check-us-ex-ms raw/wonder/wonder_C_us_ex_ms.txt` → `processed/wonder_mortality_2019_2023.csv`, `reports/c04_wonder_output.md`.
- Cross-check against the 1-decimal pull: 14 Black/White rows (MS, AL, AR, LA, TN, US, US excluding MS) compared; deaths agree exactly and rounded rates and CI limits agree (the script stops otherwise).
- Deaths add up: MS + US excluding MS = US, Black 227 + 5,227 = 5,454; White 420 + 44,168 = 44,588.
- Suppression: no suppressed or unreliable cell among the rows used (smallest count: Arkansas Black, 79 deaths). Other states' rows (some suppressed) are ignored by design. Population and Crude Rate "Not Available" in Q3 do not block the analysis because only deaths, the age-adjusted rate, its CI and its standard error are used.
- Reviewer's values (cross-check only): MS 3.8187 and 3.4106, RR about 1.120; US excluding MS 2.3959 and 2.8983, RR about 0.827; ratio about 1.35. The script reproduces them (1.1197; 0.8267; 1.3544), computed independently from the exports.

## 1-decimal vs precise (short note)
Rounded rates give the primary ratio (3.8/3.4)/(2.4/2.9) = 1.35, the same as the precise 1.354 (1.14–1.60), so rounding does not change the conclusion or its significance. The precise exports are the analysis inputs; the earlier rounding-sensitivity analysis of the 2020–2024 State Cancer Profiles rates (1.24–1.41) is superseded and not repeated.

## Statistical notes
- **Hierarchy (post hoc):** primary, Mississippi vs US excluding Mississippi ratio of Black/White mortality RRs; sensitivity, all US; secondary, AL, AR, LA, TN with Holm over 4. Set after the preliminary results were reviewed.
- **Bonferroni-20:** the earlier Phase 1 analysis used a Bonferroni correction across 20 tests. For transparency, min(1, 20 × p) is applied here to the 2019–2023 p-values: primary 0.0091, Tennessee 0.058 (Holm 0.0088). The primary result survives either correction; Tennessee is significant by Holm but not by Bonferroni-20. The earlier 2020–2024 values (primary 0.034; Tennessee 0.206) are in `conference_methods_results.md`.
- **CIs:** approximate (log-normal; delta method from exported SEs). Check using SEs implied by the WONDER CI widths: primary 1.35 (1.14–1.61), all-US 1.34 (1.13–1.59) (rows 24 and 26). The CI for MS vs all US ignores that Mississippi is part of the US (conservative).
- **Crude ratio removed:** the crude MS vs US-excluding-MS ratio (1.42) is no longer used; crude and age-adjusted ratios are not comparable.
- **2020 incidence dip:** unchanged limitation (Mississippi single-year incidence RR lowest in 2020, 0.54; `processed/conference_results.csv` lines 42–51).
- **Race definitions:** mortality is single race (WONDER); incidence and stage are bridged race (State Cancer Profiles). Stated as a limitation. Mortality and incidence now cover the same years, so the period-mismatch limitation is removed.
- Rows of `processed/conference_results.csv` that used 2020–2024 mortality or crude ratios (lines 8–10, 14–37, 41, 52–57) are superseded by the WONDER results and are not used in the v3 abstracts.
- The incidence and stage rows used are unchanged: lines 2–7, 11–13, 38.

## Validated results table (source file:line for every number in the v3 abstracts)
| File:line | Quantity | Value | 95% CI | p (unadjusted) | Holm p | Bonferroni-20 p |
|---|---|---|---|---|---|---|
| processed/wonder_mortality_2019_2023.csv:2 | MS mortality, Black NH, age-adjusted per 100,000, 2019-2023 | 3.8187 | 3.321–4.379 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:3 | MS mortality, White NH, age-adjusted per 100,000, 2019-2023 | 3.4106 | 3.083–3.773 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:4 | MS Black/White mortality RR, 2019-2023 | 1.1197 | 0.947–1.323 | 0.1846 |  |  |
| processed/wonder_mortality_2019_2023.csv:20 | US_ex_MS mortality, Black NH, age-adjusted per 100,000, 2019-2023 | 2.3959 | 2.329–2.464 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:21 | US_ex_MS mortality, White NH, age-adjusted per 100,000, 2019-2023 | 2.8983 | 2.870–2.926 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:22 | US_ex_MS Black/White mortality RR, 2019-2023 | 0.8267 | 0.802–0.852 | <0.000001 |  |  |
| processed/wonder_mortality_2019_2023.csv:17 | US mortality, Black NH, age-adjusted per 100,000, 2019-2023 | 2.4292 | 2.363–2.497 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:18 | US mortality, White NH, age-adjusted per 100,000, 2019-2023 | 2.9070 | 2.879–2.935 |  |  |  |
| processed/wonder_mortality_2019_2023.csv:19 | US Black/White mortality RR, 2019-2023 | 0.8357 | 0.812–0.860 | <0.000001 |  |  |
| processed/wonder_mortality_2019_2023.csv:23 | PRIMARY: MS/US_ex_MS ratio of Black/White mortality RRs, 2019-2023 | 1.3544 | 1.143–1.605 | 0.000454 |  | 0.00909 |
| processed/wonder_mortality_2019_2023.csv:25 | Sensitivity (all US): MS/US ratio of Black/White mortality RRs, 2019-2023 | 1.3399 | 1.131–1.587 | 0.000716 |  | 0.01432 |
| processed/wonder_mortality_2019_2023.csv:27 | Secondary: MS/AL ratio of Black/White mortality RRs, 2019-2023 | 1.6037 | 1.265–2.032 | 9.3e-05 | 0.000372 | 0.00186 |
| processed/wonder_mortality_2019_2023.csv:7 | AL Black/White mortality RR, 2019-2023 | 0.6982 | 0.590–0.826 | 2.8e-05 |  |  |
| processed/wonder_mortality_2019_2023.csv:30 | Secondary: MS/TN ratio of Black/White mortality RRs, 2019-2023 | 1.4435 | 1.133–1.838 | 0.002924 | 0.008773 | 0.05849 |
| processed/wonder_mortality_2019_2023.csv:16 | TN Black/White mortality RR, 2019-2023 | 0.7757 | 0.651–0.924 | 0.004412 |  |  |
| processed/wonder_mortality_2019_2023.csv:29 | Secondary: MS/LA ratio of Black/White mortality RRs, 2019-2023 | 1.1192 | 0.897–1.397 | 0.3188 | 0.6376 | 1 |
| processed/wonder_mortality_2019_2023.csv:13 | LA Black/White mortality RR, 2019-2023 | 1.0004 | 0.865–1.157 | 0.9956 |  |  |
| processed/wonder_mortality_2019_2023.csv:28 | Secondary: MS/AR ratio of Black/White mortality RRs, 2019-2023 | 1.0989 | 0.817–1.479 | 0.5332 | 0.6376 | 1 |
| processed/wonder_mortality_2019_2023.csv:10 | AR Black/White mortality RR, 2019-2023 | 1.0189 | 0.797–1.302 | 0.8814 |  |  |
| processed/conference_results.csv:2 | MS Incidence rate, Black NH, per 100,000 (2019-2023) | 9.5000 | 8.800–10.400 |  |  |  |
| processed/conference_results.csv:3 | MS Incidence rate, White NH, per 100,000 (2019-2023) | 15.6000 | 14.900–16.400 |  |  |  |
| processed/conference_results.csv:4 | MS Incidence rate ratio, Black/White | 0.6090 | 0.553–0.670 |  |  |  |
| processed/conference_results.csv:38 | Secondary B: MS/US ratio of Black/White incidence RR | 0.9887 | 0.897–1.089 | 0.8184 |  |  |
| processed/conference_results.csv:5 | MS Late-stage incidence rate, Black NH, per 100,000 (2019-2023) | 6.9000 | 6.300–7.600 |  |  |  |
| processed/conference_results.csv:6 | MS Late-stage incidence rate, White NH, per 100,000 (2019-2023) | 10.0000 | 9.500–10.700 |  |  |  |
| processed/conference_results.csv:7 | MS Late-stage incidence rate ratio, Black/White | 0.6900 | 0.618–0.771 |  |  |  |
| processed/conference_results.csv:11 | MS late-stage share, Black NH, % of all cases incl. unstaged | 73.1000 |  |  |  |  |
| processed/conference_results.csv:12 | MS late-stage share, White NH, % of all cases incl. unstaged | 64.8000 |  |  |  |  |
| processed/conference_results.csv:13 | MS ratio of late-stage shares, Black/White | 1.1281 | 1.063–1.197 |  |  |  |
Raw-line sources: MS deaths 227 and 420 are at `raw/wonder/q1_states_precise.txt` lines 50–51; the 595 and 1,852 incidence cases are at `phase1/raw/uscs/byarea_oral_states.csv` lines 978 and 996. Every number in each abstract is mapped to a file and line in the "Numbers and sources" table of `abstract-aao-v3.md` and `abstract-backup-mas-v3.md`.
