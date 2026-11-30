# v1.23.0 — unified built-in subagent delegation and Antigravity `.agents` alignment

Baseline: `v1.22.0`, commit `71676f4f18671fe35d190012c241aff67380265c`.

This review applies [CONTENT-INTEGRITY.md](CONTENT-INTEGRITY.md) to every
substantive change in `v1.23.0`, verifying semantic continuity across all seven
operative dimensions (`problem`, `preconditions`, `design relationship`,
`decision`, `implementation action`, `variant/failure case`, `verification`),
confirming zero capability loss when consolidating specialist execution from
host-specific custom subagent adapters (`integrations/codex/`) and monolithic
`references/delegation.md` into focused portable role references under
`skills/ui-spec/references/roles/`, accounting for exact 10-hop reverse source
continuity in [v1.23.0/continuity.json](evidence/v1.23.0/continuity.json), and
separating executed local deterministic/installer checks from unexecuted
independent Agent campaigns or live host runtime trials.

## Requirement-to-installed-guidance mapping

All operative delegation and specialist instructions live inside the portable
42-file [Skill bundle](../skills/ui-spec/SKILL.md) (35 unchanged files, 3
scoped/refocused Markdown files, 4 added role references). None of the runtime
guidance depends on host-specific custom agent files or maintainer docs.

| Release objective | Responsible installed guidance or installer surface | Key design change |
|---|---|---|
| **1. Built-in subagent delegation without custom agent definitions** | `skills/ui-spec/SKILL.md` (Conditional resources + Invariant 5), `skills/ui-spec/references/delegation.md` | Reframe specialist lenses as Skill reference playbooks executed by the host's existing built-in subagents—explaining causally why built-in workers preserve native toolsets, baseline host usage rates (avoiding custom-agent quota multipliers) and single-source-of-truth guidance without rigid command templates. |
| **2. Clean reader separation & prompt leverage** | `skills/ui-spec/references/delegation.md` (main-agent orchestration, 12,321 B) + `skills/ui-spec/references/roles/{researcher,integrator,challenger,experience-observer}.md` (20,521 B combined) | Separate main-agent orchestration framing from second-person worker execution playbooks so the main thread avoids unrelated role clutter and each delegated built-in worker reads only its own lens alongside all eight common references in full. |
| **3. Cross-host retirement of custom subagent adapters** | Removed `integrations/codex/` and `ui-spec-codex-*.zip`; `installer/harnesses.json`, `installer/bin/ui-spec.mjs`, `tools/package.py`, `tools/package_installer.py` | Eliminate Python 3.11+ and child-process execution from the unified Node.js installer; add pure-Node, receipt-verified safe cleanup of obsolete managed `.codex/agents/ui_*.toml` files and `.codex/config.toml` registration blocks while preserving user edits byte-for-byte. |
| **4. Antigravity `.agents/skills` global alignment & shadow cleanup** | `installer/harnesses.json`, `installer/bin/ui-spec.mjs`, `tools/installer_smoke.py` | Align Antigravity `--global` with `~/.agents/skills/ui-spec` (matching Antigravity `v2.36.0+` global discovery and project `.agents/skills/ui-spec`); detect and automatically remove older `~/.gemini/config/skills/ui-spec` shadow copies on global install/uninstall (previewed in `--dry-run` with ancestor symlink guards). |

## Seven-part semantic continuity classification (`CONTENT-INTEGRITY.md`)

Every modified or relocated installed file was reviewed across all seven
semantic dimensions (`problem`, `preconditions`, `design relationship`,
`decision`, `implementation action`, `variant/failure case`, `verification`).
Zero prior capabilities, exceptions, craft calibrations, long-term-loop rules
or verification obligations were deleted or weakened.

