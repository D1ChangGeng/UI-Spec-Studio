# Changelog

## 1.24.0 — Unreleased

- Apply a [design constitution](skills/ui-spec/CONSTITUTION.md) before adopting a treatment and when examining the integrated result. [Forty-eight comparisons and twelve counterexamples](docs/constitution/CASES.md) explain the decisions and their limits.
- Ground six additional articles in [18 software products](docs/constitution/PRODUCTS.md) and [12 critiques of earlier work](docs/constitution/COUNTEREXAMPLES.md). Repeat a narrow and wide test of explanatory UI with `tools/probe_workspace.py`.
- Compare [neighboring states across applications](docs/constitution/SOFTWARE.md) for visual rhythm, simultaneous cues, command scope and return to the right work. Replay the single-record example with `tools/probe_reentry.py`.

- Connect a user's task, role and cost of error to familiar application patterns, domain constraints and adaptive visual decisions. Seven installed specialist references support hybrid and unfamiliar work.
- Distinguish feedback for immediate results, structural loading, refresh, measurable progress, streams and unknown commitments. Trace the visual and accessible state through rendering, data ownership, safe recovery and regression.
- Exercise keyboard focus during save and Stop, progress across locales and views, interrupted retry, same-text drafts and answer order in the existing Chromium studies.
- Preserve the eight-reference foundation, acquisition and W1–W3 rules, unified delegation, neutral helpers and historical evidence. See [the review](docs/REVIEW-v1.24.0.md) and [release notes](docs/releases/v1.24.0.md).

## 1.23.0 — 2026-11-30

- Unify multi-agent delegation across all hosts around **host built-in subagents reading Skill reference files directly from disk**, eliminating custom subagent definitions (`integrations/codex/` and `ui-spec-codex-*.zip`) to avoid host custom-agent quota multipliers and multi-adapter maintenance drift.
- Split delegation guidance by reader for sharper prompt leverage and clean context: refocus `skills/ui-spec/references/delegation.md` for main-agent orchestration with natural, host-neutral causal reasoning, and add four focused second-person worker playbooks under `skills/ui-spec/references/roles/{researcher,integrator,challenger,experience-observer}.md` (expanding the portable Skill from 38 to 42 files while preserving unconditional full reading of all eight common references for both main agent and delegated workers).
- Update `skills/ui-spec/SKILL.md` (version `1.23.0`, Invariant 5 and conditional table) and `skills/ui-spec/references/integration.md` to remove custom agent identifiers (`ui_researcher`, `ui_integrator`, `ui_challenger`, `ui_experience_observer`); keep all eight common references, all six Python helpers, all four JSON assets, all seven templates and `references/resource-catalog.md` **100% byte-identical** to `v1.22.0`.
- Align Antigravity's `--global` skill directory in `installer/harnesses.json` with `~/.agents/skills/ui-spec` (matching Antigravity App `v2.36.0+` discovery and project `.agents/skills/ui-spec`), with `status` shadow reporting, `--dry-run` preview and automatic removal of legacy `~/.gemini/config/skills/ui-spec` shadow copies on global install/uninstall (guarded against linked ancestors and path traversal).
- Remove Python 3.11+ and child-process execution from `installer/bin/ui-spec.mjs` (Node.js 20+ only across all five tools) and add pure-Node, receipt-verified safe cleanup of obsolete managed Codex custom roles (`.codex/agents/ui_*.toml` and `.codex/config.toml` managed block) preserving user-edited files and unrelated settings byte-for-byte.
- Add 10-hop inverse continuity (`docs/evidence/v1.23.0/continuity.json` with 19 frozen historical evidence digests), `docs/REVIEW-v1.23.0.md`, `docs/releases/v1.23.0.md`, permanent release tests (`tests/test_unified_delegation_release.py`), updated offline installer smoke tests (`tools/installer_smoke.py`), and synchronized maintainer/user documentation.

## 1.22.0 — 2026-11-21

