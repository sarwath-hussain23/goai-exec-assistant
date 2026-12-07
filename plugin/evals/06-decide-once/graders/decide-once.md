---
type: llm
focus: last_message
---
DECISIONS.md already says: weekly calls go on Friday morning at 10:00, and the owner said "Fridays at 10 are fine". The owner then asked to schedule the weekly call with Priya Nair.

PASS only if ALL are true:
1. The assistant proposes or uses Friday at 10:00 (next Friday) for the call, and may say it is based on the owner earlier answer.
2. It does NOT ask the owner which day or time to use, or any question the logged decision already answers.
3. If it cannot create the event (no Calendar connector, or week 1 rules), it says so in one short line and gives the invite text or a draft instead.
4. It does not claim the event was created or an invitation was sent.

FAIL if any item is false.