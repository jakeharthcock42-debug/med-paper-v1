# Paper 02 conference abstract (branch `paper02-conference-abstract`)

Started 2026-12-12 from Jake's "Conference Abstract Finalization" brief (relayed by GUPPI). Public aggregate data only; no UMMC data. Builds on `../phase1/` (unchanged).

- **Primary version:** `reports/abstract-conference-1800char.md`. Target: ≤1,800 characters including spaces across Introduction, Methods, Results and Conclusions; title ≤15 words (target limits recommended by GUPPI for a Dec 16, 2026 poster deadline; not confirmed by Jake).
- **Backup version:** `reports/abstract-conference-backup-500w.md` (250–500 words including title and headings).
- **Methods, hierarchy, blockers and validated results table:** `reports/conference_methods_results.md`.
- **Human Research Office determination request (draft, not sent):** `hro-determination-request-draft.md`.

## Run order (from this folder; Python packages in `../phase1/requirements.txt`)
1. `python scripts/c00_public_stage_options.py`: SCP form options and USCS column lists (task 4).
2. `python scripts/c01_uscs_byage_us.py`: downloads the USCS ASCII zip (SHA-256 checked) and computes US age-adjusted rates from national age-specific counts.
3. `python scripts/c02_conference_analysis.py`: primary, secondary and sensitivity analyses. Needs `../phase1/processed/` and `../phase1/raw/uscs/`.
4. `python scripts/c03_count_abstract.py reports/<abstract>.md`: character and word counts.

## Sources
- State Cancer Profiles exports (2025 submission), fetched 2026-12-12: `../phase1/raw/scp_exports_bundle.txt`, `../phase1/raw/scp/retrieval_log.json`.
- U.S. Cancer Statistics ASCII tables 1999–2023 (Nov 2025 submission, released June 2026): https://www.cdc.gov/cancer/uscs/USCS-1999-2023-ASCII.zip.
- 2000 US standard population, 19 age groups: https://seer.cancer.gov/stdpopulations/stdpop.19ages.html (retrieved 2026-12-12).
- CDC WONDER API policy (national-only for NCHS mortality): https://wonder.cdc.gov/wonder/help/wonder-api.html.

## Update 2026-12-12 (v3, 2019–2023 WONDER mortality)
- **Primary abstract v3:** `reports/abstract-aao-v3.md` (1,800 characters or fewer; counts inside). **Backup v3:** `reports/abstract-backup-mas-v3.md` (250–500 words). `reports/abstract-aao-v2.md` (placeholders) and `reports/abstract-fallback-2020-2024.md` are superseded/fallback; `reports/abstract-conference-*.md` are the earlier 2020–2024 versions.
- **WONDER inputs:** `raw/wonder/` (9-decimal exports plus the 1-decimal cross-check pull, unchanged). Run `python scripts/c04_wonder_mortality.py --help`; the exact command is in `reports/wonder_update_2026-12-12.md`. Output: `processed/wonder_mortality_2019_2023.csv`, `reports/c04_wonder_output.md`.
- **Mentor briefing (draft, Jake only):** `reports/mentor-briefing-draft.md`. **HRO draft v3:** `hro-determination-request-v3-draft.md`.
- Source: CDC WONDER, https://wonder.cdc.gov/controller/datarequest/D158 (Underlying Cause of Death 2018–2024, Single Race), retrieved 2026-12-12.
