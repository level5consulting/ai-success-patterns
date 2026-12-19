#!/usr/bin/env python3
"""Build the three post sections - fables/, bourbon/ and stories/ - from the POSTS list below.
Greg, Dec 16: "This will get huge, I would like a page for each of the 3 items" (names: Fables; Bourbon; Stories).
Usage: python3 ops/tools/build_posts.py <site_root> [fable bourbon story]   then run build_menu.py <site_root>.
Name the kinds to build only those sections (each is published on its own "publish").
Post text goes in word for word as posted. Images live in <site_root>/<section>/images/ and need Greg's approval first.
The page shell (head, styles, menu, footer) is taken from sessions/index.html so the section always matches the site.
Nothing here links to GitHub and no page carries a copy-paste prompt (Greg, Dec 2)."""
import html, os, re, sys

root = sys.argv[1]
# kind -> folder, name, lead line, share image
SECTIONS = {
 'fable': ('fables', 'Fables', 'Wizards, scrolls and magic mirrors. Short fables Greg Stellflue posts on Fridays, each with the pattern behind it.', 'the-endless-scroll.jpg'),
 'bourbon': ('bourbon', 'Bourbon', "Greg Stellflue's bourbon posts, kept in one place, most with the pattern behind the pour.", 'knob-creek-12-at-costco.jpg'),
 'story': ('stories', 'Stories', 'Stories told in pictures, with the pattern behind them.', 'keep-ai-beautiful-4.jpg'),
}
want = sys.argv[2:] or list(SECTIONS)
P = '../patterns/'

