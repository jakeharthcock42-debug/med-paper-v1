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
| Repository county covariates (AHRF 2024–2025, County Health Rankings 2025, USDA RUCC 2023) | `data/public/master_county_ms.csv` at commit b1afd8f | Built by earlier repo scripts |

## Scripts
1. `01_fetch_scp.py`: download SCP exports to `raw/scp/`.
2. `02_extract_uscs.py`: download the USCS zip, check its hash, copy the needed rows to `raw/uscs/`.
3. `03_parse_scp.py`: parse SCP exports to `processed/scp_state_us_rows.csv` and `processed/scp_county_rows.csv`.
4. `04_validate_ws1.py`: Workstream 1 validation.
