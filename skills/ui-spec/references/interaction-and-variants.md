# Interaction, accessibility, language and themes

Align interactions with the current task. Study mature behavior through its relevant controls and states, then verify the inherited relationships in composition and runtime.

Apply [default-deny original UI construction](component-sourcing.md#default-deny-original-ui-construction) to visible states, motion, feedback and quiet alternatives as well as settled components. The methods below guide mature-source selection, configuration, business connection and focused repair. A low-level API, known physics technique or source screenshot does not authorize recreating a visual mechanism. Original additions require the [closed allowlist](component-sourcing.md#closed-original-construction-allowlist) and its actual scope authorization.

## Contents

- [Control semantics and focus](#control-semantics-and-focus)
- [Objects, choices and action relationships](#objects-choices-and-action-relationships)
- [Language and content](#language-and-content)
- [Themes and perception](#themes-and-perception)
- [Motion](#motion)
- [Read motion through perceptible qualities](#read-motion-through-perceptible-qualities)
- [Resilience](#resilience)
- [Scrolling and content growth](#scrolling-and-content-growth)
- [Continuity is a user-visible contract](#continuity-is-a-user-visible-contract)
- [Choreograph attention across elements](#choreograph-attention-across-elements)
- [Interactive time and authored time](#interactive-time-and-authored-time)
- [Published documents and screen artifacts](#published-documents-and-screen-artifacts)
- [Preserve behavior across resource boundaries](#preserve-behavior-across-resource-boundaries)
- [Preserve the primary loop and perceived responsiveness](#preserve-the-primary-loop-and-perceived-responsiveness)
- [Inherit behavior at its useful scope](#inherit-behavior-at-its-useful-scope)
- [Assets have runtime states](#assets-have-runtime-states)
- [Content communicates state and intent](#content-communicates-state-and-intent)
- [Map episodes across components and conditions](#map-episodes-across-components-and-conditions)
- [Select motion by effect, control ownership and source maturity](#select-motion-by-effect-control-ownership-and-source-maturity)

## Control semantics and focus

Use the relevant [control pattern and error path](interaction-contracts.md#control-behavior) and [accessible operating conditions](adaptive-design.md#establish-accessible-operating-conditions). Check focus during the action as well as after it. When the user initiates a save by keyboard, disabling the focused button can drop focus before success or failure arrives. Keep a guarded, focusable action or deliberately move to an available control, then avoid stealing focus if the person continues editing.

Use native elements or suitable accessible primitives. Name icon-only controls and provide usable targets; hover hints supplement names and touch. Follow each control pattern's focus entry, movement, dismissal and return. When a control disappears, disables itself or closes, never leave keyboard focus stranded on `BODY` or trapped inside a hidden dialog or off-screen panel — after Stop, Save failure, cancellation, item deletion or modal/drawer dismissal, move focus explicitly to the originating trigger, the logical next item or the visible recovery control.

Separate their responsibilities: native controls can carry their platform-provided visual treatment when it fits the target, while unstyled primitives supply semantics, focus and state. A custom visual layer around a primitive still needs its mature visual foundation; using an accessible dependency does not satisfy the whole component's design-source obligation.

Complete key paths with keyboard and pointer/touch. Check focus visibility, pending/disabled semantics, field-error association and useful announcements. Reinforce color status with language, shape or icons. Meet the project's accessibility target and report the checks actually performed.

Reference patterns: https://www.w3.org/WAI/ARIA/apg/
WCAG 2.2: https://www.w3.org/TR/WCAG22/

## Objects, choices and action relationships

Choose a carrier from the recognizable object and task: a product, record, file, conversation or media item may suit a card, row, table, message or editor. Preserve identity and selection as details and actions change. Make object-level opening or transformation discoverable; keep independent actions separately operable and avoid nested interactive targets.

Offer controls for real choices; show determined values and permitted revision clearly. A single option can need confirmation without a multi-option selector. Establish primary/secondary, peer, sequential or consequential relationships before assigning weight and position.

Judge material and state together: resting, hovered, focused, expanded, selected, pending, disabled and invalid where supported. Inspect text, icon, border, translucency and elevation against the actual background. Clear selection, contrast and focus remain necessary on glass or decorative surfaces.

## Language and content

Localize menus, dialogs, validation, empty states and dynamic product text with natural, consistent terminology. Preserve fixed identifiers, brand names and user-authored content.

Define locale initialization, preference priority and persistence; preserve the task during switching. Format dates, numbers and units according to the contract. Language selection does not itself change stored values or contractual currency. Check long labels, actual responses, mixed scripts, font fallback and supported writing direction. Define missing-translation fallback and make omissions discoverable during development.

## Themes and perception

Inherit the selected design system's semantic roles for surfaces, type, borders, focus, status, elevation and effects, then configure supported themes for the product. View each theme under actual backgrounds and font rendering: brightness and contrast affect perceived weight and legibility. A missing theme is a source/adaptation question, not automatic permission to invent a new surface system.

**Dedicated dark and light mode re-authoring:** dark mode is not inverted light mode. Treat each supported theme as a separately calibrated optical environment within the chosen token system:

- **Elevation physics:** on light surfaces, softly tinted directional drop shadows and quiet borders establish depth; on dark surfaces, black drop shadows largely vanish against dark grounds. Re-author dark elevation through **stepped surface luminance** (higher layers step subtly lighter from recessed well → base canvas → raised surface → floating overlay) paired with subtle **top-edge specular hairlines** (`rgba`/OKLCH light rim) so depth remains legible without harsh outlines.
- **Chromatic accent calibration:** highly saturated accents and bright semantic borders that sit cleanly on light paper often bloom with optical halation and vibration on dark grounds. Slightly desaturate or step lightness for dark-theme accents, badges and focus rings so meaning stays vivid without glowing painfully.
- **Glare and neutral temperature:** avoid harsh unmodulated `#000000` / `#FFFFFF` glare for sustained reading unless high-contrast art direction intentionally calls for it and passes optical review; prefer subtly temperature-matched near-blacks, charcoal elevations and soft off-white ink/paper grounds that harmonize across both themes.
- **Optical font-weight bloom and boundary legibility:** light text on a dark surface optically blooms heavier and brighter than the same font weight set dark-on-light. Inspect actual rendered glyphs, thin dividers, disabled controls, placeholder text and focus-ring contrast in *both* themes at intended use scale rather than assuming symmetric token contrast behaves identically.

Define initialization, system preference and explicit overrides; establish theme before meaningful paint. Keep all components coherent and retain task state during switching. Controls communicate action or current state consistently. Group locale, theme, identity and navigation utilities by meaning.

## Motion

Name the event and purpose: entry, navigation, manipulation, local change, feedback or expressive emphasis. Select a mature mechanism and configure timing, trajectory and easing for its meaning and frequency while retaining its defining relationships. Inspect corresponding reference, demo, trial and integrated episodes; recheck affected motion after theme, container or state-adapter changes. Endpoints leave the transition unresolved.

**Tactile motion personality (diagnostic starting ranges for tuning adopted mechanisms):**

- **Easing and settling:** favor fast-start exponential-out curves or critically damped spring settling for crisp, immediate responsiveness; avoid sluggish linear ramps or cartoonish overshoot/bounce on routine professional controls unless expressive art direction explicitly calls for elastic playfulness.
- **Distance and frequency scaling:** keep timing proportional to travel distance and repetition — snappy micro-feedback (`~100–180ms`) for toggles, buttons and focus shifts; structural transitions (`~200–350ms`) for drawers, panels and layout shifts; make exits slightly faster and quieter than entries (`~70–85%` of entry duration) so dismissed surfaces clear promptly without stealing attention.
- **Zero-jitter tactile feedback:** tune hover, active press and selection responses (subtle surface luminance shift, crisp hairline brightening or restrained scale press) so neighboring text, icons and sibling controls never experience layout jitter or subpixel blur.

Preserve object identity through expansion, reversal and return. A flip needs coordinated faces, pivot, visibility and active hit regions; test reversal from intermediate positions. During 3D flips, sliding drawers or animated panel swaps, synchronize `inert`/`aria-hidden`, keyboard tabbability and pointer hit-testing with the **live visible transform and geometry** — not merely the logical target state — so `Shift+Tab`, `Tab` and mid-flight clicks never enter an invisible or back-facing surface mid-transition. Acknowledgment can begin before data arrives, while pending presentation carries unresolved work. A completed animation does not establish business completion.

Compose the full movement: rotation, scaling, particles, shadows and brightness extend beyond a resting box and shift visual weight. Observe text clearance, hierarchy and material coherence across the range. Adjust amplitude, layers, masks, layout or delivery, then judge the complete scene again. Deliberate overlap retains readable content, recognizable motion and operable targets.

Honor reduced-motion preferences with equivalent meaning and access; retain identity through type, composition, material and static relationships. Provide appropriate control for prolonged nonessential motion. Essential information remains available through keyboard and touch without optional pointer effects. The [temporal method](verification.md#inspect-a-time-bounded-visual-episode) governs behavior-sized windows, sampling and evidence limits.

## Read motion through perceptible qualities

Judge these connected qualities in actual episodes; correlate findings with code, state and traces. Use them for diagnosis rather than a single aesthetic score.

| Quality | What to observe | Design decision it informs |
|---|---|---|
| Temporal continuity | Input, acknowledgment, change and completion have clear order and readable holds | Sequence dependencies without delaying unrelated work |
| Object continuity | Shape, content, pivot, position and selection retain identity through change | Coordinate anchors, replacement, reversal and return |
| Motion quality | Speed, easing, trajectory, rhythm and settling fit the event | Tune paths and timing, including frequent/reversed use |
| Dynamic composition | Moving elements, light and text retain hierarchy and usable space | Coordinate effects, bounds, masks and foreground placement |
| State and feedback alignment | Progress, content, animation and controls describe the same outcome | Bind presentation to valid intent and authoritative readiness/completion |
| Temporal stability | Late resources, content changes and repeated input retain layout and control | Reserve space, reconcile stale responses and preserve focus/scroll |
| Cross-view continuity | Navigation, overlays and task steps retain identity and orientation | Coordinate chrome, transitions and return/resume state |

A stationary trigger can clarify expansion; an unrelated shifting panel can weaken it. Compare episodes when selecting candidates. Diagnose material, wording, layout and state ownership alongside easing.

## Resilience

Exercise short heights, text/browser zoom, mobile keyboards, safe areas, slow assets, offline/errors and repeated actions where relevant. Reflow preserves content and operation. A table or editor may use scoped horizontal scrolling while the surrounding page remains usable; verify that narrow containers keep horizontal overflow visually discoverable, keyboard-reachable and unobstructed by sticky headers or fixed overlays.

Use fixtures for reproducible scenarios and real integration for service responses, authorization and persistence.

## Scrolling and content growth

Choose scroll ownership from the task and content growth: continuous reading often suits a document; workspaces may retain navigation around a local region. Give regions clear roles. Observe entry, hold, exit and reverse browsing with scroll position/direction retained. Test wheel, touch, keyboard, focus reveal, sticky controls and overlays at relevant short heights and virtual-keyboard conditions.

For narrow or dense tables and horizontal containers, preserve explicit scroll affordances (subtle edge-fade cues or visible scrollbars) and keyboard horizontal access (a focusable scrollable container or cell/arrow navigation) so off-screen columns remain discoverable without a trackpad. Ensure sticky headers, floating action bars and fixed toasts carry coordinated z-index and `scroll-padding` clearances so they never occlude table column headers, active controls or the first visible reading line.

Preserve reading position as content arrives or expands. Decide when to reveal a new result, retain an existing reading point or restore an object's position on return. Following a live feed and reading older material are distinct intentions. Pagination or virtualization needs stable anchors and usable search/focus/assistive behavior.

Coordinate scrollbar visibility, color and width with theme and platform behavior. Reserve space when classic scrollbars would shift composition; [scrollbar-gutter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter) has different effects for classic and overlay scrollbars. Verify discoverability and actual access to hidden content through the scrolling control.

## Continuity is a user-visible contract

Distinguish first entry, navigation, local edits and asynchronous feedback. Retain meaningful input, focus, selection and scroll; transition the part whose meaning changes. For rapid requests, show the latest valid intent and reconcile optimistic state with its authority.

Overlays need deliberate positioning, dismissal and focus return at supported sizes; verify after Stop, Save failure, deletion or modal/drawer close that focus lands on an active visible task element rather than falling back to `BODY` or an inert hidden node. Latency, denied actions and recovery receive the same content and material care as the default state. Inspect the departure, intervening presentation and arrival across related views; stable endpoints alone can conceal a shared-shell flash or context loss.

## Choreograph attention across elements

Use **Motion Storytelling** to express a relationship: signals propagate, evidence groups, objects connect or results form. Establish the trigger, first acknowledgment, dependent changes, retained anchor and attention destination. Sequence, stagger and hold elements to make that relationship perceptible; important text needs readable holds.

A professional tool can combine prompt routine feedback with expressive result formation or a branded stage change. Assign these motion roles within one system. Keep selection/actions associated, pending distinct from confirmed, and unrelated input usable. Resume reversible motion from its current presentation where appropriate; duration follows distance, frequency and urgency.

Inspect normal, reversed, interrupted and rapid input, including new results during movement. Resolve competing attention or blocked operation at its cause while retaining the accepted expressive direction.

### Coordinate concurrent feedback without inventing an event order

When multiple controls, panels or assets move, distinguish which change acknowledges the input, which depends on a service response, which can operate concurrently and which must remain anchored. Coordinate motion to keep the user's object and primary action identifiable; simultaneous effects should not compete for attention or imply a false sequence of confirmed results. For frequent actions, favor stable layout and promptly readable feedback over repeated entrance choreography.

Exercise rapid reversal, new input during an active transition, delayed completion, interruption and recovery. Keep selector, results and focus associated when values change; a decorative animation can finish while the business result is still pending. Recheck the combined implementation with language expansion, scrolling, reduced motion, keyboard and touch.

## Interactive time and authored time

Choose the intended output. A **working product** needs semantic, operable components and truthful feedback under user/service timing. A **product demonstration** selects representative tasks and identifies staged data or timing. An **authored visual work** can use a fixed stage, layers and deterministic timeline; inspect seeking, readable holds, resets, loop joins and final encoded playback. Shared assets do not make their validation interchangeable.

Transfer anticipation and attention order within those boundaries. Sound and haptics supplement semantic/visual feedback under user and platform control. Preserve expressive identity in reduced-motion equivalents.

## Published documents and screen artifacts

Anchors, links, copyable code, disclosures and media alternatives form a document's interaction. Preserve essential text and a clear route to the next action. Inspect promised language/theme variants and graphics at actual display widths. Use the host's supported markup, scroll and focus behavior. A local preview establishes its renderer; final-host readback and visible inspection establish publication conditions.

## Preserve behavior across resource boundaries

Assign focus, selection, scrolling, portals and request state clear owners. Prefer the source's supported configuration/composition; preserve its effective state and motion mechanisms. Trial consequential changes under actual content and adapters. A positioning engine needs the relevant semantic control; animation follows application intent and outcome.

Coordinate listeners, engines and cleanup. Exercise combined controls with keyboard/touch, re-entry, reversal, delayed results, real text, themes, growth and reduced motion. Judge cumulative attention and runtime cost.

When old and new component families coexist during [staged foundation migrations](component-sourcing.md#migrate-shared-foundations-across-existing-surfaces-in-stages), protect interactive continuity explicitly across every seam where migrated and legacy surfaces meet:

- **Single focus and keyboard ownership:** prevent competing focus traps, duplicate `Escape` or shortcut handlers and dropped focus return when a migrated control opens a legacy overlay or a legacy page triggers a migrated dialog, drawer or menu.
- **Coherent overlay, portal and backdrop stacking:** align stacking contexts, portal containers and modal inertness/backdrop isolation across both libraries so active menus, tooltips, popovers and dialogs never render behind stale z-index layers or leave orphaned dimmers.
- **Shared scroll and layout-lock ownership:** coordinate document scroll locking, scrollbar-gutter compensation and sticky headers so opening an overlay from either family does not shift page width or leave scrolling locked after dismissal.
- **Synchronized theme, locale and reduced-motion state:** drive migrated and legacy surfaces from one shared preference source and initialization path so switching themes, languages or reduced-motion settings updates both sides immediately without split theme flashes, mismatched contrast or stale localized labels.

Inspect these boundary transitions directly as part of [migration seam regression](verification.md#scope-regression-across-shared-migrations-and-evolving-code) before advancing to wider rollout waves.

## Preserve the primary loop and perceived responsiveness

For perceptible waits use [the feedback decision table](interaction-contracts.md#choose-feedback-by-what-is-known). A generic loading string alone leaves the scope and cost of a wait unclear. Use stable skeletons for predictable first-load structure, local busy treatment for uncertain work, measured progress for known totals and retained valid content during refresh. Fast results can appear directly. Pair visual feedback with accessible meaning, truthful outcomes and safe recovery. Exercise cancellation, stale completions and reduced motion.

Identify the continuing operation: conversation preserves its composer; editing preserves the object and selection; task work preserves filters and progress. Supporting evidence or artifacts retain a clear return to that primary work.

Acknowledge input promptly and preserve drafts. Separate feedback, usable result and authoritative completion. Trace input handling, calculation, requests, decoding, state updates and layout/paint to the dependency delaying the next action.

Prepare likely data/assets when use probability, validity and cost justify it. Bound concurrency, prioritize current/next objects and retain capacity for direct input. Deduplicate in-flight work, reuse valid results and defer or discard obsolete work. Compare large eager batches with staged preparation. The [integration reference](integration.md#prepare-data-with-correct-authority-and-lifetime) owns identity, freshness and commitment boundaries.

Keep independently operated objects independent: ready items respond immediately, while unready items provide truthful local feedback. Entry-time preparation does not guarantee readiness. Speculation that consumes quota, reserves inventory or creates a commitment follows the real authority contract.

Where measurement supports it, split expensive work, move suitable computation off the main thread, reduce repeated layout or render fewer active items. Choose media/motion complexity for target devices and sustained use. Compare saved wait with added requests, bytes and processing. [INP guidance](https://web.dev/articles/optimize-inp) explains input, processing and presentation delay; service completion needs its own measure.

Exercise input, submit/cancel/retry, rapid selection, loading and long-content scrolling. Correlate stalls with runtime evidence; synthetic timing retains its fixture scope. Tune resource and motion cost to observed sustained-use needs while preserving accepted expression.

## Inherit behavior at its useful scope

Study a foundation's complete task loop through actual controls, including concealed menus, panels and return paths. For an auxiliary area, observe width allocation, stable task entry, reading measure and focus through opening and closing. Adopt and adapt the implementation carrying the useful relationship, then test it with current content, input, loading and recovery. Observation or technique transfer alone does not authorize rebuilding the visible mechanism. The current application owns product-specific behavior and outcomes.

## Assets have runtime states

Design loading, ready, unavailable, paused, reduced-motion and renderer-limited conditions. Retain intrinsic space and useful content during arrival. Informative imagery needs an equivalent, functional icons an action name and decoration a suitable accessibility role.

Connect asset state inputs to actual intent/outcomes; manage visibility, interruption, teardown, posters and fallbacks across media/canvas boundaries. Observe late fonts/images and failure paths from initial appearance through the stable result. A failed renderer leaves the primary task accessible.

## Content communicates state and intent

Pair consequential controls with accurate action and outcome language. Distinguish pending, confirmed, denied and failed states; associate errors with fields and expose them through focus and announcements. Preserve drafts through retry, cancellation and locale changes. Localize visible copy, names and state text together, then inspect the changed layout. The [content method](content-design.md) owns writing decisions; this file owns their interaction semantics.

## Map episodes across components and conditions

Associate a meaningful transition with the journey, affected page/regions and shared controls in [the evidence map](evidence-map.md). Name pre-trigger state, action, first feedback, changing objects, anchors, result and return. Connect focus, selection, draft, scroll and reading-width effects across the same episode. Preserve the actual observation window and relevant interruption/reversal states.

Conditions belong to the observed episode: viewport, theme, language, content growth, motion preference, device/input and service timing may change its behavior. Viewed endpoints or a downloaded clip leave intervening claims open. When a dependency changes, preserve historical observations and identify affected conditions for recheck; do not promote every related state from one successful run.

When delegating interaction observation or integration work across agents, follow the [delegation guidance](delegation.md) to keep continuous episodes, browser-session boundaries and main-agent authority intact.

## Select motion by effect, control ownership and source maturity

Treat **Effect**, **Interaction Ownership** and **Implementation Route** as different questions. The effect is what becomes perceptible: reveal, flip, expand, reorder, spatial transition, changing material or narrative progression. Ownership identifies who controls progress: an authored clock, scroll position, direct input, application state or a combination. The route is a mature component, platform animation, Motion/GSAP, Canvas/WebGL or another implementation. A technology name is not a visual goal and a timed demonstration is not evidence for direct manipulation.

A platform animation API or engine is a technical support layer unless a concrete mature implementation supplies the effect's visual relationships. It may run an adopted effect, implement a faithful complete-design translation, or support a narrowly authorized original exception. Choosing the engine is not a fourth construction route or an exemption for short animations.

Use the relationship **intended effect → actual control requirements → mature resource discovery → viewed original episode → current-project trial → integrated-use verification**. A ready-made drawer may already coordinate focus, drag, constraints, dismissal and settling. Its adjustable visual layer is a stronger starting point than implementing gesture physics from a screenshot. An ambient material can be appropriate for a different task and should not inherit the drawer's input rules. Select a route for actual capability and total cost, not a rigid engine ladder, unverified bundle-size claim or preference for familiar technology.

### Inspect how an adopted component answers uncertain input

For a directly manipulated object, inspect the interval while input is held, the release and the final settle. A residual transform transition can make the object chase the pointer rather than follow it. Boundary resistance, travel and snapping should communicate the intended object and constraints. Direction changes can conflict with page scrolling; taps and drags need distinguishable behavior. Inspect fast flicks, slow deliberate movement, reversal, new input while settling, cancellation and lost capture. A component that looks good after settling may mishandle every one of these cases.

Prefer a source that already supports the relevant behavior and exposes useful controls. Investigate its velocity sampling and release decision when physical response fails: an isolated near-zero event interval can magnify noise, whereas a whole-gesture average can hide the final flick. A recent sampling window is a useful implementation candidate, but its interval, distance thresholds, damping and spring constants depend on the object and device. Do not transfer a recipe's numbers as product requirements. A simple tap control may need only immediate feedback; elaborate physics is not a universal maturity requirement.

Use that diagnostic knowledge to configure or repair the selected source without replacing its defining interaction. A new visible gesture mechanism requires the applicable W2/W3 necessity, bounded scope and authorization; poor first integration or familiarity with the algorithm does not supply them. Continue supported state, focus and business integration while an independent visual gap remains unresolved.

Read the actual platform contract before changing gesture ownership. With Pointer Events, browser gesture handling and `touch-action` are established at gesture start; changing it later does not retroactively claim the current gesture. Account for `pointercancel`, captured input, ordinary scrolling and pinch zoom. A mature drag component and a mature semantic dialog can still conflict when composed; check the combined focus, dismissal and scrolling owners. See [platform touch handling](https://developer.mozilla.org/en-US/docs/Web/CSS/touch-action) and [Motion's drag controls](https://motion.dev/docs/react-drag) for their scoped APIs rather than assuming every host implements the same route.

### Preserve identity, readability and actual outcome

For a card flip, inspect the source's pivot, front/back geometry, face visibility, active hit regions, illumination and reversal. Synchronize `inert`/`aria-hidden` and active hit regions with the live visible face geometry across the transition so keyboard `Shift+Tab` and pointer events never enter a face that is still turned away. A cosmetic rotation does not by itself supply those relationships. Keep result readiness at its authoritative owner; do not animate a false completed quote or payment. Prepare predictable data earlier when appropriate, so the chosen effect does not conceal avoidable critical-path waiting.

For reordering or expansion, identify whether the source preserves the same object or crossfades separate surfaces. FLIP (First, Last, Invert, Play) is a possible implementation technique, not a requirement to rebuild a mature layout component. Font arrival, content insertion, scrolling and interruption can invalidate measured geometry; verify the retained mechanism under those conditions before altering it.

For authored motion, inspect the trigger, first readable feedback, stable holds, full progression and return/seam. Reduced motion needs a deliberately composed readable state or simpler equivalent, not hidden content frozen at the start. A generic near-zero duration rule can leave content invisible or produce unintended event ordering. Keep meaningful controls operable without optional pointer effects. Measure actual rendering cost in the integrated task; a smooth-looking sampled clip cannot establish device-wide frame rate or input latency.
