---
name: rtp-resume-work
description: "Review or design resumable tasks, shared queues and result retrieval when the UI can close or a worker can fail."
---

# Recover interrupted work without repeating effects

1. Trace submit, durable claim, dispatch, external acknowledgement, result storage and readback. Mark which component owns progress at each boundary.
2. Bind the operation to an authorized project, task, input revision, scope and unique attempt. Recheck authority before dispatch and settlement. Expired, superseded or cancelled work cannot silently resume.
3. Distinguish a known failure before dispatch from unknown completion. Reconcile the original receipt before retrying. Never repeat a paid or irreversible effect on timeout. Resume only a safe unfinished step within its retry budget.
4. Check client exit, competing consumers, late result, restart and a second eligible project. A held project must not consume the other project’s permission. Closing a screen is different from cancelling a job.

**Deliver** a state and ownership trace, the first unsafe boundary and a recovery check with before and after effect counts.

**Source cues** · *I Built My Own Higgsfield with Claude Code (Open Source)*, 29:55–35:45, 41:43–48:58, 61:58–64:24. The procedure and acceptance checks are adaptations. Reference material grants no permission to act.
