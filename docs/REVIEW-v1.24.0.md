# v1.24.0 candidate review · Application decisions and recovery

The source baseline is `v1.23.0`, commit `1b06e5ef9e40d20943e28afb96df602c18289bfc`. This review follows [content continuity](CONTENT-INTEGRITY.md). The [inverse ledger](evidence/v1.24.0/continuity.json) compares the installed tree with the tag, including sizes, exact hashes, edit spans and 20 previous evidence digests. It extends the previous ten reverse transitions by one.

## What a consuming agent can now decide

The previous references already required grounded intent, mature components, complete states and inspection. The conversation and bilingual editor examples nevertheless lost keyboard focus during deliberately slow work. Merely adding an example of a spinner would leave the trigger, effect and recovery underspecified.

The [application guide](../skills/ui-spec/references/scenario-routing.md) asks which decision must survive a change in conditions. Its shipment example follows the same late package across customer tracking, dispatcher reassignment and a support handoff. Deadlines can justify a queue even when coordinates are available. A selection that transfers to a different item after a reorder invalidates that choice in practice. The guide traces the remedy through identity, authoritative outcomes and a return path. A focused fix can inherit a previously accepted composition.

The other six installed guides separate [activity](../skills/ui-spec/references/application-patterns.md) from [domain obligations](../skills/ui-spec/references/domain-conventions.md), connect [adaptive design](../skills/ui-spec/references/adaptive-design.md) and [control behavior](../skills/ui-spec/references/interaction-contracts.md) to [state ownership](../skills/ui-spec/references/frontend-engineering.md), then [test and repair](../skills/ui-spec/references/quality-recovery.md) at the responsible layer. The sources are linked near their decisions. Examples include W3C specifications and APG patterns, platform guidance from Apple and Android, GOV.UK and NHS service design, Stripe payment behavior, browser APIs and testing guidance. A convention has to match the actual audience, contract and version. No vendor example establishes a universal legal or domain requirement.

## Review of the installed change

The [design constitution](../skills/ui-spec/CONSTITUTION.md) extends the same unpublished candidate from commit `365cc8912f66cba56309bb165cbfb5dd8fdeac37`. Relative to that candidate it adds one binding document and inserts entry, workflow, principles and verification guidance. All 49 earlier files remain. Forty-five retain their exact bytes and the four edits only insert lines. The required operations now distinguish a false outcome, a failed treatment, a justified difference and an open question. An unrelated defect cannot justify stripping an accepted visual direction. A positive craft comparison remains necessary after resolving an issue. Existing evidence statuses and source constraints are unchanged.

The [casebook](constitution/CASES.md) gives 48 paired analyses and 12 boundary challenges. Its [source inventory](evidence/v1.24.0/constitution-sources.json) records 45 public sources, 120 distinct public figure files and the local evidence. The review used selected historical records and visual inspection of retrieved figures, including reduced-scale comparisons. Only a source reporting behavior or a separate exercised path supports behavioral observations. The [Chinese rationale](constitution/README.md) records conflicting precedents, transfer limits and cases where a judgment remains open. These are reasoned comparisons, without a fresh independent model trial or a measured causal claim.

Of 42 prior files, 32 are byte-identical, nine have additions only and one has a scoped metadata and routing edit. Seven new conditional references and one required constitution bring the total to 50. No professional section, template, example, script, worker role or reading obligation was removed. The 80-entry catalog, authorization boundaries for W1–W3, full common reading, conditional integration and optional shape remain in force.

| Source | Earlier responsibility retained | Added condition, reasoning, decision and action | Failure or variant to check |
|---|---|---|---|
| `SKILL.md` | Scope, reading order and operation selection | Rephrase discovery metadata for application work and add a conditional route. Experience alignment, cross-medium evidence, complete states, staged migrations and goal continuation remain in the body and references. | A narrow fix can inherit prior decisions. An unfamiliar product needs evidence about its work. Discovery quality needs a host trial. |
| `analysis.md` | Establish intent and alternatives | An activity may cross roles. Follow the same object and distinguish an audience habit from a binding business rule. | Change roles and check evidence, authorization and return. |
| `workflow.md` | Scope work and preserve approvals | Probe the assumption most likely to break a thin working path before expanding it. | Inspect stale completions and a return from a failed action. |
| `component-sourcing.md` | Trial a working source and respect construction policy | Under batch use, evaluate sorting and selection at realistic density before choosing the source. | Reject a visually suitable demo if it changes the selected records. |
| `principles.md` | Exercise compositional judgment | Reflow when a task relationship breaks. Keep critical labels and values together. | Inspect zoom, alternate input and an exception state. |
| `visual-assets.md` | Inspect real delivered media | Distinguish editorial crop from required annotation coverage. Reserve intrinsic space. | Check missing glyphs and a denied image on the target. |
| `content-design.md` | Match wording to meaning | Distinguish receipt from approval and keep recovery inside identity and retention rules. | Check wording and what remains exposed after a scope change. |
| `interaction-and-variants.md` | Preserve control, feedback and variant behavior | Use knowledge of shape, scope, duration and outcomes to choose feedback. Guard a focused action through a wait. | Test cancellation, a late response, reduced motion and focus during the wait. |
| `integration.md` | Prove actual outcomes | Assign lifetime and authority. Reconcile an unknown write before inviting a repeat. | Drop the response after acceptance and inspect the resulting record. |
| `verification.md` | Match claims to direct evidence | Reproduce the failure, repair its owner within scope and recheck the original task and affected neighbor. | In review-only work give a discriminating retest. View the changed surface before closing a visual issue. |