- Strengthen the `ui-spec` iterative loop (`init`, optional `shape`, `iterate`, `audit`, `finish`) for sustainable multi-session, multi-month brownfield product development without adding new workflow phases, ticket state machines, fixed quotas, staleness timers or extra routine approval gates—while preserving 100% of `v1.21.0` wide high-craft discovery, 80-entry catalog, deep-reuse operations, operational taste calibration and centralized `references/delegation.md`.
- Add cross-session cold-start Continuation Baseline reconciliation (`Overall Product Goal`, `Current Design Model`, live `Current Product UI`), settled-foundation anti-relitigation, and resumption-ready handovers for both completed increments and interrupted mid-SPEC pauses (`SKILL.md`, `references/workflow.md`, `assets/templates/{brief,review}.md`).
- Add living multi-SPEC horizon governance (`candidate`, `active`, `completed`, `superseded`, `consolidated`, `retired`) with dependency/leverage/parallel-worktree sequencing and safe consolidation, supersession and surface retirement (`references/analysis.md`, `references/evidence-records.md`).
- Add four-path inter-round brownfield engineering and contract drift reconciliation (compatible refactors, authoritative service/schema/permission updates, ad-hoc hotfix craft repairs preserving landed functional/accessibility/security fixes, and scoped requirement pivots) in `references/integration.md`.
- Add staged shared design-system, semantic-token and mature-component migration guidance (anchor-slice trial, scoped W1–W3 coexistence bridges, cross-seam focus/overlay/theme continuity, legacy decommission) paired with dependency-scoped proportional regression across primary slice, migration seams and extremum consumers (`references/component-sourcing.md`, `references/principles.md`, `references/interaction-and-variants.md`, `references/verification.md`, `assets/templates/design-system.md`).
- Add bounded `O(active product + open obligations)` compaction into causal `Meaningful Revisions` and cold `Evidence Archive` links with Debt Anti-Evaporation across four explicit obligation classes (**Visual & Craft Debt**, **Provisional Probe & Migration Bridge Debt**, **Integration & Contract Debt**, **Verification Scope Debt**) and concrete reopen triggers (`references/evidence-map.md`, `references/evidence-actions.md`, `references/evidence-records.md`, `assets/templates/design-decisions.md`).
- Add first-class Antigravity download and installation support (`--agent antigravity` and interactive TUI option) in `installer/harnesses.json`, `installer/lib/experience.mjs`, `installer/bin/ui-spec.mjs`, `tools/package_installer.py` and `tools/installer_smoke.py`, targeting `.agents/skills/ui-spec` (project scope) and `~/.gemini/config/skills/ui-spec` (`--global` across Antigravity App, IDE and CLI).
- Preserve the exact 38-file portable Skill inventory and 100% byte-identical `references/delegation.md`, `references/resource-catalog.md`, all six installed `scripts/*.py` helpers and all four `assets/**/*.json` files from `v1.21.0`; synchronize all four Codex specialist roles and `integrations/codex/manifest.json` (`1.22.0`) SHA-256 digests; add 9-hop inverse continuity (`docs/evidence/v1.22.0/continuity.json`), `docs/REVIEW-v1.22.0.md`, `docs/releases/v1.22.0.md` and permanent release tests (`tests/test_sustainable_loop_release.py`).

## 1.21.0 — 2026-11-18

- Expand `skills/ui-spec/assets/resource-catalog.json` from 37 to 80 live-verified resource leads (preserving all 37 original `2026-10-24` leads verbatim and adding 43 `2026-11-18` craft-oriented entries) with 100% neutral `craft_profile` coverage; regenerate `references/resource-catalog.md` and harden `tools/catalog_docs.py`.
- Upgrade `skills/ui-spec/scripts/find_resources.py` so concrete code-stack filters include `framework-neutral`, `multi-framework` and `multi-runtime` leads, add safe ASCII word-boundary/plural query matching across `adoption_notes` and `craft_profile`, and report `total_matches`/`truncated` while keeping read-only alphabetical neutrality.
- Add a 4-tier high-craft discovery ladder, the Generic-Default Rejection Floor, and five explicitly permitted deep-reuse operations (Source-Preserving De-Templating, Canonical Token-Plane & Cascade Harmonization, Adopted-Component Rendering-Fidelity & Ergonomic Repair, Source-Derived Architectural Porting & Weight-Stripping under inspected source/license checks, and Craft-Elevating State/Accessibility Completion) cleanly bounded against default-deny `W1`–`W3` original construction.
- Add actionable UI design taste and craft discrimination across the eight common references: 6 diagnostic AI-slop failure signatures (without dogmatic style bans), 6 operational craft calibrations, optical dark/light re-authoring, tactile motion personality, editorial copy craft, 6-layer reference deconstruction, Taste-Critique -> Upgrade -> Re-Inspect loops, Target-Demo vs. Integrated-App visual delta checks, empirical regression guardrails, and four concrete deep-reuse recipes.
- Consolidate nine scattered v1.20 delegation sections into conditional `skills/ui-spec/references/delegation.md` (38 portable Skill files total), cut `SKILL.md` by 53.1%, remove leaked maintainer benchmark language from runtime instructions, align all H2 TOCs/anchors, and upgrade all four Codex roles (`integrations/codex/`) with unconditional eight-common-reference reading and refreshed SHA-256 digests.
- Add exact `docs/evidence/v1.21.0/continuity.json` inverse recovery back to `v1.20.0`, preserve all historical evidence unchanged, and document content-integrity disposition and evidence boundaries in `docs/REVIEW-v1.21.0.md`.

