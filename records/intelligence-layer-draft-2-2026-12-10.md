# The Intelligence Layer - draft 2 (Thu Dec 10, 2026 night run)
Built ONLY from the team items Greg accepted on the Morning Review form (2026-12-09-intel, answered Thu Dec 10): 1, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15, 16, 17 as written; 9, 10 and 18 with his changes; 2 rejected ("No other stories"). Sources: Greg's six answers word for word in records/intelligence-layer-interview-2026-12-09.md; the team review in records/intelligence-layer-team-2026-12-09.md.
[Synthesized] marks where Claude wrote connecting or structuring text from an accepted item. Greg's words are word for word (typos kept in quotes; fix on the page only if he says so). Nothing published; no page built.
Category: Runs on its own. Audience: leaders (directors and above) who keep adding AI tools. No product names on the page (item 18, Greg: "Keep product names off").

**Lead:** "It is having the AIs talk to each other." Build the layer that connects the AI you already have, instead of buying one more tool.

## The problem
Greg's own loop - the only story on the page (item 2 rejected: "No other stories"):
"I copy a prompt from Claude. I run the prompt in CHatgpt, sometimes I have ChatGpt adjust the image, I save the file to my computer, I load it back to claude, sometimes it asks me to redo the whole process when it finds somethign wrong with the image"

And it is about to get worse: "That will work until the first Saas vendor gives you their free new AI solution. Suddenly you have 15 free AI solution that you have to have because the vendors are releasing new function via their Ai solution going forward."

## What comes off your plate (item 11) [Synthesized]
The copy, run, save, load, redo loop. Today a person carries the work between AI tools by hand - copy from one, paste into the next, save the file, load it back, and start over when something is wrong. The layer does the carrying. You get that time back.

## What it is
"No it is not just middleware. It is having the AIs talk to each other. It is have something like our operations manager that know which AI is the best one for which task and then can use multipels to get a task done."
"I want something that I talk to and it can direct to the right thing."

**Not middleware (item 5) [Synthesized]:** middleware moves data between systems on fixed contracts. This routes a request to whichever AI should do it, and that choice changes as the tools change.

**Plain words (item 14) [Synthesized]:** you talk to it in plain words. You don't need to know which AI is which - that's its job, not yours.

## The other path (item 1) [Synthesized]
Sometimes the better answer is fewer AIs: standardize, say no, turn the vendor AIs off. If one tool does the work your people need, stop there - that's Right Tool, Right Job doing its job. The layer is for when you can't say no: the work needs more than one AI, or the vendors keep shipping AI inside the tools you already pay for.

## What exists today (item 4) [Synthesized]
Nothing sold today does this for a business user across vendors. The pieces exist - routers for developers, orchestration inside one vendor's stack - but not one thing you talk to that routes between all your AIs. So this is a design to grow into, not a product to buy. (Product check Dec 9; no product names on the page.)

## What you can do Monday - no new product (item 3) [Synthesized]
1. List every AI your people use, including the free ones the vendors switched on.
2. Write a short record for each one (the list in How it's built, step 2).
3. Write down where data may go - which AI may see customer, financial or personnel data.
4. Name the owner.
That list and those records are the layer's first version. A person does the routing from them until something can do it for you.

## How it's built
"I would think the dispathcer would be more like something that got onbarded not programmed, used right tool right job to build out it flow and was tracked by an operations manager"
"It would automate the right tool right job and be like the operations manager but not the same. The operations maanger give feedbackl on how agents are doing."

1. **Onboard it - including where data may go (item 15) [Synthesized].** Every route is a data-sharing decision: this request, this data, to this vendor. People set the where-data-may-go rules before it runs, as part of onboarding - the constraints part of Onboard, Don't Program. The dispatcher can't route around them.
2. **A short record per AI tool (item 6) [Synthesized].** What it's good at, what it costs, what data it may see, how to call it. The dispatcher reads the records, picks, and logs why it picked. When a tool changes, a person updates the record, or a check catches the change and flags it.
3. **Build its flow with Right Tool, Right Job.**
4. **Route the weak spots to the right fix (item 17) [Synthesized].** Math, copying exact data, regulatory wording - Models Are Not Good at Everything names the fix for each. The dispatcher is where that routing happens.
5. **Hand off the briefing, not just the file (item 9, Greg's change: "Use ghost in the machine here") [Synthesized - CONFIRM: read as Ghost in the Workflow].** Work passed from one AI to the next carries the briefing with it - the written record Ghost in the Workflow keeps - so the next AI knows what the work is for. That's the redo in the loop above: the file came back without the briefing.
6. **Show which AI did what (item 12) [Synthesized].** Every result shows which AI did which part, so the person can check it.
7. **Track it with The AI Operations Manager.**

## Who owns it (items 13 and 16) [Synthesized]
- **One named owner** for the dispatcher's routing decisions, the way someone owns a vendor contract. Tracking by The AI Operations Manager isn't owning.
- **Name who onboards it and who updates it** when vendor AI number sixteen arrives. Write it down with Ghost in the Workflow, or it lands on whoever is closest.

## Where it fails
"When they are built to tightly couple to the end points."
"We had a connection from a PPM tool to MS Project. Every time there was an upgrade to the PPM tool the integration broke. They used custom fields in project for their internal fields and it overwrote anything we did with custom fields. We fianlly made a rule that we strarted out custom fields form the end and that helped, until the 2 overlapped in the middle"

**The rule from that story (item 8) [Synthesized]:** the layer keeps its own record and stores nothing inside the tools - not in their fields, their chat history or their projects. That's The Chat Is Not Your Memory, applied to the dispatcher.

**When the right AI is down or changed overnight (item 10, Greg's change: "Stop and tell the person") [Synthesized]:** it stops and tells the person. It never silently picks the next best.

## Where the line is (item 7) [Synthesized]
Greg's interview said it "would have to be self aware and laerning about it end points and pivoting when appropriate." What's buildable today is the record per tool and the check that flags a change (step 2). The dispatcher doesn't rewrite its own routing on its own - a person changes the routing.

## Value
Value realized from pattern usage: insert your own savings numbers.

## Related patterns [Synthesized]
Right Tool, Right Job; The AI Operations Manager; Onboard, Don't Program; The Chat Is Not Your Memory; Ghost in the Workflow; Models Are Not Good at Everything.

## Open for Greg (Friday form)
1. Item 9: "Use ghost in the machine here" - read as a link to Ghost in the Workflow. Right, or did you mean the phrase "ghost in the machine" on the page?
2. Draft 2 reads right? (Yes / Change - see note)
3. Next: team review of draft 2, or straight to an In Review page build (Greg decides; nothing built until he says).
