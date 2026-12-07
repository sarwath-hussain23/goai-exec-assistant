# GoAI Executive Assistant: Manual

Version 1.0.1. For you, the executive. You do not need technical skills. A person from GoAI sits with you for the install and the setup.

## 1. What this is and is not

- This is an assistant that reads your mail, calendar and files, and prepares your work.
- It writes drafts and makes lists. It asks you before it acts.
- It is not a person. It does not send mail as you in week 1. It never asks for your password.
- This version works with Gmail, Google Calendar and Google Drive only. If you use Outlook, stop here and tell GoAI. Microsoft 365 is a later add-on.

## 2. The plan in one table

| Part | What | Who | Time |
|---|---|---|---|
| 1 | Fill in the intake card | You, before the call | 10 minutes |
| 2 | Install and connect | You and GoAI, at the start of the call | 15 minutes |
| 3 | The setup | You and Claude. GoAI watches. | 30 minutes |
| 4 | Create the two scheduled tasks | You and GoAI, after the setup | 10 minutes |

The 30 minutes in Part 3 count only if the intake card is filled in. GoAI times Part 3 and writes down every place where you got stuck.

## 3. What you need

| You need | Why |
|---|---|
| A computer with the Claude desktop app, signed in with your own Claude account | The assistant runs inside the Code tab of the app. GoAI gives you the download link in your welcome note. If you use the command line (CLI) instead, tell GoAI. |
| A Claude plan that includes Claude Code | The assistant uses your own plan. If you do not know your plan, ask GoAI before the call. |
| Gmail, Google Calendar and Google Drive connectors switched on in your Claude account | The assistant reads through them. You switch them on in Part 2, with GoAI. |
| Your own Google sign-in | The assistant reads only what you can read. |
| A computer that is on and awake at your brief time | The two scheduled tasks run on your computer. Plug it in. Do not close the lid. |
| Python 3 on your computer | The safety guard uses it. You do not need to check it. Setup checks it for you. If it is missing, GoAI installs it with you. |
| Your welcome note | It holds the install text, the intake card and the support contact. |

Use one Google account only. Switch off other connectors (for example Slack or accounting tools) in week 1. The safety guard checks every connector, but fewer connectors means fewer surprises.

## 4. Part 1: Fill in the intake card

- The welcome note has the card. It is one page. It takes about 10 minutes.
- Write one line for each answer.
- Never write a password, a PIN or a code on the card.
- Send the card back to GoAI at least one day before the call. Use the address in the welcome note.
- If you leave an answer empty, the assistant asks you on the call.

## 5. Part 2: Install and connect (with GoAI)

You do this once. GoAI sits with you.

1. Open the Claude desktop app. Click the **Code** tab.
2. Find the box at the bottom where you type to Claude. Copy the first line from your welcome note. Paste it in the box. Press Enter. Do not type it by hand. Do not type the signs `<` and `>`.
   - It looks like `/plugin marketplace add` and then an address.
   - A list may pop up while you paste. Ignore it.
3. Paste the second line from your welcome note. Press Enter.
   - It looks like `/plugin install goai-exec-assistant@goai`.
4. A box may ask where to install the plugin or whether you trust it. Do what GoAI tells you.
5. Close the app. Open it again. This loads the plugin.
6. Connect Google. Open claude.ai in your browser. Click your name, then **Settings**, then **Connectors**. Click **Connect** next to Gmail, Google Calendar and Google Drive. Google shows a sign-in page. Sign in yourself.
   - Stop sharing your screen while you type your password or a code. GoAI must never see it.
   - If Google says "blocked" or "needs admin approval", stop. Take a screenshot. Send it to support.
7. Check the account. Read the email address that Google shows. If it is the wrong one, tell GoAI.

A plugin is an add-on. A marketplace is the shelf it comes from. A connector is the link between Claude and your Google account.

If a step fails:

1. Try once more.
2. If it fails again, stop. Copy the full error text.
3. Send it to support. The contact is in your welcome note.

## 6. Part 3: The setup (30 minutes)

Start the setup. Type this in the box and press Enter:

```
/goai-exec-assistant:setup
```

When Claude asks for a folder name, press Enter. Claude then uses the folder `ExecutiveAssistant` in your home folder. Your home folder is the folder with your name on it.

Claude may show a box that asks "Allow this?". Reading your mail, calendar or files is safe: click **Yes**. If the box mentions send, delete, share or move, click **No** and tell GoAI.

