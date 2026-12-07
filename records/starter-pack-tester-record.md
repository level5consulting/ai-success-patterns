# Ghost in the Workflow record - Starter Pack Tester (prompt)
Full record (its report decides whether pack changes go live). Drafted Dec 7, 2026; updated Dec 7 to fully automated, one chat.

- **Purpose:** A prompt Greg pastes into ChatGPT, Gemini or Copilot after installing the starter pack, to check that every skill does what its own SKILL.md says - Start Here routing and the five skills' steps - before pack changes are published.
- **Owner:** Greg Stellflue. He keeps it current when the skills change.
- **How to use it:**
  - Inputs: the installed starter pack in one tool; the prompt (records/starter-pack-tester-prompt.md).
  - Steps: install the pack, paste the prompt in that tool; it runs all 11 tests (6 Start Here routing + 5 skill walk-throughs) by itself in that one chat, acting out each test as a transcript, and returns only the report.
  - Output: a pass/fail table (one line per test), a short note per fail with the tool's exact words, and the tool name, version and date.
- **Depends on:**
  - The current starter pack skills - Start Here's six options and their mapping are written into the prompt. [Inferred - confirm: if Start Here's list or mapping changes, the prompt must change too.]
  - The Copilot pack's extra Execution Contract (Copilot only).
- **Can reach:** Only the chat it's pasted into and the skills installed in that tool. Reads the skills; writes a report. Sends nothing, changes nothing, no real data (made-up data only).
- **Decisions and rejected approaches:**
  - No real work, a new chat per test, made-up data (Greg, Dec 7).
  - Report = pass/fail table plus notes on what went wrong (Greg, Dec 7).
  - Fully automated, one chat (Greg, Dec 7: "I want it to be fully automated"). Rejected: new chat per test (ChatGPT can't open chats itself, so it handed the work back to Greg); API scripts (need keys and network access; Copilot doesn't load the skills through an API).
  - Tests go past routing - each skill must follow its own steps (Greg, Dec 7).
  - A choice card passes only if it shows all six options (Greg, Dec 7, after Claude's card dropped two).
  - The tester judges against each SKILL.md, not whether the patterns are good ideas.
- **Known limits:**
  - It's a self-test: the tool acts out how it would follow each skill, not a true fresh run - it can miss problems like Claude's 4-option choice card. A hand check of Start Here in a fresh chat is still needed before a big publish.
  - The tool tests itself, so it may grade its own behavior kindly. [Inferred - confirm: Greg reads the fails and spot-checks one pass per tool.]
  - Made-up data can hide problems that real work would show.
  - Covers the starter pack only, not the library pack.
- **Review:** Last reviewed Dec 7, 2026. Review when any starter skill changes, when a tool changes how skills load, or before each pack publish. [Inferred - confirm]

Where the asset lives: records/starter-pack-tester-prompt.md (ops branch).

## Runs
- 2026-12-07 - Claude (claude.ai, Opus 5.5): 10 pass, 1 fail. Fail: Start Here option 3 offered scheduling plus Night Shift's Phase 1 question in one turn (two questions; Phase 2 says no extra talk). Fixed Dec 7: Start Here checks silently; The Night Shift's Phase 5 makes the offer. Tester prompt updated to match.
- 2026-12-07 (rerun after fix) - Claude (claude.ai, Opus 5.5): 11 of 11 pass. Wording risks it flagged (not fails): Chat Is Not Your Memory Phase 2 asks to paste a note it just made; Night Shift 4b "trigger tonight" vs morning choices; Night Shift 4c "next afternoon's check" has no setup; Ghost Phase 4 offer vs "stop after the draft"; Start Here Phase 4 says "Models Are Not Good at Math" (skill is "...at Everything") and names Judge the Outcome (not in this pack); Start Here option 6 doesn't say how to pick the suggestion.

### Run 3 - ChatGPT Work (Codex), Dec 7 2026
- Result: 5/11 as scored; the six Start Here fails were all the one-time workspace explanation before the menu, which the skill requires. Menu and routing passed in all six. Tests 7-11 passed.
- Decision (Greg, Dec 7): fix the tester, not the skill. Check 3 now allows what the SKILL.md says, and names the workspace explanation as expected. Rescored, this run is 11/11.

### Run 4 - ChatGPT Work (GPT-6), Dec 7 2026
- Result: 9/11. Start Here 6/6 with the new check 3.
- Fail 7 (Avoid AI Slop Phase 1): asked "Is this still the right frame" after a fresh context answer. Real skill gap - fixed in the skill (Greg, Dec 7): after asking the fresh question, take the answer as confirmed.
- Fail 9 (Night Shift Phase 4b): gave a text mockup instead of a web page. A transcript can't build a page - fixed in the tester: a step that builds a page or file is written as "Skill: [builds ...]" with its contents.

### Run 5 - Microsoft Copilot, Dec 7 2026
- First try: 5/11 - Copilot was reading the old Start Here from main (Greg's Copilot automation installs from main; the six-choice version is on branch starthere-choices, not yet published).
- Second try, current skills from OneDrive: 11/11. Copilot notes these are instruction-level simulations, not live invocations of the installed agent.
- Open: Greg's Copilot install automation pulls from main - it gets the new skills only after "publish". Candidate for its own Ghost in the Workflow record.

### Run 6 - Gemini, Dec 7 2026
- Result: 11/11. Start Here showed the workspace setup and the exact six options; all five skills followed their steps and stopped where told.
- All four tools now pass on the current skills (Claude 11/11, ChatGPT 9/11 with both fails fixed, Copilot 11/11, Gemini 11/11). Fresh-chat hand check of Start Here still to do before a big publish.
