# Finish: carry the accepted experience into real behavior

Read this reference for finish and whenever a design depends on actual data, authority, persistence or consequential business rules. Apply the common analysis and visual principles throughout. Real content and asynchronous states continue to be design work.

## Contents

- [1. Reconcile the accepted scope with the actual system](#1-reconcile-the-accepted-scope-with-the-actual-system)
- [2. Establish the behavior contract](#2-establish-the-behavior-contract)
- [3. Sequence complete user outcomes](#3-sequence-complete-user-outcomes)
- [4. Connect in the current implementation](#4-connect-in-the-current-implementation)
- [5. Verify design and behavior together](#5-verify-design-and-behavior-together)
- [6. Deliver the completed scope accurately](#6-deliver-the-completed-scope-accurately)
- [Reconcile ongoing engineering and contract drift between rounds](#reconcile-ongoing-engineering-and-contract-drift-between-rounds)
- [Preserve design intent at four boundaries](#preserve-design-intent-at-four-boundaries)
- [Carry adopted resources through the real boundary](#carry-adopted-resources-through-the-real-boundary)
- [Carry the selected product model and its decision record](#carry-the-selected-product-model-and-its-decision-record)
- [Preserve the foundation through real integration](#preserve-the-foundation-through-real-integration)
- [Carry asset sources and delivery through Finish](#carry-asset-sources-and-delivery-through-finish)
- [Connect content to real product truth](#connect-content-to-real-product-truth)
- [Prepare data with correct authority and lifetime](#prepare-data-with-correct-authority-and-lifetime)
- [Support content maintenance and operational work](#support-content-maintenance-and-operational-work)
- [Carry decision identity through implementation](#carry-decision-identity-through-implementation)
- [Coordinate bounded integration](#coordinate-bounded-integration)

## 1. Reconcile the accepted scope with the actual system

Identify the routes, states, interactions and shared rules the user approved. Use approval already supplied in context and relate it to a reproducible source reference, content and captures. Read current implementation, existing APIs, business rules, tests and runtime configuration.

Classify each required capability as reusable, adaptable, missing or dependent on an external resource. Identify the difference between fixture behavior and real behavior. Keep this mapping proportional to the scope; a brief action-to-owner table is often enough.

Carry the [visual-source obligation](component-sourcing.md#default-deny-original-ui-construction) into this assessment. Missing business wiring can be implemented at its normal owner; missing visual design remains a mature-resource or [authorized allowlist](component-sourcing.md#closed-original-construction-allowlist) question. New adapter, state, focus, responsive or compatibility code is normal integration when it preserves the adopted design responsibility. A provisional technical probe remains distinct from the formal UI.

Determine actual product maturity. In an unreleased build, evolve current code and data models in place, with reproducible initialization and fixtures. In an operating product, derive data, availability and compatibility work from its evidenced obligations. Git provides source history. Operational artifacts serve the system that actually exists.

## 2. Establish the behavior contract

For implementation, use [frontend engineering](frontend-engineering.md) to choose rendering and component boundaries, scope state by lifetime, handle stale reads and uncertain writes, protect data and measure cost. Map the actual authority's outcomes to [distinct user remedies](interaction-contracts.md#distinguish-outcomes-with-different-remedies). Prove the critical contract in a representative path before repeating it across the application.

Trace each meaningful action:

`Visible control → UI intent/state → application action → trusted owner → persisted or computed result → feedback and recovery`

Identify inputs, outputs, identity, permission, validation, error meaning and retained context. Reuse authoritative project contracts and establish missing rules at their actual owner. Resolve consequential business questions from reliable sources or explicit decisions; continue independent work while a material decision is pending.

Presentational components render data and emit intent. Application state/adapters coordinate requests, cancellation, synchronization and user continuity. Trusted services enforce protected decisions such as access, object ownership, financial values, inventory, entitlements and workflow authority. A local/offline product uses the local ownership and persistence its architecture requires.

Different entry paths to one task should resolve to the same business meaning and authoritative state. Reconcile duplicate UI state at the correct boundary. A client-side disabled button is feedback; the authorized owner enforces whether the action can happen.

## 3. Sequence complete user outcomes

Choose vertical slices that reach observable real results. Connect the most valuable path and its required dependencies first; follow with related states and supporting surfaces. Consider which missing contracts could change the accepted experience before connecting many dependent pages.

For each slice, know the accepted UI, existing reusable capability, required change, external dependency and verification target. Prefer the current architecture and smallest coherent extension. A static site may need real content and routing; a server-backed workflow may need API, authority and persistence; choose the actual boundary.

## 4. Connect in the current implementation

Reuse approved components behind fixture and real adapters where practical. Maintain deterministic stories or fixture states for visual regression. Keep preview facilities in the development boundary and real actions in the product boundary.

Complete loading, validation, empty content, denied access, concurrency, pending requests, cancellation, retry, duplicate actions, expiration, refresh and interruption recovery according to task relevance. Match response handling to the latest valid intent. For optimistic interactions, reconcile the result and explain recovery when the authoritative state differs.

For consequential side effects, enforce applicable idempotency and authorization at the trusted owner. Treat credentials, private content, output rendering, logging and caches according to the project's security boundaries. Keep user feedback aligned with actual results.

Use real content lengths and errors to refine layout within the accepted system. A materially changed task, appearance or user commitment returns only the affected scope for review. Maintain stable anchors and meaningful focus/input/selection during data updates.

## 5. Verify design and behavior together

**Design track:** re-answer the research questions in the connected product, including whether the selected art direction survives populated navigation, inputs, results and repeated work. Compare approved and integrated views at corresponding content, scale, fonts, theme and locale. Inspect whole → detail → whole and waiting, arrival, interruption and return. Source-fidelity differences locate departures from approved/adopted work; perceptual review judges the actual expression. Preserve anchors, scrolling and object identity; record intentional differences and real latency.

**Product track:** execute the actual UI path, observe the authority/persistence result, then verify feedback and recovery. Check relevant permissions, failure/retry, repeat actions, refresh and direct entry. Evidence should connect the visible action to the real result.

Keep experience validity and expressive completion separately evidenced; success in one leaves failures in the other open. Repair concrete conflicts while retaining the accepted direction, with any necessary direction change made explicit. A demonstration's staged completion does not replace the product's actual outcome.

Fixture checks establish design behavior. Mocked boundary checks establish the exercised contract. Real integration checks establish the specific environment and actions executed. Record these distinctions alongside pending external validation. Recheck related components when a common cause is repaired.

## 6. Deliver the completed scope accurately

Provide working entry/run instructions, actual configuration boundaries, implemented changes, verification evidence and precise remaining dependencies. Keep design approval, connection, verification and release as separate facts for each scope.

A request to finish authorizes the scoped implementation. Production operations, real payments, publication and third-party account actions use the user's applicable authorization and host controls. Existing authorization can be reused for its stated scope.

General implementation, continuation or finish authority does not expand into original visual construction. Reuse any already explicit original-design authorization for its actual W1–W3 responsibility without asking again. When that authority is absent, resolve the concrete resource gap and original necessity before requesting the scoped decision; continue independent authorized connections.

Complete independent work while credentials or external services are pending. Describe the next required resource and the behavior it will verify. Final handover states what is working and observed, so the next developer can continue directly from the current source and evidence.

## Reconcile ongoing engineering and contract drift between rounds

In long-lived products, backend APIs, domain rules, dependencies and production bug fixes continue evolving between UI rounds. On re-entry—as part of establishing the [Continuation Baseline](workflow.md#establish-the-continuation-baseline-before-changing-work)—run a targeted **tri-way drift reconnaissance** before mutating UI or reusing prior verification claims:

1. **Current Design Model:** accepted commitments, adopted mature sources, verified conditions and open obligations.
2. **Code and Service Contract Reality:** recent Git commits, modified routes or components, API/schema types, permission rules, error contracts and dependency updates.
3. **Rendered Product UI:** what the running interface currently displays and how key states behave under live or fixture data.

Classify each observed divergence by causal layer and apply the matching reconciliation path:

| Drift class | Typical evidence between rounds | Causal reconciliation action |
|---|---|---|
| **Compatible engineering evolution** | Internal refactors, state-management cleanup, performance optimizations, dependency patches or non-breaking backend adjustments that preserve rendered UI, copy, states and timing | Keep existing visual approvals and verified claims intact; update tracked module or file paths in the `Current Design Model` only where recorded, without triggering needless redesign or blanket re-audits. |
| **Authoritative backend, domain, permission or error contract change** | New required inputs, renamed business entities, altered pagination or streaming schemas, tightened role permissions, rate limits or new async error and timeout states | Treat the trusted backend and domain contract as authoritative fact owner. Preserve real backend wiring rather than reverting it or hiding new contract states behind stale fixtures; open or extend a bounded UI adaptation inheriting the established mature visual system and product content voice so loading, denied, partial and recovery states remain truthful. |
| **Ad-hoc UI hotfix or unreviewed surface drift** | Emergency production patches, accessibility fixes, security guards or unstyled developer-scaffolded controls landed outside a formal UI round | Inspect the live rendered UI and Git history before editing. Preserve the functional, accessibility, security or edge-case fix that landed, diagnose whether visual craft, spacing, semantic token roles, layout/scroll ownership or [default-deny visual provenance](component-sourcing.md#default-deny-original-ui-construction) degraded, repair the visual relationship on top of the preserved behavior using the adopted mature component and token system, and re-verify both the repaired craft and the preserved fix. |
| **Product requirement or direction pivot** | Confirmed changes in stakeholder priority, workflow scope, target audience or explicit art direction since prior SPECs | Scope invalidation strictly to affected L0–L5 objects, states and approval scopes while keeping unaffected verified surfaces intact. Record a concise `Meaningful Revision` explaining what changed, why and how open obligations transferred or retired; surface a focused user choice only when binding prior commitments conflict. |

**Co-evolve cleanly during active integration and parallel engineering.** Multi-round brownfield work routinely overlaps with phased backend delivery and concurrent engineering branches:

- **Feature flags, phased rollouts and contract version skew:** design and verify truthful states for both enabled and fallback paths when capabilities roll out gradually. Keep unfinished controls behind explicit capability gates and isolate transient payload versions behind an adapter boundary so visual components remain stable.
- **Deterministic review fixtures alongside evolving live adapters:** update fixture adapters whenever authoritative backend contracts change so visual regression fixtures express current domain truth while keeping fixture checks distinct from live boundary verification.
- **Concurrent branch integration:** when parallel engineering changes touch shared schemas, routes or shells during an active UI increment, reconcile the merged behavior and re-inspect affected seams before delivery rather than overwriting concurrent commits.

## Preserve design intent at four boundaries

| Fidelity | What to preserve in real integration | Example verification |
|---|---|---|
| Meaning | Content roles, terminology, provenance, user commitments and honest state | Real values and errors express the same task meaning as the accepted design |
| Structure | Information grouping, reading order, stable anchors and task-local paths | Variable content and permissions retain coherent relationships |
| Visual | Type roles, proportions, image treatment, hierarchy and supported variants | Equivalent states match intent and real extremes stay readable |
| Behavior and timing | User control, focus/selection, response ownership and attention sequence | Slow, failed, repeated and out-of-order actions preserve correct feedback |

Identify the relationships that carry the concept, then expose them through semantic tokens, content fields, component variants and state/timing logic. Preserve these controls when replacing fixtures. A decorative rebuild is unnecessary when approved components can render the real states.

For a static publication, connect the actual links, install instructions, source assets and publishing path. For a diagram, connect the real data/relationships and reproducible export. For timed media, preserve source timing and inspect encoded output. These are real delivery boundaries even when a backend is not part of the artifact.

A precise handover explains what can be adjusted, where the authoritative content/state lives, which conditions were inspected and what remains external. Keep high-quality source editable so future refinement improves the existing design rather than reconstructing it from pixels.

## Carry adopted resources through the real boundary

Reconcile each consequential adopted item with its exact source, version/variant, local trial, preserved mechanisms, modifications and ownership. Retain proven resources while conditions hold; replace fixture adapters without rebuilding their effective UI or regressing into generic styling fallbacks when live APIs, async states or SSR/hydration arrive.

Preserve four craft-critical layers across live data wiring:
- **Canonical token harmonization:** keep adopted surfaces bound to the project's semantic typography, luminance, hairline and concentric radius tokens across real loading, empty, error and dynamic-content states rather than letting unstyled defaults leak back in.
- **Cascade isolation:** preserve CSS `@layer` boundaries, scoped custom properties and non-clipping wrapper geometry through bundle/SSR builds so shadows, backdrop filters, glows and focus rings remain intact.
- **Rendering-fidelity and ergonomic repairs:** carry forward fixes such as flattened resting 3D transforms (preventing crisp text blur), verified webfont loading, mobile first-screen spacing, keyboard focus return and mid-transition `inert` synchronization.
- **Authorized source-derived ports:** where a verified cross-framework port or complete-design translation was authorized, preserve its exact state, optical and motion mechanics under real latency, hydration and cleanup rather than simplifying it into a bare substitute.

Check actual dependency/CSS impact, SSR or hydration, cleanup, content growth and real data states. Source copies retain local maintenance responsibility; package updates follow their compatibility contracts. Map demo callbacks and sample data to real intent and trusted outcomes—protected prices, permissions, entitlements and workflow decisions remain with their authorities. Recheck affected visual and state relationships under real loading, denial and failure. An adaptation that replaces the source's defining layout, material, state presentation or motion is a new visual responsibility: reconsider the mature source/configuration first and apply the [closed allowlist](component-sourcing.md#closed-original-construction-allowlist) before any original construction. Validate components and the integrated journey separately, diagnosing craft loss at its source rather than silently lowering the target.

Keep license notices, asset permission and reproducible configuration with the resulting source. Capture integration evidence in project records and propose reusable lessons through authorized maintenance. Final connection quality is the actual product's behavior and appearance, supported by its observed conditions.

## Carry the selected product model and its decision record

Read the accepted model, primary action/result loop, retained context and scoped resource map with the approved SPEC. Preserve business contracts inherited from the existing project while connecting the presentation chosen for the new target. Reuse local visual code because its fit is documented or accepted, and preserve unrelated work.

Resolve consequential decisions from the studied relationship through the selected implementation resource and adaptation to the real component/adapter and visible state. Check resumed work, pending results, permissions and durable outcomes against the experience target. When runtime constraints change the model or key interaction, reopen that decision with evidence and the appropriate owner; continue unaffected integration.

Handover includes the current preview, experience questions, design/resource map, actual approval source, connected task outcomes and observed conditions. Preserve why the chosen reference fits this user, task and platform. Runtime findings can reopen experience understanding, resource choice or adaptation at the responsible layer. The next developer can distinguish a studied reference, adopted implementation and accepted product result.

## Preserve the foundation through real integration

Carry the accepted page/block relationships and behavior into the current product rather than rebuilding their surface from memory. Keep source configuration and adaptation controls identifiable. Replace fixture boundaries with the real application's owners, preserving hierarchy, content measure, state continuity and editable design decisions. Reassess only the affected foundation choice when actual constraints materially change its fit.

## Carry asset sources and delivery through Finish

Resolve each significant asset to its authorized master, reproducible export and actual delivery variants. Map theme, crop, density, locale or runtime state to the correct file. Retain source/notice requirements and publish only material permitted for the destination. Keep protected masters within their authorized locations.

Verify actual URLs, MIME, loading/cache behavior, decoding and dependency support in the product host. Recheck real text and state transitions after replacing fixtures; compare the exported spatial/material result in the target runtime. Validate delayed/failed loading, quiet/static alternatives and cumulative rendering cost. Deliver the editable source, transformation settings, usage locations and observed limits appropriate to the scope.

## Connect content to real product truth

Before replacing fixture values, map important strings to their actual source: brand vocabulary, product copy, service responses, localization catalog, business rule, price, eligibility, permission or persisted content. The trusted owner supplies protected facts and action outcomes. The application selects the right text for loading, success, failure, recovery and conditional display; design components render it in the accepted hierarchy.

Carry consistent user-level labels through routes, notifications and documentation. Keep translation keys and dynamic substitutions meaningful, encode values safely, preserve formatting and verify supported locale variants. Test that interface promises match actual results: saved, submitted, paid, published and delivered are distinct states. Material new contractual or product claims receive the appropriate approval. Preserve the reviewed text composition under genuine content lengths, themes and accessibility requirements.

## Prepare data with correct authority and lifetime

Map preparation to the real operation before moving it earlier. Distinguish read-only calculation from creating an offer, consuming a quota, reserving stock or submitting an order. The trusted owner decides protected values and validity. A prepared quote can accelerate display while checkout still follows its validation or reservation contract; client readiness and animation completion do not extend its validity or prove purchase success.

Identify the inputs that make a cached or in-flight result reusable: object and variant, user/permission context, quantity, currency, rule revision and any relevant time window. Invalidate or revalidate when those inputs change, and handle expiration while the page remains open or resumes from the background. Keep personalized results within their authorized scope. Match HTTP caching to the server's freshness and privacy policy; application caches also need their own keys, ownership and lifetime. [HTTP caching guidance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) explains freshness, revalidation and response variation.

Bound concurrency, deduplicate matching work and preserve per-object progress and recovery. Give direct user actions priority over optional preparation. Reconcile out-of-order responses against current intent and the result's validity. Abort supported obsolete reads and release resources, using mechanisms such as [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController); reconcile consequential operations with their trusted owner because a locally aborted wait does not establish server rollback. A lost response can leave an outcome unknown, requiring status recovery before a retry could duplicate it.

Measure the complete task with the actual adapter as well as the reproducible fixture. Verify cold entry, warm reuse, rapid independent actions, expiration, input changes and partial failure at the affected boundary. Preserve correctness and input responsiveness while checking the resource cost of preparation. Record the observed improvement and remaining service dependency.

## Support content maintenance and operational work

Trace maintained content from its editing source through validation, localization, rendering and publication. Establish who can change it, which surfaces consume it and how the current value is determined. Where the product needs templates and individual overrides, define inheritance and reset behavior, distinguish missing values from intentional emptiness, and preview which objects a shared change affects. Use the existing content model when it expresses these responsibilities clearly.

Test replacement images, long names, optional fields, special values, rich text or Markdown, translation changes and new records in the actual components. Render authored content through the project's safe content boundary. Preserve the design's hierarchy as data changes; important business conditions remain visible at their decision points. Keep editable sources, locale versions and asset references maintainable at their actual owner.

Design batch operations from operator frequency, scale and exceptions. Make selection scope explicit across filters and pagination; show what will change and preserve individual control where needed. Enforce permission and validation per affected object. Report completed, failed, skipped, pending or unknown results according to actual outcomes, retain successful work, and offer retry or correction for the appropriate remaining scope. Distinguish a stopped client wait from cancellation of queued or completed work. Use atomic application, partial completion or rollback according to the underlying contract and expose the resulting behavior clearly.

Present the same underlying service state according to each role's task and access. A customer needs the impact on availability, commitment and next action; an operator may need the reason, affected objects and a diagnostic or recovery route. Derive both from the same business truth, retaining authorized detail at the appropriate surface. Verify cross-role consistency, persistent results, override behavior and recovery through actual UI paths. These operational choices apply where the product has maintained content or repeated management work; a static artifact uses its simpler publishing and editing boundary.

## Carry decision identity through implementation

Resolve important decisions in [the evidence map](evidence-map.md) to actual component/asset locations, source versions, configuration, adaptation and integrated checks. Preserve the reference → demo → trial → adoption distinctions while replacing fixtures with real owners. Verify dependent states and conditions when runtime data, authority or timing changes. A completed dependency installation is not a connected user task; a local pass does not approve a whole journey.

For consequential unresolved fit or visual questions, apply [the action rules](evidence-actions.md): advance supported independent connections, use bounded probes where they resolve uncertainty, and keep unsupported dependent commitments provisional. Record actual approval or a scoped exception separately from verified product behavior.

## Coordinate bounded integration

When delegating bounded integration of an already selected mature source to a write-capable built-in subagent, follow [delegation guidance](delegation.md) and the [integrator role reference](roles/integrator.md): lock source/variant, protected craft relationships, allowed modules, shared contracts and non-overlapping checkout boundaries before parallel writes, escalate unresolved visual/source choices back to the main agent instead of improvising CSS, and complete whole-product visual and behavioral verification in the main thread. Verify the actual checkout and recent contract commits before writing; when a scoped integrator encounters unexpected external commits, API or schema drift, or an unstyled functional hotfix inside its assigned scope, preserve the functional fix and report the divergence (what changed and which contract or visual relationship is affected) back to the main agent rather than silently improvising visual UI or overwriting unrelated engineering commits.
