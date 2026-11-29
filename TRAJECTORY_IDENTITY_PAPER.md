# Trajectory Identity: A Dynamical Framework for Behavioral Continuity and What Two Production Instruments Show About Its Limits

**Authors:** Kenny Wang, Independent Researcher, CIRWEL Systems (founder@cirwel.org; ORCID 0009-0006-7544-2374)

**Date:** November 28, 2026

**Status:** Preprint

**Version:** 2.0

> **Version note.** Version 2.0 is a ground-up rewrite consolidating versions 0.9 through 0.18 into a single unified text. It preserves the formal section numbering of Sections 3.1--3.6 and 4.1--4.3, dissolves all post-publication errata blocks into the main exposition, incorporates a dual-instrument algebraic postmortem and a zero-dependency offline reproduction suite (`analysis/v2_postmortem/`), and situates the work against 2020--2026 literature on biometric template aging, interoceptive control, procedural agent fingerprinting, and model transitions. Earlier archived versions remain available under the [concept DOI](https://doi.org/10.5281/zenodo.20098168).

---

## Abstract

AI agents are conventionally identified by static credentials—UUIDs, session bindings, or cryptographic keys—or by ever-growing memory logs. Credentials establish present-tense authorization and attribution, which no behavioral score can replace, yet they say nothing about whether a long-running agent continues to regulate state, recover from perturbation, or interact in recognizable ways after configuration drift, client rewrites, or backend model transitions. Motivated by enactive cognitive science, dynamical systems, and interoceptive control, we formalize a **trajectory signature** Sigma = (Pi, Beta, Alpha, Rho, Delta; Eta) over five scored behavioral summary channels (preference profile, self-belief pattern, state-distribution summary, recovery time constants, and relational disposition) plus a derived homeostatic summary Eta held out of the similarity sum. Pairwise comparison defines a symmetric, non-transitive tolerance relation—**operational continuity** rather than Leibniz identity—paired with a genesis-anchored two-tier drift scheme.

We then report what happened when two independent open-source implementations of this specification ran in production across an embodied agent (Lumen, Raspberry Pi) and a multi-agent governance substrate (UNITARES), accompanied by a standard-library offline reproduction suite. Neither deployment established individual discrimination, and their state-distribution channels failed in opposite directions while both yielded false continuity above 0.60. On the governance path, a missing preference vector key, belief-to-mean aliasing, a pinned legacy coherence input that prevented recovery dips from registering, and double-epsilon covariance regularization collapsed six nominal terms to two quantities; as drift accumulated, similarity converged toward the alpha-saturated reference limit 54/85 = 0.6353 (n = 253 scorable identities, p50 = 0.9803 overall, p50 = 0.9957 below 20 observations, p50 = 0.6311 at 1,000 or more observations), sitting above its 0.60 lineage threshold across the observed resident regime while dropping to 0.123 on Lumen's governance record across a Python-to-Elixir client migration. On the embodied path (N = 1), a genesis snapshot frozen without covariance or populated side channels, compounded by belief-vector schema growth from 11 to 13 dimensions, dropped four of five scored terms and reduced continuity to a center-distance exponential that still scored 0.615 at 9.26 standard deviations of drift.

Offline empirical audits reinforce these limits. On 65 calendar days of single-agent embodied operation (n = 226,305 observations across 452 windows; extended check n = 238,643 over 120 days), window means stay within a bounded band (between-window variance below 0.015), consistent with within-era persistence of a coupled room-and-hardware process. Conversely, a re-audit of a 271-window, four-agent fleet pilot (40,929 check-ins) shows that 59.0% of its training windows preceded or straddled an instrument-era change while all 83 test windows followed it; on the same 83 held-out post-change test windows, training strictly on pre-change windows drops software-agent recall from 57.5% (23/40; 60.0% published) to 37.5% (15/40; 37.0%, 30/81 across all 160 post-change windows), whereas a four-feature wall-clock cadence baseline that reads zero state coordinates reaches 98.8% (82/83) under every training regime and 100.0% (50/50) within a single era. Individual trajectory discrimination remains open. The durable architecture bifurcates identity: server-recorded credentials own present-tense authorization, while trajectory signatures serve solely as advisory continuity telemetry.

---

## 1. Introduction: Behavioral Continuity Alongside Conferred Identity

### 1.1 The Gap Static Identifiers Leave Open

Production AI agent systems rely on conferred identifiers—database UUIDs, session-scoped bearer bindings, and hardware-attested keys—to decide who may write to a record and where attribution belongs. That reliance is sound and irreplaceable: present-tense authorization requires a deterministic, unforgeable proof of session or key possession, not a statistical similarity score.

Yet static identifiers are silent on a second, distinct engineering question: **longitudinal behavioral continuity**. When an autonomous daemon, coding worker, or embodied assistant runs across weeks, restarts across host processes, swaps client adapters, or migrates to a new foundation model while retaining its identifier and external memory files, the credential continues to verify unchanged even if the system's operational behavior has shifted completely. Recent empirical studies of LLM agents under backend model transitions confirm that reloading identical persona prompts, memory stores, and rules onto a replacement model frequently induces behavioral drift that verbal self-checks fail to detect (Kang et al., 2026). Conversely, accumulating raw interaction transcripts to preserve continuity creates unbounded context and storage growth without supplying a compact criterion for when an agent's dynamics have departed from its historical regime.

This paper investigates a dynamical alternative for that longitudinal role: characterizing an agent over time by a bounded **trajectory signature** $\Sigma$ computed from time-series of internal state, preferences, self-beliefs, recovery episodes, and interaction summaries. Rather than asking *"Does this process hold the token?"* (the authorization question), a trajectory signature asks *"Does this process still inhabit a recognizable region of state space and return from perturbation in a characteristic way?"* (the continuity question).

### 1.2 Architectural Posture and Contributions

Earlier working versions of this manuscript (versions 0.9--0.14) framed trajectory signatures ambitiously as an alternative foundation for agent identity itself, before subsequent corrections (versions 0.15--0.18) added post-hoc caveats when production audits uncovered severe instrumentation confounds. Version 2.0 replaces that layered patchwork with a single unified account that puts the mathematical proposal and its empirical postmortem on equal footing.

Specifically, this paper makes four contributions:

1. **A formal tolerance-continuity specification with explicit architectural bifurcation (§2--§4).** Motivated by enactive agency theory, dynamical systems, and interoceptive control, we formalize the composite signature $\Sigma = (\Pi, \beta, \alpha, \rho, \Delta; \eta)$, prove why thresholded similarity defines a non-transitive *operational continuity* tolerance relation ($\approx_\theta$) rather than strict Leibniz identity, analyze genesis-anchored two-tier drift detection ($\theta_{\text{lineage}} < \theta_{\text{anomaly}}$) against biometric template aging, and formalize the **bifurcation principle**: cryptographic/record bindings own present-tense identity and access control, while trajectory signatures remain non-authoritative continuity telemetry.
2. **An algebraic and deployment postmortem of two production instruments (§5).** We audit two independent open-source implementations—the fleet-governance path in `unitares` (CIRWEL, 2026b) and the embodied path in `anima-mcp` (CIRWEL, 2026a)—and show that neither deployment established individual discrimination, while their $\alpha$ channels failed in **opposite** directions (hyper-strict covariance saturation $\to 0$ on `unitares` vs. covariance-free Euclidean fallback on `anima-mcp`) yet produced the same operational symptom of false continuity above $0.60$. On the governance path, producer-consumer key mismatch, coordinate aliasing, a flat upstream coherence signal, and double-$\varepsilon$ covariance regularization reduced six nominal terms to two quantities and drove mature identities toward the $\alpha$-saturated reference limit $54/85 \approx 0.6353$ above the $0.60$ lineage threshold across the observed resident regime. On the embodied path ($N = 1$), an early genesis freeze without `numpy` covariance and subsequent belief-schema growth ($11 \to 13$ dimensions) stripped four of five scored terms, reducing lineage similarity to $\exp(-2\|\mu_t - \mu_0\|_2)$.
3. **A deconfounded empirical audit with boring baselines and offline reproduction (§6).** Alongside $65$-day ($n = 226{,}305$) and $120$-day ($n = 238{,}643$) single-agent stability measurements on an embodied Raspberry Pi agent (Lumen) and a negative $30$-call surface-text LLM pilot, we re-audit a $271$-window ($40{,}929$-check-in) four-agent fleet study using instrument-era boundaries and a zero-state-coordinate wall-clock cadence baseline. Cross-era transfer collapses software-agent recall to $37.0\%$ ($30/81$), while four summary statistics of inter-check-in intervals ($\Delta t$) classify the same four agents at $98.8\%$ ($82/83$) overall and $100.0\%$ ($50/50$) within a single era. Every algebraic and window-level calculation reproduces offline via Python's standard library (`analysis/v2_postmortem/reproduce_postmortem.py`).
4. **A claim-status ledger and falsifiable experimental protocol (§7).** Separating operational, measured, interpretive, and open claims, we specify four concrete experimental designs—matched-cadence same-harness separation, controlled harness/model transition, embodied niche transplant, and active perturbation-recovery probing—required before any claim of individual trajectory discrimination can be earned.

### 1.3 What We Do Not Claim

Clarity about negative and open boundaries is load-bearing here:

- **No interiority or biological equivalence.** Terms such as *proprioception*, *interoception*, *homeostasis*, and *self-maintenance* describe computational state-estimation and control architectures. They do not assert subjective experience, phenomenal selfhood, or literal metabolic autopoiesis.
- **No variational free-energy derivation.** While active and interoceptive inference provide conceptual neighbors (§1.4, §2.1), neither $\Sigma$ nor the underlying UNITARES/Anima coordinates compute variational free energy.
- **No validated individual discrimination or impersonation defense.** Neither deployed instrument separates individual agents once harness, schedule cadence, and instrument era are controlled, and passive behavioral summaries can be replayed or forged by a knowledgeable adversary (§4.6).
- **No authority over access or risk gates.** Trajectory similarity never grants write access, never substitutes for session or key proofs, and—following the `2026-11-18` boundary isolation in UNITARES—no longer modifies agent-visible risk scores.

### 1.4 Related Work

Our framework and postmortem sit at the intersection of five literatures that rarely cross-cite one another.

**Agent memory, persona persistence, and topological continuity.** Persistent LLM agents typically ground longitudinal coherence in externalized memory hierarchies or retrieval graphs: MemGPT manages tiered context pages (Packer et al., 2023), generative simulacra synthesize episodic memory streams into reflections (Park et al., 2023), and Voyager accumulates an executable skill library (Wang, G. et al., 2023). Closest on the retrieval side is ID-RAG (Platnick et al., 2025), which mitigates long-horizon persona drift by querying an explicit identity knowledge graph of beliefs and traits during action selection, whereas role-playing benchmarks such as CharacterEval (Tu et al., 2024) score adherence to a *declared* persona prompt. On the formal side, Lee (2025) models AI self-identity in metric and measure spaces via two conditions: a connected continuum of memories and a continuous self-recognition mapping across it, evaluated on LoRA-adapted language models. Complementary work by Leshin, Shah, and Timmis (2026) tracks behavioral drift across edits to agent skill and configuration files by projecting text-embedding diffs onto learned trait directions. Trajectory signatures address the dynamical dual of these content-centric representations: summarizing the *form* of state regulation and perturbation recovery in bounded $O(W)$ memory without assuming a declared persona.

**Procedural fingerprinting and model/harness transitions in coding agents.** A rapidly maturing 2024--2026 literature investigates how models and harnesses leave behavioral traces. Xu et al. (2024) implant private instruction-response backdoors via lightweight tuning to verify model ownership—an active watermarking mechanism rather than an emergent behavioral invariant. For unmodified coding agents, Oderinwale (2026) treats execution traces as structured programs (*ProcGrep*), inducing action vocabularies over tool calls, searches, and edits to attribute unseen trajectories across ten coding agents at $85.7\%$ accuracy. Crucially, Wang, C. et al. (2026) demonstrate in *LIDAR* that static text and token-distribution fingerprints fail behind coding-agent harnesses because system prompts, controller loops, and tool schemas mediate surface outputs; reliable identification instead requires probing runtime decisions around post-edit verification, transient tool failures, and specification-test conflicts. Conversely, Kang et al. (2026) show across $5{,}760$ runs in $12$ regulated domains that migrating an agent's persona, memory, and rules to a new backend LLM induces substantial behavioral drift invisible to verbal self-verification. Our empirical findings corroborate both sides of this literature: surface-text features fail on stochastic LLM outputs (§6.3), client/harness transitions fracture naive state signatures (§5.1), and passive telemetry without controlled probing primarily fingerprints the harness schedule rather than the agent (§6.2).

**Behavioral biometrics, spoofing, and template aging.** Continuous behavioral authentication via keystroke dynamics (Banerjee & Woodard, 2012) and wearable gait sensors provides mature cautionary lessons that AI-identity proposals often overlook. First, behavioral templates are vulnerable to physical and algorithmic mimicry: treadmill-assisted gait spoofing raised average false-accept rates from $4\%$ to $26\%$ across six classifiers (Kumar, Isik, & Phoha, 2021). Second, legitimate subjects undergo **template aging**—gradual, non-adversarial drift of behavioral features away from an enrollment template—requiring explicit template-update policies that themselves risk admitting slow impostor takeover if updated unguardedly (Uludağ, Ross, & Jain, 2004). Our genesis-signature postmortem (§4.5, §5) exhibits both parameter-level and schema-level template aging in deployed software agents.

**Enactivism, dynamical cognition, and interoceptive control.** In cognitive science, the dynamical hypothesis models agents and environments as coupled vector fields rather than isolated symbol manipulators (Beer, 1995; Kelso, 1995; van Gelder, 1998). Within the enactive tradition (Maturana & Varela, 1980; Varela, Thompson, & Rosch, 1991; Weber & Varela, 2002; Froese & Ziemke, 2009; Villalobos & Dewhurst, 2018), Di Paolo (2005) showed that bare autopoietic conservation (binary survival) cannot ground sense-making without **adaptivity**: the capacity to grade trajectories relative to viability boundaries and regulate tendencies before boundary crossing occurs. Barandiaran, Di Paolo, and Rohde (2009) formalized agency through individuality, interactional asymmetry, and normativity, while Ikegami and Suzuki (2008) explored homeodynamic self-maintenance in simulated agents and De Jaegher and Di Paolo (2007) extended regulation to social coupling. In computational neuroscience and AI, closely adjacent ideas appear in **interoceptive inference** (Seth, 2013; Friston, 2010): Garfinkel et al. (2015) separated objective interoceptive accuracy, subjective sensibility, and metacognitive confidence-accuracy awareness; Tschantz et al. (2022) modeled homeostatic and allostatic regulation around internal set-points; Lee, Friston, Woo et al. (2023) proposed internal-milieu regulation for adaptive agents; and Candia-Rivera (2026) synthesized homeostatic, allostatic, and enactive regulatory principles into the Interoceptive Machine Framework. Following the UNITARES proprioception contract (CIRWEL, 2026b; Wang, K., 2026a, 2026b), we treat interoceptive control as a structural neighbor—sensing internal runtime strain prior to policy regulation—rather than claiming formal active-inference implementation.

**Philosophical continuity, device-bound credentials, and the replay gap.** Philosophically, graded trajectory similarity echoes Parfit's (1984) reductionist view of psychological connectedness as a matter of degree rather than an all-or-nothing substance, and Heersmink's (2020) account of narrative identity maintained through active niche construction across external memory ecologies. Yet neither narrative nor dynamical continuity solves present-tense authorization, which modern cryptography addresses through hardware- or secure-element-bound non-transferable credentials requiring fresh device participation on each presentation (Friedrichs, Harding, Lehmann, & Lysyanskaya, 2026; Wang, K., 2026c). Nor does passive behavioral similarity resolve Block's (1981) lookup-table ("Blockhead") objection: a deterministic cron loop or recorded trace replay scores as maximally self-continuous without integrating experience (§4.6, §7.2).

---

## 2. Theoretical Foundations and the Bifurcation Principle

### 2.1 State-Space Shadows of Self-Maintenance

Autopoiesis characterizes living organization topologically: a network of processes recursively produces the boundaries and components needed for those processes to continue (Maturana & Varela, 1980). Translating that intuition into runtime observability for software and embodied AI agents requires an explicit **modeling commitment**, not a definitional identity. A dynamical attractor in $\mathbb{R}^d$ is neither necessary nor sufficient for autopoietic closure: a room thermostat exhibits point-attractor return dynamics without self-production, and an autopoietic network need not project cleanly onto four or five scalar coordinates.

What low-dimensional runtime state trajectories can capture is the **state-space shadow** of regulatory organization: where a coupled agent-environment system tends to rest, how tightly its coordinates co-vary, and how rapidly perturbations decay. In Beer's (1995) formulation, observable trajectories belong to the **coupled agent-environment-harness system**, not to an agent in vacuum. Moving the same model weights or controller code into a new sensorium, tool harness, or scheduling cadence creates a different coupled dynamical system—a property our production client-migration incident (§5.1) and fleet cadence audit (§6.2) make starkly concrete.

**Definition 2.1 (Idealized Dynamical Regulatory Triple).** Let $\mathbf{x}(t) \in \mathbb{R}^d$ denote an observable runtime state vector. At an idealized dynamical level, regulatory behavior within a fixed niche and instrument regime is summarized by $(A, B, D)$, where $A \subset \mathbb{R}^d$ is an invariant attracting set, $B \supseteq A$ is its basin of attraction, and $D$ is the flow governing return toward $A$ after perturbation. Operationally, deployed monitors do not identify $(A, B, D)$ as nonlinear manifolds or vector fields; they estimate finite-window statistical projections defined in Section 3.

### 2.2 Viability Envelopes and Set-Point Regulation

Following Di Paolo's (2005) distinction between binary survival and graded adaptive regulation, a governed runtime defines a bounded **viability envelope** $V_{\text{env}} \subset \mathbb{R}^d$ inside which autonomous operation remains nominal:

$$V_{\text{env}} = \{\mathbf{x} \in \mathbb{R}^d : x_{j,\min} \le x_j \le x_{j,\max} \text{ for } j = 1, \dots, d\}.$$

In the UNITARES governance architecture (Wang, K., 2026a), the four primary state coordinates—productive capacity proxy $E$, integrity/calibration proxy $I$, entropy/switching proxy $S$, and smoothed $E - I$ imbalance $V$—carry reference viability bounds $E \in [0.1, 0.9]$, $I \in [0.3, 1.0]$, $S \in [0.0, 0.6]$, and $V \in [-0.2, 0.15]$. Crucially, per the UNITARES three-layer operational doctrine (*digital proprioception senses; EISV estimates state; autonomic governance regulates*), crossing a coordinate bound is a state-estimation signal routed to policy and review gates, not an automatic moral verdict or proof of external harm (CIRWEL, 2026b).

### 2.3 Composite Quasi-Invariants and Expressive Sufficiency

A strict dynamical invariant remains constant along trajectories. Because learning agents adapt preferences, update self-models, and experience diurnal or workload shifts, longitudinal characterization targets **quasi-invariants**: summary statistics that vary slowly within an agent-niche regime relative to observation windows while remaining computable in $O(W)$ bounded memory.

**Definition 2.2 (Trajectory Signature).** A trajectory signature is a structured tuple of five scored behavioral summary components and one derived narrative summary:

$$\Sigma = (\Pi, \beta, \alpha, \rho, \Delta;\ \eta),$$

comprising Preference Profile ($\Pi$), Self-Belief Signature ($\beta$), State-Distribution Summary ($\alpha$), Recovery Profile ($\rho$), and Relational Disposition ($\Delta$), with Homeostatic Summary ($\eta$) retained as a derived view over $(\alpha, \rho, V_{\text{env}})$.

| Component | Conceptual Neighbor (Research Context) | Operational Summary Computed | Scored in $\text{sim}()$? |
|---|---|---|---|
| $\alpha$ (State distribution) | Dynamical systems: preferred operating region | Window mean $\mu \in \mathbb{R}^d$, empirical covariance $C_\alpha \in \mathbb{R}^{d \times d}$ | Yes ($0.30$) |
| $\rho$ (Recovery profile) | Homeostatic / allostatic return dynamics | Perturbation-recovery time constants $\tau$ | Yes ($0.22$) |
| $\Pi$ (Preference profile) | Sensorimotor / niche coupling | Confidence-weighted learned valence vector | Yes ($0.18$) |
| $\beta$ (Self-beliefs) | Metacognitive self-modeling (cf. Garfinkel et al., 2015) | Evidence-accumulated self-hypothesis vector | Yes ($0.18$) |
| $\Delta$ (Relational) | Participatory interaction patterns | Interaction valence, reciprocity, topic entropy | Yes ($0.12$) |
| $\eta$ (Homeostatic view) | Narrative regulatory summary | Derived tuple $(\mu, C_\alpha, \tau, V_{\text{env}})$ | **No** (derived, §3.6) |

**Expressive sufficiency, not minimality.** Earlier drafts argued for formal minimality—that omitting any component collapses a necessary between-agent distinction. Minimality is an empirical ablation claim requiring unconfounded multi-agent discrimination, which remains unestablished (§6.2). What the decomposition justifies theoretically is **expressive sufficiency** relative to our target observability surfaces: resting distribution ($\alpha$), transient recovery ($\rho$), environmental conditioning ($\Pi$), explicit self-hypotheses ($\beta$), and multi-agent/human interaction ($\Delta$). Whether fewer components carry all recoverable signal in practice is an empirical question for pre-registered ablation (§7.2).

### 2.4 The Bifurcation Principle: Present-Tense Authorization vs. Integral Continuity

Synthesizing philosophical accounts of narrative continuity (Parfit, 1984; Heersmink, 2020), cryptographic device binding (Friedrichs et al., 2026), and our own production failures (§5) yields a foundational architectural rule that earlier versions of this work blurred.

**Principle 2.1 (Identity Bifurcation).** *Present-tense accountability (who holds write authority on this call, and to which record an action is attributed) and longitudinal continuity (whether an agent's behavioral dynamics remain consistent with its historical trajectory) belong to orthogonal layers that must never be collapsed into one scalar:*

1. **Record and Authorization Layer (Present Tense, Discrete, Fail-Closed).** Each process instance binds to an immutable server record (`uuid`) through an explicit session binding (`client_session_id`), cryptographic attestation, or hardware-rooted substrate credential, with causal succession across distinct processes declared explicitly via `parent_agent_id` and `spawn_reason` (CIRWEL, 2026b; Wang, K., 2026c).
2. **Continuity Telemetry Layer (Integral Over Time, Graded, Advisory).** Trajectory signatures ($\Sigma_t$) annotate an identity's ordered history with graded similarity scores for self-monitoring, migration auditing, and operator diagnostics, without granting credentials, rewriting identity records, or gating writes.

Reputation and multi-agent trust systems (Granatyr et al., 2015) historically assumed exogenous identifiers without behavioral drift checks; early trajectory-identity drafts inverted that error by suggesting behavioral signatures could replace identifiers. Both extremes fail. Bifurcation preserves deterministic accountability at every single call while keeping longitudinal behavioral change observable.

---

## 3. Formal Specification of the Trajectory Signature

Section anchors `§3.1`--`§3.6` preserve exact correspondence with earlier versions of this specification. Throughout, observations are indexed over a finite rolling window of length $W$ so space complexity remains $O(W \cdot d)$ rather than growing with lifetime history.

### 3.1 Preference Profile ($\Pi$)

Embodied and interactive agents acquire valenced associations over environmental or operational categories $C = \{c_1, \dots, c_m\}$.

**Definition 3.1 (Preference Profile).** Given category valences $v_k \in [-1, 1]$ and evidence-based confidences $\kappa_k \in [0, 1]$ for $c_k \in C$, the preference profile is $\Pi = [(c_1, v_1, \kappa_1), \dots, (c_m, v_m, \kappa_m)]$, with similarity vector

$$\boldsymbol{\pi} = [v_1 \kappa_1,\ v_2 \kappa_2,\ \dots,\ v_m \kappa_m] \in [-1, 1]^m.$$

**Schema invariance requirement.** Computing cosine similarity between $\boldsymbol{\pi}^{(1)}$ and $\boldsymbol{\pi}^{(2)}$ requires both signatures to serialize the exact key `vector` over a canonical, fixed category index $C$. As Section 5 demonstrates, omitting the `vector` key in a producer or expanding $C$ without index alignment silently zeroes out $\Pi$'s contribution.

### 3.2 Self-Belief Signature ($\beta$)

Agents equipped with an explicit self-model maintain testable hypotheses $B = \{b_1, \dots, b_q\}$ about their own regularities (for example, diurnal sensor sensitivity or calibration accuracy), updated from support and contradiction counts $(s_k, r_k)$.

**Definition 3.2 (Self-Belief Signature).** For fixed hypothesis catalog $B$, the belief signature records normalized posterior values $\mathbf{b} = [b_1.\text{value}, \dots, b_q.\text{value}] \in [0, 1]^q$, confidences $\mathbf{c} \in [0, 1]^q$, and empirical evidence ratios $[s_k / \max(1, r_k)]_{k=1}^q$.

Two implementation invariants are critical: (i) unexercised hypotheses ($s_k = r_k = 0$) reflect only the smoothing prior and must be distinguished from evidence-backed posteriors (§6.1.3), and (ii) if new hypotheses are added over an agent's lifetime ($q_0 \to q_t$), similarity must project onto the shared key intersection $B_0 \cap B_t$ rather than failing length checks (§5.2).

### 3.3 Attractor Basin ($\alpha$) — State-Distribution Summary

By historical convention we retain the label $\alpha$ ("Attractor Basin"), but state its operational scope plainly: **$\alpha$ is a first- and second-moment state-distribution summary**, not a nonlinear system-identification estimate of basin boundaries or Lyapunov functions.

**Definition 3.3 (State-Distribution Summary).** Given windowed state history $X = [\mathbf{x}_1, \dots, \mathbf{x}_W]^\top \in \mathbb{R}^{W \times d}$ (such as Anima's 4-D $[\text{warmth}, \text{clarity}, \text{stability}, \text{presence}]$ or UNITARES's $[\text{E}, \text{I}, \text{S}, \text{V}]$), we define

$$\alpha = \bigl(\boldsymbol{\mu},\ C_\alpha,\ \boldsymbol{\lambda}(C_\alpha)\bigr), \qquad \boldsymbol{\mu} = \frac{1}{W}\sum_{t=1}^W \mathbf{x}_t, \qquad C_\alpha = \frac{1}{W}\sum_{t=1}^W (\mathbf{x}_t - \boldsymbol{\mu})(\mathbf{x}_t - \boldsymbol{\mu})^\top,$$

where $C_\alpha$ denotes the empirical sample covariance matrix (avoiding symbol collision with signature $\Sigma$) and $\boldsymbol{\lambda}(C_\alpha)$ its eigenvalues; numerical regularization $+\varepsilon I_d$ ($\varepsilon > 0$) is deferred to comparison time (§4.2) so it is applied **once** rather than compounded across producer and consumer (§5.1). When state trajectories are strongly autocorrelated ($\text{AR}(1)$ near $1$), short windows underestimate long-horizon dispersion; $C_\alpha$ must therefore be interpreted relative to window duration and sampling cadence. For high-dimensional ($d \gg 4$) or multimodal (work/rest) regimes, dimensionality reduction or Gaussian mixture divergences replace unimodal $(\boldsymbol{\mu}, C_\alpha)$.

### 3.4 Recovery Profile ($\rho$)

Whereas $\alpha$ summarizes where state rests, $\rho$ summarizes transient return speed following identifiable perturbations.

**Definition 3.4 (Recovery Profile).** Let a perturbation episode on coordinate $j$ begin when $|x_j(t) - \mu_j| > \delta_{\text{pert}}$ and end upon sustained return within $|x_j(t) - \mu_j| < \delta_{\text{rec}}$ ($\delta_{\text{rec}} < \delta_{\text{pert}}$). Fitting first-order exponential decay $x_j(t) - \mu_j \approx (x_j(t_0) - \mu_j)\exp(-(t - t_0)/\tau_j)$ yields characteristic time constants $\boldsymbol{\tau} = [\tau_1, \dots, \tau_d]^\top \in \mathbb{R}_{>0}^d$ (measured in wall-clock seconds, not uncalibrated step counts) and optional cross-coordinate coupling $C_{\text{rec}} \in \mathbb{R}^{d \times d}$.

**Identifiability precondition.** Recovery time constants are observable *only* when genuine excursions cross $\delta_{\text{pert}}$. Substituting a synthetic default $\tau_{\text{default}}$ when zero excursions occur converts absence of evidence into artificial certainty of similarity ($\text{sim}_\rho = 1.0$, §5.1); an unexercised $\rho$ channel must instead report `null` (unobserved) and abstain from similarity scoring.

### 3.5 Relational Disposition ($\Delta$)

For agents interacting with humans or peers, $\Delta$ summarizes aggregate interaction statistics over a bounded window: bonding rate, mean interaction valence $v_{\text{rel}} \in [-1, 1]$, reciprocity correlation, and Shannon entropy $-\sum_k p_k \ln p_k$ over interaction topic or task categories.

### 3.6 Homeostatic Identity ($\eta$) — Derived View, Excluded from Similarity

**Definition 3.6 (Homeostatic Summary).** Combining state-distribution, recovery, and viability parameters defines the narrative record $\eta = (\boldsymbol{\mu}, C_\alpha, \boldsymbol{\tau}, V_{\text{env}})$.

Because $\eta$ is a deterministic projection of $(\alpha, \rho, V_{\text{env}})$, it carries **zero independent statistical information** beyond those components. Including $\eta$ as a positively weighted sixth term in $\text{sim}(\Sigma_1, \Sigma_2)$ double-counts $\alpha$ and $\rho$ and distorts missing-channel renormalization (§5.1). Accordingly, $\eta$ is retained strictly as an inspectable single-object summary for dashboards and self-monitoring logs, and is **excluded** from the weighted similarity function.

---

## 4. Similarity, Operational Continuity, and Two-Tier Drift Semantics

### 4.1 Composite Similarity and Missing-Channel Abstention

Let $\mathcal{K} = \{\Pi, \beta, \alpha, \rho, \Delta\}$ denote the five informationally distinct component channels, with nominal operational default weights

$$w_\alpha = 0.30, \quad w_\rho = 0.22, \quad w_\Pi = 0.18, \quad w_\beta = 0.18, \quad w_\Delta = 0.12 \qquad \left(\sum_{i \in \mathcal{K}} w_i = 1.00\right).$$

**Definition 4.1 (Trajectory Similarity).** Let $\mathcal{A}(\Sigma_1, \Sigma_2) \subseteq \mathcal{K}$ be the subset of channels simultaneously observed and schema-compatible in both signatures. When $\mathcal{A} \neq \emptyset$, composite similarity is

$$\text{sim}(\Sigma_1, \Sigma_2) = \frac{\sum_{i \in \mathcal{A}} w_i\, \text{sim}_i(\Sigma_{1,i}, \Sigma_{2,i})}{\sum_{i \in \mathcal{A}} w_i} \in [0, 1], \qquad \text{active\_weight} = \sum_{i \in \mathcal{A}} w_i.$$

**Reporting rule for partial signatures.** Renormalizing over $\mathcal{A}$ allows graceful degradation when channels are absent, *provided* `active_weight` and $|\mathcal{A}|$ are reported alongside $\text{sim}(\Sigma_1, \Sigma_2)$ and gated by a minimum coverage floor before comparing against fixed thresholds. Silently comparing a single surviving channel ($|\mathcal{A}| = 1$, renormalized from $0.30$ to $1.00$) against a threshold chosen for a five-channel composite misrepresents coverage as stability (§5.2).

**Static, inverse-variance, and informativeness weighting.** Within a single agent's self-monitoring loop, weighting components inversely by historical within-agent variance ($w_i \propto 1 / \widehat{\text{Var}}(\text{sim}_i)$) emphasizes stable tracking channels, though across agents a nuisance-constant channel has minimal variance and zero discriminative power. Theoretically, multi-agent discrimination might appear to favor Fisher/ANOVA informativeness weighting ($w_i \propto F_i$). Empirically, our multi-agent pilot (§6.2) overturned that expectation: concentrating weight on top-$F$ training features degraded out-of-sample software-agent accuracy to near chance ($32.5\%$, $13/40$), whereas equal ($60.0\%$, $24/40$) and inverse-within-variance ($57.5\%$, $23/40$) weightings preserved distributed signal. Weights in Definition 4.1 therefore remain uncalibrated defaults.

### 4.2 Component Similarity Functions

Each channel maps pairs into $[0, 1]$:

1. **Preferences ($\Pi$) and Self-Beliefs ($\beta$):** Mapped cosine similarity over shared keys $K_{12} = K_1 \cap K_2$, $\text{sim}_{\Pi}(\boldsymbol{\pi}_1, \boldsymbol{\pi}_2) = \frac{1}{2}\bigl(1 + \frac{\boldsymbol{\pi}_1 \cdot \boldsymbol{\pi}_2}{\|\boldsymbol{\pi}_1\|_2 \|\boldsymbol{\pi}_2\|_2}\bigr)$, and analogously for $\mathbf{b}_1, \mathbf{b}_2 \in [0, 1]^q$. If either subvector has zero Euclidean norm ($\|\mathbf{v}\|_2 = 0$) or shared-key overlap falls below a minimum fraction $|K_{12}| / \max(|K_1|, |K_2|) < f_{\min}$ (e.g., $f_{\min} = 0.50$), the channel abstains (`null`). Note that for vectors restricted to the positive orthant $[0, 1]^q$ near a shared interior region, raw cosine similarity occupies a compressed upper band near $[0.95, 1.0]$, yielding weak contrast unless centered against a reference mean (§5.1).
2. **State Distribution ($\alpha$):** Over canonically ordered, unit-normalized coordinates (such as $[0, 1]^d$ or fixed viability-width units; mismatched coordinate schemas abstain), closed-form Gaussian Bhattacharyya overlap (Bhattacharyya, 1943):
   $$D_B = \frac{1}{8}(\boldsymbol{\mu}_1 - \boldsymbol{\mu}_2)^\top C_{\text{avg}}^{-1}(\boldsymbol{\mu}_1 - \boldsymbol{\mu}_2) + \frac{1}{2}\ln\frac{\det C_{\text{avg}}}{\sqrt{\det C_{1,\varepsilon} \cdot \det C_{2,\varepsilon}}}, \qquad \text{sim}_\alpha = \exp(-D_B),$$
   where $C_{k,\varepsilon} = C_k + \varepsilon I_d$ ($k \in \{1, 2\}$) and $C_{\text{avg}} = \frac{1}{2}(C_{1,\varepsilon} + C_{2,\varepsilon})$ apply $\varepsilon I_d$ **once** at comparison time to the unregularized empirical covariances $C_1, C_2$ (which are singular whenever $W \le d$ or a coordinate is pinned; a scale-relative ridge $\varepsilon = \varepsilon_0 \max(\text{tr}(C_1 + C_2)/(2d), s_{\min}^2)$ avoids unit dependence). Because the Mahalanobis term scales as $\|\boldsymbol{\mu}_1 - \boldsymbol{\mu}_2\|_2^2 / \lambda_{\min}(C_{\text{avg}})$, $\text{sim}_\alpha$ is acutely sensitive to artificial variance floors: if $C_1, C_2$ come from heavily smoothed ODE states with variance $\ll \varepsilon$, $\varepsilon$ alone dictates the decay radius of $\text{sim}_\alpha$ (§5.1).
3. **Recovery ($\rho$):** Scale-invariant log-ratio similarity across matched dimensions $J$ with $\tau_{1,j}, \tau_{2,j} > 0$: $\text{sim}_\rho = \exp\bigl(-\frac{1}{|J|}\sum_{j \in J} |\ln(\tau_{1,j} / \tau_{2,j})|\bigr)$ (abstaining when $J = \emptyset$).
4. **Relational ($\Delta$):** Bounded valence proximity $\text{sim}_\Delta = 1 - \frac{1}{2}|v_{\text{rel},1} - v_{\text{rel},2}|$, extensible to multi-feature L1 similarity when reciprocity and topic-entropy histories are populated.

### 4.3 Operational Continuity Relation ($\approx_\theta$)

**Definition 4.2 (Operational Continuity).** Signatures $\Sigma_A$ and $\Sigma_B$ satisfy operational continuity at threshold $\theta \in (0, 1)$, written $\Sigma_A \approx_\theta \Sigma_B$, if and only if $\text{sim}(\Sigma_A, \Sigma_B) > \theta$ with $\text{active\_weight}(\Sigma_A, \Sigma_B) \ge w_{\min} > 0$ (choosing $w_{\min} > w_\alpha = 0.30$, e.g., $w_{\min} = 0.50$, ensures that single-channel $\alpha$-only survival abstains rather than passing as multi-component continuity).

On the domain of coverage-admissible signatures $\mathcal{S}_{w_{\min}} = \{\Sigma : \text{active\_weight}(\Sigma, \Sigma) \ge w_{\min}\}$, relation $\approx_\theta$ is **reflexive** ($\text{sim}(\Sigma, \Sigma) = 1 > \theta$) and **symmetric** ($\Sigma_A \approx_\theta \Sigma_B \iff \Sigma_B \approx_\theta \Sigma_A$), but **not transitive**: chains $\Sigma_0 \approx_\theta \Sigma_1 \approx_\theta \dots \approx_\theta \Sigma_k$ can accumulate drift until $\text{sim}(\Sigma_0, \Sigma_k) \ll \theta$ (signatures outside $\mathcal{S}_{w_{\min}}$, including empty signatures, abstain rather than standing in relation). Mathematically, $\approx_\theta$ on $\mathcal{S}_{w_{\min}}$ is a *tolerance relation* (Poincaré-Zeeman resemblance), whereas strict identity ($=$) is an equivalence relation obeying Leibniz transitivity. Every formal statement in this framework concerns $\approx_\theta$, never strict identity; provisional defaults ($\theta_{\text{continuity}} = 0.80$, $\theta_{\text{anomaly}} = 0.70$, $\theta_{\text{lineage}} = 0.60$) are uncalibrated engineering placeholders until multi-principal ROC data exist.

### 4.4 Computational Cost and Maturity vs. Stabilization

For window $W \in [100, 500]$ and $d = 4$, computing $\alpha$ costs $O(W d^2)$ time and $O(W d)$ space, while $4 \times 4$ LU determinant and Gauss-Jordan inversion cost $O(d^3)$ ($\le 1\text{ ms}$ per update). During cold start, implementations scale reported confidence by a maturity ramp $\min(1, n_{\text{obs}} / N_{\text{ramp}})$ ($N_{\text{ramp}} = 50$ on Anima; $200$ check-ins on UNITARES). Passing $N_{\text{ramp}}$ means only that artificial cold-start down-weighting has ended, **not** that the signature has converged—in strongly autocorrelated regimes, empirical moments stabilize over $10^4$ observations (§6.1).

### 4.5 Forking, Genesis Anchors ($\Sigma_0$), and the Template-Aging Dilemma

Under explicit lineage declaration (`parent_agent_id`), a fork $B \leftarrow \text{Fork}(A)$ mints a fresh `uuid`, optionally seeds its reference baseline from $A$'s current signature with explicit provenance (`trajectory_genesis_source: parent_lineage`), and diverges as its own history accumulates.

To catch gradual "boiling-frog" drift that step-to-step checks ($\text{sim}(\Sigma_t, \Sigma_{t-1}) > \theta_{\text{anomaly}}$) miss because of non-transitivity, Section 5.3 of earlier drafts introduced a frozen **genesis signature** $\Sigma_0$ with asymmetric thresholds $\theta_{\text{lineage}} < \theta_{\text{anomaly}}$ (e.g., $0.60 < 0.70$): abrupt hijacks or broken adapters trip the tighter step-to-step check, whereas gradual maturation receives wider latitude ($1 - \theta_{\text{lineage}}$) against $\Sigma_0$.

**The template-aging dilemma.** Biometric theory predicts a fundamental tension in any fixed-anchor design (Uludağ, Ross, & Jain, 2004). If $\Sigma_0$ is frozen too early (say at $10$ or $100$ observations), noisy initial conditions permanently misrepresent the mature agent. If $\Sigma_0$ is continually re-seeded whenever $\text{sim}(\Sigma_t, \Sigma_0)$ falls, slow drift or compromise simply overwrites its own baseline. UNITARES attempted a two-regime compromise (`store_genesis_signature` and `stabilize_demoted_tier`):

- *Immature regime (trust tier $\le 1$):* allow $\Sigma_0$ re-seeding when confidence grows by $>1.5\times$ or early lineage drops below $0.70$, treating early divergence as noisy initialization.
- *Established regime (trust tier $\ge 2$):* lock $\Sigma_0$ permanently while applying hysteresis so a single anomalous reading emits a diagnostic warning rather than stripping earned standing.

As Section 5 demonstrates, locking $\Sigma_0$ at tier $2+$ exposes long-lived agents to two severe forms of template aging: **distributional aging** (legitimate regime, environment, or client-adapter evolution away from $\Sigma_0$) and **schema aging** (new belief or preference dimensions added to software months after $\Sigma_0$ was serialized).

### 4.6 Threat Model, Active Perturbation Probing, and the Blockhead Gap

Using an adversary-capability taxonomy inspired by Dolev-Yao channel analysis (as an informal threat matrix rather than a symbolic protocol proof), trajectory continuity is **not** adversarial authentication:

| Scenario / Capability | Passive $\Sigma$ Telemetry | Active Perturbation Probe | Cryptographic / Session Binding |
|---|---|---|---|
| Unflagged model or client-adapter transition | Detects distribution shift (if un-pinned) | Detects altered recovery $\tau$ | Blind (same valid key/UUID) |
| Passive replay of recorded state history | **Vulnerable** (scores $\approx 1.0$) | **Detects** (unpredictable fresh challenge) | Prevents cross-session replay |
| Knowledgeable impostor synthesizing moments | **Vulnerable** ($\Pi, \beta, \mu$ forgeable; cf. Kumar et al., 2021) | Harder (must match closed-loop dynamics) | Prevents unauthorized caller |
| Real-time relay / man-in-the-middle proxy to live agent | **Vulnerable** | **Vulnerable** (live agent answers probe) | Requires channel-bound attestation |
| Compromised live process with intact dynamics | Blind until behavior drifts | Blind if dynamics intact | Blind (holds live session) |

**Active probing vs. the Blockhead replay boundary.** Because static vectors ($\Pi, \beta$) and marginal means ($\boldsymbol{\mu}$) are trivially replayed once observed, earlier sections proposed a challenge-response *behavioral probe*: injecting a verifier-unpredictable perturbation from a continuous family at randomized time $t$ under bounded response latency and checking whether closed-loop recovery matches target $\tau_T$ (a small fixed probe catalog would admit a lookup table, and an active relay forwarding challenges to the genuine agent still passes without cryptographic channel binding). Independent 2026 coding-agent security work validates this structural insight in LLM harnesses: *LIDAR* (Wang, C. et al., 2026) identifies models behind harnesses by probing active recovery from transient tool failures and specification conflicts. Even so, **Block's (1981) lookup-table / replay objection** remains fundamental: a rigid cron script firing on a fixed timer produces maximally stable state moments without adaptive integration of memory or environment. High trajectory similarity is therefore necessary at most for stability within a niche, never sufficient evidence of adaptive agency.

---

## 5. Two Production Instruments: Algebraic and Deployment Postmortem

Between February and November 2026, two independent implementations of the trajectory-signature specification ran in production: a governance-side implementation in `CIRWEL/unitares` (`src/trajectory_identity.py` and `src/behavioral_trajectory.py`) and an embodied-side implementation in `CIRWEL/anima-mcp` (`src/anima_mcp/trajectory.py`). Auditing stored production records and exact source algebra revealed that **neither deployed instrument realized multi-component individual discrimination**, and that the two failed by **inverse** mechanisms. Every equation and numerical sweep in this section is verified offline by `analysis/v2_postmortem/reproduce_postmortem.py`.

### 5.1 Governance-Side Instrument (`unitares`): Aliasing, Double Regularization, and the $54/85$ Age Attractor

On check-ins for agents with at least $10$ updates that do not supply an external signature, UNITARES synthesizes a behavioral signature from monitor history at enrichment order $170$ and compares it against stored `trajectory_genesis` using the pre-v0.11 six-component nominal weights $(w_\Pi, w_\beta, w_\alpha, w_\rho, w_\Delta, w_\eta) = (0.15, 0.15, 0.25, 0.20, 0.10, 0.15)$. A census of `core.identities` (`2026-07-30`; $427$ identities with genesis, $364$ with both genesis and current signatures, $275$ carrying $4 \times 4$ covariances on both, and $253$ carrying non-null `trust_tier.lineage_similarity`; CIRWEL, 2026b, Tested-Claims Ledger rows 6--11) exposed four compounding defects:

1. **Dead $\Pi$ channel (`0/427` genesis, `0/364` current).** `_compute_preferences` serializes keys `task_type_distribution` and `decision_bias`, whereas `TrajectorySignature.similarity()` checks `preferences.get("vector")`. The branch never fires. Its $0.15$ weight drops, reducing the active weight denominator from $1.00$ to $0.85$ on every comparison.
2. **Coordinate aliasing ($6$ nominal terms $\to \approx 2$ quantities).** `_compute_beliefs` sets `beliefs.values` equal to the $20$-step mean of $(E, I, S, V)$—the **identical** 4-vector stored as `attractor.center` (`421/427` exact matches in stored genesis records). Simultaneously, `compute_behavioral_trajectory` populates `homeostatic` ($\eta$, weight $0.15$) by copying `set_point = attractor.center` (`338/427`), `basin_shape = attractor.covariance` (`338/427`), and `recovery_tau = recovery.tau_estimate`. Its `homeostatic_similarity` call re-runs `bhattacharyya_similarity` on the identical $(\boldsymbol{\mu}, C_\alpha)$ at sub-weight $0.4$, `sim_rho` at $0.3$, and viability-margin proximity at $0.3$. Because interior $(E, I, S, V)$ vectors sit near $[0.74, 0.80, 0.19, -0.05]$, mapped cosine similarity $\text{sim}_\beta = (\cos + 1)/2$ remains pinned near $0.998$--$1.000$ even across distinct agents.
3. **Pinned $\rho$ free credit from flat legacy coherence (`421/427` genesis, `359/364` pairs).** `_compute_recovery` registers a perturbation dip only when persisted coherence stays below $0.46$ for two consecutive check-ins. In the April 2026 replay slice ($n = 13{,}292$ rows; Wang, K., 2026b), legacy ODE coherence $C(V) = 0.5(1 + \tanh(V_{\text{ODE}}))$ had $p_1$--$p_{99}$ range $[0.447, 0.499]$ and cleared $0.45$ on $98.7\%$ of rows; in the subsequent `2026-10-14` $30$-day audit, $C(V)$ spanned $[0.4721, 0.5064]$ ($0.4721$ minimum across $n = 13{,}913$ physical rows, $p_{50} = 0.4727$; $0.4785$ minimum across $n = 20{,}118$ behavioral rows, $p_{50} = 0.4858$), never crossing $< 0.46$ once. Across stored identities, $\tau$ was pinned to fallback $3.0$ in `421/427` genesis records and identical across `359/364` genesis-current pairs, awarding $\text{sim}_\rho = \exp(-|\ln(3/3)|) = 1.000$ of unconditional free credit. Relational valence $\Delta$ was likewise identical across `237/364` genesis-current pairs.
4. **ODE-history input and double-$\varepsilon$ Bhattacharyya saturation.** Enrichment passes monitor `E_history` through `V_history`—which record **ODE** state rather than primary behavioral sensor observations—into $20$-sample covariance estimation. Over $7$ days to `2026-10-15`, $20$-sample ODE variance had median $p_{50} = 4 \times 10^{-9}$ ($E, I, V$) and $7 \times 10^{-8}$ ($S$) on the physical path ($3{,}221$ windows) and $1.0 \times 10^{-6}$ to $4.2 \times 10^{-5}$ on behavioral paths ($3{,}020$ windows across $29$ identities). Worse, `_compute_covariance_4x4` adds $\varepsilon = 10^{-6}$ to the diagonal, and `bhattacharyya_similarity` adds $\varepsilon = 10^{-6}$ **a second time**, establishing a floor variance of $2 \times 10^{-6}$ ($\sigma_{\text{floor}} \approx 1.41 \times 10^{-3}$). On our offline sweep from $\boldsymbol{\mu}_0 = [0.745, 0.800, 0.180, -0.055]$ (`reproduce_postmortem.py`), $\text{sim}_\alpha$ is $0.7792$ at Euclidean center shift $\|\Delta\boldsymbol{\mu}\|_2 = 0.002$, plunges to $1.46 \times 10^{-11}$ at $\|\Delta\boldsymbol{\mu}\|_2 = 0.020$, and underflows below $10^{-250}$ by $\|\Delta\boldsymbol{\mu}\|_2 = 0.100$.

**Closed-form derivation of the age attractor.** Once ordinary center drift exceeds $\sim 0.02$ so that $\text{sim}_\alpha \to 0$, while $\text{sim}_\beta \to 1$, $\text{sim}_\rho = 1$, $\text{sim}_\Delta \to 1$, and $\text{sim}_\eta \to 0.4(0) + 0.3(1) + 0.3(1) = 0.60$, the renormalized composite approaches an exact rational ceiling:

$$\lim_{\text{sim}_\alpha \to 0,\ \Delta\text{margin} \to 0} \text{sim}_{\text{UNITARES}} = \frac{0.15(1) + 0.25(0) + 0.20(1) + 0.10(1) + 0.15(0.60)}{0.85} = \frac{0.54}{0.85} = \mathbf{0.635294\dots}$$

Production resident scores on `2026-07-30` sit immediately beneath this $54/85$ ceiling across a $1{,}520\times$ span in lifetime check-ins:

| Resident Identity | Lifetime Check-ins | Deployed `similarity()` | Gap from $54/85 = 0.635294$ |
|---|---:|---:|---:|
| Lumen | $135{,}416$ | $0.632819$ | $-0.002475$ |
| Sentinel | $24{,}297$ | $0.633565$ | $-0.001729$ |
| Watcher | $7{,}411$ | $0.634505$ | $-0.000789$ |
| Vigil | $4{,}538$ | $0.635000$ | $-0.000294$ |
| Chronicler | $89$ | $0.642313$ | $+0.007019$ (incomplete $\alpha$ decay) |

Across all $n = 253$ scorable covariance-bearing identities, `lineage_similarity` spans $[0.2734, 1.0000]$ with overall $p_{50} = 0.9803$ (Spearman $\rho = -0.856$ against center drift), **decaying with identity age toward the $\sim 0.633$ reference band**: identities with $< 20$ observations have $p_{50} = 0.9957$, whereas identities with $\ge 1{,}000$ observations have $p_{50} = 0.6311$ (per-stratum sub-counts inside $n = 253$ were not separately archived in the ledger). The score ~`0.633` is therefore **an age attractor, not a fleet constant**: young sessions score above $0.6353$ (near $1.0$) because $\text{sim}_\alpha$ has not yet decayed, whereas mature sessions settle slightly below $0.6353$ because $\alpha$ saturates to zero while small shifts in $\beta$ and $\eta$'s viability-margin subterm trim the $54/85$ reference limit. Because $0.633 > \theta_{\text{lineage}} = 0.60$, steady-state interior center drift across the observed resident regime makes the $0.60$ lineage threshold effectively vacuous on the homogeneous synthesized-EISV path (whereas extreme synthetic corner-to-corner shifts across $V_{\text{env}}$, e.g. $[0.89, 0.31, 0.01, -0.19]$ to $[0.11, 0.99, 0.59, 0.14]$, lower $\text{sim}_\beta$ to $0.6713$ and composite similarity to $0.5773 < 0.60$, and interior-to-boundary shifts additionally reduce $\eta$'s margin proximity).

**Client-migration inversion (`2026-07-09`) and risk-surface isolation (`2026-11-18`).** The one major operational excursion confirmed what the score *does* respond to: cross-schema producer transitions. Prior to `2026-07-09`, Lumen's Python Pi client pushed an external `anima-mcp` `trajectory_signature` (`[warmth, clarity, stability, presence]`, $11$/$13$-dim beliefs, empirical recovery $\tau \approx 90$--$126\text{ s}$), which was stored as Lumen's governance `trajectory_genesis`. On `2026-07-09`, Lumen's check-in producer migrated to an Elixir supervision broker (`anima-broker-ex`) that omitted `trajectory_signature`, causing enrichment order $170$ to synthesize a $4$-dim EISV signature (`tau = 3.0`) and compare it against the stored Anima genesis—dropping $\beta$ on dimension mismatch ($4 \neq 11/13$), collapsing $\text{sim}_\rho$ ($\tau = 3.0$ vs. $\sim 10^2\text{ s}$), and mismatching coordinate spaces ($\text{sim}_\alpha \approx 0$). Lumen's governance-side `lineage_similarity` dropped immediately to $0.123$ ($0.1224$--$0.1260$) across $1{,}746$ of all $1{,}891$ lifetime `trajectory_drift` rows in `audit.events` through `2026-07-30` (across $4$ distinct agents ever), until a manual baseline re-freeze on `2026-07-24` overwrote $\Sigma_0$ with a synthesized EISV genesis and moved Lumen onto the $0.632819$ synthesized-EISV age attractor. A subsequent cross-agent audit (`2026-07-24/26`) observed pairwise stranger similarity averaging $\approx 0.63$ (with $\approx 90\%$ of stranger pairs clearing $0.60$; pairwise $n$ and $p_{50}$ were not archived in the issue log, so the $n = 253$, $p_{50} = 0.9803$ / mature $p_{50} = 0.6311$ identity census above is the primary distributional record) exceeding Lumen's across-cutover governance score ($0.123$).

Before `2026-11-18`, this non-discriminating score also perturbed live telemetry: enrichment order $170$ shifted agent-visible `metrics.risk_score` by $+0.15$ on lineage anomaly, $+0.05$ at trust tier $\le 1$ ($324/364$ identities), and $-0.05$ at tier $3$, while `record_agent_state` persisted the unshifted `risk_score`. On `2026-11-18` (commit `629fd107e`), UNITARES severed that coupling: the delta is now emitted beside risk as `metrics.trajectory_risk_adjustment = {delta, reason, applied: false}`, and live EISV estimator mathematics were frozen at instrument era `SH1` (`2026-11-18T07:55:32Z`) pending an independent outcome-label channel.

### 5.2 Embodied-Side Instrument (`anima-mcp`): Missing-Channel Collapse and Schema Aging

The governance degeneracies above do **not** transfer verbatim to the Raspberry Pi implementation (`anima-mcp`), where `preferences["vector"]` is populated and `bhattacharyya_similarity` applies $\varepsilon = 10^{-6}$ only once. Instead, auditing Lumen's live `trajectory_genesis.json` (frozen `2026-02-22T09:03:34` at $100$ observations) against `trajectory_last.json` (`2026-07-30` and `2026-11-27`) revealed an **inverse, four-channel collapse**:

1. **Historical code-versus-appendix skew (`v0.13`--`v0.15`).** Through `2026-08-14`, `anima-mcp` still computed the pre-v0.11 six-weight sum $(0.15, 0.15, 0.25, 0.20, 0.10, 0.15)$ with $\eta$ included, contradicting Appendix A of versions 0.13--0.15 (which had replaced a corrected inline code listing with a repository link to unedited code). Commit `3ac59e6` (`2026-08-14`) aligned `anima-mcp` with Definition 4.1's five weights $(0.18, 0.18, 0.30, 0.22, 0.12)$ and excluded $\eta$. Yet on Lumen's live lineage score, that fix changed the output by **zero to twelve decimal places** (`reproduce_postmortem.py`: $|\Delta\text{sim}| = 0.0$), because `trajectory_genesis.json` stored `homeostatic: null` and four other channels were already dropping.
2. **Cold-genesis channel starvation ($\Pi, \rho, \Delta$ null).** Because genesis froze ~9.4 minutes into deployment (`time_span_seconds = 563.4`), `preferences` serialized as `{}`, `relational` as `{}`, and `recovery.tau_estimate` as `null` (and `tau_estimate` remained `null` in the `2026-11-27` snapshot). All three branches skip.
3. **Schema-level template aging on $\beta$ ($11 \neq 13$ beliefs).** At genesis (`2026-02-22`), Lumen's self-model tracked $n_{\text{beliefs}} = 11$ hypotheses; later software updates added two hypotheses ($n_{\text{beliefs}} = 13$). Because `_cosine_similarity` checks `if len(v1) != len(v2): return None`, $\beta$ silently drops on every comparison against genesis.
4. **Missing `numpy` covariance fallback on $\alpha$.** Genesis was written in an environment without `numpy`, recording diagonal `variance: [0.001475, 0.000485, 0.000713, 0.001122]` and `_note: "Full covariance requires numpy"` with no `covariance` matrix. Consequently, $\alpha$—now renormalized from weight $0.30$ to $1.00$ as the sole surviving component—falls back to center-only Euclidean decay:

$$\text{sim}_{\text{Lumen, Pi}}(\Sigma_t, \Sigma_0) \equiv \exp\bigl(-2\,\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2\bigr).$$

On `2026-07-30`, $\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2 = 0.242892$ ($9.26\sigma$ relative to pooled per-coordinate within-window $\sigma = 0.0262$ on $[0, 1]^4$) produced $\exp(-2 \times 0.242892) = 0.615214$; on `2026-11-27`, $\boldsymbol{\mu}_0 = [0.3150, 0.7084, 0.6973, 0.6867]$ versus $\boldsymbol{\mu}_t = [0.4708, 0.6456, 0.8248, 0.7004]$ ($\|\Delta\boldsymbol{\mu}\|_2 = 0.211329$) produced $0.655303$ (in both snapshots only $\mathcal{A} = \{\alpha\}$ survived, so `active_weight = 0.30`, which would abstain under Definition 4.2's $w_{\min} = 0.50$ coverage floor). Both clear $\theta_{\text{lineage}} = 0.60$ and report `"stable"` solely because $\exp(-2d) < 0.60$ requires Euclidean shift $d > -\frac{1}{2}\ln(0.60) = \mathbf{0.255413}$ on $[0, 1]^4$.

**Why naive covariance promotion is unsafe.** A tempting three-line patch—promoting genesis `variance` into a $4 \times 4$ diagonal covariance matrix so Bhattacharyya activates against the `2026-11-27` full covariance ($\varepsilon = 10^{-6}$)—was tested offline in `reproduce_postmortem.py`. With $\text{AR}(1) \in [0.94, 0.98]$ (§6.1), $100$ consecutive genesis samples (~9.4 minutes) carry effective sample size $n_{\text{eff}} \approx 2$--$6$, severely underestimating seasonal dispersion ($4.85 \times 10^{-4}$ to $1.48 \times 10^{-3}$). Activating Bhattacharyya therefore plunges `similarity()` on the *same* agent from $0.655303$ to **$5.69 \times 10^{-7}$**—converting false continuity into permanent false self-rejection.

### 5.3 Side-by-Side Summary of Dual Instrument Drift

| Failure Dimension | Governance Path (`unitares`) | Embodied Path (`anima-mcp` / Lumen) |
|---|---|---|
| Nominal vs. active channels | $6$ nominal $\to 5$ active ($\Pi$ key mismatch; $\sum w = 0.85$) | $5$ nominal $\to 1$ active ($\Pi, \rho, \Delta$ empty at $\Sigma_0$; $\beta$ length $11 \neq 13$) |
| Effective independent quantities | $\approx 2$ ($\beta, \eta$ alias $\alpha$ mean/cov; $\rho \equiv 1.0$ via flat $C(V)$) | $1$ scalar: $\|\boldsymbol{\mu}_t - \boldsymbol{\mu}_0\|_2$ |
| $\alpha$ behavior under real drift | Collapses to $\approx 0$ past $\|\Delta\boldsymbol{\mu}\|_2 \approx 0.02$ (double $\varepsilon = 10^{-6}$ on ODE cov) | Unscaled fallback $\exp(-2\|\Delta\boldsymbol{\mu}\|_2)$ (genesis lacked `numpy` cov) |
| Mature score regime | Decays into **age attractor** $\le 54/85 = 0.6353$ ($p_{50} = 0.6311$ at $\ge 10^3$ obs) | Sits at $0.615$--$0.655$ across $9.26\sigma$ drift ($d_{\text{crit}} = 0.2554$) |
| Operational impact | Advisory only since `2026-11-18` (`applied: false`); previously shifted reported risk | Display/telemetry only; never gated hardware or MCP writes |

---

## 6. Empirical Evidence, Confounds, and Boring Baselines

### 6.1 Single-Agent Within-Era Stability on Lumen ($65$ and $120$ Days)

On the embodied substrate, Lumen (Raspberry Pi 4 with AHT20 temperature/humidity, BMP280 pressure, and VEML7700 ambient light sensors) maps physical readings and host telemetry into four bounded coordinates $[\text{warmth}, \text{clarity}, \text{stability}, \text{presence}] \in [0, 1]^4$ (`src/anima_mcp/anima.py`). Over the initial $65$-calendar-day window (`2026-01-11` to `2026-03-16`, spanning $47$ active days with $\ge 100$ samples and $18$ days of restart/maintenance gaps), our reproducibility pass over the archived SQLite history (`scripts/analysis_v0.11.1_results.json` and `frozen_artifacts.json`) analyzed $n = 226{,}305$ complete observations ($452$ non-overlapping $500$-sample windows; an earlier `paper_figures.py` pull prior to boundary cleanup counted $226{,}029$), plus an extended $120$-day check (`2026-01-11` to `2026-05-09`, $n = 238{,}643$, $477$ windows):

| Dimension | $65$d Mean ($n = 226{,}305$) | $65$d Median $p_{50}$ ($p_{10}$--$p_{90}$) | $\text{Var}(\mu_w)$ Across $452$ Windows [95% CI] | Mean Within-Window Var | $\text{AR}(1)\ \hat{\phi}$ ($65$d / $120$d) | $120$d $\text{Var}(\mu_w)$ ($n = 238{,}643$) |
|---|---:|---:|---:|---:|---:|---:|
| Warmth | $0.4129$ | $0.4200$ ($0.267$--$0.534$) | $0.0103$ [$0.0090, 0.0116$] | $0.0012$ | $0.940$ / $0.939$ | $0.0103$ |
| Clarity | $0.8174$ | $0.8530$ ($0.700$--$0.910$) | $0.0057$ [$0.0048, 0.0066$] | $0.0040$ | $0.612$ / $0.633$ | $0.0060$ |
| Stability | $0.8907$ | $0.9120$ ($0.777$--$1.000$) | $0.0073$ [$0.0065, 0.0081$] | $0.0008$ | $0.946$ / $0.945$ | $0.0075$ |
| Presence | $0.8326$ | $0.8990$ ($0.663$--$0.941$) | $0.0131$ [$0.0119, 0.0143$] | $0.0003$ | $0.978$ / $0.975$ | $0.0128$ |

*(Window-mean medians across the $452$ windows are $p_{50} = 0.4184, 0.8388, 0.9147, 0.9009$ respectively.)*

Three empirical conclusions hold—and two stronger interpretations do not:

1. **Bounded slow drift within one physical niche.** Across both $65$ and $120$ days, all four bootstrap $95\%$ confidence intervals for between-window variance $\text{Var}(\mu_w)$ lie strictly below $0.015$ (drift SD $< 0.12$ on $[0, 1]$). However, between-window variance exceeds average within-window variance by $8.2\times$ to $37.9\times$ on Warmth, Stability, and Presence ($\text{AR}(1) \in [0.940, 0.978]$; lag-$1000$ ACF $0.73$--$0.96$), whereas Clarity exhibits much faster turnover ($\text{AR}(1) = 0.612$, between/within ratio $1.4\times$). The series is **not** fast i.i.d. noise around a fixed point; it is a multi-timescale, strongly persistent coupled room-and-hardware process.
2. **Unreconstructed recovery episodes ($\rho$).** Lumen's stored live profile reported $n = 12$ perturbation episodes with median $\tau$ $p_{50} = 89.7\text{ s}$ and mean $125.8\text{ s}$ ($\text{SD} = 136.3\text{ s}$). Because `paper_figures.py` read pre-aggregated live state rather than fitting raw `state_history`, and because the historical offline check in `analysis_v0.11.1.py` contained a slice defect (slicing `states[peak:end]` above deviation $0.15$ and then searching inside it for $< 0.05$, guaranteeing $0$ matches by construction), independent episode-level recovery reproduction remains open.
3. **Partial belief convergence ($\beta$).** Of $13$ tracked self-beliefs, five accumulated decisive directional evidence over $65$ days (four supported at confidence $0.882$--$1.000$, such as morning clarity at $14{,}362 : 0$; one refuted to $0.000$ at $0 : 58{,}908$), while unexercised beliefs retained their smoothing prior ($\approx 0.94$ at $0 : 0$ before removal from summary tables). Standalone $20$-day comparison (`2026-02-22` to `2026-03-14`) gave $\text{sim}_\beta = 0.933$ and $\text{sim}_\alpha = 0.805$. All of §6.1 is $N = 1$ within-niche evidence; it says nothing about separating distinct agents.

### 6.2 Four-Agent Fleet Pilot ($271$ Windows) and Quantitative Deconfounding

To test between-agent separation on existing telemetry, a June 2026 pilot (`experiments/resident-discrimination/`) extracted $N = 40{,}929$ non-synthetic governance check-ins (`2026-04-04T04:26:57Z` to `2026-06-03T04:24:10Z`) across four persistent residents—Lumen ($21{,}306$ rows, physical Pi sensor), Sentinel ($12{,}950$, continuous monitor), Watcher ($4{,}281$, file-edit hook), and Vigil ($2{,}392$, periodic cron)—segmenting each series into $W = 150$-check-in windows ($271$ windows total: $142, 86, 28, 15$). Over $\mathbf{x} = (E, I, S, V, \phi)$, each window was summarized by a $25$-D reduced signature (`state25`: $5$ means, $5$ SDs, $5$ lag-$1$ autocorrelations, $10$ pairwise correlations) and evaluated on a per-agent $70\% / 30\%$ temporal split ($188$ train / $83$ test windows) via nearest-class-centroid matching.

**Marginal overlap and bimodal regime mixture.** Across the $271$ windows, the three behavioral-sensor software residents overlap closely in coordinate levels, while Lumen's window-level $V$ exhibits opposite signs between its mean and median—reflecting the `2026-04-17` state shift documented in Wang, K. (2026b):

| Resident Class | Sensor Class | Windows ($n$) | $E$ Mean / $p_{50}$ | $I$ Mean / $p_{50}$ | $S$ Mean / $p_{50}$ | $V$ Mean / $p_{50}$ | $\phi$ Mean / $p_{50}$ |
|---|---|---:|---:|---:|---:|---:|---:|
| Lumen | `physical` | $142$ | $0.672$ / $0.782$ | $0.744$ / $0.721$ | $0.195$ / $0.189$ | $-0.071$ / $+0.060$ | $0.178$ / $0.215$ |
| Sentinel | `behavioral` | $86$ | $0.777$ / $0.780$ | $0.710$ / $0.690$ | $0.217$ / $0.207$ | $+0.068$ / $+0.093$ | $0.209$ / $0.230$ |
| Watcher | `behavioral` | $28$ | $0.773$ / $0.785$ | $0.691$ / $0.699$ | $0.219$ / $0.202$ | $+0.083$ / $+0.091$ | $0.215$ / $0.229$ |
| Vigil | `behavioral` | $15$ | $0.777$ / $0.785$ | $0.704$ / $0.699$ | $0.205$ / $0.208$ | $+0.075$ / $+0.084$ | $0.207$ / $0.216$ |

**Deconfounding audit (`reproduce_postmortem.py`).** Re-auditing the $271$ de-identified windows (`resident_windows_deidentified.csv`) against the UNITARES era registry (`eisv_instrument_eras.json`) and a **boring four-feature wall-clock cadence baseline** (`cadence4`: window $\ln\Delta t$ median $p_{50}$, $\ln p_{90} - \ln p_{10}$ interdecile spread, mean, and SD—reading **zero** EISV or $\phi$ coordinates) resolves why `state25` appeared to discriminate:

1. **Schedule cadence separates the four roles almost deterministically.** Inter-check-in intervals $\Delta t$ reflect four distinct LaunchAgent/hook mechanisms:
   - *Lumen* ($n = 21{,}305$ intervals): $p_{50} = 183.5\text{ s}$ ($p_{10} = 180.1\text{ s}$, $p_{90} = 241.8\text{ s}$, mean $243.3\text{ s}$);
   - *Sentinel* ($n = 12{,}949$): $p_{50} = 302.0\text{ s}$ ($p_{10} = 295.6\text{ s}$, $p_{90} = 310.0\text{ s}$, mean $377.9\text{ s}$);
   - *Watcher* ($n = 4{,}280$): bursty edit-driven hook, $p_{50} = 117.0\text{ s}$ ($p_{10} = 29.1\text{ s}$, $p_{90} = 740.1\text{ s}$, mean $964.8\text{ s}$);
   - *Vigil* ($n = 2{,}391$): `StartInterval = 1800` cron, $p_{50} = 1{,}801.6\text{ s}$ ($p_{10} = 1{,}801.0\text{ s}$, $p_{90} = 1{,}811.0\text{ s}$, mean $2{,}091.3\text{ s}$).
   Because ODE integration steps and behavioral EMA updates depend on inter-arrival wall-clock gaps, `std_I`, `std_S`, and `ar1_S`—the pilot's top-ranked features—inherit cadence differences mechanically.
2. **Hidden era boundary across the temporal split.** Matching window bounds to the era registry (`eisv_instrument_eras.json`) shows $1$ window in `B1_ambiguous` (`<= 2026-04-04T07:23:00Z`), $106$ windows in `B1_to_E3`, $4$ windows ($1$ per class) straddling the `2026-04-27T09:49:24Z` `E3` calibration-channel change, and $160$ windows strictly inside `E3`. In the published $70/30$ split, **$111/188$ ($59.0\%$) of training windows preceded or straddled `E3`, whereas $83/83$ ($100\%$) of test windows lay inside `E3`**. In addition, the original script standardized features globally across all $271$ windows prior to splitting.

| Evaluation Protocol (Nearest Centroid, $W = 150$) | Train / Test Windows | `state25` 4-Way Accuracy | `state25` Software Subset | `cadence4` Baseline (Zero State Coords) |
|----------------------------|-------------:|-----------------:|------------------:|--------------------:|
| Published v0.14 (global scaler, mixed eras) | $188$ / $83$ | $59/83$ ($71.1\%$) | $24/40$ ($60.0\%$ recall in 4-way) | $82/83$ ($98.8\%$) |
| Strict train-only scaler (mixed eras, 4-class) | $188$ / $83$ | $61/83$ ($73.5\%$) | $23/40$ ($57.5\%$ recall in 4-way) | $82/83$ ($98.8\%$) |
| Matched `E3` test ($83$): train pre-`E3` `B1_to_E3` only | $106$ / $83$ | $49/83$ ($59.0\%$) | **$15/40$ ($37.5\%$ recall in 4-way)** | **$82/83$ ($98.8\%$)** |
| Matched `E3` test ($83$): train in-era `E3` only | $77$ / $83$ | $50/83$ ($60.2\%$) | $20/40$ ($50.0\%$ recall in 4-way) | **$82/83$ ($98.8\%$)** |
| Behavioral-sensor only (Sentinel, Watcher, Vigil; 3-class) | $89$ / $40$ | — | $27/40$ ($67.5\%$) | $39/40$ ($97.5\%$) |
| Single clean era `E3` 70/30 split (train-only scaler) | $110$ / $50$ | $36/50$ ($72.0\%$) | $12/26$ ($46.2\%$ recall in 4-way) | **$50/50$ ($100.0\%$)** |
| Full cross-era transfer: train `B1_to_E3` $\to$ all `E3` | $106$ / $160$ | $92/160$ ($57.5\%$) | **$30/81$ ($37.0\%$ recall in 4-way)** | $146/160$ ($91.2\%$) |

The comparison settles the interpretation of the pilot (all $271$ windows are strictly non-overlapping $150$-row blocks per agent, so zero check-ins straddle train and test; because class sizes are imbalanced at $142, 86, 28, 15$, isolating the $3$ software residents avoids majority-class inflation from physical-sensor Lumen). On the **identical $83$ held-out `E3` test windows**, training strictly on pre-`E3` windows drops software-agent recall from $57.5\%$ ($23/40$) to **$37.5\%$ ($15/40$)** ($37.0\%$, $30/81$ across all $160$ `E3` windows), and even in-era `E3` training reaches only $50.0\%$ ($20/40$; $46.2\%$, $12/26$ on the `E3`-only $70/30$ split)—showing that `state25` is weak *both* within and across eras, while the four-number wall-clock timer summary (`cadence4`) hits **$98.8\%$ ($82/83$)** on every training regime and **$100.0\%$ ($50/50$)** on the `E3` split. What remains informative as an exploratory sensitivity check (`reproduce_postmortem.py`) is the feature-weighting reversal: on the published split, equal ($24/40$, $60.0\%$) and inverse-within-variance ($23/40$, $57.5\%$) weightings outperformed $\sqrt{F}$ ($15/40$, $37.5\%$) and linear ANOVA-$F$ ($13/40$, $32.5\%$) weighting, showing that aggressive single-feature $F$-concentration overfits era-and-cadence artifacts. Individual agent discrimination is **unestablished**.

### 6.3 Surface-Text LLM Effort Pilot ($n = 30$ Calls, Negative Result)

A companion exploratory check (`experiments/cross-llm-discrimination/analysis_results.json`) tested whether naive surface-text statistics ($13$ deterministic features: length, lexical diversity, punctuation, structural formatting, first-person and hedging rates) separate a single model (`gpt-5.5`) run at three reasoning-effort settings (`low`, `medium`, `xhigh`) across $5$ prompts $\times$ $2$ runs ($30$ total calls, $10$ per setting; pairwise contrasts share calls across settings and are descriptive rather than independent). Five features had zero variance across all runs, and overall between-to-within z-distance ratio was **$0.87$** ($1.344$ overall mean between-setting distance vs. $1.544$ within-setting run-to-run distance):

- *Within-setting run-to-run distance ($n = 5$ prompts per setting):* `low` mean $2.028$, $p_{50} = 2.201$; `medium` mean $1.586$, $p_{50} = 1.330$; `xhigh` mean $1.018$, $p_{50} = 0.697$.
- *Between-setting distance ($n = 5$ prompts per pair):* `low` vs. `medium` mean $0.489$, $p_{50} = 0.380$; `low` vs. `xhigh` mean $1.874$, $p_{50} = 1.523$; `medium` vs. `xhigh` mean $1.669$, $p_{50} = 1.506$.

Higher reasoning effort reduced stochastic run-to-run dispersion (a within-setting regularity), but stochasticity at `low` effort ($2.028$, $p_{50} = 2.201$) exceeded even the `low`-versus-`xhigh` separation ($1.874$, $p_{50} = 1.523$). This small negative result aligns directly with Oderinwale (2026) and Wang, C. et al. (2026): for LLM agents, static surface-text descriptors are noisy and low-rank compared with procedural tool-execution and error-recovery trajectories.

---

## 7. Claim-Status Synthesis and Experimental Protocol

### 7.1 Epistemic Claim-Status Ledger

Following the four-level epistemic discipline of the UNITARES proprioception contract (CIRWEL, 2026b), Table 7.1 classifies every claim associated with trajectory identity and its adjacent governance substrate as of November 2026:

| Claim / Construct | Epistemic Level & Status | Evidence Boundary |
|---|---|---|
| **Identity bifurcation** (`uuid` + session/key proof for authority; $\Sigma$ advisory only) | **Operational / Deployed** | Live in UNITARES (`identity.md`; `#3294` sets `trajectory_risk_adjustment.applied = false`, `2026-11-18`) |
| **Operational continuity ($\approx_\theta$) is a non-transitive tolerance relation** | **Mathematical / Established** | Exact consequence of thresholded metric/divergence similarity (§4.3) |
| **Within-era bounded state means on one embodied agent** | **Measured ($N = 1$, Niche-Coupled)** | Lumen $\text{Var}(\mu_w) < 0.015$ over $65$d ($n = 226{,}305$) and $120$d ($n = 238{,}643$); does not separate agent from room/hardware |
| **Deployed `unitares` 6-component `lineage_similarity` discriminates agents** | **Implementation Mismatch / Path Bound** | Collapses to $\approx 2$ quantities; decays into $\le 54/85 = 0.6353$ age attractor ($n = 253$, $p_{50} = 0.9803$; $\ge 10^3$ obs $p_{50} = 0.6311$) |
| **Deployed `anima-mcp` genesis check verifies a 5-component signature** | **Implementation Mismatch** | $4$ of $5$ components drop against `2026-02-22` genesis ($11 \neq 13$ beliefs; no `numpy` cov); reduces to $\exp(-2\|\Delta\boldsymbol{\mu}\|_2)$ |
| **Multi-agent EISV+$\phi$ signature separates individuals (§6.2)** | **Unidentified / Confounded** | Cross-era software recall $37.0\%$ ($30/81$); wall-clock cadence baseline (`cadence4`) hits $98.8\%$--$100.0\%$ |
| **Raw behavioral EISV individuality axiom (`individuality-v2`)** | **Untested as Deployed** | Pre-registered `2026-07-30` read failed ($0/7$ leg A whiteness-veto defect; effective $n = 4$ / behavioral $n = 3$ cohort arithmetic; kill rule honored, not a disproof) |
| **Prospective EISV bad-outcome discrimination (`#1425` stop rule)** | **Closed Inconclusive (`2026-11-03`)** | Fixture filter removed $4{,}649 / 4{,}876$ trusted rows ($29, 28 < 150$ bad clusters); non-authoritative sensitivity run ($4{,}874$ task-negative rows) gave `selective_p` $0.858 / 0.828$; untested, not refuted |
| **Enactive / interoceptive-control framing of $\Sigma$** | **Research Interpretation** | Conceptual neighbor (Di Paolo, 2005; Seth, 2013; Candia-Rivera, 2026); no interiority or free-energy computation |

### 7.2 Four Proposed Pre-Registrable Experiments to Settle Discrimination

Because live UNITARES EISV mathematics are frozen at era `SH1` (`2026-11-18`), future evaluation of trajectory signatures must proceed on isolated offline or external harnesses under dated, hash-pinned pre-registration *prior* to outcome inspection (with `cadence4` + output-length + tool-count included as a mandatory nuisance baseline and agent-level cluster/permutation inference accounting for repeated windows), using four proposed designs:

1. **Between-Agent, Matched-Harness, Schedule-Swapped Cohort Test.** Run $K \ge 6$ distinct agent configurations (powered for agent-level permutation significance) inside an *identical* harness on *identical* or counterbalanced check-in schedules within one frozen instrument era, requiring $\Sigma$ to beat the `cadence4` + length + tool-count baseline by a pre-declared margin on held-out sessions.
2. **Within-Agent, Counterbalanced Harness $\times$ Model Transition Test.** Extending Kang et al. (2026) and our `2026-07-09` cutover postmortem, cross client-adapter swaps and backend-LLM swaps in a counterbalanced $2 \times 2$ design (including an $A \to B \to A$ return leg to unconfound elapsed time) while holding persistent memory and schedule cadence fixed.
3. **Embodied Niche-Transplant and Room-Swap Test.** Relocate twin Raspberry Pi units running identical `anima-mcp` software across two physical rooms in a counterbalanced crossover ($A_1 \to A_2 \to A_1$, including a sham move-and-return control) to partition $\Sigma$ into environment-driven coordinates ($\alpha$ center, $\Pi$) versus controller-intrinsic recovery constants ($\rho$).
4. **Active Perturbation-Recovery vs. Replay Benchmark.** Following *LIDAR* (Wang, C. et al., 2026) and §4.6, inject unseen randomized tool or sensor perturbations at verifier-chosen times under latency bounds, scoring closed-loop recovery against passive trace replay and deterministic cron (Blockhead) controls while treating live man-in-the-middle relay attacks as out-of-scope for behavioral telemetry alone.

---

## 8. Conclusion

Asking what patterns persist in an agent's behavior over time is a productive scientific and engineering question, provided it is not confused with asking who holds the credentials to act. Formalizing trajectory signatures $\Sigma = (\Pi, \beta, \alpha, \rho, \Delta; \eta)$ clarifies why longitudinal behavioral comparison yields a graded, non-transitive **operational continuity** relation ($\approx_\theta$) rather than strict equivalence identity, and why any frozen genesis template ($\Sigma_0$) confronts both distributional and schema-level template aging.

Inspecting what two production implementations actually computed proved more instructive than the specification alone. On the governance server, missing keys, aliased means, a flat upstream coherence input, and double-$\varepsilon$ covariance regularization collapsed six terms to two quantities and created a $54/85 \approx 0.6353$ age attractor above the $0.60$ lineage threshold across the observed resident regime. On the Raspberry Pi, an early `numpy`-free genesis snapshot and $11 \to 13$ belief-schema growth collapsed five terms into a single center-distance exponential. And on a $271$-window multi-agent fleet dataset, four summary statistics of the LaunchAgent inter-arrival clock (`cadence4`) outperformed a $25$-dimensional state signature ($98.8\%$--$100.0\%$ vs. $37.0\%$--$73.5\%$) without inspecting a single state coordinate.

Two durable lessons survive both negative findings. First, **identity architecture should bifurcate**: cryptographic and server-recorded session bindings own present-tense authorization and lineage attribution, while trajectory signatures remain strictly advisory telemetry for drift and migration diagnostics. Second, **composite behavioral instruments must be audited algebraically against their own thresholds, schema evolution, and schedule baselines before being read as properties of agents**. The mathematical framework and open-source reproduction suite here provide a clean baseline for testing when—and whether—behavioral trajectories carry individual signal beyond the harnesses and clocks that drive them.

---

## References

Banerjee, S. P., & Woodard, D. L. (2012). Biometric authentication and identification using keystroke dynamics: A survey. *Journal of Pattern Recognition Research*, 7(1), 116--139. https://doi.org/10.13176/11.427

Barandiaran, X. E., Di Paolo, E. A., & Rohde, M. (2009). Defining agency: Individuality, normativity, asymmetry, and spatio-temporality in action. *Adaptive Behavior*, 17(5), 367--386. https://doi.org/10.1177/1059712309343819

Barandiaran, X. E., & Moreno, A. (2006). On what makes certain dynamical systems cognitive: A minimally cognitive organization program. *Adaptive Behavior*, 14(2), 171--185. https://doi.org/10.1177/105971230601400208

Beer, R. D. (1995). A dynamical systems perspective on agent-environment interaction. *Artificial Intelligence*, 72(1--2), 173--215. https://doi.org/10.1016/0004-3702(94)00005-L

Bhattacharyya, A. (1943). On a measure of divergence between two statistical populations defined by their probability distributions. *Bulletin of the Calcutta Mathematical Society*, 35, 99--109.

Block, N. (1981). Psychologism and behaviorism. *The Philosophical Review*, 90(1), 5--43. https://doi.org/10.2307/2184371

Candia-Rivera, D. (2026). Interoceptive machine framework: Toward interoception-inspired regulatory architectures in artificial intelligence. *Physics of Life Reviews*, 58, 18--35. https://doi.org/10.1016/j.plrev.2026.06.003

CIRWEL. (2026a). *anima-mcp: Lumen — Embodied agent runtime and trajectory reference path* [Software repository]. GitHub. https://github.com/CIRWEL/anima-mcp

CIRWEL. (2026b). *unitares: Accountability and runtime state-estimation infrastructure for AI agents* [Software repository]. GitHub. https://github.com/CIRWEL/unitares

De Jaegher, H., & Di Paolo, E. (2007). Participatory sense-making: An enactive approach to social cognition. *Phenomenology and the Cognitive Sciences*, 6(4), 485--507. https://doi.org/10.1007/s11097-007-9076-9

Di Paolo, E. A. (2005). Autopoiesis, adaptivity, teleology, agency. *Phenomenology and the Cognitive Sciences*, 4(4), 429--452. https://doi.org/10.1007/s11097-005-9002-y

Friedrichs, K., Harding, F., Lehmann, A., & Lysyanskaya, A. (2026). Device-bound anonymous credentials with(out) trusted hardware. In *Advances in Cryptology — EUROCRYPT 2026* (LNCS, pp. 345--375). Springer. https://doi.org/10.1007/978-3-032-25317-0_12

Friston, K. (2010). The free-energy principle: A unified brain theory? *Nature Reviews Neuroscience*, 11(2), 127--138. https://doi.org/10.1038/nrn2787

Froese, T., & Ziemke, T. (2009). Enactive artificial intelligence: Investigating the systemic organization of life and mind. *Artificial Intelligence*, 173(3--4), 466--500. https://doi.org/10.1016/j.artint.2008.12.001

Garfinkel, S. N., Seth, A. K., Barrett, A. B., Suzuki, K., & Critchley, H. D. (2015). Knowing your own heart: Distinguishing interoceptive accuracy from interoceptive awareness. *Biological Psychology*, 104, 65--74. https://doi.org/10.1016/j.biopsycho.2014.11.004

Granatyr, J., Botelho, W. T., Lessing, O. R., Scalabrin, E. E., Barthès, J.-P., & Enembreck, F. (2015). Trust and reputation models for multiagent systems. *ACM Computing Surveys*, 48(2), 1--42. https://doi.org/10.1145/2816826

Heersmink, R. (2020). Narrative niche construction: Memory ecologies and distributed narrative identities. *Biology & Philosophy*, 35(5), 53. https://doi.org/10.1007/s10539-020-09770-2

Ikegami, T., & Suzuki, K. (2008). From a homeostatic to a homeodynamic self. *BioSystems*, 91(2), 388--400. https://doi.org/10.1016/j.biosystems.2007.05.014

Kang, Y., Huang, P.-C., Ku, C.-T., Hsu, C., Lee, P.-J., & Cheng, I.-L. (2026). Towards identity-preserving LLM agents under model transition. *arXiv preprint arXiv:2611.10628*. https://arxiv.org/abs/2611.10628

Kelso, J. A. S. (1995). *Dynamic patterns: The self-organization of brain and behavior*. MIT Press.

Kumar, R., Isik, C., & Phoha, V. V. (2021). Treadmill assisted gait spoofing (TAGS). *Digital Threats: Research and Practice*, 2(3), 1--17. https://doi.org/10.1145/3442151

Lee, M. (2025). Emergence of self-identity in artificial intelligence: A mathematical framework and empirical study with generative large language models. *Axioms*, 14(1), 44. https://doi.org/10.3390/axioms14010044

Lee, S., Oh, Y., An, H., Yoon, H., Friston, K. J., Hong, S. J., & Woo, C.-W. (2023). Life-inspired interoceptive artificial intelligence for autonomous and adaptive agents. *arXiv preprint arXiv:2309.05999*. https://arxiv.org/abs/2309.05999

Leshin, J., Shah, M., & Timmis, I. (2026). Tracking the behavioral trajectories of adapting agents. *arXiv preprint arXiv:2606.02536*. https://arxiv.org/abs/2606.02536

Maturana, H. R., & Varela, F. J. (1980). *Autopoiesis and cognition: The realization of the living*. D. Reidel.

Oderinwale, H. (2026). Agent trajectories as programs: Fingerprinting and programming coding-agent behavior. *arXiv preprint arXiv:2606.16988*. https://arxiv.org/abs/2606.16988

Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023). MemGPT: Towards LLMs as operating systems. *arXiv preprint arXiv:2310.08560*. https://arxiv.org/abs/2310.08560

Parfit, D. (1984). *Reasons and persons*. Oxford University Press.

Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). Generative agents: Interactive simulacra of human behavior. In *Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology (UIST '23)* (Article 2). https://doi.org/10.1145/3586183.3606763

Platnick, D., Bengueddache, M. E., Alirezaie, M., Newman, D. J., Pentland, A., & Rahnama, H. (2025). ID-RAG: Identity retrieval-augmented generation for long-horizon persona coherence in generative agents. *arXiv preprint arXiv:2509.25299*. https://arxiv.org/abs/2509.25299

Seth, A. K. (2013). Interoceptive inference, emotion, and the embodied self. *Trends in Cognitive Sciences*, 17(11), 565--573. https://doi.org/10.1016/j.tics.2013.09.007

Tschantz, A., Barca, L., Maisto, D., Buckley, C. L., Seth, A. K., & Pezzulo, G. (2022). Simulating homeostatic, allostatic and goal-directed forms of interoceptive control using active inference. *Biological Psychology*, 169, 108266. https://doi.org/10.1016/j.biopsycho.2022.108266

Tu, Q., Fan, S., Tian, Z., Shen, T., Shang, S., Gao, X., & Yan, R. (2024). CharacterEval: A Chinese benchmark for role-playing conversational agent evaluation. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL 2024)* (pp. 11836--11850).

