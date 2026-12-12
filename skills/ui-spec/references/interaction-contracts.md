# Feedback and control behavior

For each consequential action, trace what the person will perceive and can still do from input to resolution. Separate acceptance of input, useful content, authoritative completion and recovery. Select a mature component or supported platform treatment for the actual behavior under the [source policy](component-sourcing.md#default-deny-original-ui-construction). Connect [implementation ownership](frontend-engineering.md) and [episode verification](verification.md#inspect-a-time-bounded-visual-episode).

## Choose feedback by what is known

Determine **which region is blocked, whether useful content exists, how predictable the layout is, what progress the authority exposes and how long real waits vary**. Use observed timing and the design system to tune when a busy treatment appears. Acknowledge input immediately. Avoid flashing a loader for a fast result or artificially holding up real content to finish an animation.

| Evidence and task | Preferred response | Failure to look for |
|---|---|---|
| Immediate local result or warm hit | Press, selection or changed value can be the feedback. Render the usable result directly. | Artificial waits, skeleton flash, double activation before the control reflects input |
| First read, no usable data, stable expected structure, perceptible wait | Keep navigation and known headings. Use a representative skeleton from the adopted system, reserve media aspect ratios and reveal usable regions independently. | A blank canvas, fake numbers, placeholder controls that look operable, mismatched heights or perpetual shimmer |
| Unknown shape or duration, work confined to a region or action | Give the action a visible busy state and an inline indeterminate indicator with a meaningful label. Keep adjacent work usable. | A loose “Loading…” line as the sole cue, whole-page overlay for one row or a spinner detached from its action |
| Refresh of still-valid data | Keep the view, selection, draft and reading anchor. Show local refresh and freshness where material. On failure retain safe content with a retry. | Wiping valid results, flipping to empty or implying old results match a new query. Clear or shield data immediately if access no longer holds. |
| Real total with measured completion | Show determinate progress with units, completed and total, or a supported estimate with uncertainty. Update coherently if scope changes. | Timers inventing percent, reporting transfer as final processing, “100%” while the user still cannot use the result |
| Stream or partial results | Show useful chunks, incomplete status, source or item identity, and Stop where supported. Keep stable regions interactive and allow return to latest. | Replacing the active draft, following every token while someone reads history, claiming a complete answer on disconnect |
| Long-running durable job | Expose job identity, stage, progress if known, where to return and safe cancellation or notification options. Survive reload when supported. | An indefinite blocking modal, disappearing status on navigation or equating a stopped wait with canceled work |
| Entire task truly unavailable | Bound the blocker to affected work. Keep safe navigation, help or recovery reachable. Explain why and when to check again using known facts. | Blocking the application just because one resource is slow, endless retry with no exit or an inaccessible overlay |

For a file import, show bytes transferred only while the transfer is measurable. Remove the numeric value for unmeasured processing. If validation returns rejected rows, show imported and rejected counts, correction details and the supported subset retry. A successful HTTP upload proves only the transferred stage. See [Apple progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators) for the measured versus indeterminate distinction and [Carbon loading patterns](https://carbondesignsystem.com/patterns/loading-pattern/) for container, inline and progressive examples. Timings in a design system are starting evidence for that system.

### Keep feedback perceivable

- Give [native progress](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress) a label. Omit `value` for indeterminate work. For determinate work use a meaningful positive `max` and the actual value. Text between the tags alone does not supply the accessible name. For a custom progressbar use equivalent accessible range semantics. Keep essential controls outside it.
- Mark the updating region `aria-busy` where useful and clear it on success, failure, cancellation and supersession **for the owning request**. Keep a persistent, named or understandable [status message](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) outside a busy subtree when it must announce immediately. Keep decorative skeletons hidden from assistive technology and out of the focus order. Expose real headings, names and useful content as they become available.
- Announce meaningful transitions, including important completion or failures. Coalesce chunk and percentage updates. Reserve assertive interruption for urgent cases. Avoid duplicate alerts from a focused summary and multiple live regions. Do not move focus just to announce progress. Retain focus when possible. If a focused control is removed or disabled, explicitly move to its logical successor. A persistent focusable `aria-disabled` button still needs actual prevention of click, keyboard, form submit and repeated invocation.
- [Reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) needs a stable labeled alternative that still distinguishes busy from ready. Avoid repeated shimmer and large movement. On slow or failed operations keep next actions visible. A toast may confirm a minor, reversible outcome. Put blocking errors, persistent receipts and necessary recovery where the user can find them again.

## Distinguish outcomes with different remedies

| State to provoke | How the user recovers |
|---|---|
| No records yet | Explain what belongs here and offer the permitted creation, import or invitation. An observer may need guidance instead of a disabled create button. |
| No matches | Preserve search and facets, identify the constraint and offer a narrow reset. Never infer an empty collection from a failed read. |
| Partially available, offline, stale or deferred | Mark affected items and last known time or local-only state. Preserve authorized usable content and offer a safe retry, queue or reconnect path. |
| Validation or correctable business refusal | Point to the affected value, explain the accepted condition and keep the rest of the work. Recalculate dependent limits or price before retry. |
| Authentication expired, denied or removed | Offer a safe sign-in return, request-access or alternate route according to policy. Protect private content, including cached previews, after access changes. |
| Version conflict | Show the affected object and differing version. Preserve the draft where allowed. Offer compare, merge, copy, reload or explicit overwrite only under the real contract. |
| Transport failure or timeout | Separate a failed read, a confirmed rejected write and an unknown write. Retry the read, correct the rejection or reconcile the original operation. Do not blindly resubmit a commitment. |
| Canceled, expired, interrupted or superseded | Distinguish work never started, canceled by the owner, still running elsewhere or replaced by a newer intent. State what remains and give an appropriate next step. |
| Confirmed success | Show what changed, where it lives and whether further processing remains. Make the next likely task or permitted undo easy to reach. Verify return, refresh and related views. |

Model simultaneous conditions where they can really coexist. “Saved previous revision, newer edits unsaved” is more accurate than a single success flag. A region can contain useful data and a failed refresh. For mutually exclusive conditions encode one outcome and its payload. Use [state ownership](frontend-engineering.md#state-by-lifetime) to keep these distinctions true.

## Control behavior

Start with native elements, visible labels and the adopted design system's documented behavior. For richer controls inspect the actual [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) pattern, then test the installed implementation. ARIA describes semantics. It does not implement keyboard handling.

| Decision | Required behavior to inspect |
|---|---|
| Navigate or invoke | Use a real link for destinations and a button for a command. Preserve modified clicks, link targets and history. Name icon buttons from the action. Keep nested independent actions separately operable. |
| Expose options or change content | Use disclosure for extra in-place content, [tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) for peer panels and navigation for destinations. Expose expanded, selected or current state correctly. For tabs with latency prefer manual activation so arrow exploration does not fire a series of slow loads. |
| Choose, toggle or suggest | Use radios for one of a small set, checkboxes for independent selections and a switch for an immediate setting when appropriate. Use a native select for simple options. In a [combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) distinguish typed text, active option and committed value. Check arrows, Enter, Escape, dismissal, editing keys and late suggestions after close. |
| Table or [interactive grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) | Prefer native headings, headers, caption and explicit sort buttons for reading. Communicate sorted column and direction. Use a grid only when managed cell focus and keyboard navigation benefit the task. Verify arrow traversal, edit exit, Tab out, virtualization, selection and restoration after sort. |
| Overlay or dedicated route | A short blocking decision may need a modal. Use a nonmodal disclosure for supplementary detail, a durable route for long or linkable work. In a [modal dialog](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) verify name, appropriate initial focus, contained Tab order, inert background, deliberate dismissal and visible return. For layered overlays dismiss the topmost first. Never strand focus behind the overlay. |
| Gesture, tooltip or shortcut | Supply discoverable equivalent controls, a single-pointer alternative to nonessential dragging and keyboard access. Keep critical hints available on touch. Test hover/focus content for dismissal, movement onto the content and persistence. Respect browser and assistive shortcuts. |

Keep [focus distinct from selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/). A selected row can remain selected while focus visits its actions. When that row disappears, restore focus by stable identity, next available item or a visible empty-state action. Async completion must not steal focus after the user moved elsewhere.

## Forms and authentication

Use persistent labels, instructions and examples where they prevent errors, grouped related fields, suitable types, `inputmode`, `autocomplete` and accessible required indicators. Preserve leading zeros in identifiers. Accept realistic names and addresses. Let people paste, autofill and use password managers, alternative methods and accessible recovery consistent with [accessible authentication](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html). Avoid splitting one code across fields if paste, correction or screen reading breaks.

Validate at a useful point such as completion or submit. Allow intermediate values and input method editor (IME) composition. Do not send a message on Enter while the user is composing. Test keyboard submit, autofill, paste and server-side errors. Associate specific errors with their fields, set invalid state when established and clear it on resolution. A short form can focus the first error. For longer forms use a [focused error summary](https://design-system.service.gov.uk/components/error-summary/) with links and messages matching inline errors. Reveal hidden sections before moving focus. Preserve safe input after failure.

For risky changes make the affected object, scope and cost visible, offer correction or cancellation where supported and confirm the actual result. During session expiry keep return paths safe and recover only permitted drafts for the same identity. Revalidate time-sensitive facts after returning. Inspect [domain-specific consequences](domain-conventions.md) and [failure tests](quality-recovery.md#inject-the-failure-at-its-owner).
