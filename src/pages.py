"""Writes the case study pages in /work/. Run from the repository root: python3 src/pages.py"""
import pathlib
V = "9"
GH = "https://github.com/"
LB, EA, T3, HA = (GH + r for r in ("ethanyen-nthu/LyricBar", "ethanyen-nthu/taiwan-ecoatlas", "ethanyen-nthu/Transform3D", "Harry1667/haquaso-game"))

def part(title, body):
    return f'<section class="part"><h2>{title}</h2><div>{body}</div></section>'

P = {}
P["lyricbar"] = dict(
    name="LyricBar", tone="plum", n=6.6, m=6.6, title="LyricBar: how it hears each word",
    lead="A free Mac app that shows the words of a song as they’re sung.",
    desc="How LyricBar times each sung word on your Mac, how that was measured, and what still doesn’t work.",
    facts=[("When", "First version 2 December 2026, still going"), ("My part", "It’s my project. I decide what goes in, test it and release it."),
           ("Built with", "Swift, and AI coding tools"), ("Price", "Free and open source, no account")],
    links=[("https://ethanyen-nthu.github.io/LyricBar/", "Download LyricBar"), (LB, "Read the code")],
    img=("lyricbar.avif", 1280, 720, "LyricBar in full screen: an album cover on the left and large lyrics on the right, with the words being sung lit up in white."),
    a=part("The problem", "<p>Most lyrics on the web are timed line by line, and often a little off. If you only know when a line starts, you have to guess when each word is sung. Fast parts, long notes and pauses all break the guess.</p>")
      + part("The idea", "<p>The words are already known. Only their times are missing. So LyricBar takes the voice out of the music, listens for the sounds the lyrics say must come next, and works out where each word falls.</p><p>It all runs on your own Mac. It keeps the times, throws the sound away and sends nothing anywhere.</p>"),
    moment=("plum", """<h2>Words lit within 0.3 seconds of being sung</h2>
<dl class="meter"><div style="--v:55%%"><dt>Guessing from the line times</dt><dd>55%%</dd></div><div class="good" style="--v:95%%"><dt>Listening to the song</dt><dd>95%%</dd></div></dl>
<p class="cap">Measured with the app’s own code on 16 songs in English, French, German and Spanish, with every word timed by hand. The two listening networks are other people’s open-source work. <a href="%s/tree/main/scripts/word-model">How it was measured</a></p>""" % LB),
    b=part("The bug I like most", "<p>LyricBar can add effects to your music, like an equalizer or reverb. To do that it plays its own changed copy of the sound. Until version 0.7.57 it was also listening to that copy, so it was trying to understand a song with an echo on top.</p><p>Now it listens to the music before any effect is added.</p>")
      + part("How I know it still works", f"<p>Every change runs more than 700 automated tests on a Mac in the cloud. Then a second check opens the real app, goes through its windows and settings, and looks up real lyrics.</p><p><a href=\"{LB}/tree/main/Tests\">See the tests</a></p>")
      + part("What isn’t good yet", f"<ul><li>The first time you play a song, some words still follow the guess. From the second play it uses what it heard.</li><li>Rap, choirs and voices behind heavy effects do worse.</li><li>In tests with a single singer, Mandarin reached 96%, Korean 82% and Japanese 77%. Real records in those languages haven’t been measured.</li><li>YouTube support is a beta and has had little testing on real Macs.</li></ul><p><a href=\"{LB}#honest-status\">The full list is in the project’s own notes</a></p>"),
    next="arsenal")

