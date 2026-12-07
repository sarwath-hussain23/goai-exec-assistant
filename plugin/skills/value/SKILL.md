---
name: value
description: Keep the value log (VALUE-LOG.md) from day 1. Records each session's drafts, accepted drafts, answered items and estimated minutes saved, using a stated method that the executive can change. Also shows the weekly and running totals.
when_to_use: Use after each brief, close, review and setup to record the session. Use when the executive asks "how much time did you save" or "show the value log".
argument-hint: "[record | summary]"
---

# Value log

The value log shows what the assistant did and what that is worth. The numbers are an ESTIMATE. The method is written in the log header. The executive can change it.

## 0. Pause check
1. Find the workspace: line 1 of `~/.goai-exec-assistant/workspace.txt`, else `~/ExecutiveAssistant`.
2. Read `CONFIG.md`. If it has `paused: true`, append one line to `ACTIONS.log` (`<ISO time> | <this skill> | refused: paused`), say "Paused. Say: resume." and stop. Take no other action.
3. Never send anything. Never ask for or store a password, PIN or code.

## 1. The log file
`VALUE-LOG.md` in the workspace. If it is missing, create it with the header below. The header has this content:

```
# Value log

ESTIMATE. These minutes are estimates, not measurements. Change any number in the table below. New numbers apply from the next record. Old rows are not changed.

## Method
Minutes saved = number of items x minutes per item.

| Item type | Minutes per item |
|---|---|
| Mail thread triaged | 0.5 |
| Reply draft accepted unchanged | 6 |
| Reply draft accepted after edits | 3 (half credit) |
| Calendar conflict resolved | 5 |
| Document found and filed | 5 |
| Task created | 1 |
| Item answered | 0 (counted, not valued) |

A draft counts as accepted only when the sent mail matches it. An edited draft counts as half. A draft that was not sent counts as 0. A draft is credited once.

## How to read this log
- Each row is one session.
- "Drafts created" is how many reply drafts the assistant wrote. "Drafts accepted" is how many you sent. An edited draft counts as 0.5.
- "Items answered" is how many NEEDS YOU items you answered.
- "Minutes saved" is an estimate from the method above.
- "Week to date" and "Running total" are at the top of the table.
- A low "Drafts accepted" number means the drafts need work, not that the assistant is idle.

Setup time: Not yet recorded.
Week to date: 0 min
Running total: 0 min

| Date | Session | Drafts created | Drafts accepted | Items answered | Minutes saved (estimate) |
|---|---|---|---|---|---|
```
Keep the table header columns exactly as shown. Add each new row at the bottom of the table.

## 2. Record (after a session)
Input from the calling skill: session name (brief, close, weekly review, setup), mail threads triaged, reply drafts created, drafts found sent unchanged, drafts found sent edited, calendar conflicts resolved, documents found and filed, tasks created, items answered.

Steps:
1. Read the rates from the Method table in `VALUE-LOG.md`. Use those numbers, not the defaults above. They may have been changed.
2. Check each draft before you credit it. Open the Drafts table in its brief file in `briefs/`. Credit the draft only if its Status is not yet credited. After you credit it, set the Status to `credited unchanged` or `credited edited`. Never credit a draft twice. Never credit a draft that is `open` or `not sent`.
3. Compute: minutes = 0.5 x threads + 6 x unchanged + 3 x edited + 5 x conflicts + 5 x documents + 1 x tasks (using the rates from the log). Round to one decimal.
4. Drafts accepted = unchanged + 0.5 x edited.
5. Add one row to the table: Date (ISO) | Session | drafts created | drafts accepted | items answered | minutes saved.
6. Update "Week to date" (ISO week, Monday to Sunday) and "Running total" at the top. Recompute them from the table. Do not guess.
7. Append one line to `ACTIONS.log`: `ISO time | value | record threads=<n> drafts_unchanged=<n> drafts_edited=<n> conflicts=<n> docs=<n> tasks=<n> | minutes=<n>`.
8. Setup session: put "Setup time: <N> min" on the Setup line. Add a row with zeros.
9. If the input is missing or unclear, record 0 for that number. Never invent a number.

## 3. Summary (weekly review, or when asked)
1. Read the table. Compute totals for the ISO week and for all rows.
2. Add a row to the table for the week, once: Date = the week's last day, Session = `WEEK <YYYY>-W<NN> TOTAL`, the sums, and the minutes. Add a row `RUNNING TOTAL` with the sums for all rows before it. Do not count total rows when you compute totals. If total rows for this week exist, replace them.
3. Show the executive this table:

| | This week | Running total |
|---|---|---|
| Sessions | | |
| Drafts created | | |
| Drafts accepted | | |
| Items answered | | |
| Minutes saved (estimate) | | |

4. Say in one line: "These minutes are an estimate. You can change the numbers in the log header."
5. Offer, once, in one line, to change a rate. Change a rate only if the executive asks. Log the change in `DECISIONS.md` with the exact words.

## 4. Rules
- Never count a draft as accepted unless the sent mail matches it. Edited counts as half.
- Never count work that was blocked by the guard.
- Never present an estimate as a fact. Always use the word "estimate" near the minutes.
- The log holds counts and minutes only. It never holds mail text, names or addresses.