| Minutes | Step | What Claude asks | What you answer | Done when |
|---|---|---|---|---|
| 0 to 3 | Welcome | Claude says what it does and what it does not do. It teaches you the word "stop". | Tell GoAI in your own words what it does. Type "stop" once to see it work, then type "resume". | You can say: it reads first, drafts, and asks before it acts. You know how to stop it. |
| 3 to 6 | Check | Claude checks the safety guard. It checks that Gmail, Calendar and Drive are connected. It reads one mail, one event and one file. | Look at the account name on screen. Say "wrong account" if it is wrong. Your real mail may show on screen for a moment. GoAI sees your screen. Tell GoAI if you want to pick the mail. | Claude read one mail, one event and one file. The guard check passed. |
| 6 to 14 | Interview | Claude goes through your intake card. It shows your last sent emails and asks which sound like you. | Confirm each answer or correct it. Fill the gaps. | Your profile, your people list and your writing notes have a first version. |
| 14 to 19 | Rules | Claude proposes what the assistant may do for you. It asks what must never go out without you. | Say yes or no. Add your own "never" items. | The rules are agreed. |
| 19 to 26 | First brief | Claude builds your first morning brief on screen. It asks questions by number. | Answer by number. Example: "1 yes, 2 no, 3 Friday". | You see one brief. You answered at least one item. |
| 26 to 30 | Hand over | Claude asks for your brief time, close time and review day. It asks for the support contact from your welcome note. It tells you where your files are. | Give the times. Give the contact. | The times are set. The support contact is written down. Two items for the day-3 check and the day-7 review are on your list. |

The setup has no password step. If you type a password or a code in the chat, Claude tells you to stop. It does not store it.

## 7. Part 4: Create the two scheduled tasks (10 minutes)

The plugin cannot create scheduled tasks by itself. GoAI helps you create two scheduled tasks in the Claude desktop app: the morning brief and the evening close. Setup has already written the text for each task in the folder `schedules` in your workspace.

- Scheduled tasks exist in the Claude desktop app only.
- The computer must be on and awake at the set time.
- The Claude desktop app must be open.

If a run is missed:

- A missed run may not happen later by itself.
- To make the brief now, type `/goai-exec-assistant:brief`.
- To make the close now, type `/goai-exec-assistant:close`.

The brief and the close are shown in the app and saved as a file in the folder `briefs`. They are never sent by email.

If a brief does not arrive:

1. Check that the computer was on and awake and the app was open.
2. Check the scheduled task in the desktop app. Make sure it is switched on.
3. Run the brief by hand with `/goai-exec-assistant:brief`.
4. If it still fails, send the error text to support.

## 8. Your files

Setup creates a folder on your computer. You never need to open these files. To read one, ask Claude. Example: "Show me my action log."

| File | What it is for |
|---|---|
| CONFIG.md | The mode (week 1 or standard), your times and your folder path. |
| SKILL.md | Your own rules for the assistant. |
| PROFILE.md | Who you are, your accounts, the things it must never do without your yes, and your top priorities. |
| VOICE.md | How you write. |
| PEOPLE.md | The key people, and how you greet them. |
| DELEGATED.md | What the assistant may do, and how many clean runs each job has. |
| NEEDS-YOU.md | The open items that wait for your answer. |
| DECISIONS.md | Every answer you gave, with the date and your exact words. |
| VALUE-LOG.md | The count of drafts, answers and estimated minutes saved. |
| SUPPORT.md | Who to contact for help. |
| ACTIONS.log | One line for each action, including actions that were refused. |
| briefs/ | One brief for each day. |
| schedules/ | The text for the two scheduled tasks. |

The plugin files and your files are separate. An update of the plugin never changes your files.

## 9. Week 1 rules

In week 1 the assistant can only read and write drafts.

What the assistant will do:

- Read your mail, calendar and files.
- Sort your mail into groups. It does this in the brief only. It does not label or move anything in Gmail.
- Write reply drafts in your voice. They go into **Drafts** in Gmail.
- Find and summarise documents.
- Make your daily brief and close.

What the assistant will not do:

- Send, reply or forward mail.
- Delete, archive, label or move anything in your Google account.
- Accept or change calendar events.
- Create, change or share files in your Google account.
- Ask for a password, PIN or code.

A safety guard blocks these actions. The guard is a small program on your computer. It checks each connector action before it runs. It does not depend on the assistant's good behavior. If the guard cannot run, setup stops and tells you.

How drafts appear: each reply draft goes into **Drafts** in your Gmail. Open Gmail, look in Drafts, read the draft, and send it yourself if you want to.

How you answer: the brief lists items with numbers. Open Claude, type your numbers in the box. Example: "1 yes, 2 no, 3 Friday".

| When | What happens |
|---|---|
| Day 3 | A check. You and GoAI read the action log. The assistant fixes what you corrected. |
| Day 7 | A review. You look at what was right and what was wrong. |

Week 1 cannot change your calendar. So setup does not create these two dates. It adds two items to your list. Put the day-3 check and the day-7 review in your calendar yourself. Ask GoAI for a time.

What "5 clean runs" means: one job did its work 5 times and you needed no correction. After 5 clean runs, Claude may propose to give that job more freedom.

