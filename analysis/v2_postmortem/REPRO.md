# Offline Reproduction Guide — Trajectory Identity v2.0

Everything in `analysis/v2_postmortem/` runs offline with the Python 3 standard library only (no `numpy`, `scipy`, `pandas`, `scikit-learn`, database, or network access).

```bash
python3 analysis/v2_postmortem/reproduce_postmortem.py
```

The script verifies the SHA-256 digests of `resident_windows_deidentified.csv`, `frozen_artifacts.json`, and `scripts/analysis_v0.11.1_results.json`, recomputes every algebraic and window-level result reported in the v2.0 manuscript, prints a JSON summary, and exits `0` only when `DISCREPANCIES: 0`. The same checks run automatically inside the repository test suite (`python3 -m unittest discover -s scripts/tests -v`).

## Bundled Artifacts

| File | SHA-256 | Contents |
|---|---|---|
| `resident_windows_deidentified.csv` | `bd7aa9b47535ce8cf370b72e5e16808b48fb104efeb21e73f00a703d54da9d1a` | `271` non-overlapping `150`-check-in windows across four resident classes (`Lumen` = `142`, `Sentinel` = `86`, `Watcher` = `28`, `Vigil` = `15`). Carries `agent_class`, `sensor_class` (`physical` vs `behavioral`), within-agent temporal index `window_seq`, instrument-era membership `era_regime` (`B1_ambiguous`, `B1_to_E3`, `crosses_E3`, `E3`), the `25` reduced-signature statistics (`mean`, `std`, `ar1`, pairwise correlations over `(E, I, S, V, phi)`), and `4` log-cadence inter-arrival statistics (`log_dt_p50`, `log_dt_iqr80`, `log_dt_mean`, `log_dt_std`). |
| `frozen_artifacts.json` | `ba4a5ef445c3d809c356efb084d588bfe9f249f9372baa0ea7f3b7853884d8b1` | De-identified numeric vectors from Lumen's `2026-02-22` genesis and `2026-11-27` live signature snapshots (no string labels, visitor records, or identifiers), plus provenance-backed production census summaries from the UNITARES tested-claims ledger (`2026-07-30`) and per-agent inter-check-in interval summaries (`n`, `p10`, `p50`, `p90`, `mean`). |

## Privacy & Provenance Boundary

- **Raw production check-in rows are not published.** Individual timestamped check-in rows (`40,929` rows in the private pull) remain excluded per `experiments/resident-discrimination/.gitignore`. `resident_windows_deidentified.csv` publishes `150`-row window aggregates indexed only by ordinal `window_seq` and categorical `era_regime`, which suffices to reproduce every window-level classification, standardization, weighting, single-era, cross-era, and cadence-baseline result to the exact integer numerator and denominator.
- **Database-wide identity census figures** (`427` genesis signatures, `364` paired signatures, `253` covariance-bearing scorable identities, age-band medians `0.9957` below `20` observations and `0.6311` at `1,000+` observations, and the `2026-07-09` client-migration event counts) are provenance-backed from the audited UNITARES ledger (`docs/ontology/eisv-tested-claims-ledger.md`, rows 6–12); the algebraic mechanism producing the `54/85 = 0.635294` (`~0.633`) ceiling is verified directly by `reproduce_postmortem.py`.
- **Single-agent variance and autocorrelation figures** (`226,305` observations in the May 9 SQLite pass over the `65`-day window, `452` windows of `500`, and `238,643` observations over the `120`-day extended window; `~226,029` in the earlier `paper_figures.py` count) are verified against `scripts/analysis_v0.11.1_results.json`. Raw SQLite state history is not bundled.