P["arsenal"] = dict(
    name="Handy Arsenal", tone="amber", n=10.9, m=6, title="Handy Arsenal: a 3D game in 30 hours",
    lead="A browser game where whatever you draw becomes your weapon. It won first place at a 2026 hackathon at National Taiwan Normal University.",
    desc="How three people built a 3D browser game in 30 hours, what Ethan Yen made, and the bug that kept the hero spinning.",
    facts=[("When", "December 2026, 30 hours"), ("My part", "The world: scenery, hero and camera. Later the monsters’ looks and the forging scene."),
           ("Team", "Three people. A teammate led it and built the forging and the server; another built the fighting."), ("Built with", "JavaScript, three.js and AI coding tools")],
    links=[("https://arsenal.looptw.com", "Play the game"), (HA, "Read the code")],
    img=("arsenal.avif", 1200, 750, "Handy Arsenal gameplay: a red-haired hero carrying a large hammer beside a glowing brick forge in an autumn forest."),
    a=part("How three of us worked at once", f"<p>Our captain split the game into three parts: the world, the fighting and the forging. One page described exactly how the parts talk to each other, and only he could change it. Each of us could then tear up our own part without breaking anyone else’s.</p><p><a href=\"{HA}/blob/main/docs/CONTRACT.md\">Read that page (in Chinese)</a></p>")
      + part("What I made", "<p>A mountain with four levels and a boss at the top, with cliffs, ruins, a bridge and a sky around it. The hero’s armor and the way he runs, swings and breathes. His cape is a small cloth simulation: it swings when he turns, and his arms and legs push it out of the way.</p>"),
    moment=("amber", """<h2>The hero wouldn’t stop spinning</h2>
<p class="wide">I added a lean and a sway on top of his running animation. The animation doesn’t reset every bone, so each frame’s turn was added to the last one, and he went round and round.</p>
<pre tabindex="0" role="region" aria-label="The fix, in JavaScript"><code>joints.forEach((joint, i) =&gt; joint.quaternion.copy(clean[i]));
update(dt);
joints.forEach((joint, i) =&gt; clean[i].copy(joint.quaternion));</code></pre>
<p class="cap">The fix puts each bone back to its clean position before the animation moves it again. <a href="%s/commit/c646f64">See the change</a></p>""" % HA),
    b=part("Another one", f"<p>The ghosts’ glowing ornaments kept shrinking to a dot and drifting off. Every ornament was meant to be a copy of one gem, but the function I used hands back the original when there’s nothing to convert. So each ghost squeezed the same gem a bit more. The fix was to copy it first.</p><p><a href=\"{HA}/commit/413d5d5\">See the change</a></p>")
      + part("What isn’t good yet", "<ul><li>It’s a hackathon game. We’ve hardly touched it since that weekend.</li><li>Forging depends on an outside AI service, so it can’t work offline.</li><li>The game’s text is in Chinese.</li></ul>"),
    next="ecoatlas")

P["ecoatlas"] = dict(
    name="Taiwan EcoAtlas", tone="sea", n=12.5, m=6.9, title="Taiwan EcoAtlas: a map that shows its gaps",
    lead="Taiwan’s public environmental data on one map, in English and Chinese, with the limits written beside it.",
    desc="How Taiwan EcoAtlas handles missing numbers, protects wildlife locations and checks its data.",
    facts=[("When", "November 2026"), ("My part", "It’s my project, from the sources to the design."),
           ("Built with", "Next.js, MapLibre, public data and AI coding tools"), ("Languages", "English and Traditional Chinese")],
    links=[("https://taiwan-ecoatlas.vercel.app", "Open the atlas"), (EA, "Read the code")],
    img=("ecoatlas.avif", 1200, 750, "Taiwan EcoAtlas home page: the headline “What the open data says about Taiwan’s environment, and what it leaves out” beside a map of Taiwan covered in weather and air stations."),
    a=part("The problem", "<p>Taiwan publishes a lot of environmental data, but each agency does it its own way, with its own dates, units and holes. A map can make all of that look equally certain. I wanted this one to say what each number can’t tell you.</p>"),
    moment=("sea", """<h2>I left a hole in the chart</h2>
<img loading="lazy" src="/img/atlas-gap.avif" width="1500" height="893" alt="Line chart of Taiwan’s average fine-particle pollution falling from 24.0 in 2013 to 12.8 in 2025. 2020 and 2021 are shaded and marked “not plotted”.">
<p class="cap">The ministry’s early figures for 2020 and 2021 don’t match its final series. A line straight through would have looked nicer. The page leaves the gap and says why. <a href="https://taiwan-ecoatlas.vercel.app/environment/air-over-time">Open this page</a></p>"""),
    b=part("Keeping animals safe", f"<p>The wildlife section uses a public record of animals found on roads. Exact spots could help someone find a rare animal, so protected and at-risk species are left out, and every remaining point is moved to the center of a 10 km square.</p><p>Of 46,416 records in the archive, the map shows the 10,841 that have passed those checks so far.</p><p><a href=\"{EA}/blob/main/WILDLIFE_DATA.md\">Read the rules I used</a></p>")
      + part("How I know it still works", f"<p>Tests run on every change: the numbers, the pages and the map itself in a real browser. The November release also passed 23 checks on the live site.</p><p><a href=\"{EA}/tree/main/tests\">See the tests</a></p>")
      + part("What isn’t good yet", f"<ul><li>Land cover is mapped for 19 of Taiwan’s 22 counties.</li><li>The tree counts are for Taipei’s parks and riversides only.</li><li>Temperatures since 1950 come from a computer model of past weather, not from thermometers.</li><li>Live air and weather readings aren’t kept, so you can’t look back through them.</li></ul><p><a href=\"{EA}/blob/main/DATA_QUALITY.md\">All the known limits</a></p>"),
    next="transform3d")