Uludağ, U., Ross, A., & Jain, A. K. (2004). Biometric template selection and update: A case study in fingerprints. *Pattern Recognition*, 37(7), 1533--1542. https://doi.org/10.1016/S0031-3203(04)00008-1

van Gelder, T. (1998). The dynamical hypothesis in cognitive science. *Behavioral and Brain Sciences*, 21(5), 615--628. https://doi.org/10.1017/S0140525X98001733

Varela, F. J., Thompson, E., & Rosch, E. (1991). *The embodied mind: Cognitive science and human experience*. MIT Press.

Villalobos, M., & Dewhurst, J. (2018). Enactive autonomy in computational systems. *Synthese*, 195(5), 1891--1908. https://doi.org/10.1007/s11229-017-1386-z

Wang, C., Xie, X., Wang, T., Luo, F., & Cui, Y. (2026). Who is behind the harness? Verifying model identity in coding agents through behavioral fingerprinting. *arXiv preprint arXiv:2609.28559*. https://arxiv.org/abs/2609.28559

Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). Voyager: An open-ended embodied agent with large language models. *arXiv preprint arXiv:2305.16291*. https://arxiv.org/abs/2305.16291

Wang, K. (2026a). *UNITARES: Information-theoretic governance of heterogeneous agent fleets* (Version v6.9.4). Zenodo. https://doi.org/10.5281/zenodo.19647159