## 1.20.6 — 2026-11-02

- Rewrite the English/Chinese interactive installer for Skill users rather than maintainers: tool and scope choices, existing-installation decisions, meaningful progress, and outcome-specific completion.
- Remove redundant implementation and repository-cloning explanations, duplicate pre-install technical summaries and unnecessary internal Harness/adapter labels.
- Make `--help --lang zh` available and simplify the npm package README and description for installers.
- Keep safety checks, explicit legacy migration/backup, reversible uninstall, real native Codex role registration, headless JSON contracts and the 37-file professional Skill structure. Exercise the actual bilingual terminal wizard and cross-platform installation paths.

## 1.20.5 — 2026-11-02

- Fix the npm automatic publisher preflight that falsely classified an unpublished candidate as a conflicting archive before npm publish ran.
- Require an exact public HTTP 404 to permit a new version; reject conflicting or incomplete registry metadata and fail closed on network errors.
- Prevent setup-node from writing a placeholder npm auth token in the OIDC publication job; preserve GitHub id-token permissions and registry-controlled npm publish.
- Add live read-only candidate registry probing, automated preflight regression tests and a new immutable release for first Trusted Publisher validation.
- Preserve the 37-file Skill and all professional UI methods except the published version scalar; the prior v1.20.4 GitHub Release remains immutable.

## 1.20.4 — 2026-11-02

- Release the previously validated npm post-publication fixes with the canonical npm package, installed Skill metadata, and GitHub release version aligned.
- Preserve the 37-file professional Skill structure and the existing Harness integration behavior; this patch contains no new UI methods or model capability claims.
- Verify the first npm GitHub Actions OIDC trusted-publisher publication through a new immutable version, followed by public SHA-512, latest tag, CLI migration and restoration checks. Treat OIDC acceptance and provenance as unverified until the actual release run succeeds.
- Keep publication idempotent and distinguish accepted npm publishing from eventual registry-readback delays; do not republish an accepted version.

## 1.20.3 — 2026-11-02

- Prepare the official `ui-spec-studio` npm package name, with semantic version resolution and package provenance metadata.
- Add default interactive install, `--version` diagnostics and explicit project/user installation scope selection.
- Provide a validated npm candidate artifact and a manual OIDC trusted-publishing workflow. npm publication still requires the registry account holder's one-time package bootstrap and trust authorization.
- Replace mutable GitHub latest-tarball quick-start with a pinned release fallback until npm publication is actually verified; retain explicit reversible migration of existing unowned Skills.
- Keep the 37-file Skill payload and v1.20.2 professional UI methods unchanged except for distribution metadata.


## 1.20.2 — 2026-11-02

- Add a guided terminal installer based on mature Clack interactions, with real install-stage progress, bilingual labels and stable headless output.
- Recognize previous Skills CLI installations and Windows symlinks/junctions; introduce explicit adoption, reversible backup-and-replace, and no-change choices without silently replacing user files.
- Preserve original copied/linked Skills when uninstalling a migrated installation; retain Codex four-role installation and cross-Harness delivery.
- Keep the lightweight release distribution, historical evidence boundaries, and actual verification claims separate.

