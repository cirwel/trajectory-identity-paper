# AI-use disclosure (SAGE / preprint policy)

This manuscript was developed with substantial AI assistance in editorial, bibliographic-verification, and reproducibility-engineering roles under the human author's direction and final authority.

## What AI was used for

**Initial drafting and early review cycles (`v0.10`–`v0.12`, May 2026).** Anthropic's Claude (via Claude Code CLI) assisted in drafting prose, restructuring sections, and applying revisions. OpenAI's Codex (`gpt-5.5`) ran an independent adversarial review (`REVIEW-CODEX-2026-05-09.md`), catching a variance-prose-vs-data inversion, the $\eta$ similarity double-count, and a contribution-vs-scope contradiction (fixed in `v0.11`). A subsequent three-agent review pass (`REVIEW-COUNCIL-2026-05-09.md`) identified circularity in the §2.4 minimality claim (reframed as expressive sufficiency in `v0.12`). Those May 2026 review files are retained by the author and available on request; they were removed from the current working tree, and remain in the Git tags `paper-v0.11` to `paper-v0.15` (except `paper-v0.15.1`; the second review file from `paper-v0.12` on) and in the Zenodo source archives of versions `v0.11.1` to `v0.15`.

**Post-deployment corrections (`v0.15`–`v0.18`, July–October 2026).** Claude Code and Codex sessions assisted in documenting the `2026-07-09` client-migration confound (`v0.15`), the `anima-mcp` Appendix A weight discrepancy (`v0.16`), abstract/conclusion alignment (`v0.17`), and recovery-snapshot provenance plus bibliographic corrections (`v0.18`).

**Ground-up `v2.0` rewrite and offline reproduction suite (November 2026).** Google's Gemini (via Antigravity) assisted in consolidating `v0.9`–`v0.18` into the unified `v2.0` manuscript, querying CrossRef, OpenAlex, and arXiv APIs to verify primary bibliographic metadata (`references.bib`), and writing the zero-dependency standard-library reproduction suite (`analysis/v2_postmortem/reproduce_postmortem.py`) that verifies the $54/85$ governance age-attractor derivation, the Pi-side genesis channel-drop counterfactuals, and the instrument-era / wall-clock cadence baseline audit on the 271-window dataset, followed by cross-family review passes (Anthropic and OpenAI models).

## What AI was *not* used for

- Originating the core research questions, architectural decisions (including Identity Bifurcation and the `SH1` live-maths freeze), or publication gates.
- Fabricating empirical observations: all telemetry originated from the deployed Raspberry Pi (`anima-mcp`) and `unitares` governance server, with every derived figure recomputed deterministically by tracked scripts.
- Minting tags, cutting GitHub Releases, or depositing records to Zenodo (reserved exclusively to the human author).
- Final editorial sign-off.

## Specific SAGE categories per policy

| SAGE category | Use in this manuscript | Disclosed? |
|---|---|---|
| Assistive (no disclosure required) | Spell-check, formatting, mechanical metadata guards | n/a |
| **Generative (disclosure required)** | Prose drafting and consolidation under author direction; multi-model adversarial critique; deterministic reproduction-script authoring | **This document** |
| Prohibitive (cannot be used) | None — no AI authorship, no fabricated data, no undisclosed peer review of third-party work | n/a |

— Kenny Wang, founder@cirwel.org, updated 2026-11-28