POSTS = [
 dict(id='the-friendly-crystal', kind='fable', title='The Friendly Crystal', date='December 18, 2026',
  img='the-friendly-crystal.jpg', alt='A young witch on a country road holds up a cloudy crystal ball showing three unfriendly faces: a merchant, a farmer and a rival.',
  blurb='A witch asks her crystal ball about her plan. It loves everything. The Guild master does not.',
  links=[(P+'08-assemble-the-team.html', 'Assemble the Team', 'The pattern behind the fable')], pack='starter',
  text='''If your AI has loved every idea you've had this week, this one is for you. #FableFriday

The night before she pitched the Merchants' Guild, a young witch asked her crystal ball what it thought of her plan.

"Brilliant," it said. She asked about her prices. "Wise." She asked about her rivals. "None worth worrying about." She went to bed happy.

The next morning, the Guild master turned to her fourth page and asked, "Whose customers are you taking?"

She didn't have an answer. The rest of the hour was polite.

On the road home she held up the crystal and said, "Be the merchant who said no this morning. Then be the farmer who'd buy from me. Then be the rival across the bridge."

The crystal clouded over and spoke in three voices. None of them were friendly. Her next pitch went better.

And that's why we say: Assemble the Team.

Assemble the Team is one of five free skills in my starter pack, for Claude, ChatGPT, Gemini or Copilot. #AI #AISuccessPatterns'''),
 dict(id='the-endless-scroll', kind='fable', title='The Endless Scroll', date='December 11, 2026',
  img='the-endless-scroll.jpg', alt='An archmage at the top of a tower staircase holds a scroll that runs down every step, out the door and across the courtyard to a puzzled owl.',
  blurb='An archmage keeps three months of decisions in one endless conversation. Then the Council asks why.',
  links=[(P+'25-the-chat-is-not-your-memory.html', 'The Chat Is Not Your Memory', 'The pattern behind the fable')], pack='starter',
  text='''Fridays get a fable. This week, an archmage who kept everything in one long conversation. #FableFriday

Archmage Theo spent three months choosing a new supplier of dragon-fire for his tower - all of it in one endless conversation with his enchanted scroll. It never forgot a thing, and never complained. It just grew longer.

In the third month, the Council of Elders asked why he had ruled out the cheapest supplier.

Theo asked the scroll. It answered at once, in fine gold ink, with a clear and confident reason. Nobody had ever said it.

He unrolled the scroll down the tower stairs and out into the courtyard. The real reason was in there somewhere, between a supper order and a note to the guild's lawyers. He never found it.

He told the Council, "I'll send an owl shortly," which is what archmages say when they don't know.

Now Theo keeps one page: what we decided, why, and who said so. The scroll reads it every morning.

And that's why we say: The Chat Is Not Your Memory.

The Chat Is Not Your Memory is a free skill now for Claude, ChatGPT, Gemini or Copilot. Check out aisuccesspatterns.com #AI #AISuccessPatterns'''),
 dict(id='the-wizard-who-asked-first', kind='fable', title='The Wizard Who Asked First', date='December 5, 2026',
  img='the-wizard-who-asked-first.jpg', alt='A queen on her throne studies one plain, ink-smudged scroll beside a young wizard in a muddy green cloak. Eight gold-sealed scrolls lie ignored at her feet.',
  blurb='Nine wizards, nine scrolls, one flood. Only one of them asked someone who had watched the river.',
  links=[(P+'05-avoid-ai-slop.html', 'Avoid AI Slop with an LLM Interview', 'The pattern behind the fable')], pack='starter',
  text='''I'm starting a fable series. #FableFriday

The queen of a small river kingdom asked her nine wizards how to stop the spring floods.

The night before, eight of them asked the Mirror of Answers. Eight scrolls arrived sealed in gold, and every one recommended "a harmonized enchantment of proactive flood resilience."

The ninth, young Wren, didn't start with the Mirror. She climbed to the hut of old Maud, who had watched that river for sixty springs, and asked her questions until the candle burned out. Where does the water rise first? What changed the year it got worse? Who saw it happen?

Then Wren wrote it all down and asked the Mirror to help her say it plainly.

Hers was the only scroll that mentioned the beaver dam on the east fork.

The queen read nine scrolls. She remembered one.

And that's why we say: Avoid AI Slop - start with the interview.

The interview is a free skill now for Claude, ChatGPT, Gemini or Copilot. Check out aisuccesspatterns.com #AI #AISuccessPatterns'''),
 dict(id='last-trip-to-louisville', kind='bourbon', title='My Last Trip to Louisville', date='December 17, 2026',
  img='last-trip-to-louisville.jpg', alt='A rental moving truck backed up to a brick house on a tree-lined street, with three bourbon bottles on the porch step.',
  blurb='Some meetings you give to AI so you have more time for the ones you never would.',
  links=[(P+'29-give-the-meeting-a-facilitator.html', 'Give the Meeting a Facilitator', 'The pattern behind the pour')], pack='starter',
  text='''This week I've been all about making meetings shorter. In Tuesday's Taco 'bout AI, Dan took a three hour ops review down to one.

Last weekend I had a meeting I never wanted to end.

I took my last trip to Louisville. My son is moving away, so it is a sad time. I did get one each of my favorites. Buffalo Trace, Eagle Rare 10 year and Blanton's. #Bourbon

No agenda. No facilitator. No action items. Some meetings you give to AI so you have more time for the ones you never would. #ThirstyThursday #AI'''),
 dict(id='knob-creek-12-at-costco', kind='bourbon', title='Knob Creek 12 Year, at Costco', date='December 10, 2026',
  img='knob-creek-12-at-costco.jpg', alt='A man in a quarter-zip sweater stands by a loaded cart in a warehouse store, holding up a bottle of bourbon with a pleased half-smile.',
  blurb='Sometimes things show up in places you would least expect.',
  links=[('../index.html#patterns', 'All the patterns', 'Where the PowerPoint slide ended up')], pack='starter',
  text='''Did you hear about the bottle of Knob Creek 12 year I picked up? Found it at Costco of all places. Sometimes things show up in places you would least expect. #ThirstyThursday

This is a smooth bourbon with a nice Kentucky hug. It is not as much of a bite as Eagle Rare but it is enough. I do like my bourbon to bite back a little. If you don't this might be too much for you. The finish is an explosion of flavors with hints of caramel and vanilla. #Bourbon

Kind of like these patterns. I can't believe how they came from a PowerPoint slide that was a recipe for AI success, connected to the gang of four, revised through things like LinkedIn and going to movies to where we are now.

Every one of them is a free skill now for Claude, ChatGPT, Gemini or Copilot. #AI #AISuccessPatterns

Start with the free starter pack. Check out aisuccesspatterns.com'''),
 dict(id='build-your-own-blend', kind='bourbon', title='Build Your Own Blend', date='December 3, 2026',
  img='build-your-own-blend.jpg', alt='A man measures bourbon into a small glass cylinder behind six tasting glasses, with a notebook and an empty bottle with a blank label beside him.',
  blurb='Six bourbons, none of them mine. The recipe is, and so is the name on the label.',
  links=[('../sessions/index.html#s4', 'One Routine, Seven Patterns', 'The session this post is about')], pack='starter',
  text='''Thirsty Thursday.

This one is on my wish list.

Right next to the Louisville Slugger Museum & Factory in Louisville, Big Bat Bourbon lets you build your own bourbon. They give you six to work with - three straight bourbons, and three finished in cherry, maple and smoked oak. You work out your own recipe. They bottle it and label it while you wait.

I haven't done it yet. But I know how I'd build mine.

I would use one of the three straights with the biggest bite and the cherry and maple wood. I am not a fan of smoky.

Here's the part I like. None of the six bourbons is mine. Someone else made every one of them. The recipe is mine, and so is the name on the label.

That's what Tuesday's session was about. One Routine, Seven Patterns: seven patterns, every one of them ready-made. String them into one routine, put your own stories in it, and it becomes yours.

The parts can come off the shelf. The recipe is where your name goes.

Links in the first comment.

Bringing back the past to help our future.

#AI #AISuccessPatterns #ThirstyThursday #Bourbon #Leadership'''),
 dict(id='no-pour-this-week', kind='bourbon', title='No Pour This Week', date='November 20, 2026',
  img='no-pour-this-week.jpg', alt='A small-town bottle shop glowing at dusk, seen past the open door of a car with a folded blanket and an overnight bag on the seat.', blurb="Louisville, the Bourbon Trail, and not a single bottle bought.", links=[], pack=None,
  text='''Bourbon Friday.

No pour this week.

I spent part of this week in Louisville. If you know bourbon, you know what that means. Distilleries down every road, bottle shops with things you never see up north, the Bourbon Trail practically calling my name.

I didn't buy a single bottle.

I was there to take care of family. And sometimes you need to set everything else down and focus on the most important things.

The bourbon will still be there next time. So will the work. This week, neither one was the point.

Back to the barrel next week.

Bringing back the past to help our future.

#BourbonFriday #Bourbon #Family #Louisville'''),
 dict(id='three-ages-one-lesson', kind='bourbon', title='Three Ages, One Lesson', date='November 6, 2026',
  img='three-ages-one-lesson.jpg', alt='Three tasting glasses of bourbon from pale gold to deep copper, with handwritten cards reading 2, 10 and 23.', blurb='2 years, 10 years and 23 years in the barrel. Age alone is not the point.',
  links=[(P+'03-test-adversarially.html', 'Test Adversarially', 'Test it'), (P+'12-ghost-in-the-workflow.html', 'Ghost in the Workflow', 'Document it'),
         (P+'10-models-are-not-good-at-math.html', 'Models Are Not Good at Everything', "Know when it's wrong")], pack='library',
  text='''Bourbon Friday. \U0001F943 This week's flight: three ages, one lesson.

2 years - Hardin's Creek Colonel James B. Beam. The legal minimum to call it straight bourbon. Like all young bourbons, this one is still a little hot and not for the faint of heart. This is the AI expert with 18 months in the barrel. Backwards hat, shacket, ring light, 10-step framework. I'd laugh harder, but my title is Chief AI Evangelist.

10 years - Eagle Rare. You all know this is one of my favorites. 2 words: Kentucky Huggin' Smooth. (I know it is 3 words. That is just my humor.) Enough time to learn something, still plenty in the barrel. This is the person who's actually built things with AI, broken them, and fixed them.

23 years - Pappy Van Winkle's Family Reserve. I have no idea. If I can start to make some money on these patterns, maybe I can afford some. Here's the part my fellow gray-hairs won't like. A 23-year barrel starts with 53 gallons and ends with about 14. Leave it long enough and the angels take most of it. Age alone isn't the point. What's still in the barrel is.

I've got 40 years of automation in mine. What survived the angel's share: test it, document it, know when it's wrong. Those lessons were distilled long before anyone called it AI.

Youngsters, borrow those lessons. Old-timers, use them.

Bringing back the past to help our future.

#FridayBourbonFlight #Bourbon #AI #AISuccessPatterns'''),
 dict(id='keep-ai-beautiful', kind='story', title='Keep AI Beautiful', date='December 14, 2026',
  img='keep-ai-beautiful-4.jpg', alt='A man stands on a bridge between a smoke-filled landscape of data centers and a green river valley at sunset.',
  blurb='We are flooding the world with simple ideas in enormous packages. I see two destinations.',
  links=[(P+'05-avoid-ai-slop.html', 'Avoid AI Slop with an LLM Interview', 'Teach your AI how you sound')], pack='starter',
  # figures go after the paragraph that starts with the key, in Greg's order: library, mailroom, lost skill, bridge
  figures={'We are flooding': ('keep-ai-beautiful-1.jpg', 'A woman holding one sheet of paper stands dwarfed in an endless library of identical thick volumes.'),
           'We are doing the same': ('keep-ai-beautiful-2.jpg', 'A woman with a handwritten letter looks through a doorway into a warehouse where robots sort mountains of unopened mail.'),
           'What worries me': ('keep-ai-beautiful-3.jpg', 'A man watches his laptop turn out charts while he remembers his younger self drawing the idea on a whiteboard.'),
           'I see two': ('keep-ai-beautiful-4.jpg', 'A man stands on a bridge between a smoke-filled landscape of data centers and a green river valley at sunset.')},
  text='''Remember the Keep America Beautiful commercials from the 70s? I think we need something like that for AI.

We are flooding social media and websites with simple ideas wrapped in enormous packages, teaching ourselves and AI that bigger is better.

We are doing the same thing in our inboxes, only the pollution is less visible. We already have AI writing emails for AI to read.

What worries me most is that as we teach AI to do our thinking, our own ability to think may wither away.

I see two destinations for this AI curve. One looks like The Matrix. The other looks like Star Trek, with green spaces, clean air and technology making our lives better.

I'd rather live in Star Trek.

If you haven't created a set of writing and talking techniques for your AI, I suggest you do. Start with two simple rules:

Shorter is better. Get to the point.'''),
]
PACK = {'starter': ('../starter-pack/', 'Get the starter pack - free', 'Five patterns as ready-to-load skills for Claude, ChatGPT, Gemini or Copilot. Tell us where to send it and we\'ll email you the download.'),
        'library': ('../library-pack/', 'Get the library pack - free', 'The rest of the library as ready-to-load skills for Claude, ChatGPT, Gemini or Copilot. Tell us where to send it and we\'ll email you the download.')}

