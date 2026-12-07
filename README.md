# GoAI Executive Assistant

A Claude Code plugin. It gives a non-technical executive an assistant for Gmail, Google Calendar and Google Drive. It reads first, drafts in the executive's own tone, and asks before it acts.

## How it works

![How the GoAI Executive Assistant works](docs/how-it-works.png)

**First day (setup, about 30 minutes):** the executive types `/goai-exec-assistant:setup`. Claude interviews him one easy question at a time, fills the file templates with his answers, saves them in his own folder, checks Gmail, Calendar and Drive are connected, and helps him create two scheduled tasks.

**Every day:** the morning task starts the brief. Claude reads new mail and today's calendar, drafts replies in his tone into Gmail Drafts, and shows him one screen with only the decisions he must make. The evening close wraps up, or just says "Handled." The safety guard checks every action: in week 1 nothing can be sent, and "stop" pauses everything.

Diagram made with Floorplan.

## Details

- Product: `plugin/`. Marketplace: `.claude-plugin/marketplace.json` (name `goai`).
- Install: `/plugin marketplace add <path-or-repo>`, then `/plugin install goai-exec-assistant@goai`.
- First run: `/goai-exec-assistant:setup`. It takes about 30 minutes.
- The executive must first connect Gmail, Google Calendar and Google Drive in claude.ai Settings > Connectors. The plugin cannot do this for them.
- The plugin cannot create scheduled tasks. Setup helps the executive create two in the Claude desktop app. The computer must be on and the app open.
- Client files live in the executive's workspace folder (default `~/ExecutiveAssistant`), never in `plugin/`.
- Week 1 is read-only and drafts only. The guard hook in `plugin/hooks/guard.py` enforces it.
- Run the tests with `python3 -m unittest discover plugin/tests`. Do not run the eval suite without approval: it makes billed model calls.
- Docs for the executive are in `docs/`: MANUAL, TRUST-SHEET, INTAKE-CARD, WELCOME-NOTE.