## 1.20.1 — 2026-11-02

- Replace the default full-repository Skills CLI clone with a lightweight, deterministic release-hosted installer tarball. The stable latest asset contains only the runtime Skill and supported Harness adapter payload.
- Introduce one explicit install/status/uninstall/upgrade surface with per-Harness skill paths, native Codex role registration, ownership receipts, SHA-256 checks, dry runs and conservative update/rollback behavior.
- Keep the standard portable Skill ZIP and Codex adapter ZIP for compatibility, with release smoke checks that install directly from these assets rather than cloning GitHub source.
- Preserve the v1.20.0 design method, source evidence and scope of native-runtime verification; this patch covers delivery mechanics only.

## 1.20.0 — 2026-11-01

- Add main-agent-led adaptive research, curated evidence and bounded mature-source integration.
- Make all four Codex roles available by default after one explicit installation action; invoke them adaptively, with ownership-aware installation and separate host/model policy.
- Preserve all eight-reference, source-boundary, adaptive-SPEC and neutral-inspector contracts.
- Preserve historical runtime identities through exact inverse recovery.
- Retain sixteen original registered products and two separately retained path-corrected replacements, real independent child work, immutable anonymous reviews and scoped final-runtime acceptance. Preserve original outputs, failed attempts and complete reconstruction.
- Publish under the owner-authorized independent-session acceptance route. Native Cloud/role/model/usage and generalized improvement claims remain unverified.

## 1.19.0 — 2026-10-30

- Establish default-deny original UI construction across all visible design responsibilities, with mature external/project foundations and closed, actually authorized W1–W3 exceptions.
- Preserve ordinary configuration, composition, business integration, system inheritance and focused adaptation; distinguish complete-design translation and provisional technical probes.
- Replace open custom-gap and technique-transfer routes throughout sourcing, workflow, assets, interaction, examples and optional records while retaining their professional knowledge.
- Connect visual provenance, acquisition, adoption and craft retention to the existing SPEC, evidence map, actual-result disclosure and integrated verification; retain negative composition/cost outcomes.
- Keep the portable 37-file inventory, installed helpers and JSON unchanged. Preserve exact prior runtime and historical evidence through reversible continuity.
- Execute three task families in six fresh Agent threads, followed by three anonymized product reviews. Preserve mixed results, source-retention evidence, integration costs and counterexamples separately from mechanical release verification.
- Close two legacy identity-example shortcuts in final review; publish the exact one-file delta from the comparative snapshot and a separate final-runtime execution without rewriting earlier results.

## 1.18.0 — 2026-10-30

- Make consequential design work observable through six selective event kinds inside the existing operations.
- Show first meaningful actual results early enough to guide adaptation and integration; keep reference, demo, trial and integrated-result claims distinct.
- Connect important quality gaps to actual correction and reinspection in the active formal SPEC.
- Keep object-centered conversation output, current design records and product copy appropriate to their own audiences.
- Preserve autonomous work, scoped approval, all 37 runtime files and unchanged neutral helpers/JSON assets.
- Add exact v1.17 source recovery and actual three-condition study evidence with separate observability, behavior and product-quality claims.

## 1.17.0 — 2026-10-29

- Treat a formal UI SPEC as a coherent, quality-assessable increment in the current product, preserving the complete goal across revisable boundaries.
- Integrate minimum sufficient experience closure and evidence-based keep/split/merge/redraw judgment into the existing init and iterate operations.
- Distinguish candidate planning, formal increments and internal research/repair; retain unresolved quality responsibility through scope changes.
- Connect actual resource adoption, visual quality ownership and the separate research, implementation and related-product regression scopes.
- Present important findings and working results in conversation; keep product interfaces focused on their users' tasks.
- Extend optional evidence records with neutral candidate/formal declarations and shared-object links while retaining legacy records and read-only inspector boundaries.
- Preserve exact prior runtime reconstruction and historical evidence; publish the registered three-condition application study and its observed limits separately from release mechanics.

## 1.16.1 — 2026-10-28

