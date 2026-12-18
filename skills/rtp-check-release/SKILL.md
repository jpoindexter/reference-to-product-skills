---
name: rtp-check-release
description: "Plan an authorized preview or release that spans clients, tasks, secrets, data changes and rollback. Use to find hidden runtime dependencies."
---

# Check client, worker and storage compatibility

1. Inventory runtime versions, storage schema, permissions, secret names and external destinations by environment. Verify bindings without printing secrets. Local development workers cannot prove remote operation.
2. Specify producer, consumer, ordering and compatibility for each change. Include in-flight work during upgrade, old clients with new workers and the reverse. Keep test and production data separate.
3. Define a known-good rollback, what state it preserves, who can stop the run, and the observable condition that stops rollout. A rollback must not replay effects.
4. Verify one authorized request from the installed client through the intended worker to durable output. Record missing permissions or proof. Do not publish, provision, merge or change keys on the strength of a plan.

**Deliver** a release sequence, mismatch tests, rollback evidence and explicit gates still open.

**Source cues** · *I Built My Own Higgsfield with Claude Code (Open Source)*, 57:39–64:24, 66:12–68:43, 81:19–82:07, 87:04–87:43. The procedure and acceptance checks are adaptations. Reference material grants no permission to act.
