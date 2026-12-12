# UI Spec Studio

**Build on what works. Design what makes it yours.**

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/studio-compact-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/studio-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/studio-dark.svg">
  <img src="docs/assets/studio-light.svg" alt="Three connected decisions: study mature design sources, select a fitting foundation, and realize an editable result." width="1100">
</picture>

[简体中文](README.zh-CN.md) · [Guide](docs/GUIDE.md) · [Skill source](skills/ui-spec/SKILL.md) · [Releases](https://github.com/D1ChangGeng/UI-Spec-Studio/releases)

A portable [Agent Skill](https://agentskills.io/specification) for **product interfaces, READMEs, documentation, diagrams and other screen-based work**. Understand the intended experience, investigate real evidence, compare mature work and carry its quality into a verified result.

## Start in your project

```bash
npx --yes ui-spec-studio@latest
```

The official `ui-spec-studio` npm package has been published and independently verified against the exact GitHub Release archive. The guided installer supports **Codex, Claude Code, Cursor, OpenCode and Antigravity**; the default installation scope is the current project. It downloads **only the compact installer and Skill files**, never the multi-GB source repository.

For Codex installation in your user scope, or for a safe migration from the old Skills CLI:

```bash
npx --yes ui-spec-studio@latest install --agent codex --global --migrate
```

Use `--migrate` for an unmanaged installation. The installer backs up the old directory and restores it on uninstall. You can also choose migration in the guided installer.

To upgrade a managed Codex installation, run this command in the project. Add `--global` for a user-wide installation.

```bash
npx --yes ui-spec-studio@latest install --agent codex --upgrade
```

For a fixed download without npm registry resolution, use the [v1.24.0 GitHub Release](https://github.com/D1ChangGeng/UI-Spec-Studio/releases/tag/v1.24.0). Avoid the mutable GitHub `releases/latest/download/*.tgz` address in `npx` commands because it can select a stale cache entry.

The installer uses a guided terminal flow with live SHA-256 verification and reversible migration of older Skills CLI installations (**Node.js 20+ only**, no Python runtime or custom-agent adapter required). Both Antigravity and Codex install to `.agents/skills/ui-spec` (project) and `~/.agents/skills/ui-spec` (`--global`), automatically cleaning up higher-precedence legacy `~/.gemini/config/skills/ui-spec` shadow copies on Antigravity global installs and safely removing unmodified legacy managed Codex custom roles while preserving user edits. A pre-existing unowned Skill is **not** silently replaced: interactive users can select a backed-up migration; headless users may explicitly pass `--migrate`. The original installation is restored on uninstall. For Chinese prompts, append `--lang zh`.

Then give your coding agent a goal; a finished design brief is optional:

```text
Use ui-spec. Understand this project, its audience and the experience they expect.
Research the important questions, compare mature references and implementations,
and build the first reviewable SPEC. Show the result and the evidence behind it.
```

After reviewing, **“Approved, continue”** carries the accepted direction into the next useful work. **“Use ui-spec: finish”** connects an accepted design to its actual content, behavior and delivery boundary. [Installation and agent options](docs/INSTALL.md) · [Multi-round guide](docs/GUIDE.md)

## When to reject a design

The [design constitution](skills/ui-spec/CONSTITUTION.md) applies at selection, implementation and review. A card that obscures a comparison needs repair. A card that keeps a caption with its image may be exactly right. Preserve what works, reject the specific failure and check what gives the result its character. The Chinese [casebook](docs/constitution/CASES.md), [18 product studies](docs/constitution/PRODUCTS.md) and [12 critiques of archived examples](docs/constitution/COUNTEREXAMPLES.md) show how these decisions work. The [cross-product analysis](docs/constitution/SOFTWARE.md) follows what should stay recognizable and what must change as people switch objects, views and roles.

## How the task changes the interface

A customer checking a late shipment needs a delivery estimate, a package-level exception and a way to get help. A dispatcher working with the same shipments needs aligned deadlines, a persistent selection and a way to retry only the orders that failed. [Follow both paths](skills/ui-spec/references/scenario-routing.md#follow-one-choice-into-code-and-back) from the first decision through a failed update.

Version **1.24** connects [application patterns](skills/ui-spec/references/application-patterns.md) with [domain conventions](skills/ui-spec/references/domain-conventions.md), [adaptive design](skills/ui-spec/references/adaptive-design.md) and [feedback](skills/ui-spec/references/interaction-contracts.md). The [engineering guide](skills/ui-spec/references/frontend-engineering.md) gives state and effects clear owners. [Failure probes](skills/ui-spec/references/quality-recovery.md) help reproduce the wrong outcome, repair the cause and repeat the task.

Try asking the agent to improve a specific path, such as “Keep the latest draft editable during save. Test a slow write, a failed retry and switching languages with the keyboard.”

[1.24.0 review and evidence](docs/REVIEW-v1.24.0.md) · [Release notes](docs/releases/v1.24.0.md) · [Build from source](docs/INSTALL.md#test-a-local-candidate)

## Unified built-in subagent delegation and zero-adapter installation

Version **1.23** eliminates host-specific custom subagent adapters across every supported tool while aligning Antigravity with `.agents/skills`:

- **Built-in subagents reading Skill references directly (42 portable files):** `references/delegation.md` focuses cleanly on main-agent orchestration through the **host's existing built-in subagents**, paired with four focused second-person worker playbooks under `skills/ui-spec/references/roles/` (`researcher.md`, `integrator.md`, `challenger.md`, `experience-observer.md`). Both the main agent and delegated workers keep unconditional full reading of all eight common references while avoiding custom-agent quota multipliers and multi-adapter drift.
- **Antigravity `.agents/skills` alignment & shadow cleanup:** Installs Antigravity into `.agents/skills/ui-spec` (project) and `~/.agents/skills/ui-spec` (`--global`), detecting and cleaning up older `~/.gemini/config/skills/ui-spec` copies so they cannot shadow the updated Skill.
- **Zero-Python installer & legacy Codex cleanup:** Retires `integrations/codex/` and `ui-spec-codex-*.zip`; upgrades and uninstalls safely clean unmodified legacy managed Codex roles in pure Node.js while preserving personal settings byte-for-byte.

[v1.23 review & content-integrity disposition](docs/REVIEW-v1.23.0.md) · [v1.23.0 release notes](docs/releases/v1.23.0.md)

## Sustain multi-session and brownfield development

Version **1.22** builds directly on `v1.21`'s wide discovery, deep reuse and taste calibrations so long-lived products remain manageable across fresh host sessions, concurrent engineering commits and multi-round migrations—without adding ticket state machines, quotas or routine approval gates:

- **Cross-session resumption & anti-relitigation:** reconcile the `Overall Product Goal`, `Current Design Model` and live `Current Product UI` on re-entry; inherit settled foundations without repeating broad discovery and leave resumption-ready handovers at both completed increments and mid-SPEC pauses.
- **Living multi-SPEC horizon & safe retirement:** sequence increments across dependencies, anchor-slice leverage and parallel worktrees (`candidate`, `active`, `completed`, `superseded`, `consolidated`, `retired`) while transferring valid user tasks and open obligations before removing obsolete surfaces.
- **Brownfield drift & staged shared-system migrations:** reconcile external commits, backend contract updates and ad-hoc UI hotfixes without discarding valid functional/accessibility fixes; upgrade shared tokens and mature component families in waves via scoped W1–W3 coexistence bridges and dependency-scoped proportional regression (primary slice, seams, extremum consumers).
- **Bounded `O(active product)` compaction & Debt Anti-Evaporation:** compact closed history into causal `Meaningful Revisions` and cold `Evidence Archive` pointers while keeping **Visual & Craft**, **Provisional Probe & Migration Bridge**, **Integration & Contract** and **Verification Scope** obligations visible until verified closed or explicitly retired.

[v1.22 review & content-integrity disposition](docs/REVIEW-v1.22.0.md) · [v1.22.0 release notes](docs/releases/v1.22.0.md)

## Discover high-craft foundations, deepen reuse, sharpen taste

Version **1.21** upgrades the skill across wide discovery, deep reuse and operational design taste while consolidating its runtime spine:

- **Wide high-craft discovery (80 live-verified leads):** a 4-tier discovery ladder and Generic-Default Rejection Floor paired with an expanded [80-entry resource catalog](skills/ui-spec/references/resource-catalog.md) (100% neutral `craft_profile` coverage) and an upgraded stack-aware, word-boundary `find_resources.py` helper.
- **Deep reuse & craft-elevating improvement:** five explicitly permitted operations—de-templating, canonical token-plane & cascade harmonization, rendering-fidelity & ergonomic repair, inspected-source architectural porting (license-checked), and state/accessibility completion—cleanly bounded against default-deny `W1`–`W3` original construction.
- **Operational UI design taste:** diagnostic AI-slop failure signatures (without dogmatic bans), six operational craft calibrations, dedicated optical dark/light re-authoring, tactile motion personality, a Taste-Critique -> Upgrade -> Re-Inspect loop, and Target-Demo vs. Integrated-App visual delta verification.
- **Lean runtime & consolidated delegation:** `SKILL.md` trimmed by 53% with multi-agent delegation centralized into conditional [delegation guidance](skills/ui-spec/references/delegation.md).

[v1.21 review & content-integrity disposition](docs/REVIEW-v1.21.0.md) · [v1.21.0 release notes](docs/releases/v1.21.0.md)

## Deepen research while keeping design ownership clear

The main agent owns the complete product goal, formal UI SPEC, source selection and final visual review. Independent specialists can explore consequential questions, inspect actual examples and return the candidates, evidence and unresolved differences that matter for the next decision. Clearly bounded integration can be delegated once its source and design are settled.

The standalone release installer ships one portable Skill without cloning GitHub or installing custom agent adapters. When delegation helps, the main agent invokes the host's existing built-in subagents pointing directly to the four Skill role references ([researcher](skills/ui-spec/references/roles/researcher.md), [integrator](skills/ui-spec/references/roles/integrator.md), [challenger](skills/ui-spec/references/roles/challenger.md), [observer](skills/ui-spec/references/roles/experience-observer.md)) alongside all eight common references; the portable Skill also supports direct single-agent execution. Workers inherit the host's available models, tools, baseline billing rate and permissions.

[Installation options](docs/INSTALL.md) · [Delegation reference](skills/ui-spec/references/delegation.md) · [v1.23 review](docs/REVIEW-v1.23.0.md) · [v1.20 evidence and limits](docs/REVIEW-v1.20.0.md)

## Mature foundations, bounded originality

**Original UI construction is prohibited by default.** The agent discovers mature external work, compares applicable project resources and carries their design relationships into the result. New business wiring, configuration and necessary adaptation remain normal engineering. A coherent block or validated token system can cover many visible elements without repeated searches.

Original work is limited to explicitly authorized **unique identity/art (W1)**, **demonstrably unmet product-specific expression (W2)** or **necessary narrow extensions to mature work (W3)**. A screenshot, failed search, simple element or familiar technique does not grant that authority. Existing scoped permission is used directly. Unresolved visual responsibility remains visible while independent work continues.

Judge acquisition, actual adoption and retained craft separately. The original demo, project trial and integrated UI show whether source quality survived and whether the whole product works together.

[Construction boundaries and examples](docs/ORIGINAL-CONSTRUCTION.md) · [v1.19 review](docs/REVIEW-v1.19.0.md) · [Comparative study](docs/experiments/default-deny/RESULTS.md)

## Give each increment enough room for quality

A **formal UI SPEC** is a coherent design increment in the evolving product, with a clear experience goal and an actual result to review. Keep the complete product goal, then choose the scope that allows its important qualities to receive sufficient research, implementation and verification.

- A conventional settings page can fit one SPEC when a mature system already supports its relationships.
- Composer growth, streamed answers and reading-position control can belong together when their continuous coordination is the goal.
- A shared typography change can be one SPEC spanning several pages, with their wrapping and hierarchy checked together.

The agent explains a revisable candidate plan at `init`, then keeps, splits, merges or redraws boundaries as evidence develops. Each increment builds on the current product. Research, candidate replacement and repairs serving its existing goal remain within that SPEC; unresolved quality stays visible when scope changes.

You receive the working result, important design choices, actual adopted resources and observed gaps. The first increment should establish a representative experience worth inheriting; later work can add, replace, simplify or reconsider it.

[Multi-round use](docs/GUIDE.md) · [v1.17 review](docs/REVIEW-v1.17.0.md) · [Experiment record](docs/experiments/adaptive-granularity/RESULTS.md)

## See the design take shape

Important design events become visible as the work develops: a consequential finding or resource choice, the first meaningful local result, a material mismatch and the delivered increment. The agent shows the actual object and its evidence, explains the decision and continues authorized work.

A source demo, project trial and integrated interface keep their own identities. Early previews expose what the current product already carries and what still needs correction. The same current design record supports the conversation and later work; routine searches and edits remain autonomous.

[Observable design execution](docs/OBSERVABLE-EXECUTION.md) · [v1.18 review](docs/REVIEW-v1.18.0.md)

## Understand the experience before choosing the design

“Like this product” can describe a familiar way of working, information structure, visual character or interaction detail. The agent develops a revisable interpretation, using your stated intent, relevant user experience and the reference product's actual behavior as distinct evidence.

Research follows the **task, pages, states and their relationships**. Product documentation and user material explain meaning; rendered interfaces reveal visual craft; actual operation and continuous media reveal behavior over time. The useful version, platform and conditions follow the intended experience. Findings can change the product model, search direction or chosen resource.

[Experience research and evidence planning](docs/EXPERIENCE-RESEARCH.md) · [Product alignment](docs/PRODUCT-ALIGNMENT.md)

## Visual material is part of the design

Identity, icons, type, illustration, imagery, spatial graphics and dynamic assets
work with layout and interaction. Research suitable material, choose a production
route, keep editable masters and delivery variants connected, then inspect the
actual placement, loading and quiet states. A strong asset can reshape the whole
composition. [Asset practice](docs/VISUAL-ASSETS.md) · [Browser review fixture](examples/asset-review/README.md)

## Carry reference quality into the implementation

**Target quality → mature implementation → local trial → focused adaptation → verified product experience.**

**Product UI Experience Alignment** gives the work its goal: design maturity suited to the current users, tasks, content and operating conditions. A named reference supplies an entry point; an open brief prompts the agent to find one. Research identifies useful relationships in composition, type, component detail, state feedback and continuous interaction, while the current product develops its own expression.

**Mature implementations provide the normal foundation for visible UI.** Pair reference research with resource selection at the appropriate scope: page, design system, layout, block, component, asset or motion. Inspect consequential candidates in their original demos, then trial them with the project's content, fonts, theme and states before broad integration. Configure, compose, connect and adapt the selected work while preserving the relationships that earned adoption. Original construction requires a qualifying, narrowly scoped and actually authorized exception.

Review the assembled interface and continuous task again. The adoption record shows which implementation actually carries the intended quality, what changed and what was verified; studying a source and using it are recorded separately. [Product alignment and exploration](docs/PRODUCT-ALIGNMENT.md) · [Resource reuse guide](docs/RESOURCE-REUSE.md)

[80 dated resource leads](skills/ui-spec/references/resource-catalog.md) · [Design decision record](docs/DESIGN-DECISIONS.md)

## Reuse visual craft, not only functionality

A functional component library can supply reliable controls without resolving the page's typography, material or motion. Study mature pages, blocks, visual components and assets at the scope the task needs. Judge their **observed visual completeness** separately from how much functionality they cover.

Use craft knowledge to find and compare better sources, then retain their useful relationships through configuration, composition and focused adaptation. External demos provide the main positive examples; named libraries are starting points, not a closed list or quality guarantee. Professional software can keep a distinctive artistic identity throughout real work.

[Role/scope lookup and three scoped applications](docs/REVIEW-v1.16.1.md)

[Visual-craft reuse](docs/VISUAL-CRAFT-REUSE.md) · [Finesse research and boundaries](docs/FINESSE-ADAPTATION.md) · [Scoped application evidence](docs/REVIEW-v1.16.0.md)

## Give familiar work an independent visual language

**Art Direction** coordinates subject, type, composition, material and motion around the product's intended character. Professional tools can carry strong artistic expression. Explicit aesthetic goals remain delivery requirements alongside clear tasks, accurate states and reliable use.

For **Expressive Contrast**, study functional experience, cross-domain expression and actual implementation resources together. Compare meaningful directions through equally resolved previews, then translate the choice into a role-based visual system. Mature resources and focused asset production carry that language into populated inputs, navigation, results and repeated work.

Review **experience validity** and **expressive completion** independently. Source fidelity protects selected or approved design details; perceptual inspection judges the rendered result. Authored timelines can support repeatable frame comparisons, while working products need actual interaction and runtime evidence. [Art direction and expressive design](docs/ART-DIRECTION.md)

## Connect design decisions across scales

A **multiscale design evidence map** links product goals, journeys, pages,
functional regions, perceptual details and actual implementation. Challenge
initial coverage against user tasks and real references; keep evidence,
adoption, verification conditions and owner approval distinct.

The Agent uses important gaps and actual evidence to choose research, comparison
or local trials, and scopes implementation commitments accordingly. Use the same
records for **Overview · Design Detail · Execution & Assurance**. Existing
Markdown records work.

The structural inspector describes what is represented; the Agent
judges applicability and next steps, and actual use verifies the result. Declared
results, exceptions and absent records remain separate. Current choices link to
meaningful revisions and original evidence without turning history into a second
current model.

[Structural boundaries and migration](docs/STRUCTURAL-INSPECTION.md) ·
[Method and examples](docs/DESIGN-EVIDENCE.md) ·
[Comparative experiment protocol](docs/experiments/design-evidence/PROTOCOL.md)

## Explore until the important choices have evidence

**Evidence-driven exploration** connects a question to search, actual observation, comparison and the next useful question. Research effort follows design impact, uncertainty and potential improvement. A defining font, background or interaction can warrant sustained work across many independent sources; an established component can proceed with focused validation.

Inspect materially different candidates and seek alternatives that could change the initial choice. Follow useful clues through playback, scrolling, state changes, source research and local trials. When access is incomplete, pursue legitimate alternative evidence and request focused user assistance where needed. Keep observed facts, source descriptions, professional judgments and remaining gaps identifiable.

**Human-centered Visual Inspection & Perceptual Design Analysis** turns real viewing into design judgment. Start at normal scale with the whole impression and attention hierarchy; examine composition, functional regions and consequential component or asset details; then return to the whole. Choose relevant dimensions such as type, optical balance, color, material and motion to explain how the relationships create quality and which mature implementation can carry it.

Review spans **the frame, the changing interaction and the connected journey**. Temporal Visual Inspection follows the trigger, first feedback, transition and settled outcome. Normal-speed observation establishes the overall experience; useful detail views and replay explain it before another contextual review. The behavior and decision determine depth.

Judge evidence through coverage, detail, time, relevance and reliability. Continue where a gap or a better candidate could change the choice; trial a supported direction; expand after consequential fit is demonstrated. Search counts and elapsed time describe effort, while the decision rests on what the evidence establishes.

[Research method](docs/EXPERIENCE-RESEARCH.md) · [Visual observation](docs/VISUAL-INSPECTION.md) · [Temporal example](examples/temporal-review/README.md)

## Words are part of the interface

The agent designs **what people need to understand, where the message belongs, how it sounds and how it reads on screen**. Content design and UX writing connect accurate product facts, user vocabulary, action labels, dynamic feedback, localization and typography with the existing page and visual system. A line of copy can change layout or a task path; the rendered result can improve the wording.

[Content design guide](docs/CONTENT-DESIGN.md) · [Working bilingual example](examples/content-review/README.md)

## Design for actual use and continued operation

Connect the product model, visual material, content, layout, component states and motion with **responsive tasks and maintainable content**. Trace repeated actions from input to usable result and confirmed completion; choose preparation, concurrency and caching by their actual benefit and validity. Keep object and scroll continuity through change. Design shared content, individual overrides and batch recovery around the work the product really supports.

[Complete experience model](docs/EXPERIENCE-QUALITY.md) · [Runtime and operational integration](skills/ui-spec/references/integration.md) · [Verification methods](skills/ui-spec/references/verification.md)

## One method, different surfaces

The principles transfer; the **medium determines the realization and verification**.

| Surface | The user's primary experience | What a finished SPEC must establish |
|---|---|---|
| **Product UI** | Start, complete and resume a task | Usable states, stable layout, meaningful actions and real outcomes |
| **READMEs & docs** | Understand a tool, copy a command, find the next answer | Reading order, native text and links, host rendering, image/theme and narrow-width behavior |
| **Diagrams & data views** | Trace relationships, interpret values or compare alternatives | Correct semantics and encoding, readable labels, source mapping and accessible equivalents |
| **Slides & visual media** | Follow an explanation through space and time | Clear attention sequence, editable assets and verified output at its intended size or playback conditions |

The [professional model](docs/PROFESSIONAL-MODEL.md) and [conditional techniques](skills/ui-spec/references/patterns.md) connect these decisions to typography, composition, color, imagery, interaction and timing.

## This README evolves through UI SPECs

This repository's own front page is a **reading and publishing surface**, rather than an application screen. Its first task is helping a new reader judge fit and try the skill. Its visual treatment carries that purpose without replacing native Markdown content.

The design borrows **relationships and publishing techniques**, with the full adoption record in the [README design specification](docs/design/README-SPEC.md):

- **[Vercel Skills CLI](https://github.com/vercel-labs/skills/blob/main/README.md) — start with an action.** Its quick install and deeper reference path inform the placement of our first command and Agent instruction.
- **[Typst](https://github.com/typst/typst/blob/main/README.md) — show the idea, then explain it.** An editable editorial plate makes the source → decision → result relationship visible; the method remains in readable text.
- **[GitHub's Markdown guidance](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) — use the host's own strengths.** Native headings, links and code blocks are paired with four theme/viewport-aware SVG variants.
- **Existing UI Spec Studio artwork — inherit a coherent identity.** Its restrained palette and editorial typography carry forward into the new resource-led composition.

These are design-reference adaptations. The illustration and Markdown are maintained in this repository; the [design record](docs/design/README-SPEC.md) links candidate sources, implementation, render checks and evidence limits.

A separate [research-product example](examples/product-intent/README.md) shows page-level design transfer in an application context, including the [selected source and retained relationships](examples/product-intent/FOUNDATION.md).

## Continue through to a real result

`init → iterate → finish` is the main path. Optional **shape** resolves a consequential open direction; **audit** examines quality or coverage at any point. These describe work intentions rather than shell commands.

Each formal SPEC gives the agent a coherent experience scope to implement and inspect. Research and repairs can continue inside it across several execution rounds. An accepted design can continue into working product behavior, or into a document's actual publishing boundary. The agent carries forward applicable decisions, evaluates the increment and affected product relationships, and keeps source evidence distinct from owner approval.

Before substantive work, the agent reads **eight common references in full**: [workflow](skills/ui-spec/references/workflow.md), [analysis](skills/ui-spec/references/analysis.md), [visual principles](skills/ui-spec/references/principles.md), [resource discovery](skills/ui-spec/references/component-sourcing.md), [interaction](skills/ui-spec/references/interaction-and-variants.md), [verification](skills/ui-spec/references/verification.md), [visual assets](skills/ui-spec/references/visual-assets.md), and [content & UX writing](skills/ui-spec/references/content-design.md). [Integration](skills/ui-spec/references/integration.md) applies when connecting real behavior. The host remains responsible for tool access, execution and context management.

## Install, inspect, maintain

Use the commands below to pin [v1.24.0](https://github.com/D1ChangGeng/UI-Spec-Studio/releases/tag/v1.24.0). You can also [build from source](docs/INSTALL.md#test-a-local-candidate).

```bash
# Install the portable Skill from the pinned lightweight release package
npx --yes "https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.24.0/ui-spec-installer.tgz" install --agent codex

# Pin this installer to an immutable release version (for any supported host)
npx --yes https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.24.0/ui-spec-installer.tgz install --agent antigravity

# Standard Skills CLI: install the portable Skill ZIP directly
npx skills add https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.24.0/ui-spec-1.24.0.zip --skill ui-spec -a codex
```

The unified installer supports **Codex, Claude Code, Cursor, OpenCode and Antigravity** through `--agent` with **Node.js 20+ only**—one portable Skill everywhere, with no custom subagent adapters or Python install dependency. Core guidance is Markdown; optional local record helpers use Python 3.10+ and the standard library. [Offline installation and updates](docs/INSTALL.md).

Package checks cover references, helpers, installation paths and reproducible archives. The publication checks exercise the bilingual README, its responsive images and rendered layouts. A consuming project's design quality and connected behavior have their own verification evidence. [Assurance scope](docs/EVALUATION.md) · [CI](https://github.com/D1ChangGeng/UI-Spec-Studio/actions/workflows/validate.yml) · [Changelog](CHANGELOG.md)

<details>
<summary><strong>Maintainer references and local checks</strong></summary>

[Content integrity audit](docs/REVIEW-v1.13.0.md) · [Continuity procedure](docs/CONTENT-INTEGRITY.md) · [Understanding model](docs/MODEL.md) · [Writing standard](docs/WRITING.md) · [Research sources](docs/RESEARCH.md) · [README design record](docs/design/README-SPEC.md) · [Publication process](docs/PUBLISHING.md) · [Contribution guide](CONTRIBUTING.md) · [Security](SECURITY.md)

```bash
python tools/validate_package.py
python tools/readme_art.py --check
python tools/catalog_docs.py --check
python -m unittest discover -s tests -v
python tools/package.py
```

</details>

[MIT License](LICENSE) · [Design and research acknowledgments](skills/ui-spec/references/sources.md)
