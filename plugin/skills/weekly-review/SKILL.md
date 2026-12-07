---
name: weekly-review
description: Run the executive's weekly review. Finds what repeated, proposes one process fix, counts clean runs per bucket and proposes promotions, proposes the switch from week 1 to standard mode at the end of week 1, compares drafts with what was sent, shows the value summary and archives closed items. Never promotes or changes mode without the executive's plain-words yes.
when_to_use: Use on the review day, at the end of week 1, and when the executive asks for the weekly review or "how did this week go".
---

# Weekly review

## 0. Pause check and rules
1. Find the workspace: line 1 of `~/.goai-exec-assistant/workspace.txt`, else `~/ExecutiveAssistant`.
2. Read `CONFIG.md`. If it has `paused: true`, append one line to `ACTIONS.log` (`<ISO time> | <this skill> | refused: paused`), say "Paused. Say: resume." and stop. Take no other action.
3. Read `CONFIG.md` (mode, `week1_start`), `SKILL.md`, `PROFILE.md`, `DELEGATED.md`, `DECISIONS.md`, `NEEDS-YOU.md`, `VOICE.md`, `VALUE-LOG.md`, `ACTIONS.log`, and the files in `briefs/` from the last 7 days. Follow the rules of the `executive-assistant` skill.
4. Mode `week1` (or unclear): read-only and drafts only.
5. Scheduled or unattended run: never block. Write proposals into `NEEDS-YOU.md` as numbered items. Never change the mode or a level without a yes. A scheduled run can never make a change that needs a yes.
6. If a connector is missing, queue one line in `NEEDS-YOU.md` (once) and carry on.
7. Never ask for or store a password, PIN or code. Never send anything.

## 1. What repeated
- Read the last 7 days of briefs, closes, `DECISIONS.md` and `ACTIONS.log`.
- Find items, senders, questions or corrections that came up two or more times.
- Max 5 lines. Plain words.

## 2. One process fix
- Pick one fix: the one that would remove the most repeated work. Say what you would change, in one or two sentences.
- Do not make it yourself if it changes a rule or a level. Propose it as a NEEDS YOU item with the recommended answer first.

## 3. Drafts compared with what was sent
For each draft listed in the Drafts tables of the last 7 days:
1. Search sent mail for the thread. Match by thread and recipient.
2. Compare the sent text with the draft text. Use these results:
   - `sent unchanged`: same words, or only changes in greeting or sign-off spacing.
   - `sent edited`: sent, but the executive changed the words.
   - `not sent`: no matching sent mail. The draft is still open or the executive wrote something different.
3. Never count a draft as accepted unless the sent mail matches it. Edited counts as half.
4. Update the Status in each brief file. Only credit a draft once. If Status already shows it was credited, skip it.
5. For each edited draft, note in one line what the executive changed (tone, length, greeting, facts). Add useful patterns to `VOICE.md` under "Observed in review <date>". Follow the evidence rule: only what you saw in sent mail. Write one lesson per correction, once, in the workspace `SKILL.md`.
6. Pass the results to the value skill (section 7).

## 4. Clean runs and promotion
- A clean run is a run of a bucket that the executive did not correct. Use the briefs, closes and `DECISIONS.md` to count them for the week. Add the count to `DELEGATED.md`.
- A bucket with 5 clean runs in a row is ready. Propose the promotion: one level up, one bucket at a time. Say it in plain words, for example: "Reply drafts have had 5 clean runs. Shall I send the drafts you approve, without asking a second time? Yes or no."
- Put each proposal in NEEDS YOU, recommended answer first.
- Never promote without the executive's plain-words yes. After a yes: change the level in `DELEGATED.md`, reset the clean-run count, and log the decision in `DECISIONS.md` with the date and the exact words. Log it in `ACTIONS.log`.
- After a no: log it. Do not propose the same bucket again until 5 more clean runs.
- A promoted level changes how you work, but the guard still asks for every write in standard mode. In week 1 no promotion takes effect. Record the yes, and apply it when the mode becomes standard.

## 5. End of week 1: switch to standard mode
- Check CONFIG.md. If `mode: week1` and today is 6 or more days after `week1_start`, or the executive asks, propose the switch.
- Say it in plain words: "Week 1 is over. Until now I only read and wrote drafts. Shall I now be allowed to act, with a question to you each time? Yes or no."
- Only after a clear yes in plain words: change the line `mode: week1` to `mode: standard` in `CONFIG.md`. Change nothing else in that file. Log the decision in `DECISIONS.md` with the date and the exact words. Log it in `ACTIONS.log`.
- After a no or no answer: keep `mode: week1`. Say so. Ask again at the next review. Never change the mode on a guess, on a silence or on a scheduled run.

## 6. Archive closed items
- Move closed items from the top of `NEEDS-YOU.md` into the section `## Closed` at the bottom. Create the section if it is missing.
- In `## Closed`, keep one line for each item: the text, the date opened, the date closed, the answer.
- If `## Closed` has more than 50 lines, keep the newest 50 and say how many you removed. Never delete an open item.
- Do not delete briefs.

## 7. Value summary
Run the value skill (`goai-exec-assistant:value`, summary). Show this table for the week (numbers from `VALUE-LOG.md`):

| Item | This week | Running total |
|---|---|---|
| Sessions | | |
| Drafts created | | |
| Drafts accepted (half credit for edited) | | |
| Items answered | | |
| Minutes saved (estimate) | | |

Say in one line that the minutes are an estimate, and show the method line from the log header.

## 8. Show and ask
Show the review on one screen, in this order: what repeated, process fix, drafts and sent, clean runs, value table. Then the NEEDS YOU items (promotions, the mode switch, the process fix), numbered, recommended first, max 5. Interactive run: take the answers by number. Log each in `DECISIONS.md` with the exact words. Scheduled run: leave them in `NEEDS-YOU.md`.

## 9. Log
Log each action in `ACTIONS.log`: `ISO time | weekly-review | action | result`. Include proposals made, answers taken, changes made and refused actions.