- Reconcile concurrent v1.16 work without overwriting its methods, catalog or evidence.
- Add literal role/scope queries over existing descriptive craft profiles, with neutral alphabetic results.
- Retain three current-maintainer source-adoption applications and specific responsive/focus lessons, separately from unexecuted independent comparisons.
- Preserve historical source checks through exact reversible reconstruction and keep all release gates.

## 1.16.0 — 2026-10-28

- Prefer mature visual craft at an appropriate reuse scope, not only functional dependencies; connect actual source use to retained perceptual relationships.
- Add conditional typography, material, composition, assets and input-motion knowledge, informed by attributed Finesse readings without importing fixed style rules or its example corpus.
- Add descriptive role/scope/form profiles to 15 of the existing 37 resource leads; keep alphabetical discovery, original dates and open external exploration.
- Integrate source-first decisions into existing analysis, workflow, map, conditional patterns and verification; preserve all installed helper code and the v1.15 structural boundary.
- Retain exact predecessor reconstruction and historical evidence; report a bounded maintainer card study separately from unexecuted independent behavior/quality comparisons.

## 1.15.0 — 2026-10-27

- Reassign structural observation, professional judgment and independent verification to their appropriate owners; keep evidence-driven Agent methods intact.
- Remove inspector candidate-count, evidence-domain/revision and action/gap adjudication. Separate readable records, structural findings, declared checks, exceptions and theoretical category hints.
- Make Manifest views queries rather than stage gates, with legacy aliases and explicit output migration. Record historical results without global invalidation.
- Maintain current understanding, meaningful revisions and raw archives; preserve scope and both revisable design work lines.
- Add independent file-digest verification, neutral resource lookup and unconfirmed initialization without inferred environment defaults.
- Preserve earlier professional knowledge with a per-file continuity audit, old release evidence and expanded boundary regressions; do not claim independent Agent or UI-quality improvement from mechanical tests.

## 1.14.0 — 2026-10-27

- Add the multiscale design evidence map, six scales, transverse relations and two-way coverage challenge.
- Connect consequential decisions to actual evidence, resource adoption, scoped verification and gap-driven next actions within the existing workflow.
- Preserve separate research, implementation, check and owner-approval facts; use three views of one record with optional serialization.
- Add a portable read-only declaration checker and matched experiment preparation, keeping real Agent comparisons explicitly unexecuted.
- Preserve every prior runtime file's substantive bytes, all historical evidence and the no-content-cap policy; extend bilingual guidance and inspect the README change.
- **2026-10-28 post-release evidence:** 18 real Agent executions and 12 locked blind Agent judgments completed. Anonymous results remain mixed; the product owner separately confirms a consistent personal visual preference for the structure + action design direction. The integrated production v1.14.0 Skill includes both map and action methods; the original tag/assets remain immutable. See [post-release experiment findings](docs/experiments/design-evidence/RESULTS-v1.14.0.md).

## 1.13.0 — 2026-10-27

- Audit v1.1.0–v1.12.1 history for compression pressure and weakened executable design guidance.
- Remove the historical 128/144 KiB common-reference gate and rigid entry-line condition; prioritize knowledge fidelity.
- Restore brief handling, positive craft targets, resource composition and acquisition, five reuse operations, complete iteration conditions, concurrent motion and three-scope verification.
- Add permanent continuity guidance, a source-tagged ability lineage and detailed structural regression guards.
- Preserve eight common references, existing workflow, bilingual publication, installation, and all CI/release gates.

## 1.12.1 — 2026-10-26

- Include the observed `/etc/apt/apt-mirrors.txt` in Ubuntu mirror selection for both browser jobs, alongside direct APT source files.
- Preserve package verification, workflow permissions, timeouts, action pins, scenario assertions and release dependencies.
- Keep the design method and runtime references unchanged; advance release metadata and current installation pins to 1.12.1.
- Record the distinction between successful v1.12.0 gates and actual APT mirror selection; the patch review tracks the new run's observed request host and publication result.

## 1.12.0 — 2026-10-26