CSS = '''<style>
.post-group{margin:40px 0 0}
.post-group h2{font-family:var(--font-display);font-size:1.55rem;margin:0 0 16px;color:var(--fg)}
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
.post-card{background:var(--bg-card);border:1px solid var(--rule);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--fg);display:flex;flex-direction:column}
.post-card:hover{border-color:var(--accent)}
.post-card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}
.post-card .noimg{aspect-ratio:16/9;background:var(--tag-acc);color:var(--tag-acc-fg);display:flex;align-items:center;justify-content:center;padding:18px;text-align:center;font-family:var(--font-display);font-weight:700;font-size:1.5rem;line-height:1.2}
.graphic-zone.has-graphic{padding:0;min-height:0;background:none}
.graphic-zone.has-graphic img{width:100%;height:auto;border-radius:12px;display:block}
@media(min-width:1000px){.col>.page-wrap.no-hero>.use-pattern-strip{grid-row:3 / span 60}}
.post-card div{padding:16px 18px 18px;display:flex;flex-direction:column;gap:6px}
.post-card .t{font-family:var(--font-display);font-weight:700;font-size:1.15rem;line-height:1.25}
.post-card .b{color:var(--fg-mid);font-size:.95rem}
.post-date{font-size:.85rem;color:var(--fg-sub)}
.post-fig{margin:24px 0}
.post-fig img{width:100%;height:auto;border-radius:12px;display:block}
.post-text{max-width:66ch;font-size:1.08rem;line-height:1.7;color:var(--fg)}
.post-text p{margin:0 0 1.05em}
.post-text .ht{color:var(--fg-sub)}
.post-more{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:40px;padding-top:20px;border-top:1px solid var(--rule)}
.post-more a{color:var(--accent)}
</style>'''

