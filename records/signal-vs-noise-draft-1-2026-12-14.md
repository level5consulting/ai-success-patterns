# Signal vs. Noise - draft 1 (Dec 14, 2026, built in chat from Greg's interview + his decisions)
Source: records/signal-vs-noise-interview-2026-12-14.md. Greg's words where quoted. Public: "a former employer".

**The problem.** Noise comes two ways: false alarms that make leaders react to normal variation, and the suppression of the important noise. Greg: "watermelon projects are still a kind of noise. It is just a supression of the important noise." Watermelon projects: "Green on the outside but red and nasty on the inside." At a former employer, a $200M ERP consolidation stayed green; everyone knew it was a stretch, but the leader was "intimidating and charismatic" and people worked to keep him happy - "an emperors new clothes situation." The number telling the truth was scope: it "expanded faster then gas in a vaccum." It never officially went red; the spending stopped, and a few months later a merger was announced.

**Why AI makes it harder.** "People don't understand that current LLM are not deterministic. They assume that they can effectively write prompt and add guard rails to make the world all bright an rosey, when in fact it is littered with landmines of inaccuracy." "LLMs are amazing aggregators of words and images, control systems seem like they are just words and images, however there is more to it. In a control system there is intentional and unintentional misdirection."

**The pattern.** Two kinds of AI. Deterministic AI - written, follows predefined rules, predictable results - decides what counts as a signal. The LLM is "the legion of objective assistants who can dive into more information than was ever possible in the past" - it investigates and explains what the rules flag. Example: Honeywell sorting false positives and negatives out of millions of monitor signals worldwide (Me, Myself, and AI podcast) [VERIFY before publishing]. Ties to Models Are Not Good at Everything.

**People.** A person reviews what the rules flag - most of all a number that keeps quietly growing, like scope - because that's where intentional and unintentional misdirection hide: "That is where an AI and human can have the most impact." And the loop closes: "as the person continues to investigate the noise they need to give the AI feedback as to what the noise was so it can learn what is real and what is not."

**Measure.** Greg: "They need to have a base line for signal to noise ratio and they need to see it going down as the AI learns. IE less watermelon projects." (Wording note for the page: the ratio goes UP; the noise - false alarms and watermelon projects - goes down. Greg to confirm.) Value realized from pattern usage: insert your own numbers.

## Honeywell check (Dec 14, in chat)
Episode: "See, Think, Act, and Learn With AI: Honeywell Technologies's Suresh Venkatarayalu" - Me, Myself, and AI, Oct 27, 2026 (SVP & CTO, Honeywell Technologies). Verified from the transcript page (https://podscan.fm/e/ep_wabyjg488w54j3vd, first part only):
- Earlier systems "built around deterministic models, heuristic models" (safety-critical); newer ones probabilistic; Honeywell layers probabilistic models on top of deterministic ones (~2:52-3:47).
- "20 to 60% of false positive coming from sensor inputs or from field devices"; AI can eliminate those (~4:44).
- Building example (~6:11): the system asks operators whether an alert is a false positive, and their answers train the model - same as Greg's feedback loop.
NOT verified (from ChatGPT): the "85% accurate" figure and the 18:56 timestamp - not in the visible transcript. Don't use them unless Greg hears them in the episode.