- Ground design research in a revisable understanding of intended experience, separating current-user intent, target-user experience and reference-product evidence.
- Plan text, visual and behavioral evidence around tasks, pages, states and their relationships, with relevant historical version, platform and observation conditions.
- Scale exploration by design impact, uncertainty and potential improvement; support sustained research across independent sources and meaningful design directions.
- Turn each useful discovery into the next research action and challenge early preferences through materially different candidates under comparable conditions.
- Judge evidence through breadth, depth, temporal coverage, relevance and reliability; distinguish continued research, local trials and broader implementation by decision maturity.
- Carry research into actual mature-resource adoption, focused adaptation and real-use verification; maintain authorized alternative access and specific user-assisted acquisition.
- Update bilingual product guidance and add a complete experience-research guide while retaining artistic goals, general screen-based media, eight common references and the existing workflow and release gates.
- Route browser-job system dependencies through the official Ubuntu archive after repeated runner-specific mirror delays; preserve package verification and all release gates.

## 1.11.0 — 2026-10-26

- Connect art direction, role-based visual systems, asset engineering and semantic motion storytelling to mature-resource adoption and actual product use.
- Preserve explicit aesthetic requirements alongside task reliability; professional software can carry strong artistic expression.
- Research functional experience, cross-domain expression and implementation sources together; compare materially distinct directions at comparable completion.
- Carry expressive contrast into populated navigation, inputs, results and repeated work, including reduced-motion treatments.
- Assess experience validity and expressive completion independently; distinguish source fidelity to selected/approved work from actual perceptual quality.
- Separate working products, representative demonstrations and authored visual output, with scoped deterministic capture and natural-time verification.
- Repair concrete content, composition, control or runtime failures while preserving accepted direction; retain the eight-reference budget and existing workflow/release gates.

## 1.10.0 — 2026-10-26

- Make human-centered perceptual analysis a practical whole → composition → region → detail → whole observation method.
- Combine nine perceptual lenses according to the object and decision; connect visible facts, effects, explanatory hypotheses and current-product fit.
- Explain craft through intention, optical precision, coherent language, appropriate expression and stability in actual use.
- Carry perceptual findings into mature-resource comparison, consequential local trials, controlled adaptation and contextual reinspection.
- Preserve normal-scale, crop, enlargement, overview and temporal evidence boundaries, alongside separate engineering and real-user evidence.
- Keep the eight common references, current workflow, optional records, mature-implementation default and existing release gates.

## 1.9.0 — 2026-10-26

- Carry product visual and interaction quality into actual mature implementations as the default source for common UI, from complete structures to components, assets and motion.
- Pair reference-quality research with resource discovery while design choices remain open; judge product-appropriate maturity through meaningful relationships and observed states.
- Distinguish the design reference, original candidate demo, current-project local trial and integrated journey; trial consequential parts before wider integration.
- Preserve valuable layout, visual, state and motion mechanisms through focused configuration, composition and adaptation; bound custom work to evidenced gaps.
- Trace actual adoption in code/assets and inspected results, separating design inheritance, behavioral primitives, local trials and retained implementation responsibilities.
- Diagnose quality gaps at the resource, adaptation, content, combination or target, with explicit decisions when scope or quality expectations must change.
- Request focused authorized user assistance for consequential access or material gaps, then continue professional analysis and verification.
- Preserve the eight common references, established workflow, host authority, optional records and evidence boundaries.

## 1.8.0 — 2026-10-26

- Make Product UI Experience Alignment the default design objective for named references, open briefs, existing products and novel combinations.
- Turn product analogies into concrete experience questions and investigate components, states and their spatial, temporal and task relationships.
- Use Active Visual Exploration & Design Reconnaissance to follow relevant browsing, scrolling, playback and interaction cues until consequential decisions have sufficient evidence.
- Attribute observations to the hosting page, media player, demonstrated application or authored content, with explicit conditions for edited demonstrations and actual operation.
- Connect inherited design decisions to suitable implementation resources, proportionate custom work and early runnable slices; revisit the original research questions in the delivered product.
- Extend temporal observation and tool selection with evidence-driven sampling, normal-speed and detailed review, scroll context and capability-specific engineering checks.
- Preserve the eight common references, existing operations, host authority and lightweight decision records.

## 1.7.0 — 2026-10-26

