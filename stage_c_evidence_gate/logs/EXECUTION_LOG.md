# Execution and write log

Session started 2026-11-10T16:30:06+01:00 (Europe/Paris; actual machine time). Working root was resolved to `C:\Users\Hugues Esclapez\Desktop\october research projects`. The dedicated output directory is `RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate`. Existing Python: 3.12.10.

## Scope and reads

Read the four existing project Markdown documents, applicable supplied agent instructions, the required dev-data-toolkit guidance and the selected analyze-data-quality skill/references. A small memory lookup supplied navigation only; all quantitative conclusions were checked against current retained artifacts. No portfolio inventory or unrelated professional repository was inspected.

Read exact related research temporary paths named by the historical project report, under `%TEMP%\research_discovery_20261025`, `research_discovery_20261026` and `research_discovery_20261110`. Copied only the five bounded source files and five original metadata files listed in `cache_recovery.json`. Source temp files were not changed.

## Executed calculation/recovery commands

From the research root:
```powershell
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\acquire.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\recover_cached.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\parse_legal_table.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\audit.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\test_audit.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\reproduce.py
python -B RESEARCH_DISCOVERY_20261025\stage_c_evidence_gate\scripts\finalize.py
```

The acquisition command attempted exactly the two specified compressed ranges and one bounded dictionary; all three failed before receiving responses. It was not repeated. Cached recovery and subsequent calculations succeeded. The final offline runner's exact subprocess paths, working directory, times, stdout/stderr and return codes are in `reproduction_run.json`. Selected read-only PowerShell/Python commands inspected schemas, three source records, hashes, skill text and report lines; they did not execute project pipelines.

Independent SQL ran against an in-memory database loaded from the two retained CSVs. No persistent database was created. No project scripts were imported or run. Own helper scripts use the standard library.

## Web checks

Primary legal, statistical and administrative documentation was opened with the available web tool. Selected returned text is saved as JSON strings in `raw/web_*.json`; exact URLs, locators and limitations are in `SOURCE_REGISTER.csv`. These are tool text captures, not HTTP-body archives or newly downloaded microdata. Search results sometimes contain secondary links; substantive conclusions use the primary sources identified in the register.

One Node fetch failed; a Scrapling bulk_get attempt failed because there was no active session. The public RPLS dictionary could not be opened through the web tool. The exact bounded three-certificate ADEME query also failed. A regional RPLS access page returned 403; the SDES access-policy page succeeded. These failures were not taken as proof of universal source absence. No retries of an unchanged failed route were used.

## Corrections during implementation

- Initial legal-table parsing missed the “<=8” table row; the digit parser was corrected and all 33 rows per table then parsed.
- Default Windows text encoding caused a diagnostic read failure; subsequent reads explicitly use UTF-8.
- An initial test command redirected unittest stderr through PowerShell, which displayed NativeCommandError despite all 17 Python tests passing. It also exposed an unclosed CSV-read ResourceWarning. The read was closed via StringIO, and the offline runner now records Python return codes directly. The retained initial `logs/tests.txt` is superseded by `reproduction_run.json`.
- An apply_patch attempt could not match a BOM-prefixed line. Only local helper changes were retried with explicit file text handling; no research source was altered.
- Acquisition helper was hardened after its failed network run so future differing bytes receive a distinct vintage filename and cannot overwrite retained decompressed inputs. Its syntax is checked; its successful-network branch was **not executed**.
- Audit output was extended to include explicitly dated October RNB/BAN/RPLS fields and numeric inputs. Reproduction/tests were rerun after these changes.

## Deliberate writes and side effects

Created reports, CSVs, scripts, source captures/copies, derived tables and logs **only under this output directory**. The final path/size/hash manifest enumerates the delivered artifacts. Bytecode was suppressed with `-B`; SQLite was in-memory. Environment changes such as PYTHONIOENCODING applied only to the command process.

The four protected parent reports are byte-for-byte unchanged according to beginning/end hashes. No unexpected project side effect was observed. The entire workspace was not snapshotted, so this is not a claim of comprehensive workspace immutability.

No installation, credentials inspection, paid service, external model call, institutional contact, restricted microdata access, Git write, publication, large download or causal regression occurred. All future institutional-request text is unsent.
