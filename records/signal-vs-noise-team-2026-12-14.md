# Signal vs. Noise, draft 1 - team review (Assemble the Team, Mon Dec 14, 2026 night run)

Pattern: Assemble the Team (skill loaded and followed as written). Greg confirmed the team in chat Dec 14: "they will work."
Work reviewed: records/signal-vs-noise-draft-1-2026-12-14.md. Interview: records/signal-vs-noise-interview-2026-12-14.md. No draft 2 until Greg decides.

**The work in one sentence:** a pattern for leaders whose reports either cry wolf or stay green while the project fails - fixed rules decide what counts as a signal, AI investigates what the rules flag, a person reviews it and feeds back what was noise.

Note for Greg: the standing trusted-person seat (Renee Calloway, "who carries this?") was not on the confirmed team, so she did not speak. The form asks whether to add her before draft 2.

Facts checked in the files before the voices ran:
- Greg's interview answer 1, on a leader reacting to normal variation: "I have never experienced that to my knowledge." Draft 1 still lists false alarms first, with no story behind them.
- The Honeywell check confirmed rules-based models with probabilistic models on top, false positives from sensors and field devices, and operators' answers training the model. It did not confirm "millions of monitor signals worldwide" or false negatives, which draft 1 still says.

## The team
1. **Dr. Helen Marsh (adversarial, field expert)** - statistician, statistical process control. Says these are two different problems: variation is statistics, watermelons are people and honesty, and no rule or AI fixes a culture afraid to say red.
2. **Victor Osei** - reliability engineer, industrial alerting. Who tunes the rules, and what happens when the feedback is wrong.
3. **Karen Liu** - VP who reported project status to a charismatic CEO. Would a director use this, and what does it cost to tell the emperor.
4. **Tom Reddick** - CFO who owns the leadership dashboards. Can you take a baseline of signal to noise for status reports, and can "fewer watermelon projects" be counted.

## The voices (each speaks to the work only)

**Dr. Helen Marsh (adversarial, field expert).** You have two problems here with one name. The first is mine: a process varies, a leader sees a normal dip and calls a meeting. That is a statistics problem, and it has had a good answer since the 1920s - learn how much the process normally moves, draw limits from its own history, and leave it alone inside them. The second is a person who knows the project is failing and writes "green." That isn't variation. Nobody's instrument was noisy. Somebody decided. No control chart has ever caught that, because the data was never honest to begin with. Now read your own example. "People all knew it was going to be a stretch." Everyone knew. So the signal was received, by everyone, for the life of the project. What would your rule have told them? That scope is growing? They knew that too. I want you to answer that on the page, because it is the first thing a careful reader will ask: if everybody already knew, what does this pattern change? Third, you say the rules decide what counts as a signal and never say how. That is the whole craft. A rule that says "flag anything over five percent" is how you get the false alarms you're complaining about. Fourth, the words. You call a watermelon "noise" and then describe it as a suppression of "the important noise." In my field the important thing that got suppressed is the signal. A missed signal and a false alarm are two different errors, and they pull against each other: tighten the rule to catch more of one and you get more of the other. If you keep one name for both, the reader can't see that trade. Last, "deterministic AI." Fixed rules with predictable results are rules. They're good, I've spent a career on them. Calling them AI makes the reader think there is something new to buy.

**Victor Osei.** I've inherited alarm systems with thousands of alarms a day, and not one was designed that way. Each started as somebody's reasonable rule. So my first question is who owns the rules. Draft 1 has rules, an LLM and a person who investigates, and nobody whose job is to change a rule or delete one. Second, the feedback loop. "They need to give the AI feedback as to what the noise was so it can learn what is real and what is not." What learns? You just told me the rules are fixed and predictable - that's their virtue - so they don't learn. And the LLM doesn't remember last month unless somebody keeps a record and hands it back. So say what actually changes when a person marks something as noise. Is it a rule? A written list? Who approves it? Third, and this is the one that hurts people in my world: wrong feedback. Somebody marks an alarm as noise because it's the fourth one this week and they're tired. Or because it's their own project. Now you've taught the system to be quiet about the exact thing you built it for. In a plant, silencing an alarm has a name on it, a reason and an end date, and it comes back on by itself. Nothing in this draft does that. Fourth, the LLM explains what the rule flagged. It will write a very good explanation for why scope grew, and a good explanation is how a real alarm gets closed. I'd have it lay out evidence, for and against, and let the person close it. Fifth, every alarm needs an action and an owner. If nobody knows what to do when it fires, it shouldn't exist. And check your Honeywell line. What you verified is operators' answers training a probabilistic model that sits on top of fixed ones. That isn't an LLM explaining flags, and "millions of signals worldwide" wasn't confirmed.