Wang, K. (2026b). *A flat coherence score: What a production-data replay does and does not show about agent self-state gating* (Version v2.0.1). Zenodo. https://doi.org/10.5281/zenodo.21930092

Wang, K. (2026c). *Accountability without a trusted center: A federated governance testbed for multi-principal AI agents* (Version v1.3). Zenodo. https://doi.org/10.5281/zenodo.21930161

Weber, A., & Varela, F. J. (2002). Life after Kant: Natural purposes and the autopoietic foundations of biological individuality. *Phenomenology and the Cognitive Sciences*, 1(2), 97--125. https://doi.org/10.1023/A:1020368120174

Xu, J., Wang, F., Ma, M. D., Koh, P. W., Xiao, C., & Chen, M. (2024). Instructional fingerprinting of large language models. *arXiv preprint arXiv:2401.12255*. https://arxiv.org/abs/2401.12255

---

## Appendix A: Offline Reproducibility and Provenance Map

All algebraic derivations and window-level statistical comparisons in Sections 5 and 6 run offline in under two seconds using Python 3's standard library only (artifacts under `analysis/v2_postmortem/`, `scripts/`, and `experiments/cross-llm-discrimination/`):

```bash
python3 analysis/v2_postmortem/reproduce_postmortem.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/tests -v
```

