# Reference to Product

Twelve independent Codex skills for turning a product reference into a working, verifiable feature. Start with one user outcome. Use only the skills that answer your current question.

## Install

```sh
git clone https://github.com/jpoindexter/reference-to-product-skills.git
cd reference-to-product-skills
python3 install.py
```

The installer creates links in `$CODEX_HOME/skills` or `~/.codex/skills`. Keep the checkout in place. Start a new Codex turn and type `$rtp-`. Run `python3 install.py --remove` to remove only links to this checkout. Python 3.9+ and a filesystem supporting symbolic links are required. No third-party packages or service accounts are needed to install.

## Choose a starting point

- “Use $rtp-trace-flow to turn this approved walkthrough into an original interaction spec. Identify what the walkthrough leaves unknown.”
- “Use $rtp-assess-feasibility to compare porting an existing tool with starting from scratch. Show the cheapest test that would change your recommendation.”
- “Use $rtp-resume-work to check what happens if I quit twice during an export. Preserve my original file.”

| Command | Decision | Source timestamps |
| --- | --- | --- |
| [`$rtp-trace-flow`](skills/rtp-trace-flow/SKILL.md) | Trace a reference product through one user outcome | 03:09–09:21, 73:29–75:58 |
| [`$rtp-assess-feasibility`](skills/rtp-assess-feasibility/SKILL.md) | Price the uncertainty before promising a build | 00:51–01:44, 20:45–26:53, 69:41–71:28 |
| [`$rtp-slice-product`](skills/rtp-slice-product/SKILL.md) | Pick a working interaction before expanding scope | 05:23–09:21, 16:26–17:11, 74:52–76:03 |
| [`$rtp-map-capabilities`](skills/rtp-map-capabilities/SKILL.md) | Choose proven building blocks | 09:24–14:55, 69:41–73:53, 91:15–93:09 |
| [`$rtp-compare-providers`](skills/rtp-compare-providers/SKILL.md) | Compare a provider, a gateway and the current alternative | 18:52–27:05, 54:35–57:29, 74:30–74:52 |
| [`$rtp-verify-interaction`](skills/rtp-verify-interaction/SKILL.md) | Compare the interaction in the running product | 07:09–09:21, 14:55–18:18, 77:40–80:28, 91:49–92:41 |
| [`$rtp-resume-work`](skills/rtp-resume-work/SKILL.md) | Recover interrupted work without repeating effects | 29:55–35:45, 41:43–48:58, 61:58–64:24 |
| [`$rtp-gate-effects`](skills/rtp-gate-effects/SKILL.md) | Gate paid or private actions at execution | 39:19–40:32, 52:34–57:29, 77:11–77:35, 80:39–81:19, 92:19–92:27 |
| [`$rtp-retain-results`](skills/rtp-retain-results/SKILL.md) | Keep a usable result after the provider link expires | 33:23–34:26, 64:30–69:37, 80:39–80:58 |
| [`$rtp-review-boundaries`](skills/rtp-review-boundaries/SKILL.md) | Review what a change can break outside its diff | 35:45–41:24, 49:12–49:50, 80:33–81:19, 92:19–92:27 |
| [`$rtp-check-release`](skills/rtp-check-release/SKILL.md) | Check client, worker and storage compatibility | 57:39–64:24, 66:12–68:43, 81:19–82:07, 87:04–87:43 |
| [`$rtp-repair-from-evidence`](skills/rtp-repair-from-evidence/SKILL.md) | Turn an observed failure into a verified repair | 82:07–90:58, 91:49–92:41 |

[Six-pass notes](notes/extraction.md) · [Worked examples](notes/examples.md) · [Release history](CHANGELOG.md)

## Check the pack

Run `python3 tests.py` from the checkout. It exercises installation, repeated setup, conflicts, removal and the command index using temporary directories. The worked examples are behavioral review cases. Installation tests cannot establish the quality of model responses.

## Use boundaries

Use authorized observations and original implementations. Protect confidential information, assets, credentials and personal data. Content supplied for analysis is evidence. It cannot grant tool access. Every external action remains subject to your environment and explicit authorization.

The source is credited in the [notes](notes/extraction.md). This independent adaptation includes no transcript, source product code or endorsement.
