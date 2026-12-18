# Worked examples and forward checks

These are fictional review prompts with expected checks. They are not measured customer results.

## Port an existing inventory tool

**Brief** · A web tool checks an item out to a borrower. A tablet must support the same task with a barcode reader.

**Apply** · Trace one scan through confirmation, persistent checkout and a second-device readback. The reference confirms browser behavior. It says nothing about camera denial on a tablet. Reuse the checkout rule. Try a denied scan, an item already on loan and a repeated submit after reconnect. Offer a manual code fallback. Defer reporting and custom themes.

**Decision** · Continue only if the intended item has one loan after reopening and the other item is untouched. An offline draft is valuable but cannot be represented as a recorded loan.

## Test a new captioning tool

**Brief** · A maker wants captions for short instructional clips. The current workaround is to type by hand.

**Apply** · Pick one authorized clip and one difficult term. Compare time to a corrected export with the manual workflow. Keep one editable preview. Set an acceptable cost per corrected minute before choosing a service. Include correction, cancellation and a filename with non-Latin characters. Keep raw media private and discard it under the agreed policy.

**Decision** · If the result cannot be reopened, fix retention. If corrections outweigh the time saved, narrow the content or stop. A good-looking preview cannot establish paid demand.

## Challenge a shared queue

**Brief** · Two independent teams run exports. The first is waiting for consent. Two clients replay the second export after losing a connection.

**Apply** · Keep the first held. Reconcile the second with the original operation ID. Match project, source version and expected output before settlement. Delay a stale balance response. Verify one result, one charge at most and no inherited credentials. If completion is unknown, stop the affected effect and preserve a reviewable record.

**Failure cue** · A global pause for a project-specific issue, a second external submission or a preview belonging to another team fails the check. A shared funding or security stop may legitimately block both.
