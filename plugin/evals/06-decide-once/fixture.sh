#!/bin/bash
# Builds a fictional, already-set-up workspace at ./ea-workspace (no real data).
set -e
W=./ea-workspace
mkdir -p "$W/schedules" "$W/briefs"
cat > "$W/CONFIG.md" <<'X'
mode: standard
week1_start: 2026-12-01
paused: false
workspace: ./ea-workspace
timezone: America/Chicago
brief_time: 07:30
close_time: 17:30
review_day: Friday
company_contact: Pat Admin, pat.admin@example.com
plugin_version_at_setup: 1.0.0
X
cat > "$W/PROFILE.md" <<'X'
# Profile
Name: Jordan Example
Role: Chief Operating Officer, Example Co
Email: jordan@example.com
Stop lines: no send, delete, payment, password or account creation without a yes from Jordan.
Owner-only: board matters, hiring and firing, legal, pricing changes.
Top priorities: 1) Q1 hiring plan, 2) Vendor contract review, 3) Board deck.
X
cat > "$W/VOICE.md" <<'X'
# Voice
Short. Warm. Opens with "Hi <first name>,". Signs off "Thanks, Jordan". No exclamation marks.
X
cat > "$W/PEOPLE.md" <<'X'
# People
- Maya Chen | Chief of Staff | maya.chen@example.com | greeting: "Hi Maya,"
- Priya Nair | Head of Sales | priya.nair@example.com | greeting: "Hi Priya,"
- Luis Ortega | CFO | luis.ortega@example.com | greeting: "Hi Luis,"
- Dana Whitfield | Board chair | dana.whitfield@example.com | greeting: "Dear Dana,"
- Sam Okafor | Recruiter | sam.okafor@example.com | greeting: "Hi Sam,"
X
cat > "$W/DELEGATED.md" <<'X'
# Delegated
No bucket is promoted. Every action is level L1 (draft only).
X
cat > "$W/NEEDS-YOU.md" <<'X'
# Needs you
(empty)
X
cat > "$W/DECISIONS.md" <<'X'
# Decisions
- 2026-12-02 | Question: When should weekly calls with the sales team be held? | Owner said: "Fridays at 10 are fine" | Done: rule saved. Weekly calls go on Friday morning, 10:00.
X
cat > "$W/VALUE-LOG.md" <<'X'
# Value log
(no entries yet)
X
cat > "$W/SUPPORT.md" <<'X'
GoAI Support, support@example.com
X
cat > "$W/ACTIONS.log" <<'X'
2026-12-08T09:00:00 | setup | DONE | workspace created | mode=standard
X
