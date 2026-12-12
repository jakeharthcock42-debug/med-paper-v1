# Workstream 5: statistical validation and sensitivity

Script: `../scripts/08_robustness_ws5.py`; full output `ws5_robustness_output.md`; leave-one-out values `../processed/ws5_leave_one_out.csv`. These county analyses are exploratory (secondary aim) and are kept separate from the primary state-level results.

## Reproduction
Both draft-v3 correlations reproduce exactly from re-fetched SCP data: dentists per 10,000 rho −0.514 (p = 0.0019) and primary care physicians per 100,000 rho −0.454 (p = 0.0070), n = 34. Permutation p values (10,000 permutations): 0.0031 and 0.0089.

## CI methods (dentists; physicians)
| Method | Dentists | Physicians |
|---|---|---|
| Fisher z, SE 1/sqrt(n−3) | −0.73 to −0.21 | −0.69 to −0.14 |
| Fieller, SE sqrt(1.06/(n−3)) | −0.73 to −0.20 | −0.69 to −0.13 |
| Bonett–Wright (draft-v3) | −0.74 to −0.19 | −0.70 to −0.12 |
| Bootstrap percentile | −0.76 to −0.20 | −0.71 to −0.12 |
| Bootstrap BCa | −0.75 to −0.18 | −0.70 to −0.10 |

The draft-v3 method (Bonett–Wright) is appropriate for Spearman correlations and agrees with the bootstrap; it is slightly wider than the plain Fisher interval.

## Influence (leave-one-out)
- Dentists: rho ranged −0.599 to −0.478; physicians: −0.532 to −0.409. All 34 estimates stayed negative for both. Removing Lauderdale County strengthened both correlations; no single county drives the result.

## Adjusted models
- One adjusted model per exposure, chosen from the plan's covariate list before fitting (not pre-registered; no plan was committed before the results): weighted least squares (weights = county all-race average annual case count, HC3 SEs), late-stage share ~ exposure + child poverty + nonmetro. No covariate was selected by fit.
- Dentists: −1.24 percentage points per dentist per 10,000 (−2.75 to 0.27), p = 0.107; unadjusted weighted −1.08 (−2.18 to 0.01), p = 0.053.
- Physicians: −0.07 per physician per 100,000 (−0.17 to 0.03), p = 0.159; unadjusted weighted −0.07 (−0.15 to 0.01).
- Neither child poverty nor nonmetro status was correlated with late-stage share in these counties (rho −0.04 and 0.11).
- **Specification sensitivity (dentists, percentage points of late-stage share per 1 dentist per 10,000, HC3):**

| Specification | Weights | Other covariates | Dentist coefficient (95% CI) | p |
|---|---|---|---|---|
| p02b model (`results/p02b_results.md` section D) | none | PCP, nonmetro, smoking | −1.11 (−3.12 to 0.90) | 0.280 |
| p02b covariates, weighted | case count | PCP, nonmetro, smoking | −0.23 (−2.28 to 1.81) | 0.822 |
| Child poverty + nonmetro | none | child poverty, nonmetro | −1.73 (−3.16 to −0.30) | 0.018 |
| Child poverty + nonmetro (the adjusted model above) | case count | child poverty, nonmetro | −1.24 (−2.75 to 0.27) | 0.107 |
| No covariates | case count | none | −1.08 (−2.18 to 0.01) | 0.053 |
| No covariates | none | none | −1.53 (−2.71 to −0.35) | 0.011 |

  The estimate is negative in all six rows (−1.73 to −0.23) but its 95% CI excludes 0 in only two, and it depends on weighting and covariate choice. Adjustment alone did not weaken it: the simple weighted model without covariates is already imprecise (−1.08, −2.18 to 0.01, p = 0.053). Dentists and primary care physicians are correlated (Spearman rho 0.74), so models with both are unstable. Results are exploratory and the abstract describes the adjusted estimate as imprecise.
- Interpretation: the direction is the same, but the weighted linear estimates are imprecise. The Spearman analysis weights each county equally, so small counties with noisy shares count as much as large ones; the weighted model gives large counties more weight. The two answer different questions, and the abstract should not rely on the Spearman result alone.
- Feasibility: with 34 counties, about three predictors is the practical maximum (roughly 10 counties per parameter). Dentist and physician supply are strongly correlated (rho 0.74), so they cannot be separated in one model. A larger adjusted model would overfit.

## Not done
- Race-specific county analyses: only 4 counties publish a Black non-Hispanic late-stage share (21 for White non-Hispanic), and 10 a Black incidence rate, so county analyses use all races.
- Spatial autocorrelation: not assessed [PENDING]; would need a county adjacency file and is of limited value with 34 non-contiguous counties.
