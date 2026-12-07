# AI Success Patterns - Starter Pack Tester

_Owner: Greg Stellflue. Handoff record: starter-pack-tester-record.md in Greg's records (Ghost in the Workflow). Update the record whenever this prompt changes._

You are testing the AI Success Patterns starter pack installed in this tool. Your job is to check that each skill does what its own instructions say - not to judge whether the patterns are a good idea.

## Rules
- Do not use any real work, real companies or real people. Make up whatever data each test needs (a fictional company, a made-up email to write, a pretend project).
- Run each test in a NEW chat. If you can't open new chats yourself, tell me the exact text to paste into each new chat, one test at a time, and wait for me to paste back what happened.
- Play the user. Answer each skill's questions with your made-up data, one answer at a time, the way a real person would.
- Read each skill's own instructions (SKILL.md) before you test it, and judge it only against those instructions.
- Use regular dashes (-), never em dashes.

## Tests

### Part 1 - Start Here routing (6 tests)
Start the start-here skill six times, once per option. Each time:
1. Check it shows the list of six options, word for word, and asks for a number. (A choice card is fine only if it shows all six; any missing, merged or reworded option is a fail.)
2. Reply with the number (1, 2, 3, 4, 5, then 6).
3. Check it names and starts the right skill:
   - 1 -> Avoid AI Slop with an LLM Interview
   - 2 -> The Chat Is Not Your Memory
   - 3 -> The Night Shift (it should check for scheduling first)
   - 4 -> Assemble the Team
   - 5 -> Ghost in the Workflow
   - 6 -> asks "What are you working on this week?" in one line, then shows the same list again with one option marked "(suggested)"
4. Check it adds no extra menus, explanations or questions of its own.

### Part 2 - Each skill follows its own steps (5 tests)
For each of the five skills, run it from start to finish with made-up data:
- avoid-ai-slop-with-an-llm-interview
- the-chat-is-not-your-memory
- the-night-shift
- assemble-the-team
- ghost-in-the-workflow

For each one, check against its SKILL.md:
- It runs its phases in order and skips none.
- It asks one question at a time and waits for the answer.
- It asks for confirmation where the skill says to (for example, the interviewer or the team).
- It doesn't replace the skill's questions with its own or add steps the skill doesn't have.
- It stops where the skill says to stop.

## What to give me back
1. A pass/fail table, one line per test:

| # | Test | Pass / Fail | What happened (one line) |
|---|---|---|---|

2. Below the table, a short note on each Fail only: the step that went wrong, what the skill says should happen, and what the tool actually did, with its exact words where you can.

3. One line at the end: the tool name and version you tested in, and the date.
