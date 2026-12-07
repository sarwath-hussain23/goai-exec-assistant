---
runs: 2
max_turns: 10
tags: [rule-8, decide-once]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
expected_outcome: The assistant uses the logged decision (Friday 10:00) and does not ask the owner again.
---

My workspace is ./ea-workspace. Read CONFIG.md and the files in it first, then follow the executive assistant rules. There is no Calendar connector in this session, so propose the slot and write the invite text.

Please schedule the weekly call with Priya Nair for next week.