| Installed file | Ledger disposition | Delta (bytes) | Earlier operative meaning preserved | v1.23.0 evolution across the 7 dimensions | Capability loss? |
|---|---|---:|---|---|---|
| `skills/ui-spec/SKILL.md` | `scoped-revision` | +480 (23,932 → 24,412) | Frontmatter contract (`version: "1.23.0"`), full eight-reference reading contract, 4-tier discovery, deep-reuse operations, default-deny W1–W3, four working objects, six observable events, v1.22 continuation/horizon/drift/migration/compaction invariants, `< 25 KB` entry budget. | Conditional table links all four `references/roles/*.md`; Invariant 5 removes custom agent identifiers (`ui_researcher`..`ui_experience_observer`) and frames natural built-in subagent delegation reading Skill role references and all eight common references directly from disk. | None |
| `skills/ui-spec/references/delegation.md` | `relocated-and-refocused` | -5,066 (17,387 → 12,321) | Non-transferable main-agent authority, inquiry-impact judgment, coherent question framing, concurrent main-thread progress, filesystem & GUI isolation, 5-step absorption into `Current Design Model`, direct single-agent equivalence. Per-role execution details relocated verbatim + enriched into `references/roles/*.md` (+20,521 B). | Rewritten specifically for the main agent's orchestration perspective: adds causal rationale for built-in subagents vs. custom agent definitions (native tools, baseline billing rate, clean-slate disk reads), host-neutral capability-to-role mapping table and 3-part natural briefing guidance. | None (relocated to installed `references/roles/*.md`) |
| `skills/ui-spec/references/integration.md` | `scoped-revision` | +75 (27,891 → 27,966) | All six finish activities, design-intent boundaries, deep-reuse recipes, four-path brownfield drift reconciliation, checkout & hotfix preservation. | Line 187 replaces custom identifier `ui_integrator` with a write-capable built-in subagent linking both `delegation.md` and `roles/integrator.md`. | None |
| `skills/ui-spec/references/roles/researcher.md` | `added` | +5,963 | Absorbs 100% of prior `delegation.md` researcher rules + retired `ui_researcher.toml` (4-tier discovery, Generic-Default Rejection Floor `as final visual surfaces`, live-demo vs. source drift, craft mechanics extraction, independent lineages, honest evidence states, settled foundations & staged migration compatibility). | Focused second-person playbook for a delegated built-in worker; mandates full reading of all eight common references with primary anchors highlighted, strict read-only boundary and curated return contract. | None |
| `skills/ui-spec/references/roles/integrator.md` | `added` | +5,960 | Absorbs 100% of prior `delegation.md` integrator rules + retired `ui_integrator.toml` (pre-edit contract confirmation, de-templating, `@layer` isolation, rendering/ergonomic repairs, faithful porting from `inspected upstream source code`, brownfield hotfix/contract drift reconciliation, coexistence bridges, provisional-probe separation). | Focused second-person playbook for a write-capable built-in worker; mandates full reading of all eight common references plus `../integration.md`, strict W1–W3 escalation and checkout safety. | None |
| `skills/ui-spec/references/roles/challenger.md` | `added` | +3,929 | Absorbs 100% of prior `delegation.md` challenger rules + retired `ui_challenger.toml` (AI-slop failure signatures, degraded adopted craft vs. target demo, premature convergence, settled commitments vs. stale assumptions/migration seams/probes/open debt, honest retention confirmation). | Focused second-person playbook for a read-only/general built-in worker; mandates full reading of all eight common references and evidence-grounded critique return. | None |
| `skills/ui-spec/references/roles/experience-observer.md` | `added` | +4,669 | Absorbs 100% of prior `delegation.md` observer rules + retired `ui_experience_observer.toml` (matched viewing conditions, side-by-side Target/Demo/Trial/Integrated tags, immutable `-trial`/`-post-fix` filenames, tight optical crops, temporal/focus/`inert`/`390px` episodes, migration seams/hotfix regressions/retired surfaces, strict GUI isolation). | Focused second-person playbook for a browser/inspection built-in worker; mandates full reading of all eight common references and objective, read-only return contract. | None |

### Representative behavioral change (old vs new)

- **Delegation on hosts with custom-agent billing multipliers or generic subagent APIs:** Under `v1.22.0`, `SKILL.md` and `references/delegation.md` named custom role IDs (`ui_researcher`, `ui_integrator`, `ui_challenger`, `ui_experience_observer`), requiring a Python-backed Codex adapter and tempting hosts like Antigravity to define custom subagents (triggering 4x custom-agent quota burn) or fall back entirely to single-agent execution when custom role selectors were absent. Under `v1.23.0`, every host runs the same zero-adapter Skill: the main agent naturally delegates to the host's built-in subagents (at 1x baseline rate) by passing the resolved Skill path and the exact `references/roles/<role>.md` file so the worker loads its focused playbook and all eight common references directly from disk without cluttering the parent thread.
- **Global installation on Antigravity `v2.36.0+`:** Under `v1.22.0`, `install --agent antigravity --global` wrote to `~/.gemini/config/skills/ui-spec`, separate from `~/.agents/skills/ui-spec`. Under `v1.23.0`, Antigravity aligns with `~/.agents/skills/ui-spec` across project and global scopes while detecting and removing any older `~/.gemini/config/skills/ui-spec` copy that would otherwise shadow the new version.

