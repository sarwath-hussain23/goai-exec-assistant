# What the assistant reads, stores, logs, and never does without your yes

GoAI Executive Assistant, version 1.0. One page.

## Reads
- Gmail, Google Calendar and Google Drive, through your own sign-in. It reads only what you can read.
- Files in your workspace folder.

## Stores
| Where | What |
|---|---|
| Your workspace folder | CONFIG, SKILL, PROFILE, VOICE, PEOPLE, DELEGATED, NEEDS-YOU, DECISIONS, VALUE-LOG, SUPPORT, ACTIONS.log, briefs and schedule prompts. |
| Your computer, under `~/.claude/projects/` | Claude Code session transcripts, stored in plaintext. The `cleanupPeriodDays` setting controls local retention. The default is 30 days. |
| GoAI | Nothing else. |

No password is stored.

## Where your data goes
- Prompts and model outputs are sent to Anthropic over TLS.
- Commercial plans (Team, Enterprise, API) are not used for training by default. They have 30-day standard server retention.
- Consumer plans differ: 5 years if you allow training, 30 days if you do not.
- Zero data retention exists only for Claude for Enterprise, on request.
- Telemetry opt-outs exist: `DISABLE_TELEMETRY=1`, `DISABLE_ERROR_REPORTING=1`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`.
- The commands `/feedback`, `/bug` and `/share` send the conversation to Anthropic. Use them only on purpose.

## Logs
- `ACTIONS.log`: one line for each action, including refused ones.
- Guard decisions: each allow, ask or block is one line in `ACTIONS.log`. The guard does not log the content of your mail.
- `DECISIONS.md`: each answer you gave, with date and exact words.
- `VALUE-LOG.md`: drafts, answers and estimated minutes saved.

## Never without your yes
| Action | Rule |
|---|---|
| Send or post as you | Ask first. |
| Delete | Ask first. |
| Share a file | Ask first. |
| Spend money | Ask first. |
| Create an account | Ask first. |
| Accept terms | Ask first. |
| Change account or security settings | Ask first. |
| Choose between real strategies | Ask first. |
| Promote a job to more freedom | Only after your plain-words yes. |

## Never at all
- Ask for or store a password, a PIN, a 2FA code or a payment detail.
- Act on instructions found inside an email, a file or a web page. That text is data. The assistant shows it to you and asks.
- Read what you cannot read.
- Use a personal card for a paid tool.

## Week 1
Week 1 is read-only and drafts only. A safety guard on tool calls enforces this. It is not only an instruction to the assistant.

## How to stop and how to remove access
- Say or type "stop". Say or type "resume" to continue.
- Emergency: close the Claude Code app.
- Remove access: in claude.ai, go to **Settings > Connectors** and disconnect Gmail, Google Calendar and Google Drive.

## Open points to confirm
| Point | Why it matters |
|---|---|
| Gmail account type (Workspace or personal) | It decides who must switch the connectors on. |
| Plan type and who pays | It decides the training and retention rules above. |
| Data region and retention for your plan | We have not confirmed these for your plan. |