**Karen Liu.** I read the part about the leader being "intimidating and charismatic" and my stomach turned over, because I've carried that status report into that room. Let me tell you how green happens. Nobody says "lie." You say yellow once, and he asks, very kindly, in front of everyone, whether you're the right person for this. After that you're green. So would I use this pattern? Start with who sees the flag. If it goes to him, I look like I set it on him. If it only comes to me, I already knew, and now there's a record that I knew. The draft says "a person reviews what the rules flag" and doesn't say which person, and for me that's the entire question. What would help is timing. If he and I agree on the first day, when everyone still loves the project, that scope growing past a certain number means we talk, then later the rule says it and I don't. Draft 1 never says when the rules get set or who agrees to them. Set them after things go bad and it looks like an attack. Then there's the leader. Every step in this pattern is for the people below him. What does he do the first time something turns red? If he goes hunting for whose fault it is, you'll have green rules by spring too. Last, the ERP story. A $200 million consolidation, a merger a few months later, a described leader - with your work history public, people who were there will know who that is, and people who weren't could probably work it out. "A former employer" doesn't hide him. I'd want you to be sure you're comfortable with that.

**Tom Reddick.** You want a baseline. For alerts I can do it: count how many fired last quarter, count how many led somebody to do something, divide. Fine. For status reports I can't, not going forward. A watermelon is green today, by definition. I only find out when it breaks open. So the honest baseline looks backward - take the projects that were canceled, reset or blew their budget in the last year or two, and count how many weeks each one reported green before that. That I can put on a page. "Fewer watermelon projects" worries me as a goal. If I tell people I want fewer, I'll get fewer reported. In the first few months of doing this right, red should go up. If the draft doesn't say that, a CFO will look at the first quarter and conclude it made things worse. Your number telling the truth was scope. I agree, and most places can't show it to me: there's a signed scope at the start, then change requests, and nobody adds them up. So which number, from where, against what baseline? If I have to build that first, say so. On the wording, Greg says the ratio goes down; signal to noise going down means it's getting worse. Anyone who owns a dashboard will stop right there. And tell me what it costs. Someone is reviewing flags every week. I'd like to know how many hours that is and what a missed one cost us, so I can put my own numbers next to each other.

## The decision list (each its own form question; persona in brackets; no recommendations)
1. Split the two problems, or say which one the page is about: normal variation is statistics, watermelon projects are people and honesty (Dr. Helen Marsh)
2. Answer on the page: if everyone already knew the ERP project was a stretch, what does this pattern change? (Dr. Helen Marsh)
3. Say how a rule tells normal movement from a real change - limits drawn from the process's own history (Dr. Helen Marsh)
4. Add a plain line that a false alarm and a missed signal are two different errors, and fixing one can make more of the other (Dr. Helen Marsh)
5. Call them fixed rules, not "deterministic AI" (Dr. Helen Marsh)
6. Name who owns the rules - who changes one and who deletes one (Victor Osei)
7. Say what actually changes when a person marks something as noise - fixed rules don't learn, and the LLM only knows what's kept in a record (Victor Osei)
8. Protect against wrong feedback: marking something as noise needs a name, a reason and an end date (Victor Osei)
9. Have the LLM lay out evidence for and against, not an explanation that closes the flag (Victor Osei)
10. Give every rule an action and an owner, or don't have the rule (Victor Osei)
11. Fix the Honeywell line to only what was verified (Victor Osei)
12. Say who sees a flag first (Karen Liu)
13. Set the rules with the leader on day one, before anyone is afraid (Karen Liu)
14. Say what the leader does the first time something turns red (Karen Liu)
15. Change the ERP story's details so the company and the leader can't be worked out - or decide you're comfortable with them as they are (Karen Liu)
16. Take the baseline backward: for projects that failed or reset, count the weeks they reported green first (Tom Reddick)
17. Say that red should go up at first (Tom Reddick)
18. Say where the scope number comes from and what it's compared to (Tom Reddick)
19. Add the cost: hours spent reviewing flags next to what a missed one cost - the reader's own numbers (Tom Reddick)

Opposites: item 1 pulls against Greg's Dec 14 decision that watermelon projects are part of the noise ("No watermelon projects are still a kind of noise. It is just a supression of the important noise"). Item 5 pulls against his "Deterministic AI" wording. Both are listed so he can reject them.

The ratio wording (up or down) is its own card: form item 2026-12-14-signal-ratio.

## What happens next
- Greg decides each item on form item 2026-12-14-signal. Draft 2 only after that.