src = open(os.path.join(root, 'sessions/index.html'), encoding='utf-8').read()
main_a, main_b = src.index('<main class="page-wrap">'), src.index('</main>') + len('</main>')
shell_top, shell_end = src[:main_a], src[main_b:]
shell_end = shell_end.replace('Want this taught to your team?', 'Put a pattern to work')
esc = lambda s: html.escape(s, quote=False)


def page(title, desc, url, img, body):
    top = shell_top
    top = re.sub(r'<title>.*?</title>', lambda m: f'<title>{esc(title)}</title>', top)
    for prop, val in (('og:title', title), ('og:description', desc), ('og:url', url), ('og:image', img)):
        top, n = re.subn(rf'(<meta property="{prop}" content=")[^"]*(">)', lambda m: m.group(1) + html.escape(val) + m.group(2), top)
        assert n == 1, prop
    top, n = re.subn(r'(<link rel="canonical" href=")[^"]*(">)', lambda m: m.group(1) + url + m.group(2), top)
    assert n == 1
    top = top.replace('\n<div class="app">', CSS + '\n\n<div class="app">', 1)
    return top + body + shell_end


def para(t):
    t = esc(t)
    return '      <p>' + re.sub(r'(#[A-Za-z]+)', r'<span class="ht">\1</span>', t) + '</p>'