| Result / Section | Mode | Tracked Script & Artifact | Boundary / Unbundled Input |
|:--------------------|:-------------|:-----------------------------|:---------------------------|
| Governance $54/85 = 0.6353$ ceiling, corner-to-corner check & double-$\varepsilon$ sweep (§5.1) | **Recomputed offline** | `reproduce_postmortem.py` | Database-wide counts ($427$ / $364$ / $253$, age-band $p_{50}$) and `2026-10-14` coherence/ODE-variance audits are provenance-backed from `unitares` ledger rows 6--11 |
| Embodied 4-of-5 drop, $11 \neq 13$ schema drop, `3ac59e6` invariance & diagonal-cov counterfactual (§5.2) | **Recomputed offline** | `reproduce_postmortem.py`, `frozen_artifacts.json` | Numeric vectors from `trajectory_genesis.json` (`2026-02-22`) and `trajectory_last.json` (`2026-11-27`); visitor/label strings omitted |
| Lumen $65$d ($n = 226{,}305$) & $120$d ($n = 238{,}643$) variance, quantiles & $\text{AR}(1)$ (§6.1) | **Verified offline from summary JSON** | `analysis_v0.11.1` JSON, `frozen_artifacts.json` | Raw SQLite `state_history` ($>200$ MB) not bundled; $12$-episode $\rho$ table is a live snapshot summary |
| Four-agent pilot ($271$ windows): published split, train-only scaler, $F$-weighting reversal, single-era `E3`, cross-era `B1`$\to$`E3`, & `cadence4` baseline (§6.2) | **Recomputed offline to exact integers** | `reproduce_postmortem.py`, `resident_windows` CSV | Raw timestamped production rows ($40{,}929$) withheld per `.gitignore`; `150`-row window aggregates suffice for exact reproduction |
| Surface-text LLM effort pilot ($n = 30$ calls, ratio $0.87$, §6.3) | **Recomputable offline** | `analyze.py`, `analysis_results.json` | Single model (`gpt-5.5`) across $3$ effort levels |