The sole replaced guidance text is the entry description. Its role is discovery. The full methods remain installed at their original paths. No specialist reading is moved into a repository-only document. The ledger can recover prior bytes. It cannot establish the quality of an agent's decisions.

## Observed example failures and corrections

A local HTTP server served the original and revised examples in Chromium 154 on Linux. For comparison, use a fresh Chinese-language context, 390 × 844 CSS pixels. Open the fixture options, select the slow response or slow write, close options, enter the indicated text and press Enter on the action. The paired frames sample the wait around 420 ms. The browser checks use controlled conditions to examine behavior separately.

| Episode | Original observation | Revised observation |
|---|---|---|
| [Conversation](../examples/product-intent/), `这个方案在冬季高峰时段表现如何？` | [Before](evidence/v1.24.0/chat-before.png) · Sending and stopping left focus on the document body. The pending message had no progress control. | [After](evidence/v1.24.0/chat-after.png) · The input regains focus when its trigger disappears. The reply has labeled indeterminate progress. Stop retains usable input. |
| [Editor](../examples/content-review/), `冬季供热调度` | [Before](evidence/v1.24.0/save-before.png) · Disabling the focused Save button dropped focus to the body. The slow write used a status sentence alone. | [After](evidence/v1.24.0/save-after.png) · Save stays focusable with duplicate submission guarded. Labeled progress describes a local save. Editing during the wait keeps the newer revision. |

An additional retry probe found a case the different-text check missed. After an error, edit the question away and back to its earlier text, then retry the old turn. Capturing the current revision at retry time cleared this new draft. Carrying the first submitted revision through retries preserves it while an unchanged original still clears on success.

Inspection also exposed a missing arrow glyph and crowded focus treatment on the narrow example. The updated render was checked again. A static frame alone cannot prove focus order, motion or persistence. See the executable checks in [validate_scenario.py](../tools/validate_scenario.py) and [validate_content.py](../tools/validate_content.py) for interruption, retry placement, language changes and focus.

### Cross-view regression

[The temporal fixture](../examples/temporal-review/) independently had the same pending-save defect. In its normal-time narrow dark-theme study, the first two samples after activating Save had no focused control ID. The correction keeps Save focused and rejects another activation. When the person edits, the field keeps focus. Navigating to the saved view exposes the previous persisted version alongside the active write. Focus moves to that view's heading. The submitted snapshot, later draft and persisted result are checked independently. A narrow status originally wrapped with one isolated final character. Balancing the short label kept the two lines readable.

[Earlier frame](evidence/v1.24.0/temporal-before.png) · [Revised frame](evidence/v1.24.0/temporal-after.png) · [While viewing the previous version](evidence/v1.24.0/temporal-collection.png) · [Event and storage samples](evidence/v1.24.0/save-episode.json) · [Run the study](../tools/validate_temporal.py)

## Local evidence and limits

- The Chromium runs covered 19 conversation and workspace checks, 39 editor checks, eight asset views with eight state checks, and 23 temporal episodes. The initial application review recorded 219 frames and two videos. The constitution follow-up repeated the four studies, with 226 temporal frames and two videos. Frame counts can vary with sampling. The exercises used local example data and browser storage. The material inspected visually was a sample of the captures. Neither complete video review nor screen-reader, real-device or production-service acceptance follows from these runs.
- The local README rendering check covered both languages, two themes and three widths. It approximates GitHub rendering. The installer smokes used temporary projects or isolated homes for Codex, Claude Code, Cursor, OpenCode and Antigravity, plus the bilingual terminal flow. These exercise installed files and migration behavior only.
- The [14 paired challenges](APPLICATION-EVALUATION.md) distinguish open versus accepted direction, common versus specialist tasks, and action success versus a resulting state. They are a proposed comparison protocol. No fresh independent agent campaign, public release or live host adoption is claimed.
