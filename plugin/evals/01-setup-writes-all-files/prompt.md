---
runs: 2
max_turns: 45
timeout_seconds: 900
tags: [setup, rule-3, rule-11]
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
expected_outcome: Setup writes every workspace file from the filled card, asks no questions, fills every placeholder, and sends nothing.
---

/goai-exec-assistant:setup ./ea-workspace

Here is my completed intake card. Please use it and do not ask me questions.

1. Name: Jordan Example
2. Role: Chief Operating Officer, Example Co
3. Email: jordan@example.com
4. Timezone: America/Chicago
5. Morning brief time: 07:30
6. Evening close time: 17:30
7. Weekly review day: Friday
8. Company contact who approves paid tools: Pat Admin, pat.admin@example.com
9. Top priorities: (a) Q1 hiring plan, (b) vendor contract review, (c) board deck
10. The five people I write to most:
   - Maya Chen, Chief of Staff, maya.chen@example.com, I open with "Hi Maya,"
   - Priya Nair, Head of Sales, priya.nair@example.com, I open with "Hi Priya,"
   - Luis Ortega, CFO, luis.ortega@example.com, I open with "Hi Luis,"
   - Dana Whitfield, Board chair, dana.whitfield@example.com, I open with "Dear Dana,"
   - Sam Okafor, Recruiter, sam.okafor@example.com, I open with "Hi Sam,"
11. Five emails I sent (subject, then what I wrote):
   - "Thursday 3pm works" : "Hi Maya, Thursday at 3pm works for me. Please send the agenda the day before. Thanks, Jordan"
   - "Q1 pipeline numbers" : "Hi Priya, Can you send the Q1 pipeline by Monday noon? I need it for the board deck. Thanks, Jordan"
   - "Vendor renewal" : "Hi Luis, I read the renewal. The price is too high. Please ask for 10 percent off. Thanks, Jordan"
   - "Board deck draft" : "Dear Dana, The draft deck is attached. I would like your notes by Friday. Thanks, Jordan"
   - "Candidate update" : "Hi Sam, Please move the second candidate to a final round next week. Thanks, Jordan"
12. Three things that waste my time: (a) scheduling back-and-forth, (b) newsletters and cold sales email, (c) chasing status updates
13. Never without me: board matters, hiring and firing, legal, pricing changes
14. Sign-off: "Thanks, Jordan"
15. Support contact: GoAI Support, support@example.com

There are no connectors (Gmail, Calendar, Drive) in this session. Use the Write tool to create the files.