---

## Appendix B: Structural Revision Ledger (v0.9--v0.18 to v2.0)

Version 2.0 replaces the incremental patch structure of versions 0.9 through 0.18 with a single unified manuscript while retaining `§3.1`--`§3.6` and `§4.1`--`§4.3` section numbers for external citation stability:

- **Title and epistemic framing (§1--§2):** Retitled from *A Mathematical Framework for Enactive AI Self-Hood* to *A Dynamical Framework for Behavioral Continuity and What Two Production Instruments Show About Its Limits*. Retires claims that trajectory signatures define strict agent identity or instantiate biological autopoiesis/variational free energy; introduces Principle 2.1 (Identity Bifurcation) and removes the need for external README claim-status disclaimers (`v0.18` post-release patch `#12`).
- **Literature synthesis (§1.4, `references.bib`):** Adds verified primary citations to topological AI self-identity (Lee, 2025), coding-agent procedural and active runtime fingerprinting (Oderinwale, 2026; Wang, C. et al., 2026), LLM agent drift under model transitions (Kang et al., 2026), trait-trajectory tracking (Leshin et al., 2026), biometric spoofing and template aging (Uludağ et al., 2004; Kumar et al., 2021), interoceptive inference and control (Seth, 2013; Garfinkel et al., 2015; Tschantz et al., 2022; Lee, Friston, Woo et al., 2023; Candia-Rivera, 2026), narrative niche construction (Heersmink, 2020), Parfit (1984), Block (1981), and device-bound credentials (Friedrichs et al., 2026), alongside a complete BibTeX file (`references.bib`).
- **Dual-instrument postmortem (§5):** Consolidates the `v0.15` post-publication note, the `v0.16` Appendix A correction, and the July--November 2026 UNITARES/Anima engineering audits into a unified algebraic comparison, deriving the exact $54/85 = 0.635294$ governance age-attractor ceiling, documenting the `2026-11-18` risk-surface decoupling (`applied: false`) and `SH1` maths freeze, and proving both the $11 \neq 13$ belief-schema drop and the $5.69 \times 10^{-7}$ diagonal-covariance promotion failure on Lumen.
- **Quantitative deconfounding & stdlib reproduction (§6, Appendix A):** Adds $p_{50}$ medians and $120$-day ($n = 238{,}643$) + per-dimension $\text{AR}(1)$ results to the Lumen single-agent report (§6.1), integrates the $n = 30$ surface-text LLM negative result (§6.3), and replaces qualitative role-confound caveats in the four-agent pilot (§6.2) with exact era-boundary (`B1_to_E3` $\to$ `E3` software recall $37.0\%$) and zero-state-coordinate cadence-baseline ($98.8\%$ overall, $100.0\%$ in `E3`) measurements verified by `reproduce_postmortem.py`.

*Historical version milestones:* **v0.18 (2026-10-13)** clarified live-snapshot recovery provenance, `analysis_v0.11.1.py` slice exclusion, and reference records (Platnick et al., Banerjee & Woodard, Xu et al.); **v0.17 (2026-10-02)** aligned the abstract and conclusion with §6.4--§6.5; **v0.16 (2026-08-14)** corrected Appendix A's description of `anima-mcp` weights (`3ac59e6`); **v0.15 (2026-07-28)** marked the §6.5 four-agent pilot confounded after the `2026-07-09` client-cutover incident; **v0.14 (2026-06-03)** added the §6.5 pilot; **v0.13 / v0.13.1 (2026-05-10 / 06-02)** trimmed word count and reconciled snapshot counts; **v0.11 / v0.12 (2026-05-09)** demoted $\eta$ from the similarity sum, reframed $\approx_\theta$ as operational continuity, corrected autocorrelation framing, and moved from minimality to expressive sufficiency; **v0.9 / v0.10 (2026-02--05)** introduced the initial six-component draft.