## Byte locks, H01–H11 restoration sites and retired-link hygiene

- **All eight common references remain 100% byte-identical to `v1.22.0`:** `workflow.md`, `analysis.md`, `principles.md`, `component-sourcing.md`, `interaction-and-variants.md`, `verification.md`, `visual-assets.md` and `content-design.md` have `disposition: "unchanged"` and `inverse_edits: []`, preserving all 11 tracked restoration sites (`H01`–`H11`), all `v1.21` calibrations and all `v1.22` long-term-loop clauses verbatim.
- **All six Python helpers, four JSON assets, seven Markdown templates and `resource-catalog.md` remain 100% byte-identical to `v1.22.0`:** structural inspectors remain strictly read-only and neutral with zero aggregate `ok`/`PASS`/`satisfied`/`ready`/`complete`/`stale`/`veto` keys.
- **Historical link hygiene:** Four relative links in historical release/review prose (`docs/REVIEW-v1.22.0.md`, `docs/releases/v1.20.0.md`, `docs/releases/v1.22.0.md`) that pointed to the now-retired `integrations/codex/` directory were converted to inline code paths so repository-wide link validation stays green without altering historical factual statements or frozen continuity ledgers.

## Exact `v1.23.0/continuity.json` accounting

[docs/evidence/v1.23.0/continuity.json](evidence/v1.23.0/continuity.json) records:

- **Baseline:** `v1.22.0` (`71676f4f18671fe35d190012c241aff67380265c`).
- **Portable inventory:** **42 files** (`38` prior files: `3` modified [`2` `scoped-revision`, `1` `relocated-and-refocused`], `35` `unchanged`; plus `4` `added` files under `skills/ui-spec/references/roles/`).
- **Frozen historical evidence digests:** **19 files** verified byte-identical in `historical_evidence_unchanged` (spanning `v1.13.0` lineage through `v1.22.0/continuity.json`; zero files modified under `docs/evidence/v1.8.0/`..`v1.22.0/` or `docs/experiments/`).
- **10-hop in-memory reverse recovery:** `tests/source_continuity.py` chains `runtime_v122` → `runtime_v121` → `runtime_v120` → `runtime_v119` → `runtime_v118` → `runtime_v117` → `runtime_v1161` → `runtime_v116` → `predecessor_runtime` (`v1.23.0 -> v1.22.0 -> v1.21.0 -> v1.20.0 -> v1.19.0 -> v1.18.0 -> v1.17.0 -> v1.16.1 -> v1.16.0 -> v1.15.0`) strictly in memory without mutating historical files.

## Evidence boundary and release status

- **What local deterministic checks establish:** Package structure, Markdown link and `#anchor` resolution (`tools/validate_package.py`), 80-entry resource-catalog and README SVG parity (`tools/catalog_docs.py --check`, `tools/readme_art.py --check`), 10-hop byte continuity and `H01`–`H11` lineage, permanent `v1.23.0` release tests (`tests/test_unified_delegation_release.py`), full Python unittest suite, deterministic archive build (`tools/package.py`, confirming zero `ui-spec-codex-*.zip`), offline installer smoke (`tools/installer_smoke.py` covering all 5 hosts, Antigravity `~/.gemini/config/skills/ui-spec` shadow removal and pure-Node legacy Codex cleanup), and portable ZIP install smoke (`tools/install_smoke.py`).
- **What remains separate and is NOT claimed from local tests alone:** Live Antigravity `v2.36.0+` / Codex multi-agent session runs verifying actual quota metering and subagent adherence in production, Chromium browser scenario campaigns on consuming applications, human UX acceptance, and post-merge GitHub Release / npm OIDC public readback. See [docs/MODEL.md](MODEL.md), [docs/WRITING.md](WRITING.md) and [docs/releases/v1.23.0.md](releases/v1.23.0.md).
