# Workstream 1: independent data validation (Paper 02, Phase 1)

Branch `paper02-phase1-expansion`. Run 2026-12-12 (America/Chicago). Public aggregate data only; no UMMC data. Draft-v3 (`../draft-v3.md`, commit 6f9ceff) and the original results files were not changed. Full numeric output: `ws1_validation_output.md`; table: `../processed/ws1_validation_table.csv`.

## Summary
Every number in the draft-v3 abstract was reproduced from State Cancer Profiles (SCP) exports fetched again on 2026-12-12. A second federal source, the CDC/NCI U.S. Cancer Statistics (USCS) ASCII tables, reproduces the incidence results exactly and supplies exact case and death counts. Two items differ between the two sources; neither changes the direction of any finding, and neither has been applied to draft-v3.

## Discrepancies (documented, not applied)
1. **White non-Hispanic mortality, 2020–2024: SCP 3.5 (3.2–3.9) vs USCS 3.6 (3.2–3.9) per 100,000.** Black non-Hispanic mortality is 3.7 in both (upper CI 4.2 in SCP, 4.3 in USCS). Both draw on the same National Vital Statistics System deaths. SCP states that its death rates are age-adjusted with 20 age groups (<1, 1–4, …, 85–89, 90+); the USCS technical notes state 19 age groups (to 85+). This is the most likely reason; it is an inference, not confirmed by either source. Consequences if USCS were used instead: mortality rate ratio 1.03 (0.86–1.23) instead of 1.06 (0.89–1.25); White M:I 0.23 instead of 0.22. Draft-v3 is internally consistent because it uses SCP for every rate. **Flag for Jake:** decide which source the paper cites for mortality, or cite SCP and note the USCS value in a footnote or limitation.
2. **Case and death counts.** Draft-v3 writes "about 595 vs 1,850 cases" and "about 230 vs 440 deaths" (SCP average annual counts × 5). USCS exact 5-year counts are 595 and 1,852 cases (2019–2023) and 228 and 438 deaths (2020–2024). The draft wording is accurate as an approximation; exact counts could replace it.

## Definitions verified
| Item | What the sources say | Source |
|---|---|---|
| Race and ethnicity | Incidence: bridged race with Hispanic origin from the NAACCR Hispanic Identification Algorithm (NHIA v2); "Black Non-Hispanic" and "White Non-Hispanic". Mortality (2018+ deaths): single race and Hispanic origin from death certificates. CDC advises caution when comparing bridged-race incidence with single-race mortality. This affects every M:I. | USCS technical notes, "Interpreting Race and Ethnicity in Cancer Data" (cdc.gov/united-states-cancer-statistics/technical-notes/interpreting-race-ethnicity.html); USCS variable definitions |
| Age adjustment | 2000 US standard population. SCP incidence: 19 age groups for NPCR areas; SCP mortality: 20 age groups; USCS incidence and mortality: 19 age groups. | SCP export footnotes (raw/scp files); USCS technical notes, "Incidence and Death Rates" |
| Site definition | Oral cavity and pharynx, ICD-O-3 C00.0–C14.8, malignant (invasive) cases. | SCP footnotes ("malignant based on ICD-O-3"); NAACCR cancer-site definitions |
| Reporting periods | Incidence and stage 2019–2023; mortality 2020–2024 (both SCP and USCS 5-year tables). | SCP and USCS files |
| Suppression | SCP and USCS suppress counts under 16 in an area-sex-race cell. SCP shows "3 or fewer" as an average annual count when the 5-year total is 16 or more but rounds to 3. USCS also applies complementary suppression. | SCP footnotes; USCS data dictionary |
| Stage | Late stage = regional or distant (Merged Summary Stage for NPCR data). | SCP footnote |
| Stage denominator | Percent late = late-stage average annual count ÷ all-stage average annual count (Black 87/119 = 73.1%; White 240/370 = 64.9%, published 64.8% after rounding of counts). The denominator includes unknown or unstaged cases. A group with more unstaged cases would show a lower late-stage share; the unknown-stage share by race is not published in these tables [PENDING]. | SCP files; calculation in `04_validate_ws1.py` |

## Confidence intervals checked
- Rate ratios: the draft method (log-scale SE from each published CI, combined assuming independence) reproduces 0.61 (0.55–0.67) and 1.06 (0.89–1.25). A count-based check with USCS exact counts gives 0.61 (0.56–0.67) and 1.03 (0.88–1.21).
- Ratio of late-stage shares: reproduces 1.13 (1.06–1.20).
- Spearman correlations: reproduce −0.51 (−0.74 to −0.19) and −0.45 (−0.70 to −0.12), n = 34, using the live SCP late-stage shares and the repository AHRF and County Health Rankings covariates. Further CI checks are in Workstream 5.

## Identical reporting periods
A common 5-year period cannot be built from the public tables, because combining single-year age-adjusted rates requires age-specific counts. USCS single-year age-adjusted rates do allow same-year comparisons for 2019–2023: in every year, Black M:I (0.33–0.44) exceeded White M:I (0.19–0.27). Summing single-year deaths gives 227 Black and 420 White deaths in 2019–2023, the same years as incidence. A common-period 5-year mortality rate by race would need a CDC WONDER mortality query by state, race and year (web form; not attempted in this pass) [PENDING].

## Not obtained
- Exact late-stage case counts by race (only rounded average annual counts are public in SCP) [PENDING; available through the NPCR/SEER*Stat restricted-access database or a request to the Mississippi Cancer Registry].
- Independent re-download of AHRF and County Health Rankings county covariates: the repository's processed county file was used (`data/public/master_county_ms.csv`, commit b1afd8f).
