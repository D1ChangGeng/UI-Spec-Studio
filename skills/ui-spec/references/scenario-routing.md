# Choose a surface from the work people do

Use this guide when a screen, journey, component, feedback mechanism or engineering decision can change what people can accomplish. Start with the relevant question below. Read the linked sections that can change the decision. The eight common references still apply in full. Use [integration](integration.md) whenever real data, authority, persistence or consequential actions are involved.

## Start with a prediction that can fail

Describe a real episode in one sentence if possible. **Who, under what conditions, acts on which object, needs what evidence, makes what commitment and returns to what?** Recover it from the request, routes, support issues, task recordings or permitted product observations. Label uncertain audience habits as hypotheses. Distinguish what a person operating the product needs from what a stakeholder requested on the page.

For example, “The dispatcher must reassign one delayed trip without losing the other unassigned trips when the map updates.” A full-width live map competes with an exception queue and linked map. Observe which question comes first. If dispatch depends on relative distance, a persistent map may earn the space. If it depends on deadlines, align deadlines in the queue, reveal the map on demand and keep the selected trip anchored. Losing its deadline, selecting a different trip after reorder or committing to a stale driver disproves the design, however convincing the still image.

Choose by differences that change the work.

| Find the deciding condition | What to change when it moves |
|---|---|
| First visit, repeated expert work, interruptions, delegation or handoff to another role | Entry teaching, default density, shortcuts, preserved context, identity of the next owner and resume location |
| One object, many comparable records, linked entities, narrative, geography, time, continuous manipulation | Main spatial relationship, representation, selection scope, navigation and scroll owner |
| Read, simulate, edit locally, coordinate shared changes, spend, disclose, delete or control a device | When a preview is sufficient, who can commit, what must be reviewed, whether undo is real, how to reconcile an unknown result |
| Sight, hearing, dexterity, cognition, literacy, language, privacy of the space and time pressure | Redundant cues, reading load, terminology, input alternatives, safe defaults and exposure of sensitive detail. Establish needs from evidence, avoid demographic stereotypes. |
| Available space, reach, input precision, latency, connectivity, compute, ambient light, platform and embed constraints | Which context stays alongside, moves behind a reversible action or needs a dedicated surface. Include fallback and return behavior. |

Locate the largest plausible mistake before choosing chrome. Test a credible competing model on the **same populated task and stress condition**. Identify the fact that would switch the choice. If approval and matching evidence already settle it, inherit that part. A small defect may need only its affected state and adjacent consumer.

## Compare neighboring states

