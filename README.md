# Trajectory Identity: A Dynamical Framework for Behavioral Continuity and What Two Production Instruments Show About Its Limits

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20098168.svg)](https://doi.org/10.5281/zenodo.20098168)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version: v2.0](https://img.shields.io/badge/manuscript-v2.0-blue.svg)](./TRAJECTORY_IDENTITY_PAPER.md)

**Author:** Kenny Wang (Independent Researcher, CIRWEL Systems) — ORCID [0009-0006-7544-2374](https://orcid.org/0009-0006-7544-2374)  
**License:** [CC BY 4.0](./LICENSE)

> **Plain-language summary.** Static credentials (UUIDs, session bindings, hardware-bound keys) decide who is authorized to act at the moment of a call, which no behavioral score can replace. They do not say whether a long-running AI agent still regulates state, recovers from perturbation, or interacts in recognizable ways after configuration drift, client migrations, or backend model swaps. This paper formalizes a bounded *trajectory signature* $\Sigma = (\Pi, \beta, \alpha, \rho, \Delta; \eta)$ for longitudinal **operational continuity** (a symmetric, non-transitive tolerance relation on coverage-admissible signatures rather than strict identity), paired with a genesis-anchored two-tier drift scheme—and then audits what happened when two independent open-source implementations (`unitares` and `anima-mcp`) ran in production. Neither deployment established individual discrimination, and their state-distribution channels failed in opposite directions while both yielded false continuity above $0.60$: the governance path collapsed six terms to two quantities and converged toward the $\alpha$-saturated reference limit $54/85 \approx 0.6353$ above its $0.60$ lineage threshold across the observed resident regime while dropping to $0.123$ on Lumen's governance record across a client migration; the embodied Raspberry Pi path ($N = 1$) lost four of five scored channels to an early `numpy`-free genesis freeze and $11 \to 13$ belief-schema growth, leaving an unscaled center-distance fallback. Re-auditing a $271$-window ($40{,}929$-check-in) four-agent pilot shows that on the same $83$ held-out post-change test windows, pre-change training drops software-agent recall from $57.5\%$ ($23/40$; $60.0\%$ published) to $37.5\%$ ($15/40$; $37.0\%$, $30/81$ across all $160$ post-change windows), whereas a four-feature wall-clock cadence baseline that reads zero state coordinates reaches $98.8\%$ ($82/83$) under every training regime and $100.0\%$ ($50/50$) inside one instrument era. Identity architecture therefore bifurcates: server-recorded credentials own authorization, while trajectory signatures serve solely as advisory continuity telemetry.

---

## Read

- [`TRAJECTORY_IDENTITY_PAPER.md`](./TRAJECTORY_IDENTITY_PAPER.md) — **main manuscript (`v2.0`, 2026-11-28)**; unified ground-up rewrite replacing the incremental `v0.9`--`v0.18` patch sequence
- [`TRAJECTORY_IDENTITY_PAPER.pdf`](./TRAJECTORY_IDENTITY_PAPER.pdf) — compiled `v2.0` PDF (`./scripts/build_pdf.sh`)
- [`TRAJECTORY_IDENTITY_WORKSHOP.md`](./TRAJECTORY_IDENTITY_WORKSHOP.md) & [`TRAJECTORY_IDENTITY_WORKSHOP.pdf`](./TRAJECTORY_IDENTITY_WORKSHOP.pdf) — condensed companion workshop reading draft (`./scripts/build_pdf.sh workshop`; not a separate DOI deposit)
- [`references.bib`](./references.bib) — verified BibTeX matching the manuscript's 44 references
- [`CITATION.cff`](./CITATION.cff) & [`.zenodo.json`](./.zenodo.json) — citation and Zenodo deposit metadata
- [`analysis/v2_postmortem/`](./analysis/v2_postmortem/) — zero-dependency standard-library reproduction suite and de-identified window/snapshot artifacts ([`REPRO.md`](./analysis/v2_postmortem/REPRO.md))

---

## Headline Findings

1. **Formal tolerance continuity and architectural bifurcation (§2--§4).** On coverage-admissible signatures ($\text{active\_weight} \ge w_{\min} > 0$), thresholded trajectory similarity $\Sigma_A \approx_\theta \Sigma_B$ is reflexive and symmetric but non-transitive, making it a Poincaré-Zeeman tolerance relation rather than Leibniz identity. Present-tense accountability (`uuid`, `client_session_id`, explicit `parent_agent_id` lineage, or device-bound keys) and longitudinal behavioral continuity belong to separate layers that must not be fused.
2. **Governance-side postmortem (`unitares`, §5.1).** A missing `preferences["vector"]` key ($0/427$ genesis, active weight $0.85$), belief-to-mean aliasing ($421/427$), $\eta$ re-evaluating $\alpha$ and $\rho$ ($338/427$), a flat legacy coherence input ($p_1$--$p_{99}$ $[0.447, 0.499]$ in April 2026, $98.7\% > 0.45$; $[0.4721, 0.5064] > 0.46$ in the `2026-10-14` $30$-day audit) pinning $\tau = 3.0$ ($421/427$), and double $\varepsilon = 10^{-6}$ covariance regularization on $20$-step ODE histories drove $\text{sim}_\alpha \to 0$ past $\|\Delta\boldsymbol{\mu}\|_2 \approx 0.02$. Mature identities decay into an exact rational ceiling $54/85 = 0.635294$ ($n = 253$ scorable identities, $p_{50} = 0.9803$ overall, $p_{50} = 0.9957$ at $< 20$ obs, $p_{50} = 0.6311$ at $\ge 1{,}000$ obs), sitting above the $0.60$ lineage threshold across the observed resident regime while collapsing to $0.123$ across a `2026-07-09` Python-to-Elixir client migration. Since `2026-11-18` (`#3294`), trajectory deltas no longer modify agent-visible `risk_score` (`applied: false`).
3. **Embodied-side postmortem (`anima-mcp` / Lumen, §5.2).** Lumen's `2026-02-22` genesis froze without `numpy` covariance and with empty $\Pi, \rho, \Delta$ and null $\eta$; later expansion of self-beliefs from $11$ to $13$ caused cosine similarity to return `None` on $\beta$. Four of five channels dropped, leaving $\exp(-2\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2)$ ($0.6152$ at $9.26\sigma$ drift on `2026-07-30`; $0.6553$ on `2026-11-27`, unchanged to $12$ decimal places by the `2026-08-14` `3ac59e6` weight fix). Promoting genesis diagonal `variance` to a $4 \times 4$ covariance matrix in offline replay collapses similarity to $5.69 \times 10^{-7}$.
4. **Empirical bounds and cadence deconfounding (§6).** On $65$ days ($n = 226{,}305$, $452$ windows) and $120$ days ($n = 238{,}643$, $477$ windows) of single-agent embodied operation, window-mean variance stays below $0.015$ ($95\%$ CIs $\le 0.0143$), with slow persistence on three axes ($\text{AR}(1) \in [0.940, 0.978]$) and faster turnover on `clarity` ($\text{AR}(1) = 0.612$). On the $271$-window ($40{,}929$-check-in) four-agent fleet pilot, $59.0\%$ ($111/188$) of training windows preceded or straddled the `2026-04-27` `E3` instrument boundary while all $83$ test windows followed it: cross-era `B1_to_E3` $\to$ `E3` software-agent recall falls to $37.0\%$ ($30/81$), whereas a four-feature wall-clock cadence baseline (`cadence4`, reading zero EISV or $\phi$ coordinates) reaches $98.8\%$ ($82/83$) overall and $100.0\%$ ($50/50$) inside `E3`.

---

## Offline Reproduction

Standard library only (Python 3; no third-party packages, database, or network access):

```bash
python3 analysis/v2_postmortem/reproduce_postmortem.py
python3 scripts/check_release_metadata.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/tests -v
```

`reproduce_postmortem.py` verifies SHA-256 digests of `resident_windows_deidentified.csv`, `frozen_artifacts.json`, and `scripts/analysis_v0.11.1_results.json`, recomputes every algebraic and window-level result in §§5--6, and asserts `DISCREPANCIES: 0`. To rebuild the PDFs (requires `pandoc` and `xelatex`):

```bash
./scripts/build_pdf.sh
./scripts/build_pdf.sh workshop
```

---

## Citation & Release Status

- **Concept DOI (resolves to the latest published Zenodo deposit):** [10.5281/zenodo.20098168](https://doi.org/10.5281/zenodo.20098168)
- **Manuscript in this branch:** `v2.0` (`2026-11-28`); a Zenodo version DOI for `paper-v2.0` is minted only when the author publishes the corresponding GitHub Release.
- **Latest previously deposited Zenodo archive:** [`v0.18`](https://doi.org/10.5281/zenodo.23337710) (`2026-10-13`); earlier versions remain preserved in [GitHub Releases](https://github.com/cirwel/trajectory-identity-paper/releases) and under the concept DOI.

## Companion Work

- [**UNITARES v6**](https://github.com/cirwel/unitares-paper-v6) ([DOI: 10.5281/zenodo.19647159](https://doi.org/10.5281/zenodo.19647159)) — *Information-Theoretic Governance of Heterogeneous Agent Fleets*
- [**A Flat Coherence Score**](https://github.com/cirwel/digital-proprioception-paper) ([DOI: 10.5281/zenodo.21930092](https://doi.org/10.5281/zenodo.21930092)) — production replay and calibration-staleness study of the legacy coherence gate
- [**Accountability Without a Trusted Center**](https://doi.org/10.5281/zenodo.21930161) — federated multi-principal governance testbed and two-host attestation study