for k in want:
    folder, SECTION, LEAD, share = SECTIONS[k]
    SITE = f'https://aisuccesspatterns.com/{folder}/'
    os.makedirs(os.path.join(root, folder), exist_ok=True)
    cards = ['  <section class="post-group" aria-label="Posts">\n    <div class="post-grid">']
    for p in [p for p in POSTS if p['kind'] == k]:
        im = f'<img src="images/{p["img"]}" alt="" loading="lazy" width="1672" height="941">' if p['img'] else f'<span class="noimg" aria-hidden="true">{esc(p["title"])}</span>'
        cards.append(f'      <a class="post-card" href="{p["id"]}.html">{im}<div><span class="post-date">{p["date"]}</span><span class="t">{esc(p["title"])}</span><span class="b">{esc(p["blurb"])}</span></div></a>')
    cards.append('    </div>\n  </section>')
    body = f'''<main class="page-wrap">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../index.html">Library</a>
    <span class="sep">›</span>
    <span>{SECTION}</span>
  </nav>

  <header class="pattern-header">
    <h1 class="pattern-title">{SECTION}</h1>
    <p class="pattern-lead">{esc(LEAD)}</p>
  </header>

''' + '\n'.join(cards) + '\n</main>'
    open(os.path.join(root, folder, 'index.html'), 'w', encoding='utf-8').write(
        page(f'{SECTION} - AI Success Patterns', LEAD, SITE, SITE + 'images/' + share, body))

for p in [p for p in POSTS if p['kind'] in want]:
    folder, SECTION, _, _ = SECTIONS[p['kind']]
    SITE = f'https://aisuccesspatterns.com/{folder}/'
    same = [q for q in POSTS if q['kind'] == p['kind']]
    i = same.index(p)
    prev = same[i + 1] if i + 1 < len(same) else None
    nxt = same[i - 1] if i else None
    figs = p.get('figures', {})
    out = []
    for t in p['text'].split('\n\n'):
        out.append(para(t))
        for key, (f, alt) in figs.items():
            if t.startswith(key):
                out.append(f'      <figure class="post-fig"><img src="images/{f}" alt="{html.escape(alt)}" width="832" height="465" loading="lazy"></figure>')
    assert sum('<figure' in x for x in out) == len(figs)
    hero = '' if figs or not p['img'] else f'''  <figure class="graphic-zone has-graphic">
    <img src="images/{p['img']}" alt="{html.escape(p['alt'])}" width="1672" height="941" loading="eager">
  </figure>

'''
    pack = ''
    if p['pack']:
        h, b, d = PACK[p['pack']]
        pack = f'''
  <section class="use-pattern-strip" aria-label="Get the patterns">
  <h2>Get the patterns</h2>
  <p>{esc(d)}</p>
  <a class="use-pattern-btn" href="{h}" style="text-decoration:none">{b}</a>
</section>
'''
    rel = ''
    if p['links']:
        rel = '''
  <aside class="related">
    <h2 class="related-heading">''' + ('The patterns behind it' if len(p['links']) > 1 else 'Behind the post') + '''</h2>
    <div class="related-grid">
''' + '\n'.join(f'''      <a href="{h}" class="related-card">
        <span class="related-title">{esc(t)}</span>
        <span class="related-rel">{esc(r)}</span>
      </a>''' for h, t, r in p['links']) + '''
    </div>
  </aside>
'''
    more = f'  <nav class="post-more" aria-label="More posts"><span>' + (f'Earlier: <a href="{prev["id"]}.html">{esc(prev["title"])}</a>' if prev else f'<a href="index.html">All {SECTION.lower()}</a>') + '</span><span>' + (f'Next: <a href="{nxt["id"]}.html">{esc(nxt["title"])}</a>' if nxt else '') + '</span></nav>\n'
    body = f'''<main class="page-wrap{'' if hero else ' no-hero'}">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../index.html">Library</a>
    <span class="sep">›</span>
    <a href="index.html">{SECTION}</a>
    <span class="sep">›</span>
    <span>{esc(p['title'])}</span>
  </nav>

  <header class="pattern-header">
    <h1 class="pattern-title">{esc(p['title'])}</h1>
    <p class="post-date">Greg Stellflue - {p['date']}</p>
  </header>

{hero}  <article class="post-text">
''' + '\n'.join(out) + f'\n  </article>\n{pack}{rel}\n{more}</main>'
    img = SITE + 'images/' + p['img'] if p['img'] else 'https://aisuccesspatterns.com/assets/share/default.jpg'
    open(os.path.join(root, folder, f'{p["id"]}.html'), 'w', encoding='utf-8').write(
        page(p['title'], p['blurb'], SITE + p['id'] + '.html', img, body))
print(', '.join(f"{SECTIONS[k][1]}: {sum(p['kind'] == k for p in POSTS)}" for k in want))
