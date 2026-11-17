# Reproduce this evidence gate

Stage B feasibility. All outputs and deliberate edits are inside this folder. The four parent Markdown documents are protected by recorded SHA-256 checks.

## Offline command

From this directory:

```powershell
python -B scripts\reproduce.py
```

From the research root:

```powershell
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\reproduce.py
```

Uses the existing Python interpreter and its standard library only. No package installation, network access, external model, project pipeline or temporary source directory is required. Python 3 is required; the actual version is recorded in `logs/final_validation.json`.

Execution order:
1. `parse_legal_table.py`: reparse frozen legal capture into threshold table.
2. `reproduce_cohort.py`: recompute cohort, every candidate association, reciprocal cardinality, observed schema; compare Python with in-memory SQLite.
3. `audit.py`: regenerate the 318-row treatment audit and diagnostics.
4. `test_audit.py`: run 17 tests, including historical hashes and four parent-report hashes.

Writes are limited to `derived/`, `DPE_TREATMENT_AUDIT.csv` and `logs/reproduction_run.json`. It does not alter `raw/`. The run log contains exact subprocess arguments, timestamps, return codes, stdout and stderr. Reproduction validates numerical consistency, not official attestation equivalence or outcomes.

To inspect a synthetic area boundary:

```powershell
python -B -c "import sys; sys.path.insert(0,'scripts'); from classification import classify; print(classify('15.75',414,0)); print(classify('15.8',414,0))"
```

This example is synthetic and is not inserted into the observed audit.

## Optional source recovery — not needed for offline reproduction

`scripts/acquire.py` contains the bounded historical ZIP payload ranges, size limits, source URLs and expected hashes. It rejects an ignored/short Range response. A differing compressed hash is saved under a distinct vintage name; retained decompressed sources cannot be replaced. It logs response metadata if a response is obtained. This run's socket failures are in `logs/acquisition.jsonl`; no current server response headers were obtained.

`scripts/recover_cached.py` records the one-time recovery from the exact historical research temp paths. Do not run it on a different machine expecting those paths to exist; the files it preserved are now included under `raw/`. It is not part of the reproduction chain.

The original compressed relation member and original XLSX dictionary remain absent. Do not regenerate compressed bytes and pretend they are the historical archive payload.

## Evidence artifacts

- `SOURCE_REGISTER.csv`: source URLs, locators, local captures and limitations.
- `logs/file_manifest.csv`: path, bytes and SHA-256 of delivered artifacts at finalization (excluding itself and the final validation receipt).
- `logs/protected_baseline.json`: original four report hashes.
- `logs/cache_recovery.json`: recovered file paths, times and hash comparisons.
- `raw/web_*.json`: JSON-encoded text returned by the web tool, **not raw HTTP response bodies**. URLs, tool locators and viewed sections are retained. These captures support offline inspection of the selected passages, not full reproduction of a live website.
- `logs/EXECUTION_LOG.md`: successful work, failed attempts and write boundaries.

CSV status strings are intentional: UNRESOLVED, UNAVAILABLE, NOT_RETURNED, NOT_QUERIED and UNOBSERVED have different meanings. Empty/omitted external JSON fields are not evidence of zero. October values are explicitly dated; no fresh November certificate label is presented.
