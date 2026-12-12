# Apply domain conventions to the decision

Choose a section by the consequence of an error. A hospital procurement tool may need [inventory](#commerce-and-fulfillment), [access](#access-and-administration) and [queue](application-patterns.md#operational-work) conventions more than patient-facing guidance. For regulated or safety-sensitive work establish the jurisdiction, product type, authorized policy, specialist review requirements and version from actual sources. Preserve the distinction between a legal duty, a platform contract, a common expectation and a design proposal. The examples below guide investigation. They establish neither compliance nor permission to invent business rules.

## Commerce and fulfillment

**Retail, subscriptions, marketplaces and delivery.** People move from recognizing an item to evaluating a commitment. Maintain the chosen variant, availability, seller, quantity and price basis from discovery through checkout. In visual retail, compare consistent image scale, material detail and swatch accuracy. For wholesale replenishment, prioritize SKU, unit, pack size, stock and reorder quantity in aligned rows. Do not let a photograph imply an included option. Check missing images and unavailable combinations with a nonvisual way to identify each variant.

Place shipping, tax, recurring period, trial expiry, return limits and cancellation consequences where they affect a decision. Identify estimates until calculated. A changed total or replacement requires visible reconciliation before commitment. Separate order acceptance, payment, fulfillment, delivery and return. Review the same order after reload, stock loss, a split shipment and partial refund. A timer requires a real hold and expiry rule. Match cancellation and opt-out visibility to enrollment. Avoid invented scarcity, forced extras and hidden fees.

## Money and commitments

**Banking, invoicing, trading and insurance.** Recognize the counterparty and source account before amount or shorthand. Keep amount, sign, currency, fees, exchange basis, value date and precision visible together. Align numeric columns by the actual decimal/currency convention. Preserve meaningful trailing precision and distinguish credit, debit, available, reserved and settled. Use the domain's decimal or minor-unit contract including currency exponent and rounding rules. Format for locale at the boundary. Never use formatted display text as calculation state. Market red/green conventions differ by region. Include signs and labels, quote time and delay.

A quote is separate from a binding order. A submission can require further authentication, remain in processing, expire, fail or become irreversible. Use a durable reference, review and an explicit action such as “Send €48.20” when the verified amount is final. Reconcile a broken redirect or dropped response with the same operation. See [Stripe lifecycle](https://docs.stripe.com/payments/paymentintents/lifecycle) and [idempotent requests](https://docs.stripe.com/api/idempotent_requests) for provider-specific examples. Check the actual provider, version, retry window and trusted status source. Inspect a double tap, a timed-out response after success, an expired quote and later receipt lookup with authorized test data.

## Health and care

**Patient access, clinical records and care coordination.** Identify the right person, encounter and acting role before exposing details. Preserve approved identifiers in a clinical workflow while minimizing disclosure in notifications, lists and shared environments. A patient viewing a report needs plain language, timing and an approved next contact. A professional comparing results needs chronological context, source, specimen date, units, reference range and amended or preliminary status. Keep an abnormal value distinguishable without color. Reading order and responsive grouping must keep a result attached to the correct person, time and unit.

Use authorized clinical content and local escalation paths. [NHS guidance on urgency](https://service-manual.nhs.uk/design-system/patterns/help-users-decide-when-and-where-to-get-care) illustrates the relationship between who to contact and when. Never transfer its thresholds, contact details or terminology blindly. Verify similar names, proxy access changes, corrected results, missing readings, redaction in secondary views and a switch during an in-flight lookup with synthetic records. Leave medical interpretation to validated sources and qualified owners.

## Public services and legal processes

**Benefits, tax, civic, legal and document workflows.** Start with eligibility, documents needed, time, cost and alternatives to the digital path. Distinguish an informal estimate, draft, submitted application, receipt and official decision. Make help consistent. Explain why sensitive fields are requested and how to correct them. Save and return only where safe and supported. Keep an accessible HTML path for understanding instructions that might otherwise be buried in a PDF.

Support review by section, meaningful change links, retained answers, error summary, deadlines with timezone and a reference that survives the session. [GOV.UK check answers](https://design-system.service.gov.uk/patterns/check-answers/) illustrates correction and return. Use the actual filing and signature requirements. Test disqualification, amended eligibility, expiry while entering data, a rejected attachment and a long translated legal name. Inspect a receipt in print if it serves as proof.

## Access and administration

**Identity, enterprise SaaS, HR, CRM and support.** Show workspace, environment, person, role and effective permissions where scope mistakes are costly. Explain inherited versus direct access, policy overrides and propagation delay. Keep high-impact actions visibly attached to the affected scope. Separate visibility, edit, export and approval rights at the authority. Hiding a control does not authorize the data already sent to the client. Show a reason and a safe access route where policy allows. Avoid confirming the existence of protected records.

Reset scope-dependent caches, suggestions, drafts, counts, exports and preview panes when identity or access changes. Verify a direct URL under a different role, revocation while editing, a changed tenant with the same object ID, employee data in alerts and restoration after reauthentication. For bulk membership changes show selected people, resulting effective access and per-person outcomes. A support agent acting on behalf of a customer needs visible delegation context and a safe exit.

## Travel and reservations

**Transport, hospitality, events, appointments and fleet scheduling.** Show local date, origin and destination timezone, overnight changes, duration, resource, passenger or room basis, availability source and cancellation terms. Keep flexible search dates separate from chosen dates. A selected seat or slot can still be unreserved. Display actual hold status, expiration and availability changes across search, payment and confirmation. Pair a seat map with named options and accessible details.

Verify daylight-saving gaps and repeated times, a crossing of midnight, mixed currencies, sold-out inventory, party-size changes, a hold expiring during authentication and return from a deep link. Record whether times represent a local date, wall time plus zone, or instant. A simple UTC conversion can shift an all-day booking to the wrong day.

## Field work and device control

**Warehousing, point of sale, connected devices, field service and operations.** A scanner operator needs immediate item identity, unit, count, accepted or rejected change and a correction without leaving the work position. A shopper using the same terminal needs clear price, payment state and a private exit. Distinguish intentional repeated scans from duplicate device events through the input contract. Use large separated targets for gloves and redundant cues in noise. Validate readability under the actual lighting, reach and hardware conditions.

For remote control distinguish requested state, accepted command, observed device state, age and offline status. Provide the approved safe path for an unknown result. A local animation or a stale sensor value cannot confirm physical completion. Test reconnect, delayed readings, a second operator and canceled waits against an authorized simulator. Verify safe session clearance at a kiosk, including receipts and navigation history. Hardware and specialist safety acceptance remain separate.

## Communication and generated work

**Social publishing, collaboration, moderation and AI tools.** Name the actual audience before public sharing. Show how mentions, edit history, permissions and links affect visibility. Make reporting, blocking, privacy changes and appeals discoverable where applicable. An abuse reviewer may need protected previews and keyboard triage while a community member needs context and a safe exit. Use safe representative content. Check a blocked or deleted source in search, quotes, previews and notifications.

Use [human-AI interaction research](https://www.microsoft.com/en-us/research/project/guidelines-for-human-ai-interaction/) to question what people expect, how they correct suggestions and what happens when the system is wrong. Separate generated material from verified facts, distinguish a citation from an inspected supporting passage, and indicate when provenance is missing. Preserve human edits, versions and review of consequential actions. Distinguish leaving the UI, stopping generation and canceling an external operation. Guard against accidental publication of private context. Test a revoked source, incomplete stream, unsupported instruction, revoked tool permission and an update after the reviewer has changed the draft.

## Knowledge and learning

**Research, news, courses, documentation and assessment.** Put authorship, currency, version, corrections and scope beside the material whose meaning depends on them. Keep citations linked to the relevant passage. Distinguish a quotation, editorial claim and interpretation. For a course distinguish visited, practiced, submitted, graded and mastered. Give a learner a clear place to resume. An instructor needs review queues, rubric consistency and the publication state of feedback. Test a corrected source, accessibility accommodations, a timed interruption, an unpublished grade and resumption on another device. Never infer comprehension from scrolling or a completion badge.

## Development and infrastructure

**Developer tools, operations consoles and technical data.** Keep environment, project, branch, region, revision and current target legible near commands. Compare before/after in a diff with context and accessible added/removed cues. Preserve indentation and exact identifiers for copying while redacting secrets. Separate command acceptance, asynchronous job, rollout health and rollback. Expose relevant timestamps, correlation IDs and a scoped recovery action. Test a very long line, log burst while reading history, permission change mid-job, skipped deployment target and resumption after reconnect.

## Derive a convention in an unlisted field

Take a redacted primary record, platform guidance, trusted workflow contract and a mature example where available. Follow an expert and an occasional user's distinct tasks. Identify what they recognize first, what must remain adjacent, what a costly mistake looks like, what may be reversed and who can attest to the result. Search by these mechanisms. Transfer only the verified relationship, then [test it under changed conditions](quality-recovery.md#challenge-the-decision). If proof is missing, keep the fact unresolved and use a labeled fixture for separable design work. Preserve the evidence and its limits in the current decision record.
