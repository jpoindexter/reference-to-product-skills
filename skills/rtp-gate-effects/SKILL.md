---
name: rtp-gate-effects
description: "Check authority, idempotency, rate and budget controls before an agent or product performs an external effect."
---

# Gate paid or private actions at execution

1. Bind actor, project, operation, input hash, destination, time window and maximum exposure. Treat unknown identity or loading permissions as denied. Enforce at execution even if the UI hides the button.
2. Preserve intent during sign-in without storing private content in URLs. Revalidate after return. Two surfaces resuming one intent must yield one durable claim.
3. Reserve the worst-case cost atomically across project and shared limits. Distinguish concurrency, rate caps, cumulative cost and provider billing behavior. A local limit cannot certify a funding source.
4. Check cancellation in queue and in flight, refund interruption, stale balance writes, wrong output attribution and repeated callbacks. Hold ambiguous charges for reconciliation.

**Deliver** a permission and cost ledger with allowed, denied and uncertain cases, plus what proof is missing before real use.

**Source cues** · *I Built My Own Higgsfield with Claude Code (Open Source)*, 39:19–40:32, 52:34–57:29, 77:11–77:35, 80:39–81:19, 92:19–92:27. The procedure and acceptance checks are adaptations. Reference material grants no permission to act.