P["transform3d"] = dict(
    name="Transform3D", tone="black", n=10.5, m=10.5, title="Transform3D: designing the side you can’t see",
    lead="One flat picture in, one 3D model out, on your own computer.",
    desc="How Transform3D turns a flat picture into a game-ready 3D model, and where the AI model it builds on is still better.",
    facts=[("When", "December 2026"), ("My part", "It’s my project, made for the same hackathon as Handy Arsenal."),
           ("Built with", "Python, Stable Fast 3D and AI coding tools"), ("Price", "Free and open source, MIT license")],
    links=[(T3, "Read the code")],
    img=("t3d-compare.avif", 1800, 555, "The same cup three ways: the flat input picture, the gray and blurry model Stable Fast 3D makes by itself, and Transform3D’s sharper, full-color model."),
    a=part("The problem", "<p>Stable Fast 3D is an AI model that guesses a 3D shape from one picture. For game weapons its guess often comes out puffy, shiny and blurry.</p>")
      + part("What my tool adds", "<ol><li>It works out what the item is: a sword, a hammer, a shield, or something new.</li><li>It sets a thickness that suits it. A blade gets an edge, a handle gets rounded.</li><li>It paints your original picture back on, so the detail stays sharp.</li><li>It designs the sides and adds a cartoon outline.</li></ol>"),
    moment=("black", """<h2>A picture says nothing about its sides</h2>
<img loading="lazy" src="/img/t3d-sides.avif" width="1500" height="1146" alt="A dagger and a hammer before and after. Before, their sides are smeared and shapeless. After, the hammer has clean, framed panels and the dagger’s gems carry around its edge.">
<p class="cap">The tool traces the item’s outline, unrolls it into a long band and draws that band at true scale. Straight edges stay straight, and gems carry on around the corner. <a href="%s/blob/main/docs/HOW_IT_WORKS.md">How it works, step by step</a></p>""" % T3),
    b=part("Where the original is better", "<p>Stable Fast 3D makes a material that reacts to light, and it guesses the back of the item. Mine has flat color and copies the front onto the back. If you want the original shape, one word after the picture keeps it.</p>")
      + part("What isn’t good yet", "<ul><li>Round things are hardest. The cup’s side still shows stretched swirls.</li><li>There’s no skeleton or animation, so it suits items, not characters.</li><li>The automatic test checks that a valid model comes out. It can’t tell whether it looks good. I check that by eye.</li></ul>"),
    next="lyricbar")

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Ethan Yen</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#052e34">
<link rel="canonical" href="https://ethanyen-nthu.github.io/work/{slug}/">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://ethanyen-nthu.github.io/work/{slug}/">
<meta property="og:image" content="https://ethanyen-nthu.github.io/img/share-{slug}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/touch.png">
<link rel="preload" href="/familjen.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/dela.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={v}">
</head>
<body class="case" id="top">
<a class="skip" href="#main">Skip to the page</a>
<header class="bar">
  <div class="wrap top">
    <a class="name" href="/">Ethan Yen</a>
    <nav aria-label="Main">
      <a href="/#work">Work</a>
      <a href="/#experience">Experience</a>
      <a href="/#education">Education</a>
      <a href="/#story">Story</a>
      <a href="/#contact">Contact</a>
    </nav>
  </div>
</header>
"""
for slug, p in P.items():
    nx = P[p["next"]]
    src, w, h, alt = p["img"]
    links = " ".join(f'<a class="button {"solidb" if i == 0 else "line"}" href="{u}">{t}</a>' for i, (u, t) in enumerate(p["links"]))
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    html = HEAD.format(slug=slug, v=V, title=p["title"], desc=p["desc"]) + f"""<main id="main">
<div class="solid {p['tone']} case-top"><div class="wrap">
  <h1 class="mega" style="--n:{p['n']};--m:{p['m']}">{p['name']}</h1>
  <p class="wide">{p['lead']}</p>
  <p class="go">{links}</p>
  <img style="view-transition-name:shot-{slug}" src="/img/{src}" width="{w}" height="{h}" alt="{alt}" fetchpriority="high">
  <dl class="facts">{facts}</dl>
</div></div>
<div class="solid"><div class="wrap">{p['a']}</div></div>
<div class="solid {p['moment'][0]} moment"><div class="wrap">{p['moment'][1]}</div></div>
<div class="solid"><div class="wrap">{p['b']}</div></div>
</main>
<footer>
<a class="nextup {nx['tone']}" href="/work/{p['next']}/"><span class="wrap"><span>Next project</span> <span class="mega" style="--n:{nx['n']};--m:{nx['m']}">{nx['name']}</span></span></a>
<div class="solid deep contact last"><div class="wrap">
  <div class="me"><img loading="lazy" src="/img/ethan.avif" width="480" height="480" alt="Ethan Yen"><p class="wide">Questions about any of this? I’m happy to walk you through it.</p></div>
  <p class="email"><a href="mailto:ethanyen@gapp.nthu.edu.tw">ethanyen@<wbr>gapp.nthu.edu.tw</a></p>
  <p class="contact-row"><a href="/#work">All my work</a> <a href="/Ethan_Yen_Resume.pdf" download>Download résumé (PDF)</a> <a href="https://github.com/ethanyen-nthu">GitHub: ethanyen-nthu</a></p>
</div></div>
</footer>
</body>
</html>
"""
    d = pathlib.Path("work") / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html)
    print(d)
