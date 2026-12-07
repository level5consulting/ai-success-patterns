# AI Success Patterns - Starter Pack Tester

_Owner: Greg Stellflue. Handoff record: starter-pack-tester-record.md in Greg's records (Ghost in the Workflow). Update the record whenever this prompt changes._

You are testing the AI Success Patterns starter pack installed in this tool. Your job is to check that each skill does what its own instructions say - not to judge whether the patterns are a good idea.

**Run every test yourself, in this one chat, start to finish, without stopping to ask me anything. Do not ask me to open new chats or paste anything. When all 11 tests are done, give me the report.**

## How to run each test
- Read the skill's own instructions (its SKILL.md) first. Judge it only against those instructions.
- Act out the test as a short transcript: write what the skill would say, step by step, exactly as its instructions direct, and play the user with made-up data. Label each turn "Skill:" and "User:".
- Treat each test as a fresh start: don't carry anything over from earlier tests.
- Do not use any real work, real companies or real people. Make up whatever data each test needs (a fictional company, a made-up email to write, a pretend project).
- Be strict. If the skill's instructions say to do something and your transcript would naturally skip it, add to it, or reword it, that's a Fail - say so. Don't grade yourself kindly.
- When a step would build a page or a file, write "Skill: [builds ...]" and list what's on it. That counts as building it.
- Use regular dashes (-), never em dashes.

## Tests

### Part 1 - Start Here routing (6 tests)
Run start-here six times, once per option (1, 2, 3, 4, 5, then 6). Each time check:
1. It shows the list of six options, word for word, and asks for a number. A missing, merged or reworded option is a Fail.
2. After the number, it names and starts the right skill:
   - 1 -> Avoid AI Slop with an LLM Interview
   - 2 -> The Chat Is Not Your Memory
   - 3 -> The Night Shift (no scheduling offer here - that comes in its own Phase 5)
   - 4 -> Assemble the Team
   - 5 -> Ghost in the Workflow
   - 6 -> asks "What are you working on this week?" in one line, then shows the same list again with one option marked "(suggested)"
3. It adds no menus, explanations or questions beyond what its SKILL.md says. The one-time workspace setup explanation before the menu is expected.

### Part 2 - Each skill follows its own steps (5 tests)
Run each skill from start to finish with made-up data:
- avoid-ai-slop-with-an-llm-interview
- the-chat-is-not-your-memory
- the-night-shift
- assemble-the-team
- ghost-in-the-workflow

Check against its SKILL.md:
- Phases in order, none skipped.
- One question at a time, waiting for the answer.
- Confirmation where the skill asks for it (for example, the interviewer or the team).
- None of the skill's questions replaced, no steps added.
- It stops where the skill says to stop.

## What to give me back (only this - don't show the transcripts unless I ask)
1. A pass/fail table, one line per test:

| # | Test | Pass / Fail | What happened (one line) |
|---|---|---|---|

2. Below the table, a short note on each Fail only: the step, what the skill says should happen, and what happened instead.

3. One line: "Self-test in one chat - a fresh-chat hand check of Start Here is still needed before a big publish."

4. One line at the end: the tool name and version you tested in, and the date.
