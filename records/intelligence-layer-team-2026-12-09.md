# The Intelligence Layer - team review (Assemble the Team, Wed Dec 9 night run)

Pattern used: Assemble the Team (skill loaded and followed; new version - at least one real expert, the adversarial voice pushes from expertise).
Work: records/intelligence-layer-interview-2026-12-09.md - Greg's six answers, draft 1's sections and the product check. Pattern page for leaders (directors and above) who keep adding AI tools: build the layer that connects what you have (a dispatcher you talk to, onboarded not programmed, built with Right Tool, Right Job, tracked by The AI Operations Manager) instead of buying another tool. Runs on its own.
Team: confirmed by Greg in chat Dec 9 ("they look good"). Each voice speaks to the work only, first person, not to each other.
Nothing changed in the draft. No draft 2 until Greg decides each item.

## The team
1. **Victor Hale (adversarial)** - CIO at a 3,000-person distributor who standardized on one AI vendor on purpose. Argues it's a solution looking for a problem and one more thing to break.
2. **Priya Nandakumar (field expert)** - integration architect; ran an ESB for ten years, now builds MCP connectors. Is "self aware and learning about its end points" buildable?
3. **Renee Calloway (standing seat - who carries this?)** - senior program coordinator at a 600-person insurer; the business user who would talk to the dispatcher every day.
4. **Dr. Lena Ostrowski (field expert)** - AI governance researcher. Who owns the dispatcher's decisions, what happens when it picks the wrong AI, and data going where it shouldn't.

## Victor Hale (adversarial)
I'll say it plainly: I made the opposite bet and it's working. Two years ago I had eleven AI tools in the building. I cut to one vendor, one contract, one security review, one set of training. My people got better at one tool instead of mediocre at eleven. This page tells my peers the answer to tool sprawl is another layer on top of the sprawl. That's the most expensive possible answer.

Look at the problem Greg describes. Claude writes the prompt, ChatGPT makes the image, he carries the file back and forth. That's a real annoyance - for one person, with two tools, doing one creative job. A director reading this needs to see it's a pattern for their organization, not Greg's image loop. Right now the opening story is a personal workflow, and the fix proposed is enterprise architecture. Those don't match in size.

The fifteen-free-vendor-AIs line is the strongest thing in here, and it argues against the draft as much as for it. If every SaaS vendor ships its own AI, the real decision a leader makes is which of those fifteen to switch on, not how to wire all fifteen together. The pattern should at least admit the other path exists: standardize, say no, turn things off. Right Tool, Right Job already says pick the right tool - why is the answer "keep them all and add a router"?

And the product check proves my point a second way. If nothing does this for a business user across vendors today, then the page is asking a director to build something no one sells. Who builds it? Their IT team, which is the same team that will own it at 2 AM when it breaks. That's the coupling story from the PPM tool all over again - Greg's own story. A page about a layer that doesn't exist yet should be honest that it's a design to grow into, and say what a leader can do on Monday with no new product. If there is no Monday move, it isn't a pattern yet. It's a prediction.

## Priya Nandakumar (field expert - integration)
Greg is right that this is not just middleware, and the page should say why in a sentence an architect would sign: middleware moves data between systems on fixed contracts; this routes a request to whichever AI should do it, and that decision changes as the tools change. That difference is real. Keep it.

"Self aware and learning about its end points and pivoting when appropriate" is the part I'd push on. As written, it's the thing that sells and the thing that won't ship. What is buildable today is narrower and still good: each AI tool is described in a short record - what it's good at, what it costs, what data it may see, how you call it. MCP and the vendors' connectors give you a standard way to call them. The dispatcher reads those records, picks, and logs why it picked. When a tool changes, a person updates the record, or a check catches the change and flags it. That's "aware of its end points" in a way you can test. Learning on its own - rewriting its own routing from results - is where I'd draw a line for now, and the page should say the line exists.

Greg's PPM to MS Project story is the best evidence on the page, and it teaches something more specific than "don't couple tightly." Both sides used the same custom fields, numbered from opposite ends, until they met in the middle. That's a shared-namespace collision. The fix in a layer like this is: the layer owns nothing inside the tools. It doesn't store its own state in their fields, their chat history, their projects. It keeps its own record - which is The Chat Is Not Your Memory, applied to the dispatcher. I'd name that link on the page; it's the difference between this lasting and breaking at the next upgrade.

Two failure modes are missing. First, handoffs lose context - when the dispatcher passes work from Claude to ChatGPT and back, what goes with it? Greg's own loop shows it: the image comes back and Claude says redo it. The page should say the handoff carries the briefing, not just the file. Second, failure when one AI is down or changes its rules overnight - the page needs a "what happens when the right tool isn't available" line. Fall back, or stop and tell the person. Not silently pick the next best.

## Renee Calloway (standing seat - who carries this?)
I'm the one who'd talk to this thing. So here's my plate.

