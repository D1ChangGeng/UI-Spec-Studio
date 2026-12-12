# Find and repair failures in actual use

Use within [verification](verification.md) and the existing [workflow](workflow.md). Let the consequence of a wrong result determine depth. Select checks that could change the decision and run what is feasible. Keep representative evidence, the exact unresolved scope and the next corrective action. There is no aggregate quality score.

## Challenge the decision

For each consequential choice, finish the thought “This works for **this person** under **these conditions** because **this relationship** survives. I would change it if **this observation** occurred.” Then try to produce that observation. Inspect actual use before defending the original answer. A familiar pattern in the wrong role or state can still fail.

- Use a populated, representative journey with meaningful copy, quantities, imagery and errors. Enter through an actual control or supported deep link, act, inspect the result, leave and return. Include a realistic mistake, interruption or changed condition where it can expose harm. A direct jump to a component is evidence only for that component.
- Cross the factors that interact. Try translated validation under the keyboard, sticky bulk controls plus zoom, dark mode with late imagery, reduced motion while canceling a request, a new account with cached data or an old result arriving after Back. Pick boundaries where a layout, authority, state or representation actually changes. Add a neighbor using the same dependency. Avoid a costly Cartesian product without a hypothesis.
- Evaluate the task, perceptual quality, retained craft, accessibility, responsiveness and authoritative result separately. Ask what the surface makes easiest to notice and do, what mistake it invites and what survives correction. Check a changed condition against the same reference and user intent. Record a missing observation as unknown. Structural success cannot restore missing evidence.

## Choose the test by what could be wrong

| Claim | Useful evidence | Blind spot to close |
|---|---|---|
| Units, dates, permissions mapping, selection or valid transitions are correct | Small deterministic tests around boundaries, invalid input and event order. Assert the invariant across representative sequences. | Pure logic misses serialization, controls and actual authorization. |
| Component behavior works | Render with real providers and accessible queries. Operate with keyboard and pointer. Assert name, role, value, state, focus, recovery and emitted intent. | A mocked child or DOM emulator cannot prove focus geometry, native defaults or paint. |
| Adapter and service agree | Test schemas, error mapping, identity, pagination, retries and compatibility against the actual contract. Use controlled fakes to force difficult outcomes. | A fixture echoing the UI model can silently disagree with the service. Verify the real permitted boundary separately. |
| Journey reaches a durable result | Browser or platform test through real controls, inspect authorized storage or service readback, reload or reopen under a relevant role. | A success toast or intercepted response cannot prove durable success. |
| Layout and visual intent survive | Compare matched viewport captures, text extremes, themes and interaction phases with stable content, font availability and version. Inspect normal scale, local details and the return to context. | Pixel differences identify change. A human or agent still has to inspect whether it improves the target. Never update a baseline merely to quiet a failure. |
| Interaction is accessible and comfortable | Combine automated semantics checks, actual keyboard and pointer tasks, zoom, user preferences and relevant assistive technology. | An automated scan leaves reading order, speech timing, cognition and motor effort open. |
| Motion, speed or capacity are acceptable | Observe normal-time episodes, controlled reversal and a representative workload with traces. Compare before and after on the same device class. | A frozen clock tests event logic. Screenshots do not measure frame delivery or production latency. |

Use the project's build, type checks, lint and relevant suites. Exercise the production bundle where build order, SSR, styling or code splitting matters. Prefer [isolated, user-visible assertions](https://playwright.dev/docs/best-practices) over implementation selectors, private method calls and raw snapshot counts. Seed known data and isolate storage and mock lifetimes. Make tests fail for the defect they claim to catch. On a disputed regression reproduce against the previous code or inject the failure in a safe fixture. Avoid editing a live service or production record to obtain a failure.

Wait for named outcomes with a bounded failure timeout. Use controlled clocks or deferred responses to examine the middle of an operation, including a negative assertion after the old completion becomes possible. An arbitrary sleep can pass before the bug arrives. Preserve first failures and relevant traces. Retries help diagnose flakiness. A later green run needs an explanation for the original failure.

## Inject the failure at its owner

Use authorized test environments, local adapters or controlled browser scenarios. Observe the user-facing result and the affected state, request or persistence owner together.

