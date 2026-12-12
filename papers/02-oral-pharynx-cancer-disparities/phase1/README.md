# Paper 02, Phase 1 research expansion (branch `paper02-phase1-expansion`)

Started 2026-12-12 from Jake's "Paper 02: Phase 1 Research Expansion" plan. All work here is new; draft-v3, the paper README and the original `results/` files are unchanged. Public aggregate data only. No UMMC data.

## Layout
- `raw/`: source files as downloaded (SCP CSV exports; row subsets copied unchanged from the USCS ASCII tables). Not edited by hand.
- `processed/`: tidy tables built from `raw/` by the scripts.
- `scripts/`: numbered scripts; run from this folder in order (Python 3 with pandas, numpy, scipy, statsmodels).
- `reports/`: workstream reports and the proposed abstract.

## Sources (retrieved 2026-12-12)
| Source | URL | Notes |
|---|---|---|
| State Cancer Profiles CSV exports, oral cavity and pharynx (site 003), MS, AL, AR, LA, TN; race 00/07/28; all stages, late stage (211), mortality | statecancerprofiles.cancer.gov (exact URLs in `raw/scp/retrieval_log.json`) | Incidence and stage 2019–2023, mortality 2020–2024; NPCR 2025 submission |
| CDC/NCI U.S. Cancer Statistics ASCII data tables 1999–2023 (Nov 2025 submission, released June 2026) | https://www.cdc.gov/cancer/uscs/USCS-1999-2023-ASCII.zip (SHA-256 291765c9…6df7) | Rows kept: `raw/uscs/` |
| PubMed (NCBI E-utilities) | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/ | Queries in `reports/ws6_pubmed_log.md` |
| Repository county covariates | `data/public/master_county_ms.csv` at commit b1afd8f | Built by earlier repo scripts. **Not re-downloaded in Phase 1.** |
| AHRF 2024–2025 (dentists per 10,000 from `ahrf_dent_*`, population) | https://data.hrsa.gov/data/download?data=AHRF (`AHRF_2024-2025_CSV.zip`, released Dec 2025) | Retrieval date not recorded in the repo's `data-sources.md` [PENDING]; build script `scripts/public-data/build_ahrf.py` |
| County Health Rankings 2025 (primary care physicians, poverty, uninsured, rurality, race) | https://www.countyhealthrankings.org/health-data/mississippi/data-and-resources | Pulled 2026-11-26 per `data-sources.md` |
| USDA ERS Rural-Urban Continuum Codes 2023 (nonmetro = codes 4–9) | https://www.ers.usda.gov/data-products/rural-urban-continuum-codes | Retrieval date not recorded [PENDING] |
| CDC PLACES 2025 release (current smoking, used only in the sensitivity table) | https://data.cdc.gov/resource/swc5-untb.csv | Release rows updated 2025-12-04; the smoking pull date is not recorded [PENDING] |

## Environment
Python 3 with the packages in `requirements.txt` (versions used on 2026-12-12). `tabulate` is needed only to re-run the earlier repository scripts that write markdown tables with pandas.

The `retrieved` times in `raw/scp/retrieval_log.json` are America/Chicago (-06:00). The first run wrote them without an offset; the offset was added afterward, and script 01 now writes it.

## Scripts
1. `01_fetch_scp.py`: download SCP exports to `raw/scp/`.
2. `02_extract_uscs.py`: download the USCS zip, check its hash, copy the needed rows to `raw/uscs/`.
3. `03_parse_scp.py`: parse SCP exports to `processed/scp_state_us_rows.csv` and `processed/scp_county_rows.csv`.
4. `04_validate_ws1.py`: Workstream 1 validation.
5. `05_benchmark_ws2.py`: Workstream 2 benchmarking (MS, AL, AR, LA, TN, US).
6. `06_subsite_ws3.py`: Workstream 3 national subsite table.
7. `07_county_bias_ws4.py`: Workstream 4 county selection bias.
8. `08_robustness_ws5.py`: Workstream 5 robustness (bootstrap seed 20261212).
9. `09_pubmed_ws6.py`: Workstream 6 PubMed search (hit counts change with run date).

`raw/scp/` per-file exports are scratch output of script 01 and are not committed; script 01 bundles them, unchanged, into `raw/scp_exports_bundle.txt`.

## Reports
- `reports/executive_summary.md`: summary, recommendations, what was not done.
- `reports/ws1_validation_report.md` (+ `ws1_validation_output.md`): validated results table and discrepancies.
- `reports/ws2_benchmark_report.md` (+ `ws2_benchmark_output.md`): national and regional comparison.
- `reports/ws3_subsite_feasibility.md` (+ `ws3_subsite_output.md`).
- `reports/ws4_county_bias_report.md` (+ `ws4_county_bias_output.md`).
- `reports/ws5_robustness_report.md` (+ `ws5_robustness_output.md`).
- `reports/ws6_literature_gap.md` (+ `ws6_pubmed_log.md`).
- `reports/abstract-phase1-proposed.md`: proposed abstract, change list, numbers and sources table. Proposal only.
