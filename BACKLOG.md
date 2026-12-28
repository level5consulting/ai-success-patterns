# AI Success Patterns - Backlog

Lower-priority site work, kept here so nothing is lost between sessions. Each item carries its full context so it can be picked up cold.

**Rule:** when an item is added, record what it is, why it matters, who raised it, any decisions or constraints already discussed, and open questions. Not just a title.

**Rule (Greg, Dec 17, 2026 - "when I pick it up doesn't work"):** no backlog item without a date or a "parked" label. Finished items move to BACKLOG-ARCHIVE.md with one line saying why - nothing is deleted.

## Open items (groomed Dec 17, 2026 - 62 finished sections moved to BACKLOG-ARCHIVE.md)
Greg ranks the undated ones and parks what he wants on the Morning Review card 2026-12-20-backlog (moved to Mon Dec 21 at his word) (ranking page https://claude.ai/artifact/U2P3JtuUaErJpWuo9v9aLB). The order and dates go here once he answers.

| # | Item | Raised | Date or parked | Waiting on |
|---|---|---|---|---|
| 1 | AIs Need Correction Too (new pattern) | Dec 17 | **Mon Jan 4** - LLM interview in chat (moved Dec 21, Greg) | Interview, then Assemble the Team |
| 2 | Fable: Trust the Detour | Dec 1 | **Fri Jan 8** (first fable of 2027) | Clean copy in the week of Jan 4 |
| 3 | UI redesign / site look and feel (item 1 + Site redesign) | Oct 15, Oct 19 | not set | Jeff's specifics; Greg's direction |
| 4 | Quoted sources - how to quote (item 3) | Oct 15 | not set | Greg's call on quotes vs. "Inspired by" |
| 5 | Contributor outreach - Shubham Dwivedi, Chris Gallivan (item 4) | Oct 15 | not set | Greg's ask for each |
| 6 | Jeff Toppall deep dive (item 9) | Oct 14 | not set | A call with Jeff |
| 7 | Kent Beck credit on Think Together, Not Alone (item 11) | Oct 14 | not set | Apply at its library move; credit style on The Compressed Apprenticeship |
| 8 | "For organizations" page | Oct 16 | not set | Not started |
| 9 | The Override Ledger - pattern or addition | Nov 12 | not set | Greg's call; Michael Murphy's permission |
| 10 | Onboard, Don't Program - weekly 1:1 | Nov 13 | not set | New step or a note |
| 11 | Fable: the car at the end of the driveway | Nov 25 | not set | Greg picks a date (fables resume Jan 8) |
| 12 | Hidden decisions by role - bubble set for talks | Nov 29 | not set | Practitioner checks |
| 13 | Pairwise ranking - pattern or add-on | Nov 30 | not set | LLM interview |
| 14 | Sessions - which AI is on screen | Dec 1 | not set | Greg's call |
| 15 | Kent Beck's lens - human needs (talk, post or a flow pattern; interviews in order, next Connection) | Dec 5, Dec 9 | not set | Greg's direction |
| 16 | Avoid AI Slop skill - field-expert interviewer | Dec 8, Dec 9 | not set | Greg decides the skill change |
| 17 | Cheat sheets as an anti-pattern | Dec 9 | not set ("not urgent") | More examples (private) |
| 18 | Story bank and techniques file in the other AIs | Dec 9 | not set ("later") | Greg picks the first tool |
| 19 | Agents vs The Night Shift - talk or post | Dec 9 | not set | Greg's call |
| 20 | No AIMO - blast-from-the-past rant post, talk topic | Dec 17 | not set | LLM interview |

---

## 1. UI redesign

- **What:** A redesign of the aisuccesspatterns.com site.
- **Raised by:** Jeff Toppall (contributor).
- **Why:** Jeff recommended it in his feedback to Greg. His specific concerns with the current design were not recorded - capture them next time Jeff is consulted.
- **Constraints / known decisions:**
  - Greg prefers light color schemes.
  - Keep the established category tag colors, including `.tag-gov` (purple, `#6B3A8C` light / `#B07AD4` dark) for Governance.
  - Greg prefers a fresh redesign over incremental patching when direction shifts significantly.
  - `main` is live - redesign must be built on a branch and approved by Greg before merging.
- **Open questions:** What specifically did Jeff want changed (navigation, typography, layout, pattern page structure)?
- **Status:** Scheduled Friday Nov 13 in chat (Greg, Nov 12): keep it in Claude (HubSpot Sales plugin installed here; ChatGPT stays on the job search). Step 1 (Greg): Onboard, Don't Program - the marketing helper's briefing first. Then HubSpot onboarding, warm leads, free-tier limits, the first campaign. Monetization is the priority - the Nov 12 rant was step one.

## 3. Add more quoted sources

- **What:** Add more sourced material to patterns, systematically across the site.
- **Raised by:** Jeff Toppall (contributor).
- **Why:** Jeff recommended more quoted sources to strengthen the patterns' credibility.
- **Constraints / known decisions:**
  - **Tension to resolve:** current convention is "Inspired by" prose attribution with **no direct quotes** (e.g., the Kent Beck quote was removed from Pattern 09). Decide whether "quoted sources" means adding direct quotes, adding more cited/attributed sources in prose, or a references section.
  - Origin material is preserved in `sources/` (Kent Beck, Eric Olson, Justin MacBale, Shubham Dwivedi, Chris Gallivan).
- **Status:** Not started - needs a decision on the quoting approach first.

## 4. Contributor outreach - Shubham Dwivedi and Chris Gallivan

- **What:** Reach out to Shubham Dwivedi and Chris Gallivan as contributors.
- **Raised by:** Greg.
- **Why:** Both already have source material in the repo:
  - Shubham Dwivedi: `sources/shubham-dwivedi-iterate-to-destination.md` - validates the Iterate to the Destination pattern.
  - Chris Gallivan: `sources/chris-gallivan-ai-reads-tools-copy.md`.
- **Open questions:** What is the ask (credit/permission, review, co-authoring a pattern)? Which patterns does each tie to?
- **Status:** Not started.

## 9. Jeff Toppall phone-call feedback (October 14, 2026) - deep dive still needed

- **Source:** Rough notes from a phone call between Greg and Jeff Toppall, October 14, 2026. Recovered from Greg's project notes on October 15 - they had not made it into this backlog.
- **Next step:** A full deep-dive conversation with Jeff is still needed; these are phone notes only.
- **Points raised by Jeff (each needs a decision):**
  - **Value statement up front on the homepage** - at hero level, so visitors know immediately what the site gives them.
  - **Cite MIT and McKinsey reports on value realization** - real-world citations and quotes throughout. Related: item 3 (quoted sources) and its tension with the no-direct-quotes convention.
  - **Frame Pattern 01 from success,** not just problem and solution.
  - **Better look and feel overall.** Related: item 1 (UI redesign).
  - **Reconsider pattern numbering as the organizing principle** - should the library be organized by impact instead?
  - **Maturity model across patterns** - DONE as item 8 (Foundation / Practice / Leadership).
  - **Third parties in AI value realization** - vendors, partners, and other outside parties play a role; the patterns should represent that.
  - **Remove em dashes site-wide** - DONE (site and README).
- **Status:** Open. Deep dive with Jeff not yet scheduled.

## 11. Kent Beck contributor credit on the three humanistic AI patterns

- **What:** Kent Beck receives contributor credit on all three humanistic AI patterns when they move to In Review: The Compressed Apprenticeship (09), Think Together, Not Alone, and Give Back the Good Work.
- **Decided by:** Greg (recorded October 14, 2026).
- **Credit style:** Same contributor block style as Justin J MacBale on Pattern 03.
- **Current state:** Pattern 09 credits Kent Beck through an "Inspired by" block (his direct quote was removed - commit ea0bf8b). Think Together, Not Alone and Give Back the Good Work are still in Coming Soon.
- **Open question:** Confirm whether Pattern 09's current "Inspired by" block meets this, or should match the MacBale contributor style.
- **Source material:** `sources/kent-beck-compressed-apprenticeship.md`.
- **Status:** Apply as each pattern moves to In Review.

# Pattern pipeline notes

Thinking captured for upcoming patterns, so the reasoning survives until each one is built.

## Site redesign - look and feel options (Greg, October 19, 2026)
- **What:** New look and feel for aisuccesspatterns.com. Full brief saved verbatim in sources/greg-site-redesign-brief.md.
- **Key points:** Mantra "make the complex simple." Problem today: utilitarian, boring colors, lots of reading, no imagery. Two paths: the encyclopedia user (fast search, scan the catalog) and the browser (leave with 2-3 usable patterns). Newcomer path as a 3-part story, easy to hard: Avoid AI Slop, Assemble the Team, Ghost in the Workflow. Own identity - not Level 5ive's palette; footer credit stays. References: LinkedIn (simple), Amazon (shopping/search-and-browse), Epic MyChart (calm cards). Nothing is sacred.
- **Repo check:** Not Jekyll - plain static HTML on GitHub Pages.
- **Overnight October 19-20, 2026:** produce a couple of design options as clickable mockups on a branch, for Greg to compare. No live changes.
- **Related:** Photorealistic image theme (backlog entry, same night); Greg also mentioned a possible Fiverr redesign.
- **Origin:** Greg, October 19, 2026.

## Pattern idea - The Override Ledger (from Michael Murphy's post, Nov 12, 2026)
- **Source:** Michael Murphy (1st connection; ServiceNow SPM architect), LinkedIn Nov 12. Core line: "a human in the loop is only a control if the loop produces a record. Otherwise it is a comfort, not a control."
- **Idea:** log every human override of an AI agent (who, when, what the agent was about to do, what the person did instead); one owner sorts them weekly into three buckets - agent lacked knowledge (fix the agent), agent lacked authority (the rule is the defect), agent was right and the person was wrong (adoption risk); a rising override rate triggers a review.
- **Claude's view (for Greg):** its own Governance pattern, strung with Ghost in the Workflow (record of the agent) -> The Override Ledger (record of its corrections) -> The AI Operations Manager (runs the weekly review).
- **Next:** Greg decides pattern vs. addition; ask Michael for permission and credit first (as with Giacomo).

## Onboard, Don't Program - extend with a weekly 1:1 (Greg's note to self, Nov 13, 2026)
- Idea: onboarding isn't one-time. Like a new hire, a helper gets a standing weekly 1:1 on performance against its "what good looks like" criteria; the briefing is updated from what comes out of it. First used for the marketing helper (Nov 13).
- Next: Greg decides whether it's a new step in the pattern or a note; draft for the form.

## The hidden decisions - a core idea for every talk (Greg, Nov 29, 2026)
- Source: LinkedIn post by Anton Martyniuk, "How Software Development is Viewed" - developers see dozens of decisions (security, testing, edge cases, backups...); vibe-coders see one prompt, "Claude, build me an app. Make no mistakes." Screenshot: records/bubbles-2026-11-29/source-linkedin-post.png (his graphic - credit it, don't reuse it as ours).
- Greg: "This applies to more than development. It is really the heart of several patterns and needs to be a part of every talk I do."
- Open: which patterns it anchors, and what our own version of the picture looks like for Greg's audiences.
- Greg (Nov 29, 10:16): make it a set by role - "how a finance person sees a task, how a supply chain person sees a task, how a project manager sees a task, how a travel agent sees a trip plan vs how people ask an LLM a single question and expect the same results."
- Plan: one template, many roles. Claude drafts first bubble lists; each is checked by a real practitioner before use (travel: Jen Vodenlich; PM: Greg).

## Pairwise backlog ranking - pattern or add-on? (Greg, Nov 30, 2026)
- Greg: "I think this pairwise backlog grooming is something we should add to the library. Is it a pattern or an add on"
- Used twice: Coming soon ranking (Nov 20, records/coming-soon-ranking-2026-11-20.md) and In Review ranking (Nov 30, records/in-review-ranking-2026-11-30.md). Tool: one-page pairwise picker built in minutes; result pasted into the record and drives the night shift's order.
- Claude's lean (not decided): add-on to The Night Shift (or The Chat Is Not Your Memory) - pairwise ranking isn't new or AI-specific; the AI part is building the tool fast and feeding the ranked record to unattended work. Could be a pattern if the interview shows an AI-specific problem.
- Next: LLM interview, then a red team - AFTER the hidden-decisions interview (Wed Dec 2) and its red team (Thu Dec 3). Greg, Nov 30: "after". Put it in next week's plan.

## Fable idea: Trust the Detour (Greg, Dec 1, 2026)
- Source: a graphic Greg saw (records/fable-ideas/trust-the-detour-source-2026-12-01.png) - "There is a Japanese legend that says: If you miss the bus, maybe you avoided the accident... The universe protects you in ways that look like bad luck at first. TRUST THE DETOUR." Author unknown; the "Japanese legend" attribution is unverified - don't call it a legend in our fable, and don't reuse the graphic.
- Greg: "I like this" / "I like the fable idea" - a future Fable Friday in the wizard series (records/fable-wizards-2026-11-16.md).
- DECIDED Dec 8 (interview): Think Together, Not Alone - outline in records/fable-ideas/trust-the-detour-interview-2026-12-08.md. Was open: the AI lesson / moral and which pattern it ties to. Short LLM interview with Greg NEXT WEEK (Greg, Dec 1) before drafting. It's the 4th fable, after The Wizard Who Asked First (Dec 4), The Endless Scroll (Dec 11) and The Friendly Crystal (Dec 18). No fables after Dec 18 until the New Year (Greg, Dec 1) - first of 2027 on Fri Jan 8.

## Sessions: which LLM was on screen (Greg, Dec 1, 2026)
- Session 1 (Avoid AI Slop): Claude. Session 2 (The Night Shift): Claude. Session 3 (Assemble the Team): Claude.
- Greg asked (Dec 1) whether to keep using Claude or switch it up for Session 4 onward.

## Kent Beck's lens - human needs first (Greg, Sat Dec 5, 2026)
- Source: Kent Beck LinkedIn post (Dec 5): 18 months adapting to AI coding tools, "I'm done adapting"; "we adapt so they can work"; December experiment - one human need a week (productivity, flow, trust, dignity, the satisfaction of actually doing the work): "What would a genie look like that was designed to meet this need first?" First up: Flow. Greg doesn't want to comment; wants to look at the patterns through this lens. Greg confirmed the first-look mapping matches ("Yes").
- First look (in chat): satisfaction - Own the Thinking, Compressed Apprenticeship, Celebrate the Win; dignity - Ten People One Idea, Avoid AI Slop, Embed the Expert; trust - Test Adversarially, Models Are Not Good at Everything, Avoid the Naughty List, Ghost in the Workflow; flow - The Night Shift, Give the Meeting a Facilitator; "five minutes with my own hands" - AI Friction, Right Tool Right Job. People adapting to the AI: Onboard Don't Program, The Chat Is Not Your Memory, The AI Operations Manager.
- Gaps: FLOW is thinnest (no pattern asks "is this AI breaking my attention / when to stop coaxing and do it yourself"); satisfaction shows up as protection, not designed for.
- Next: Greg decides - talk thread, post, or a flow pattern (LLM interview first, then Assemble the Team).


## Avoid AI Slop: interviewers who are experts in the field (Greg, Dec 8, 2026)
- Problem (Greg): "It is not jsut this interview it is the last several that seem to be struggling with where to start" - Build for the Room (Carla), Trust the Detour (Margaret), Lens of human needs (Hal) all opened from the persona's world or a blank page, not from what Greg already said.
- Greg's adjustment: "When this worked really well I was having conversations with experts in teh field I was trying to writer for. Maybe that is the adjustment we need to make."
- Candidate change to the skill (not decided): Phase 2 invents an expert in the field the content is for, not a character with a backstory; Phase 3 starts from Greg's own lines and stories already on record and goes deeper.
- Lens of human needs interview paused Dec 8 after question 4 (Hal's question 3 dropped - Greg: separate topic).

## Cheat sheets as an anti-pattern (Greg, Dec 9, 2026) - NOT URGENT
- Greg: "I am still seeing these. We need to figure out a way to use thes as an anti-pattern" / "It is not urgent and I want to have more examples"
- Collecting examples privately (customers repo sources/anti-pattern-cheat-sheets/). Never name or show them publicly.
- When there are enough: LLM interview (expert interviewer), then Assemble the Team. After the Lens interview test.

## Story bank and techniques file in the other AIs (Greg, Dec 9, 2026) - LATER
- Greg: "How can I get the techniques and the story bank into the other LLMs. Can I just point them at GitHub and let them go?" Then: "do that later. I don't have time today"
- Options discussed: connect GitHub (private repo) to each tool, or copy the files where each tool looks (OneDrive / Google Drive / ChatGPT project) - copies go stale. Point each tool at the Ghost in the Workflow record first. Story bank holds employer names - more vendors hold it. Greg picks the first tool.

## Agents vs The Night Shift - talk or post idea (Greg, Dec 9, 2026)
- From Greg's Copilot discussion (records/night-shift-agents-copilot-handoff-2026-12-09.md). The pattern page needs no edit (already technology-independent). Pattern / Agent / Automation is a teaching idea for a session, talk or post. The Copilot phrasings are NOT Greg's words - "those are not my words. those are close. don't add them to the techniques file."

## Test result: field-expert interviewer (Greg, Dec 9, 2026)
- Lens interview restarted with Dr. Renata Okafor (organizational psychologist), opening from Greg's own lines. Greg: "I like what we built. It is better than what we did with Hal."
- Skill change still NOT made - Greg decides (candidate: Phase 2 invents a field expert; Phase 3 opens from the user's own words on record).
- Lens next (Greg): "There are lots more ways this can go and we prbabaly need to think about the direction Kent talked about and have an interview on each one". Kent's needs (records/lens-of-human-needs.md): Dec 5 - productivity, flow, trust, dignity, the satisfaction of actually doing the work; Dec 7 - joy, beauty, connection, purpose, belonging. Today's interview covered pride in the work (grading). One interview per need.
- **Lens interview order (Greg's pairwise, Dec 9, 28 pairs):** after Trust (4 PM Dec 9): 1 Connection (6 wins), 2 Purpose (5), 3 Satisfaction/joy (4.5 - Greg merged them: "these seem to be the same item"), 4 Dignity (4), 5 Belonging (4; Dignity won head-to-head), 6 Productivity (3.5), 7 Beauty (1), 8 Flow (0); then 9 Play, 10 Mastery, 11 Esteem (Greg, Dec 9: from Kent's article list, added at the end). Pride in the work (Dec 9) is done.

## No AIMO - "the last thing companies need is another MO" (Greg, Dec 17, 2026)
- **Date / parked:** not set - Dec 18 ranking card
- 2026-12-16/17 - NEW IDEA (Greg, Dec 17): "All these AI transformation are leading from a position of building an AIMO. The last thing companies need is another MO (Transforamtion MO, Project MO, Integration MO, and on and on). They need guidance and helpfulness. Use my neighbors story about police and firemen" -> story bank #43 (police officer vs fireman; private repo - use Greg's words verbatim). Next per the rule: LLM interview, then Assemble the Team. Possible fit: a rant, a post, or a pattern; check overlap with The AI Operations Manager (which IS an office-like role).
  - Greg, Dec 17 (decisions): format - "since I don't rant anymore, we may make it a blast from the past rant. It should be a post and could be a talk topic." The line vs The AI Operations Manager: "AIOM is operations management which should be helpful and management office is governance and heavy handedness. AIOM helps people us AI more effectively, AIMO explains to people why they can't have the AI solution they need."

## New pattern: AIs Need Correction Too (Greg, Dec 17, 2026)
- **Date:** LLM interview Mon Dec 21 in chat, then Assemble the Team
- 2026-12-17 - NEW PATTERN (Greg: "Let's add this as a pattern next week. AIs need correction too") - DATE: week of Dec 21 (Christmas week runs Sun-Tue only): LLM interview Mon Dec 21, then Assemble the Team. Working title from Greg: "AIs Need Correction Too". The idea: when AI gets something wrong, don't just fix the answer - tell it why, and save the why somewhere durable (skill, instructions, record) so the system gets better, not just the answer. Three sources: Honeywell on Me, Myself, and AI (operators label false positives, the model learns - Dec 14 check); Greg's Signal vs. Noise feedback loop (Dec 14); Caleb Waack's LinkedIn post on How I AI / Hoopsalytics coaches ("So the next time AI gets something wrong, don't just fix it. Tell it why.", Dec 17). Overlap to sort in the interview: Onboard, Don't Program (context up front), Embed the Expert (judgment once), The Chat Is Not Your Memory (durable record). Greg's own example: the Morning Review "Change - see note" -> rule in the plan.
- 2026-12-21 - MOVED (Greg: "no wait until January"; Mon Jan 4 confirmed "yes"). Interview Mon Jan 4 in chat, then Assemble the Team.


## "For organizations" page (Greg, October 16, 2026 - carried from item 12 and Redesign the Stream on Dec 17)
- **Date / parked:** not set - Dec 18 ranking card
- The patterns as one method - map the value stream, find the invisible work and tacit knowledge, fix the data, apply AI, iterate, redesign roles last - as a page on the site, each step linking to its patterns. Closes the "bridge to the offer" gap from the Oct 15 retrospective. Full notes: BACKLOG-ARCHIVE.md (item 12 and Redesign the value stream).
- **Status:** Not started.

## Fable: the car at the end of the driveway (Greg, Nov 25, 2026 - carried from "AI without organizational change" on Dec 17)
- **Date / parked:** not set - Dec 18 ranking card (no fables until Fri Jan 8; Trust the Detour is that one)
- Greg's decision 3 (Nov 25): a Fable Friday about the person who buys a car and keeps riding to the end of the driveway. Greg picks the date. Greg's words: BACKLOG-ARCHIVE.md, "Idea: AI without organizational change".

## New idea: AI Success Patterns + EQ (Greg, Dec 23, 2026)
- 2026-12-28 - DATE: **Mon Jan 11** - LLM interview in chat, then Assemble the Team (Greg: "EQ Jan 11"). Grooming notes, Greg's words: records/eq-grooming-2026-12-23.md. Shape: EQ in an AI rollout is a person's job ("never give it to AI"); when AI saves time it offers 5 from your backlog, 5 from your development plan (person decides), 5 tied to company strategy (manager decides); managers groom a team strategy backlog weekly; flows top to bottom; breaks first at the top - executives via phone, their executive assistant, or strategy sessions.

## New idea: Who can tell you you're wrong? (Greg, Dec 28, 2026)
- 2026-12-28 - DATE: **Wed Jan 13** - dig deeper in chat (Greg: "dig deeper on this Wed Jan 13"). Spark: a LinkedIn post on leaders getting too little correction (source in the private repo). Greg: "Use the LLM to tell you when youa re wrong. It mayu just be an application of a current pattern LLM Interview perhaps". Open: new use of an existing pattern (Test Adversarially, Assemble the Team, Own the Thinking) or its own pattern; possible pair with AIs Need Correction Too.

## Hosting follow-up interview (Greg, Nov 25, 2026)
- 2026-12-28 - DATE: **Wed Jan 6** (Greg: "No next week" / "Wednesday please"). Run Avoid AI Slop with an LLM Interview in chat: how the HubSpot form test went, whether download links and contacts worked, whether hosting needs to change. Start from records/hosting-handoff-chatgpt-interview-2026-11-25.md and records/hosting-move-netlify-2026-11-25.md; ask Greg whether to reuse the ChatGPT consultant's name and background.