| Action and disturbance | Expected observation and corrective direction |
|---|---|
| Cold read, warm hit, slow image, stalled region and background refresh failure | Known layout stays stable, useful content remains usable where valid, new scope is identifiable and the affected region alone explains recovery. Diagnose feedback scope, cache validity, media sizing and reserve space. |
| Start A, B, A again. Deliver B, then the first A or its error, then the final A. Repeat with the final A arriving first. | Only the current request owns busy, error and final content. Check generation guards in success, rejection and cleanup. Do not discard distinct valid pages of the same result. |
| Submit twice by click and Enter. Edit during save. Delay acknowledgment or lose it after commit. | One logical operation, no false success, correct snapshot and intact newer draft. Check all invocation guards, idempotency and status reconciliation with the authority. |
| Stop a stream, switch objects and deliver one late chunk. Retry an earlier turn. | No stale write into the new thread, no trapped focus or erased draft. Associate replies with the intended turn. Verify the stop and retry controls at the moment they disappear. |
| Revoke access while detail, autocomplete or export is open. Change account and go Back. | Protected data disappears from UI, accessibility tree, secondary caches and previews as required. Verify denial at the trusted boundary. A hidden button alone is insufficient. |
| Submit with errors, switch language, correct one field and navigate back | Error and input remain associated. Focus reaches the correction, other values survive and stale errors clear. Check key identity, form reset and validation ownership. |
| Resize through a breakpoint with a modal open, enlarged text and keyboard input | Single active dialog and focus order, unobscured recovery, stable selection and return. Inspect portals, inertness, clipping, scroll locks and sticky offsets. |
| Reorder live rows, lose one item in a batch or recycle a focused virtual row | Selection follows IDs and the affected count stays truthful. Reconcile status per item and repair anchoring, stable keys or rendering boundaries. |
| Deny storage, invalidate a saved schema, go offline then reconnect | The UI distinguishes memory, persisted, queued, rejected and unknown work. Keep safe input, avoid destructive replacement and verify re-entry under the same identity. |

## Diagnose at the responsible layer

Prioritize concrete harm. A privacy leak, wrong transaction, inaccessible essential action, data loss or false completion prevents claiming that path works. Contain it and repair the underlying boundary first. Next address recurring task failures, unreadable hierarchy, poor affordances and latency that change what people can do. Preserve explicit art direction and craft obligations even after critical defects are repaired. A minor alignment problem can become critical when it associates a value with the wrong recipient.

| Symptom | Distinguishing probe | Corrective move and recheck |
|---|---|---|
| Attractive dashboard, no obvious task | Try the first repeated action with realistic data. Compare how easily a queue or editor exposes the next object. | Revisit the [interaction model](application-patterns.md). Repeat the whole task with the same payload, including return. |
| Every region looks equally important or visually generic | Read at intended scale and remove one repeated wrapper in a reversible trial. Compare the adopted source's rhythm, type and imagery. | Fix information grouping, subject scale or lost source tokens at the owner. Reinspect populated, empty and adjacent surfaces. |
| Dense work breaks on small screens | Identify the first failing container, label or simultaneous comparison while resizing. Inspect DOM and keyboard order. | Recompose around the necessary relationship. Recheck just above and below the boundary with long content. Avoid blanket shrinking or clipping. |
| “Feels slow” despite fast service | Trace input to acknowledgment, usable result and settled paint separately. Look for long tasks, invalidated caches, unnecessary refetches or entrance choreography. | Repair the measured bottleneck. Add local truthful feedback for the remaining wait. Repeat under cold and warm conditions. |
| Green tests, wrong UI | Inspect whether tests bypassed the real control, mocked the owner, used the wrong build or accepted a stale screenshot. | Reproduce via the user path, add an assertion that would have caught it, fix the responsible layer and inspect the original and adjacent condition. |

If the first repair fails, preserve the observation, isolate one variable or compare a materially different cause. Reopen the assumption when the same mechanism cannot satisfy the task. Avoid stacking cosmetic overrides, arbitrary delays or redundant state flags. Respect audit-only scope by giving the reproducer, impact, responsible layer and proposed verification without editing the product.

## Measure the user path

Use field evidence when available, segment by relevant device and workload, and compare reproducible traces for diagnosis. For applicable web pages the [Core Web Vitals](https://web.dev/articles/vitals) good thresholds are LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1 at the 75th percentile, evaluated separately for mobile and desktop. A single local run cannot establish field performance. For a specific application also measure the operation people wait for, such as time to a usable row, first useful answer, saved state, reconnect, frame stability during drag or memory after repeated opening. A quick visual acknowledgment can coexist with a slow result.

## Close the loop

Verify the original failure under the same conditions after repair. Check the inverse path and a relevant neighbor for displacement. Inspect the integrated frame and time window again. Preserve new evidence alongside the earlier observation, note what changed and keep unsupported outcomes open. If real verification is blocked, run the strongest independent checks still available and identify the remaining dependency. Carry the mechanism and its conditions into the current project record. An observation about one product does not become a universal style rule.