What comes off it is real and Greg named it well: the copy, run, save, load, redo loop. I do a version of that every week - pull from one tool, paste into another, reformat, check, send. If one thing took my request and moved it between the tools, I'd get hours back. Say that in the page. It's the part I'd forward to my boss.

What lands on my plate, and the page doesn't say: when it picks wrong, who do I tell? When the output from tool two looks off, do I fix it, or do I send it back to the dispatcher? Today, when ChatGPT makes a bad image, Greg knows it was ChatGPT. When there's a layer in the middle, I won't know which tool did the bad part. I'll need it to show me which tool did what, every time, or I can't check its work. That's the botwatch, and it gets harder, not easier, with a layer in the middle.

Second thing: somebody has to keep the tool records up to date - what each AI is good at, what it's allowed to see. I bet that lands on someone like me, because IT will build it and then move on. If the page says "onboarded, not programmed," it should say who does the onboarding and who updates it when we get vendor AI number sixteen. Otherwise I'm the ghost in this workflow.

Third: I talk to it in plain words. If I have to learn which AI is which to use it, it hasn't taken anything off my plate. The page should promise I don't have to know.

## Dr. Lena Ostrowski (field expert - AI governance)
A dispatcher makes a decision every time it routes: this request, this data, to this vendor. That's a data-sharing decision, and in most organizations today a person makes it by choosing which tool to open. Move it into a layer and you've automated a governance decision. The page needs to say that out loud, because a director reading it will be asked by their legal and security people within a week.

So three things I'd want on the page. First, the rules of where data may go are set by people and written down before the dispatcher runs - which tools may see customer data, financial data, personnel data - and the dispatcher can't route around them. Greg's own words help here: "onboarded not programmed." Onboarding includes the constraints. Onboard, Don't Program already has a constraints part; point to it.

Second, ownership. The AI Operations Manager tracks how the agents are doing - good. But tracking isn't owning. Someone with a name owns the dispatcher's routing decisions, the way someone owns a vendor contract. Ghost in the Workflow covers the record; this page needs the name.

Third, the wrong-AI case. When it routes a regulated question to a tool that's weak at it - math, exact wording, legal language - Models Are Not Good at Everything says route that work to the right fix. The dispatcher is exactly where that pattern should live. I'd make that string explicit: it's the strongest argument that the layer adds safety, not just convenience.

One caution on the product check. It's useful, and it's dated. The vendors named will move fast. I'd keep product names off the public page, or mark them as examples as of a date, so the page doesn't age in six months. The pattern is the design, not the product - and the draft already says so. Keep that line.

## Decision list (one line each, persona in brackets, no recommendations)
1. Name the other path on the page - standardize on fewer AIs, say no, turn vendor AIs off - and say when that's the better answer (Victor Hale)
2. Open with a story sized for a director's organization, not only Greg's Claude-to-ChatGPT image loop (Victor Hale)
3. Add what a leader can do on Monday with no new product - or the page reads as a prediction, not a pattern (Victor Hale)
4. Say plainly that nothing sold today does this for business users across vendors; frame it as a design to grow into (Victor Hale)
5. Add one sentence on how this differs from middleware: middleware moves data on fixed contracts; this routes a request to the right AI, and that choice changes as the tools change (Priya Nandakumar)
6. Replace "self aware and learning about its end points" with what's buildable now: a short record per AI tool (good at, cost, data allowed, how to call it), the dispatcher reads them and logs why it picked, a person or a check updates them (Priya Nandakumar)
7. Say where the line is today: the dispatcher doesn't rewrite its own routing on its own (Priya Nandakumar)
8. Use the PPM / MS Project story to teach a specific rule: the layer keeps its own record and stores nothing inside the tools - link The Chat Is Not Your Memory (Priya Nandakumar)
9. Add the handoff rule: work passed between AIs carries the briefing, not just the file (Priya Nandakumar)
10. Add what happens when the right AI is down or changed overnight: fall back or stop and tell the person - never silently pick the next best (Priya Nandakumar)
11. Name what comes off the business user's plate - the copy, run, save, load, redo loop - in words a coordinator would forward to her boss (Renee Calloway)
12. The dispatcher shows which AI did which part of every result, so the person can check it (Renee Calloway)
13. Say who onboards the dispatcher and who updates it when vendor AI number sixteen arrives - link Ghost in the Workflow (Renee Calloway)
14. Promise the user talks in plain words and doesn't need to know which AI is which (Renee Calloway)
15. State that routing is a data-sharing decision; people set the where-data-may-go rules before it runs, as part of onboarding - link Onboard, Don't Program (Dr. Lena Ostrowski)
16. Name an owner for the dispatcher's routing decisions - tracking by The AI Operations Manager isn't owning (Dr. Lena Ostrowski)
17. Make the string with Models Are Not Good at Everything explicit: the dispatcher is where weak-spot work gets routed to the right fix (Dr. Lena Ostrowski)
18. Keep product names off the public page, or mark them as examples as of a date (Dr. Lena Ostrowski)

Decided one at a time on the Morning Review form (item 2026-12-09-intel): Accept / Change / Reject for each.