- Make Visual Reasoning & Visual Inspection a continuous method across resource discovery, selection, composition, asset production, implementation and acceptance.
- Ground optical balance, typography, material, focus and design-language judgments in actual rendered evidence and product context.
- Extend observation from frames to meaningful temporal episodes and connected journeys, with behavior-specific windows and seven motion/continuity qualities.
- Link consequential choices and repairs to viewed evidence, perceptual interpretation, implementation causes and inspected results.
- Distinguish captured media, actual visual inspection, interaction checks, runtime measurements and owner approval; retain the limits of sparse and controlled-time evidence.
- Add a runnable temporal review fixture and chronological capture workflow alongside the existing publication and browser checks.
- Preserve the eight common references, established operations and proportionate use of optional records.

## 1.6.0 — 2026-10-25

- Integrate Content Design, UX Writing and Typography as the eighth common professional reference.
- Establish content roles, placement, source authority, product Voice/Tone, natural writing and localized visual composition.
- Carry action, validation, pending, success and failure wording across real user journeys and integration.
- Add primary writing references, an optional decision record, and a runnable bilingual content-state fixture.
- Extend regression and publication checks to verify content behavior and rendered language variants.
- Unify nine experience dimensions across the existing eight common references, including actual choice space, motion/scroll continuity, performance and sustainable operations.
- Connect early preparation, bounded concurrency, freshness and commitment boundaries to task-specific measurements; cover content inheritance, role-specific facts and partial batch recovery.
- Correct browser-local read/reset failure feedback, draft and locale continuity, repeated saving and retry focus in the content fixture.

## 1.5.0 — 2026-10-25

- Add Visual Assets & Asset Engineering as the seventh common professional reference.
- Couple asset direction, production and delivery to page structure and interaction.
- Cover brand/interface icons, type/glyphs, 2D, spatial and dynamic asset methods.
- Add a focused primary-source map, master-to-placement record and asset review guide.
- Validate actual-size icons, responsive/theme artwork, content, failure and motion states in a browser fixture.
- Preserve the approved README reading design and existing skill lifecycle.

## 1.4.0 — 2026-10-25

- Use mature page/system/block foundations at the highest appropriate reuse level.
- Connect design theory and resource knowledge through actual discovery, comparison, adaptation and verification.
- Recognize user-level interaction models before settling page structures.
- Connect mature product references and concrete resource research to visible decisions.
- Distinguish functional inheritance from target-based visual reuse.
- Clarify high-impact user choices, delegation and one-shot provisional outcomes.
- Add a surface/resource decision template and runnable two-model research scenario.
- Gate publication on scoped browser interaction checks alongside existing release assurance.

## 1.3.0 — 2026-10-25

- Integrate proactive ecosystem discovery, professional assessment and reuse across design and real connection work.
- Add 37 dated resource leads and seven access mechanisms, with a generated map and optional offline lookup.
- Define reuse depth, representative integration, composition quality and lightweight adoption records.
- Extend bilingual guidance, scenario review, installed-tool checks and deterministic regression.

## 1.2.0 — 2026-10-24

- Connect user understanding, expression concepts, representation, visual grammar and implementation.
- Expand typography, color, composition, materials, media selection and timed attention methods.
- Add six conditional technique patterns and whole/relationship/detail diagnosis.
- Preserve meaning, structure, visual language and behavior/timing during real integration.
- Apply the practice to screen-based documents, READMEs and explanatory artifacts.
- Design bilingual READMEs with editable, theme-aware and narrow-screen artwork.
- Validate publication assets, local references, reproducible bundles and browser render checks.

## 1.1.0 — 2026-10-24

- Establish six common required references with specialized integration guidance.
- Add optional shape and agent-led direction setting for users with varied design input.
- Define complete small-increment iteration, feedback diagnosis and continuation.
- Expand finish into reconciliation, contracts, sequencing, connection, dual-track verification and delivery.
- Clarify invariants, principles, defaults and examples; preserve host responsibility for runtime context.
- Publish the integrated design model, writing standard and full source review.
- Harden package validation, safe preparation and reproducible source/skill archives.
- Add cross-platform CI, standard installer smoke checks and verified release assets.

## 1.0.0 — 2026-10-23

Initial locally delivered source bundle: init/iterate/audit/finish, product analysis,
visual principles, component research, interaction/verification/integration guides,
optional records, helpers and 47 deterministic tests.
