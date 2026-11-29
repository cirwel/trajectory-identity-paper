# Trajectory Identity: A Dynamical Framework for Behavioral Continuity and What Two Production Instruments Show About Its Limits (Workshop Reading Draft)

**Authors:** Kenny Wang, Independent Researcher, CIRWEL Systems (founder@cirwel.org; ORCID 0009-0006-7544-2374)

**Date:** November 28, 2026

**Status:** Workshop working draft — companion reading version, not separately deposited

**Version:** 2.0

> **Companion to** Version 2.0 of the [main preprint](./TRAJECTORY_IDENTITY_PAPER.md) ([concept DOI: 10.5281/zenodo.20098168](https://doi.org/10.5281/zenodo.20098168)). This condensed reading draft shares its formal definitions, dual-instrument postmortem, deconfounding audit, and claim boundaries. Only the main paper is deposited to Zenodo.

---

## Abstract

AI agents are identified for present-tense authorization by static credentials (UUIDs, session bindings, hardware-bound keys), which no behavioral score can replace. Credentials, however, cannot report whether a long-running agent's state regulation, perturbation recovery, or interaction patterns have shifted across configuration edits, client migrations, or backend model transitions. We formalize a bounded **trajectory signature** $\Sigma = (\Pi, \beta, \alpha, \rho, \Delta; \eta)$ over five scored behavioral channels plus a derived homeostatic summary $\eta$ excluded from the similarity sum, defining a symmetric, non-transitive **operational continuity** tolerance relation ($\approx_\theta$) paired with a genesis-anchored two-tier drift scheme.

Auditing two open-source production implementations (`unitares` and `anima-mcp`) with a standard-library offline reproduction suite (`analysis/v2_postmortem/`) shows that neither deployment established individual discrimination, and their state-distribution channels failed in opposite directions while both yielded false continuity above $0.60$. On the governance path, a missing preference vector key, belief-to-mean aliasing, a flat legacy coherence input, and double-$\varepsilon$ covariance regularization collapsed six terms to two quantities and drove mature identities toward the $\alpha$-saturated reference limit $54/85 \approx 0.6353$ ($n = 253$ scorable identities, $p_{50} = 0.9803$ overall, $p_{50} = 0.6311$ at $\ge 1{,}000$ observations) above its $0.60$ lineage threshold across the observed resident regime, while a Python-to-Elixir client cutover dropped Lumen's governance score to $0.123$. On the embodied Raspberry Pi path ($N = 1$), an early `numpy`-free genesis snapshot and $11 \to 13$ belief-schema growth stripped four of five scored terms, reducing lineage similarity to $\exp(-2\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2)$ ($0.615$ at $9.26\sigma$ drift). Re-auditing a $271$-window ($40{,}929$-check-in) four-agent pilot shows that $59.0\%$ of training windows preceded or straddled an instrument-era change; on the same $83$ held-out post-change test windows, training strictly on pre-change windows drops software-agent recall from $57.5\%$ ($23/40$; $60.0\%$ published) to $37.5\%$ ($15/40$; $37.0\%$, $30/81$ across all $160$ post-change windows), whereas a four-feature wall-clock cadence baseline reading zero state coordinates achieves $98.8\%$ ($82/83$) under every training regime and $100.0\%$ ($50/50$) inside one era. Identity architecture therefore bifurcates: server-recorded credentials own authorization, while trajectory signatures remain advisory continuity telemetry.

---

## 1. Motivation and Related Work

Static credentials solve present-tense attribution and access control (Friedrichs et al., 2026; Wang, K., 2026c), whereas externalized memory hierarchies and identity graphs maintain content continuity (Packer et al., 2023; Park et al., 2023; Platnick et al., 2025; Lee, 2025). Neither mechanism directly characterizes whether an agent's closed-loop behavioral dynamics remain stable across software or model transitions—a gap underscored by Kang et al. (2026), who find across $5{,}760$ runs that reloading identical persona and memory files onto a new backend LLM induces substantial behavioral drift invisible to verbal self-checks. Meanwhile, coding-agent fingerprinting studies show that surface text features fail behind harnesses, whereas procedural action traces (*ProcGrep*, Oderinwale, 2026) and active failure-recovery probes (*LIDAR*, Wang, C. et al., 2026) recover model habits.

Drawing on dynamical cognitive science and enactive agency as structural neighbors rather than literal biological or free-energy claims (Beer, 1995; Di Paolo, 2005; Barandiaran, Di Paolo, & Rohde, 2009; Seth, 2013; Candia-Rivera, 2026), we formalize **trajectory signatures** for bounded $O(W)$ behavioral continuity monitoring, and evaluate them against cautionary lessons from behavioral biometrics: spoofing susceptibility (Kumar, Isik, & Phoha, 2021) and **template aging** (Uludağ, Ross, & Jain, 2004).

**Principle 1.1 (Identity Bifurcation).** *Present-tense write authority belongs exclusively to deterministic session and cryptographic bindings (`uuid`, `client_session_id`, explicit `parent_agent_id` lineage); trajectory signatures ($\Sigma$) operate beside them strictly as non-authoritative continuity telemetry.*

---

## 2. Formal Specification ($\Sigma$ and $\approx_\theta$)

Given a rolling window of $W$ observations over state $\mathbf{x}_t \in \mathbb{R}^d$ inside viability bounds $V_{\text{env}}$, the trajectory signature $\Sigma = (\Pi, \beta, \alpha, \rho, \Delta; \eta)$ comprises five scored channels and one derived view:

| Channel | Default Weight | Summary & Similarity Function |
|---|---:|---|
| $\alpha$ (State distribution) | $0.30$ | Window mean $\boldsymbol{\mu}$, empirical covariance $C_\alpha$; single-$\varepsilon$ Bhattacharyya $\exp(-D_B)$ |
| $\rho$ (Recovery profile) | $0.22$ | Perturbation-return time constants $\boldsymbol{\tau}$ (s); $\exp(-\text{mean}|\ln(\tau_1/\tau_2)|)$ (`null` if unexercised) |
| $\Pi$ (Preference profile) | $0.18$ | Confidence-weighted learned valence vector $\boldsymbol{\pi}$; mapped cosine $(\cos + 1)/2$ |
| $\beta$ (Self-beliefs) | $0.18$ | Evidence-updated self-hypothesis vector $\mathbf{b}$ over shared keys; mapped cosine |
| $\Delta$ (Relational) | $0.12$ | Social valence and interaction entropy; $1 - |v_1 - v_2|/2$ |
| $\eta$ (Homeostatic view) | — | Derived tuple $(\boldsymbol{\mu}, C_\alpha, \boldsymbol{\tau}, V_{\text{env}})$; **excluded from similarity** to prevent double-counting |

Over simultaneously observed, schema-compatible channels $\mathcal{A} \subseteq \{\Pi, \beta, \alpha, \rho, \Delta\}$, similarity renormalizes as $\text{sim}(\Sigma_1, \Sigma_2) = (\sum_{i \in \mathcal{A}} w_i \text{sim}_i) / (\sum_{i \in \mathcal{A}} w_i)$, reported alongside `active_weight`. On coverage-admissible signatures ($\text{active\_weight} \ge w_{\min} > 0$), thresholding defines **operational continuity** ($\Sigma_A \approx_\theta \Sigma_B \iff \text{sim}(\Sigma_A, \Sigma_B) > \theta$): a reflexive, symmetric, **non-transitive** tolerance relation, never transitive Leibniz equality.

To separate sudden compromise from slow drift, a genesis anchor $\Sigma_0$ is checked alongside step-to-step coherence under asymmetric defaults $\theta_{\text{lineage}} < \theta_{\text{anomaly}}$ ($0.60 < 0.70$). However, freezing $\Sigma_0$ permanently at maturity exposes long-running agents to both distributional and schema-level **template aging** (Uludağ et al., 2004), while passive trajectories remain subject to Block's (1981) replay/cron objection unless paired with active perturbation probes (§4).

---

## 3. Dual Production Postmortem (`unitares` vs. `anima-mcp`)

Neither production deployment established individual discrimination, and their $\alpha$ channels failed in **opposite** directions (verified in `analysis/v2_postmortem/reproduce_postmortem.py`):

1. **Governance path (`unitares`, $427$ genesis / $253$ scorable identities).** `_compute_preferences` omitted the `vector` key ($0/427$, active weight $0.85$); `_compute_beliefs` aliased `attractor.center` ($421/427$); $\eta$ re-evaluated $\alpha$ and $\rho$ ($338/427$); and flat legacy coherence ($p_1$--$p_{99}$ $[0.447, 0.499]$ in April 2026, $98.7\% > 0.45$; $[0.4721, 0.5064]$ in the `2026-10-14` $30$-day audit, never crossing $< 0.46$) pinned $\tau = 3.0$ ($421/427$) for unconditional free credit. Meanwhile, double $\varepsilon = 10^{-6}$ covariance regularization on $20$-step ODE histories drove $\text{sim}_\alpha \to 0$ past $\|\Delta\boldsymbol{\mu}\|_2 \approx 0.02$. In the $\text{sim}_\alpha \to 0$ limit, the composite approaches the $\alpha$-saturated reference limit:
   $$\lim_{\text{sim}_\alpha \to 0,\ \Delta\text{margin} \to 0} \text{sim}_{\text{UNITARES}} = \frac{0.15(1) + 0.25(0) + 0.20(1) + 0.10(1) + 0.15(0.60)}{0.85} = \frac{54}{85} \approx \mathbf{0.6353}.$$
   Across $n = 253$ identities, `lineage_similarity` decays with age from $p_{50} = 0.9957$ ($< 20$ obs) to $p_{50} = 0.6311$ ($\ge 1{,}000$ obs; overall $p_{50} = 0.9803$), clustering five residents within $0.6328$--$0.6423$ above the $0.60$ lineage threshold across the observed resident regime—while dropping to $0.123$ ($1{,}746$ of $1{,}891$ alerts) when Lumen migrated from a Python producer (which pushed an external Anima genesis) to an Elixir broker (`anima-broker-ex`) that triggered synthesized EISV comparison against that Anima genesis on `2026-07-09`. Since `2026-11-18` (`#3294`), trajectory deltas no longer modify `metrics.risk_score` (`applied: false`).
2. **Embodied path (`anima-mcp` / Lumen, $N = 1$).** Lumen's `2026-02-22` genesis froze without `numpy` covariance and with empty $\Pi, \rho, \Delta$ and null $\eta$; later expansion of self-beliefs from $11$ to $13$ caused cosine similarity to return `None` on $\beta$. Four of five channels dropped (`active_weight = 0.30`, abstaining under $w_{\min} = 0.50$), leaving $\exp(-2\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2)$ ($0.6152$ at $9.26\sigma$ drift on `2026-07-30`; $0.6553$ on `2026-11-27`, unchanged to $12$ decimals by `3ac59e6`). Promoting genesis diagonal `variance` ($n_{\text{eff}} \approx 2$--$6$ under strong autocorrelation) to a $4 \times 4$ covariance matrix plunges self-similarity to $5.69 \times 10^{-7}$.

---

## 4. Empirical Observations and Deconfounding Baselines

- **Single-agent embodied stability ($65$d and $120$d).** Over $n = 226{,}305$ observations ($452$ windows of $500$, `2026-01-11`--`03-16`; extended check $n = 238{,}643$, $477$ windows to `05-09`), Lumen's four coordinates (`warmth` mean $0.4129, p_{50} = 0.4200$; `clarity` $0.8174, p_{50} = 0.8530$; `stability` $0.8907, p_{50} = 0.9120$; `presence` $0.8326, p_{50} = 0.8990$) keep between-window mean variance strictly below $0.015$ ($95\%$ bootstrap CIs $\le 0.0143$), with slow persistence on three axes ($\text{AR}(1) \in [0.940, 0.978]$) and faster turnover on `clarity` ($\text{AR}(1) = 0.612$). Stored recovery reported $n = 12$ online episodes ($p_{50} = 89.7\text{ s}$, mean $125.8\text{ s}$), not yet reconstructed from raw history.
- **Four-agent fleet pilot ($271$ windows, $40{,}929$ check-ins) vs. cadence baseline.** Re-auditing the $25$-D $(E, I, S, V, \phi)$ nearest-centroid pilot (`resident_windows_deidentified.csv`) reveals that $111/188$ ($59.0\%$) of training windows preceded or straddled the `2026-04-27` `E3` instrument boundary while all $83$ test windows lay inside `E3`. On the **same $83$ held-out `E3` test windows**, training strictly on pre-`E3` windows drops software-agent recall from $57.5\%$ ($23/40$; $60.0\%$ published) to **$37.5\%$ ($15/40$)** ($37.0\%$, $30/81$ across all $160$ `E3` windows; $46.2\%$, $12/26$ on the `E3`-only $70/30$ split). By contrast, a **four-feature wall-clock cadence baseline** (`cadence4` over $\ln\Delta t$, reading zero state coordinates) achieves **$98.8\%$ ($82/83$)** under every training regime, **$100.0\%$ ($50/50$)** on the `E3` split, and **$91.2\%$ ($146/160$)** across full eras—because LaunchAgent timers ($p_{50} \approx 183.5\text{ s}, 302.0\text{ s}, 1{,}801.6\text{ s}$) and edit-hook bursts ($p_{50} = 117.0\text{ s}$, mean $964.8\text{ s}$) mechanically drive step-to-step state dispersion.
- **Surface-text LLM pilot ($n = 30$ calls).** Across three `gpt-5.5` reasoning-effort settings ($5$ prompts $\times 2$ runs), $13$ text-surface features yielded a $0.87$ descriptive between/within ratio (`low`-effort run-to-run distance mean $2.028, p_{50} = 2.201 >$ `low`-vs-`xhigh` mean $1.874, p_{50} = 1.523$).

---

## 5. Conclusion and Next Steps

Trajectory signatures formalize a bounded tolerance relation for behavioral continuity, not agent identity. Production experience across two codebases shows that silent missing-channel renormalization, coordinate aliasing, schema evolution, and schedule-cadence confounds readily masquerade as stability or individuality unless tested against algebraic limits and zero-state clock baselines. Settling whether behavioral trajectories discriminate individuals requires four proposed pre-registrable tests (main paper §7.2): schedule-swapped matched-harness cohorts, counterbalanced adapter $\times$ model transitions, crossover physical niche transplants, and active perturbation-recovery probing.

---

## Selected References

- Barandiaran, X. E., Di Paolo, E. A., & Rohde, M. (2009). Defining agency. *Adaptive Behavior*, 17(5), 367--386.
- Beer, R. D. (1995). A dynamical systems perspective on agent-environment interaction. *Artificial Intelligence*, 72(1--2), 173--215.
- Block, N. (1981). Psychologism and behaviorism. *The Philosophical Review*, 90(1), 5--43.
- Candia-Rivera, D. (2026). Interoceptive machine framework. *Physics of Life Reviews*, 58, 18--35.
- Di Paolo, E. A. (2005). Autopoiesis, adaptivity, teleology, agency. *Phenomenology and the Cognitive Sciences*, 4(4), 429--452.
- Friedrichs, K., Harding, F., Lehmann, A., & Lysyanskaya, A. (2026). Device-bound anonymous credentials with(out) trusted hardware. *EUROCRYPT 2026*, LNCS, 345--375.
- Kang, Y., et al. (2026). Towards identity-preserving LLM agents under model transition. *arXiv:2611.10628*.
- Kumar, R., Isik, C., & Phoha, V. V. (2021). Treadmill assisted gait spoofing (TAGS). *Digital Threats*, 2(3), 1--17.
- Lee, M. (2025). Emergence of self-identity in artificial intelligence. *Axioms*, 14(1), 44.
- Oderinwale, H. (2026). Agent trajectories as programs. *arXiv:2606.16988*.
- Platnick, D., et al. (2025). ID-RAG. *arXiv:2509.25299*.
- Seth, A. K. (2013). Interoceptive inference, emotion, and the embodied self. *Trends in Cognitive Sciences*, 17(11), 565--573.
- Uludağ, U., Ross, A., & Jain, A. K. (2004). Biometric template selection and update. *Pattern Recognition*, 37(7), 1533--1542.
- Wang, C., et al. (2026). Who is behind the harness? *arXiv:2609.28559*.
- Wang, K. (2026a). *UNITARES* (v6.9.4). Zenodo. https://doi.org/10.5281/zenodo.19647159
- Wang, K. (2026b). *A flat coherence score* (v2.0.1). Zenodo. https://doi.org/10.5281/zenodo.21930092
- Wang, K. (2026c). *Accountability without a trusted center* (v1.3). Zenodo. https://doi.org/10.5281/zenodo.21930161