How the switch to the next mode happens:

1. At the day-7 review, Claude asks if you want to leave week 1.
2. You answer in plain words. Example: "Yes, leave week 1."
3. Claude writes your answer in DECISIONS.md.
4. Only then does Claude change the mode to standard.

If you say no, or you say nothing, week 1 stays on.

After week 1 (standard mode), the assistant still asks you before it does anything that writes. It asks you each time, until you promote a job.

## 10. A normal day

| When | What happens | You do |
|---|---|---|
| Morning | The morning brief appears. It shows today's meetings, what is done, what needs you, and any risk. | Answer the numbered items. About 5 minutes. |
| Evening | The close appears. It shows what moved, what is blocked, and tomorrow's three items. | Answer only what cannot wait. |
| Friday | The weekly review appears. It shows what repeated, one process fix, and the value log. | Read it. Say yes or no to each proposal. |

If nothing needs you, the assistant writes one word: "Handled."

## 11. How to say stop

- Type "stop" and press Enter, at any time.
- The assistant stops all work.
- It writes one line in ACTIONS.log.
- It tells you that it stopped. While it is stopped, the safety guard blocks every connector action.

To start again, type "resume" and press Enter.

If Claude keeps working, press the **Esc** key. If that does not work, close the Claude desktop app. Nothing runs after that.

To remove access completely: open claude.ai, go to **Settings**, then **Connectors**, and disconnect Gmail, Google Calendar and Google Drive. After that, the assistant cannot read your Google data.

## 12. Your value log

The file VALUE-LOG.md shows what the assistant did for you.

What it counts:

- Drafts created.
- Drafts you accepted.
- Items you answered.
- Estimated minutes saved.

How minutes saved is estimated: the file states the method in its first lines. It uses a fixed number of minutes for each kind of item. This is an estimate, not a measure. Ask GoAI to change the numbers if they do not fit your work.

How to read it: look at the totals in the weekly review. A draft that you accepted counts more than a draft you deleted. If the numbers stay low for two weeks, tell GoAI.

To see the log now, type `/goai-exec-assistant:value`.

## 13. Problems and answers

| Symptom | Cause | Fix |
|---|---|---|
| Claude says a connector is missing | The Gmail, Calendar or Drive connector is off in your Claude account. | Open claude.ai, go to **Settings**, then **Connectors**, and switch it on. Sign in with your own account. Run setup again. |
| Google says "blocked" or "needs admin approval" | Your company does not allow the connection. | Stop. Send a screenshot to support. |
| The setup command is "unknown" | The plugin is not loaded. | Close the app and open it again. If it still fails, send the error text to support. |
| Setup says the safety guard cannot run | Python 3 is missing or does not work. | Stop. Tell GoAI. GoAI installs Python with you. Run setup again. |
| The brief did not arrive | The computer was off or asleep, the app was closed, or the scheduled task is off. | Follow section 7. Run `/goai-exec-assistant:brief` by hand. |
| The guard blocked an action | You are in week 1, or the action is a write action. This is normal. | Do nothing. The block is a safety feature. The reason is in ACTIONS.log. If you want the action, do it yourself. |
| A draft has the wrong tone | The assistant has too few examples of your writing. | Tell Claude what was wrong. Show it one email that sounds right. Claude records the lesson once. |
| The plugin did not install | The text or web address is wrong, or you have no access to it. | Check the text in your welcome note. Copy the full error text. Send it to support. |
| Claude asks you to sign in | Your Claude or Google sign-in ended. | Sign in with your own account. Never send a password to anyone. |
| You clicked the wrong button | A mistake. | Type "stop". Tell GoAI. |

## 14. Support contact

The support contact is in your welcome note. Setup also writes it in the file SUPPORT.md in your workspace folder. Send the exact error text or a screenshot. Cover other people's names first. Never send a password.

## 15. Words used in this manual

| Word | Meaning |
|---|---|
| Plugin | An add-on for Claude. |
| Marketplace | The shelf the plugin comes from. |
| Connector | The link between Claude and your Google account. |
| Slash command | A line that starts with `/`. You paste or type it in the box and press Enter. |
| Workspace | The folder where your assistant files live. |
| Home folder | The folder with your name on it. |
| Intake card | The one-page form with your answers. |
| Welcome note | The message from GoAI with the install text, the card and the support contact. |
| Scheduled task | A job that starts by itself at a set time. |
| Brief | The one-screen summary of your day. |
| Close | The one-screen summary at the end of your day. |
| Safety guard | A small program that blocks actions the assistant must not do. |
| Week 1 | The first week: read and draft only. |
| Clean run | A job done with no correction from you. |
| Terminal, CLI | A text window for commands. You do not need it. |

## 16. Version and changes

This is version 1.0.1. Ask GoAI for the list of changes.
