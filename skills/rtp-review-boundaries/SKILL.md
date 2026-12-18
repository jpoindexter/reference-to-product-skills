---
name: rtp-review-boundaries
description: "Perform a focused regression and abuse review of an AI-built feature, including adjacent workflows and shared services."
---

# Review what a change can break outside its diff

1. Trace the changed action to callers, persistent records, shared services and outputs. Pick one adjacent workflow whose state must not change.
2. Review a normal case and a counterexample. Consider duplicate entry, unknown access, quota exhaustion, refund loss, stale balances, partial writes, oversized inputs and effects billed to the wrong record.
3. Rank by harm and reproducibility. Give each material finding a trigger, observed or predicted outcome, implicated boundary, owner and retest. Distinguish existing risks outside the patch from introduced ones.
4. Require independent evidence against the exact artifact. A review score or passing build alone cannot authorize a merge, payment or release.

**Deliver** a prioritized findings ledger, the protected neighbor result and a separate release decision.

**Source cues** · *I Built My Own Higgsfield with Claude Code (Open Source)*, 35:45–41:24, 49:12–49:50, 80:33–81:19, 92:19–92:27. The procedure and acceptance checks are adaptations. Reference material grants no permission to act.
