# GoAI Executive Assistant (for GoAI staff)

A Claude Code plugin. It gives a non-technical executive an assistant for Gmail, Google Calendar and Google Drive.

- Product: `plugin/`. Marketplace: `.claude-plugin/marketplace.json` (name `goai`).
- Install: `/plugin marketplace add <path-or-repo>`, then `/plugin install goai-exec-assistant@goai`.
- First run: `/goai-exec-assistant:setup`. It takes about 30 minutes.
- The executive must first connect Gmail, Google Calendar and Google Drive in claude.ai Settings > Connectors. The plugin cannot do this for them.
- The plugin cannot create scheduled tasks. Setup helps the executive create two in the Claude desktop app. The computer must be on and the app open.
- Client files live in the executive's workspace folder (default `~/ExecutiveAssistant`), never in `plugin/`.
- Week 1 is read-only and drafts only. The guard hook in `plugin/hooks/guard.py` enforces it.
- Run the tests with `python3 -m unittest discover plugin/tests`. Do not run the eval suite without approval: it makes billed model calls.
- Docs for the executive are in `docs/`: MANUAL, TRUST-SHEET, INTAKE-CARD, WELCOME-NOTE.