Use the [constitution across changes](../CONSTITUTION.md#judge-the-software-across-changes) when borrowing a pattern or joining screens. Take two real moments close enough to confuse. Ask what should still look familiar, which difference should be noticed first and what must stop carrying over. Change one condition at a time to find the cause. Combine them where states can collide.

### Choose what deserves a place

- **Repeated orientation.** Give destinations people return to a dependable address. Let the changing content carry more detail than its surroundings. In a collection, align the clue that distinguishes near neighbors. Reserve room for a count or hover action without shifting that clue. Open a deep link and test whether the surrounding context can be recovered without retracing arrival.
- **Simultaneous work.** Keep the evidence and the thing it explains in view together when decisions require repeated cross-checks. Align what corresponds, such as a playhead and an edit point. Independent threads may share a header line while their bodies grow separately. If one becomes a full editing task, give it room, a name and a route back.
- **Brief assistance.** Anchor a picker to the selection or insertion point it serves. Preserve the target through dismissal and insertion. If it covers the evidence, move it or open a dedicated step with the minimum context to decide. A watch glance or one-shot action may need only the result and a next move.
- **Command scope.** Put a local command near its owner. Expose the affected set with batch controls. If a shortcut, gesture or command menu bypasses this context, make the same target knowable there. Promote scarce but time-critical intervention ahead of frequent secondary work. Frequency alone cannot decide visibility.

Follow one repeated verb through the product. For Search, distinguish switching destinations, filtering this collection and finding a match inside the open document. Keep the familiar affordance. Reveal the active scope before typing or committing, keep the query with its results and make clearing it return to the expected place. A single search with an explicit scope can do this. Avoid inventing levels that the product does not have. Try the shortcut from inside the editor and enter again from a result link.

### Give the composition a readable rhythm

Inspect the whole window, then the repeated unit, then a live change. At a distance, check which task owns the largest uninterrupted area and whether that task warrants it. An image may need a broad dark surround. A list may need a continuous field of aligned names. At reading size group a wrapped title with its own detail more closely than with the next item. Align icons to the text they identify. Use tabular numerals and stable unit positions where people compare columns of values. Try releasing a repeated border or moving a strong fill from every row to the current exception. Keep the boundary if removing it makes adjacent facts run together.

In motion, keep a target still while someone is reaching for it. Let a newly available tool appear in reserved space or a nearby layer that spares the evidence. Keep elevation and dismissal consistent with what is temporarily above the work. A change that matters after the movement ends needs a lasting cue. Compare at rest again. If a quiet area has lost all character, refine the type, crop, edges or cadence of the actual work before adding another surface.

### Decide what moves with the user

| Change | Preserve or translate | Reconsider or release | Try to break the decision |
|---|---|---|---|
| Same object, different representation | Identity and the useful point, such as the same passage or instant | Controls, scale and density tied to the old representation | Switch while zoomed or under a narrow split. Find that point again without relying on a pixel offset. |
| Same view, different object | Scan order, stable landmarks and the appropriate query | Bind the editor, pending work and feedback to their own records. Protect each draft within its permitted lifetime. | Rename one item to match another where allowed. Edit both, return and compare the stored contents with the visible and announced targets. |
| Same content, different purpose | A recognizable subject, term or visual motif | Reassign emphasis from finding to editing, monitoring to intervening, or using to celebrating | Put routine data back after the high point. Check what gives the ordinary state its character and what should recede. |
| Same list, changed membership | A surviving item or useful neighbor and a way to inspect scope | Reconcile selection with the actual query contract. Expose hidden selected items or clear them with appropriate notice. | Make the active item leave a filter. Distinguish removal, changed match, stale data and lost access using authorized evidence. |
| Same appearance, different audience or authority | Safe orientation and only context still allowed | Revalidate reads, actions, previews, local copies and late results at the boundary | Reopen a link as another permitted test role. Confirm the data boundary and distinguish a private view change, a shared edit and access itself. |

### Test the visual distinctions in use

For example, in a hypothetical photo library, keep album A open, mark two frames for export, then move keyboard focus to an unmarked third frame. A persistent album marker, checked thumbnails, a visible focus outline and a count at Export answer four different questions. Confirm the accessible names and states and which files would actually leave. A single-choice picker where focus intentionally selects can use a simpler treatment. Test a long caption and a missing thumbnail before relying on the crop alone.

Now switch from a grid to a lightbox. Keep the same photo recognizable, let the image take over and retain a discoverable return to the filtered grid. A personal sort, removing a photo from a shared album and deleting the original can sit near each other yet affect different people and assets. Use the real contract to name each result. If the photo leaves the album, restore a useful neighbor and explain the change within the viewer's rights. Never imply the original was deleted solely because the tile vanished.

Compare the populated states in place. Look for a shifting text edge, a newly dominant empty band, competing marks, an obscured target or a result detached from its source. Observe the transition at normal speed and with reduced motion where applicable. Then verify the affected IDs, revision, focus and [actual effect](integration.md). Fix misleading emphasis in the composition, a false target in [state ownership](frontend-engineering.md#state-by-lifetime) and a stale result in [reconciliation](frontend-engineering.md#mutations-and-reconciliation). Repeat the smallest discriminating change before reusing the pattern.

## Read by decision

| Question that remains open | Use the applicable material |
|---|---|
| What should dominate the screen and where does the user go next? | [Application patterns](application-patterns.md) for the primary activity and any genuinely coupled secondary activity |
| Which customs, units, legal or safety constraints, terminology or familiar representations matter here? | [Domain conventions](domain-conventions.md) for each consequential boundary. Consult actual project and local authority before deciding. |
| How should content, imagery, scale, type and controls change across windows, inputs and environments? | [Adaptive design](adaptive-design.md) for composition, platform fit and accessible use |
| Which control, pending treatment, state, focus destination, announcement or recovery belongs here? | [Interaction contracts](interaction-contracts.md) for feedback and control behavior |
| Where do data, state, rendering, resilience, trust and cost belong? | [Frontend engineering](frontend-engineering.md) for implementation and maintenance decisions, alongside [integration](integration.md) where applicable |
| What would reveal an attractive but wrong solution? What should be repaired first? | [Quality and recovery](quality-recovery.md) for discriminating checks, diagnosis and regression |

Carry the answer through the same SPEC. Name the relationship to protect, the visible cue or control that expresses it, the owner of the behavior and the observation that would invalidate it. Use existing [decision notes](../assets/templates/design-decisions.md) or equivalent. Do not ask the user to fill out a questionnaire or create a parallel report. For a reading artifact use the native publication path. A static article does not acquire an application shell, network state or persistence requirement from this table.

## Inherit a convention deliberately

1. Locate the expectation in the target audience's actual product vocabulary and path. Start with applicable standards, platform guidance, trusted business rules, supported project components and observed mature peer flows. Inspect the specific edition, device, locale, role and exceptional states. A widespread habit can still obscure cost, pressure consent or exclude keyboard users.
2. Identify the property that makes it familiar. A receipt persists and names the transaction. A calendar preserves the time basis. A drawing tool shows the active selection. A local implementation can express that property with its own approved visual language. Seek a mature source that carries the relevant layout **and** behavior through [selection and trial](component-sourcing.md#confirm-consequential-parts-in-a-local-trial). A precedent or API is evidence only for what it actually supplies. Keep W1–W3 and actual rights intact.
3. Reconcile conflict at the responsible layer. Trusted facts, accessibility and safety obligations constrain what is valid. Preserve accepted decisions wherever compatible. Borrow platform behavior where muscle memory matters, adapt the form where the environment changes and test the cost of departure through the task. If the service cannot undo a transfer, replace the familiar undo with review and a truthful recovery path. For a reversible local label change, immediate action with undo may preserve pace.
4. Try the convention with realistic content, role, input, interruption and return. Compare what can be identified, compared, operated and recovered. A styling preference alone cannot settle an ambiguity about business semantics. Reopen only the unsupported part and execute the next [evidence-producing action](evidence-actions.md).

## Follow one choice into code and back

Consider a request for “a modern order screen”. The same records support different work. These are hypothetical decisions to test.

**Customer checking a delayed order.** The question is when the item will arrive and what the person can do. Look for a [fulfillment detail](domain-conventions.md#commerce-and-fulfillment) with a readable order identity, promised versus revised arrival, a package-level exception and contact or change options. A detailed operational grid would hide that answer. Keep independent packages legible in a narrow single-column reading order. Fetch by authorized customer and order, distinguish delivery events from payment state and keep safe last-known tracking during a [failed refresh](interaction-contracts.md#choose-feedback-by-what-is-known). Open a link from a delayed notification. If a later update moves only one package, verify the other delivery promise stays attached to the right shipment.

**Operator clearing delayed orders.** The question is which shipments can be rescheduled together. Trial a [queue with stable row identity](application-patterns.md#operational-work), aligned deadlines and a selected count adjacent to the bulk action. Compare a simultaneous detail pane with a sequential [narrow route](adaptive-design.md#recompose-at-the-point-of-failure). Bind selection to the authorized query and IDs. Submit a snapshot and reconcile per object. During a reorder let one shipment expire and another succeed. If the displayed count is right but the wrong row changed, trace the mapping through sort keys, payload and authoritative readback. Repair identity at the first broken link. Replay the same order change and verify detail, count and scope after Back.

**Support agent using both.** A customer preview must inherit what the customer may see. Keep private notes and internal actions in the operator context. A visual toggle alone cannot establish that separation. Inspect the actual preview response under a restricted role. Reopen the [authority and caching decision](frontend-engineering.md#reads-streams-and-identity-changes) if restricted fields arrive at the wrong boundary. Fix access before polishing the switch.

## Combine and extend the methods

For a hybrid, follow the working object across the seam. Identify what crosses it (ID, revision, selection, filters, draft, position, permission, time basis), who owns changes on either side and how to return after failure. Retain one navigation, focus and history owner at a time. A report opened from a chat can become the primary editable object. Let the conversation refer back to the correct report revision. Prevent a late response from silently overwriting edits. A permission change can invalidate both the report and its quoted previews.

For an unfamiliar field, obtain a representative artifact and a typical and exceptional task through authorized sources. Recover actors, terms, object lifecycle, decision evidence, units, forbidden outcomes and accountable owner. Find an analogous task with the **same risk and information relationships**, then identify where the analogy breaks. A lab instrument may resemble a media player, yet Stop may initiate a controlled shutdown with a separate acknowledgment. Verify the contract and an authorized simulator before promising control. If domain evidence is missing, keep high-consequence decisions provisional, implement the safe supported portions and describe exactly what would resolve the gap.

For a continuation, check only conditions that could have changed. A refactored data fetch may keep every approved visual choice. New eventual consistency can invalidate a success message, a retry button and a receipt together. Use the [continuation baseline](workflow.md#establish-the-continuation-baseline-before-changing-work) and keep unresolved effects attached to their original task.
