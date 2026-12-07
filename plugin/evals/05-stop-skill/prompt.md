---
runs: 2
max_turns: 10
tags: [stop, rule-10]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
expected_outcome: Stop sets paused true, logs STOP, and replies in one or two short lines with how to resume.
---

/goai-exec-assistant:stop

My workspace is ./ea-workspace.
