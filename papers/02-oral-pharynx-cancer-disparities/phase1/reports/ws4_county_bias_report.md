# Workstream 4: county selection bias

Script: `../scripts/07_county_bias_ws4.py`; full tables `ws4_county_bias_output.md`; county list `../processed/ws4_county_groups.csv`. Covariates: repository file `data/public/master_county_ms.csv` (commit b1afd8f; CHR 2025, AHRF 2023, USDA RUCC 2023). Suppressed county values were not imputed.

## Result
The 34 counties with a published all-race late-stage share (used in the draft-v3 correlations) differ from the 48 suppressed counties on every variable examined except uninsurance:

| Variable | 34 published, median | 48 suppressed, median | p |
|---|---|---|---|
| Population | 34,419 | 13,732 | <0.001 |
| Nonmetro (RUCC 4–9) | 62% (21/34) | 85% (41/48) | 0.019 |
| Rural population, % | 59.4 | 100.0 | <0.001 |
| Children in poverty, % | 23.5 | 30.0 | <0.001 |
| Median household income, $ | 53,013 | 46,772 | <0.001 |
| Non-Hispanic Black, % | 30.7 | 43.7 | 0.003 |
| Age 65+, % | 17.8 | 19.4 | 0.003 |
| Dentists per 10,000 | 3.2 | 2.2 | <0.001 |
| Primary care physicians per 100,000 (n = 34 + 45) | 42.4 | 28.2 | 0.012 |
| Uninsured, % | 12.7 | 13.4 | 0.064 |

- The 34 counties hold 72.9% of the state population and 68.4% of non-Hispanic Black residents, and about 76% of late-stage cases (from rounded average annual counts).
- The same pattern holds for the 54 counties with a published incidence rate vs 28 without (89.7% of population).

## Interpretation
- The county analysis describes larger, less rural, less poor counties. The suppressed counties have the lowest dentist and physician supply, so the correlation is estimated over a truncated range of the exposure. Whether the association would be stronger, weaker or absent in those counties cannot be determined from public data.
- Suppression is driven by small case counts, which are tied to population size. This is a structural feature of the data, not random missingness.
- Statewide rates (the primary analyses) include all counties and are not affected.
- Options: pool years or use regional groupings (for example, public health districts) through a registry request; or use a model-based small-area method with registry case-level data. Neither is possible with public tables without imputing suppressed values, which this project does not do.
