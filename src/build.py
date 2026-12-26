"""Builds every page of the site. Run from the repository root: python3 src/build.py"""
import pathlib
V = "10"
SITE = "https://ethanyen-nthu.github.io"
MAIL = "ethanyen@gapp.nthu.edu.tw"
GH = "https://github.com/"
LB, EA, T3, HA = (GH + r for r in ("ethanyen-nthu/LyricBar", "ethanyen-nthu/taiwan-ecoatlas", "ethanyen-nthu/Transform3D", "Harry1667/haquaso-game"))

def part(title, body):
    return f'<section class="part"><h2>{title}</h2><div>{body}</div></section>'

P = {}
P["lyricbar"] = dict(
    name="LyricBar", title="LyricBar: how it hears each word",
    lead="A free Mac app that shows the words of a song as they’re sung.",
    desc="How LyricBar times each sung word on your Mac, how that was measured, and what still doesn’t work.",
    facts=[("When", "First version 2 December 2026, still going"), ("My part", "It’s my project. I decide what goes in, test it and release it."),
           ("Built with", "Swift, and AI coding tools"), ("Price", "Free and open source, no account")],
    links=[("https://ethanyen-nthu.github.io/LyricBar/", "Download LyricBar"), (LB, "Read the code")],
    img=("lyricbar.avif", 1280, 720, "LyricBar in full screen: an album cover on the left and large lyrics on the right, with the words being sung lit up in white."),
    a=part("The problem", "<p>Most lyrics on the web are timed line by line, and often a little off. If you only know when a line starts, you have to guess when each word is sung. Fast parts, long notes and pauses all break the guess.</p>")
      + part("The idea", "<p>The words are already known. Only their times are missing. So LyricBar takes the voice out of the music, listens for the sounds the lyrics say must come next, and works out where each word falls.</p><p>It all runs on your own Mac. It keeps the times, throws the sound away and sends nothing anywhere.</p>"),
    moment=("""<h2>Words lit within 0.3 seconds of being sung</h2>
<dl class="meter"><div style="--v:55%"><dt>Guessing from the line times</dt><dd>55%</dd></div><div class="good" style="--v:95%"><dt>Listening to the song</dt><dd>95%</dd></div></dl>
<p class="muted">Measured with the app’s own code on 16 songs in English, French, German and Spanish, with every word timed by hand. The two listening networks are other people’s open-source work. <a href="%s/tree/main/scripts/word-model">How it was measured</a></p>""".replace("%s", LB)),
    b=part("The bug I like most", "<p>LyricBar can add effects to your music, like an equalizer or reverb. To do that it plays its own changed copy of the sound. Until version 0.7.57 it was also listening to that copy, so it was trying to understand a song with an echo on top.</p><p>Now it listens to the music before any effect is added.</p>")
      + part("How I know it still works", f"<p>Every change runs more than 700 automated tests on a Mac in the cloud. Then a second check opens the real app, goes through its windows and settings, and looks up real lyrics.</p><p><a href=\"{LB}/tree/main/Tests\">See the tests</a></p>")
      + part("What isn’t good yet", f"<ul><li>The first time you play a song, some words still follow the guess. From the second play it uses what it heard.</li><li>Rap, choirs and voices behind heavy effects do worse.</li><li>In tests with a single singer, Mandarin reached 96%, Korean 82% and Japanese 77%. Real records in those languages haven’t been measured.</li><li>YouTube support is a beta and has had little testing on real Macs.</li></ul><p><a href=\"{LB}#honest-status\">The full list is in the project’s own notes</a></p>"),
    next="arsenal")

P["arsenal"] = dict(
    name="Handy Arsenal", title="Handy Arsenal: a 3D game in 30 hours",
    lead="A browser game where whatever you draw becomes your weapon. It won first place at a 2026 hackathon at National Taiwan Normal University.",
    desc="How three people built a 3D browser game in 30 hours, what Ethan Yen made, and the bug that kept the hero spinning.",
    facts=[("When", "December 2026, 30 hours"), ("My part", "The world: scenery, hero and camera. Later the monsters’ looks and the forging scene."),
           ("Team", "Three people. A teammate led it and built the forging and the server; another built the fighting."), ("Built with", "JavaScript, three.js and AI coding tools")],
    links=[("https://arsenal.looptw.com", "Play the game"), (HA, "Read the code")],
    img=("arsenal.avif", 1200, 750, "Handy Arsenal gameplay: a red-haired hero carrying a large hammer beside a glowing brick forge in an autumn forest."),
    a=part("How three of us worked at once", f"<p>Our captain split the game into three parts: the world, the fighting and the forging. One page described exactly how the parts talk to each other, and only he could change it. Each of us could then tear up our own part without breaking anyone else’s.</p><p><a href=\"{HA}/blob/main/docs/CONTRACT.md\">Read that page (in Chinese)</a></p>")
      + part("What I made", "<p>A mountain with four levels and a boss at the top, with cliffs, ruins, a bridge and a sky around it. The hero’s armor and the way he runs, swings and breathes. His cape is a small cloth simulation: it swings when he turns, and his arms and legs push it out of the way.</p>"),
    moment=("""<h2>The hero wouldn’t stop spinning</h2>
<p>I added a lean and a sway on top of his running animation. The animation doesn’t reset every bone, so each frame’s turn was added to the last one, and he went round and round.</p>
<pre tabindex="0" role="region" aria-label="The fix, in JavaScript"><code>joints.forEach((joint, i) =&gt; joint.quaternion.copy(clean[i]));
update(dt);
joints.forEach((joint, i) =&gt; clean[i].copy(joint.quaternion));</code></pre>
<p class="muted">The fix puts each bone back to its clean position before the animation moves it again. <a href="%s/commit/c646f64">See the change</a></p>""".replace("%s", HA)),
    b=part("Another one", f"<p>The ghosts’ glowing ornaments kept shrinking to a dot and drifting off. Every ornament was meant to be a copy of one gem, but the function I used hands back the original when there’s nothing to convert. So each ghost squeezed the same gem a bit more. The fix was to copy it first.</p><p><a href=\"{HA}/commit/413d5d5\">See the change</a></p>")
      + part("What isn’t good yet", "<ul><li>It’s a hackathon game. We’ve hardly touched it since that weekend.</li><li>Forging depends on an outside AI service, so it can’t work offline.</li><li>The game’s text is in Chinese.</li></ul>"),
    next="ecoatlas")

P["ecoatlas"] = dict(
    name="Taiwan EcoAtlas", title="Taiwan EcoAtlas: a map that shows its gaps",
    lead="Taiwan’s public environmental data on one map, in English and Chinese, with the limits written beside it.",
    desc="How Taiwan EcoAtlas handles missing numbers, protects wildlife locations and checks its data.",
    facts=[("When", "November 2026"), ("My part", "It’s my project, from the sources to the design."),
           ("Built with", "Next.js, MapLibre, public data and AI coding tools"), ("Languages", "English and Traditional Chinese")],
    links=[("https://taiwan-ecoatlas.vercel.app", "Open the atlas"), (EA, "Read the code")],
    img=("ecoatlas.avif", 1200, 750, "Taiwan EcoAtlas home page: the headline “What the open data says about Taiwan’s environment, and what it leaves out” beside a map of Taiwan covered in weather and air stations."),
    a=part("The problem", "<p>Taiwan publishes a lot of environmental data, but each agency does it its own way, with its own dates, units and holes. A map can make all of that look equally certain. I wanted this one to say what each number can’t tell you.</p>"),
    moment=("""<h2>I left a hole in the chart</h2>
<img loading="lazy" src="/img/atlas-gap.avif" width="1500" height="893" alt="Line chart of Taiwan’s average fine-particle pollution falling from 24.0 in 2013 to 12.8 in 2025. 2020 and 2021 are shaded and marked “not plotted”.">
<p class="muted">The ministry’s early figures for 2020 and 2021 don’t match its final series. A line straight through would have looked nicer. The page leaves the gap and says why. <a href="https://taiwan-ecoatlas.vercel.app/environment/air-over-time">Open this page</a></p>"""),
    b=part("Keeping animals safe", f"<p>The wildlife section uses a public record of animals found on roads. Exact spots could help someone find a rare animal, so protected and at-risk species are left out, and every remaining point is moved to the center of a 10 km square.</p><p>Of 46,416 records in the archive, the map shows the 10,841 that have passed those checks so far.</p><p><a href=\"{EA}/blob/main/WILDLIFE_DATA.md\">Read the rules I used</a></p>")
      + part("How I know it still works", f"<p>Tests run on every change: the numbers, the pages and the map itself in a real browser. The November release also passed 23 checks on the live site.</p><p><a href=\"{EA}/tree/main/tests\">See the tests</a></p>")
      + part("What isn’t good yet", f"<ul><li>Land cover is mapped for 19 of Taiwan’s 22 counties.</li><li>The tree counts are for Taipei’s parks and riversides only.</li><li>Temperatures since 1950 come from a computer model of past weather, not from thermometers.</li><li>Live air and weather readings aren’t kept, so you can’t look back through them.</li></ul><p><a href=\"{EA}/blob/main/DATA_QUALITY.md\">All the known limits</a></p>"),
    next="transform3d")

P["transform3d"] = dict(
    name="Transform3D", title="Transform3D: designing the side you can’t see",
    lead="One flat picture in, one 3D model out, on your own computer.",
    desc="How Transform3D turns a flat picture into a game-ready 3D model, and where the AI model it builds on is still better.",
    facts=[("When", "December 2026"), ("My part", "It’s my project, made for the same hackathon as Handy Arsenal."),
           ("Built with", "Python, Stable Fast 3D and AI coding tools"), ("Price", "Free and open source, MIT license")],
    links=[(T3, "Read the code")],
    img=("t3d-compare.avif", 1800, 555, "The same cup three ways: the flat input picture, the gray and blurry model Stable Fast 3D makes by itself, and Transform3D’s sharper, full-color model."),
    a=part("The problem", "<p>Stable Fast 3D is an AI model that guesses a 3D shape from one picture. For game weapons its guess often comes out puffy, shiny and blurry.</p>")
      + part("What my tool adds", "<ol><li>It works out what the item is: a sword, a hammer, a shield, or something new.</li><li>It sets a thickness that suits it. A blade gets an edge, a handle gets rounded.</li><li>It paints your original picture back on, so the detail stays sharp.</li><li>It designs the sides and adds a cartoon outline.</li></ol>"),
    moment=("""<h2>A picture says nothing about its sides</h2>
<img loading="lazy" src="/img/t3d-sides.avif" width="1500" height="1146" alt="A dagger and a hammer before and after. Before, their sides are smeared and shapeless. After, the hammer has clean, framed panels and the dagger’s gems carry around its edge.">
<p class="muted">The tool traces the item’s outline, unrolls it into a long band and draws that band at true scale. Straight edges stay straight, and gems carry on around the corner. <a href="%s/blob/main/docs/HOW_IT_WORKS.md">How it works, step by step</a></p>""".replace("%s", T3)),
    b=part("Where the original is better", "<p>Stable Fast 3D makes a material that reacts to light, and it guesses the back of the item. Mine has flat color and copies the front onto the back. If you want the original shape, one word after the picture keeps it.</p>")
      + part("What isn’t good yet", "<ul><li>Round things are hardest. The cup’s side still shows stretched swirls.</li><li>There’s no skeleton or animation, so it suits items, not characters.</li><li>The automatic test checks that a valid model comes out. It can’t tell whether it looks good. I check that by eye.</li></ul>"),
    next="lyricbar")

P["lyricbar"]["next"], P["arsenal"]["next"], P["ecoatlas"]["next"], P["transform3d"]["next"] = "ecoatlas", "transform3d", "greenlights", "lyricbar"

DAYS = [("Mon 14 Dec", 87), ("Tue 15 Dec", 88), ("Thu 17 Dec", 93), ("Fri 18 Dec", 92), ("Mon 21 Dec", 92), ("Tue 22 Dec", 90), ("Wed 23 Dec", 94), ("Thu 24 Dec", 94), ("Fri 25 Dec, public holiday", 44)]
P["greenlights"] = dict(
    name="Hsinchu green lights", title="Hsinchu green lights: finding signal timing in bus data",
    lead="Can you tell when a traffic light will turn green, using nothing but public bus GPS?",
    desc="How public bus GPS can reveal when Hsinchu’s traffic lights turn green, how the predictions were tested, and what isn’t proven yet.",
    facts=[("When", "December 2026, still recording"), ("My part", "It’s my project, built with AI coding tools."),
           ("Built with", "Python, GitHub Actions and Taiwan’s open transport data"), ("Status", "An experiment. The code isn’t public yet.")],
    links=[], img=("lights-map.avif", 1800, 1125, "Dark map of Hsinchu drawn from thousands of small dots, one per bus position. The dots trace the roads, and green markers show the lights that have a prediction."),
    a=part("The problem", "<p>I couldn’t find Hsinchu’s traffic light timings published anywhere. Its buses, though, report where they are about every 20 seconds, and anyone can use that data for free.</p>")
      + part("The idea", "<p>When a waiting bus starts to move, the light in front of it has just turned green. One bus tells you very little. But if a light repeats on a fixed cycle, all those moments should line up once you wrap time around the right number of seconds.</p><p>So the program tries every likely cycle length and keeps the one that makes them line up best.</p>"),
    moment="<h2>Wrap time at the right length and a pattern appears</h2>" + pathlib.Path("src/fold.svg").read_text() + "<p class=\"muted\">31 moments when a bus set off at the junction of Nanda Road and Dongda Road. Each row is one weekday morning. At 130 seconds they almost all fall in one column, on eight different days.</p>",
    b=part("Does it work?", "<p>I hid one day at a time, predicted it from the other workdays, then checked how many buses set off within 10 seconds of the predicted green. Pure luck would get about 15%.</p><dl class=\"bars\">" + "".join(f'<div{" class=low" if v < 50 else ""} style="--v:{v}%"><dt>{d}</dt><dd>{v}%</dd></div>' for d, v in DAYS) + "</dl><p>Then came 25 December, a public holiday, and the score fell to 44%. The lights seem to follow another schedule on holidays, so those days need their own predictions.</p>")
      + part("What isn’t proven yet", "<ul><li>These scores show that the pattern repeats from day to day. They don’t prove the predicted second is right.</li><li>I compared three lights with the city’s road cameras. The cycle length was right for all three. The green start matched at one and was 43 and 56 seconds off at the other two, and I haven’t confirmed which approach those cameras watch.</li><li>It covers about 10 to 11 on weekday mornings, on roads that buses use.</li><li>Lights that react to traffic can’t be predicted this way.</li></ul><p>So please don’t drive by it. I’m still recording, and next I want to stand at a few junctions and check by hand.</p>")
      + part("Where the data comes from", "<p>Bus positions, stops and camera pictures: Taiwan’s Transport Data eXchange (交通部TDX平臺), Open Government Data License v1. Traffic light positions: © OpenStreetMap contributors.</p>"),
    next="arsenal")

# The real screens shown for each project: file, width, height, tab name, description, fits whole
S = {
 "lyricbar": [("lyricbar-stage", 1280, 720, "Full screen", "LyricBar in full screen: album cover on the left, large lyrics on the right, with the words being sung lit up in white.", 0),
              ("lyricbar-poster", 1280, 720, "Poster look", "LyricBar’s poster look: very large lyrics on a dark amber background.", 0),
              ("lyricbar-menu", 728, 510, "Menu bar", "LyricBar’s menu bar panel in dark and light, with playback buttons and the lyrics below.", 1),
              ("lyricbar-floating", 1560, 400, "Floating lyrics", "Four styles for the floating lyrics window: amber, champagne, frosted and noir.", 1),
              ("lyricbar-settings", 1728, 770, "Settings", "LyricBar’s settings window in dark and light.", 1)],
 "ecoatlas": [("atlas-home", 1800, 1125, "Home", "Taiwan EcoAtlas home page: the headline “What the open data says about Taiwan’s environment, and what it leaves out” beside a map of Taiwan.", 0),
              ("atlas-map", 1800, 1125, "Map", "The atlas’s map explorer, with layers on the left and colored station markers across Taiwan.", 0),
              ("atlas-air", 1800, 1125, "Air trend", "Chart of Taiwan’s average PM2.5 falling from 24.0 in 2013 to 12.8 in 2025, with 2020 and 2021 left blank.", 0),
              ("atlas-wildlife", 1800, 1125, "Wildlife", "The atlas’s wildlife page, which explains what the data shows and what it cannot tell you.", 0)],
 "sill": [("sill-looks", 1488, 936, "Looks", "Sill’s main window: a preview of a Mac desktop with city lights behind a rainy window, above rows of looks to choose from.", 0),
          ("sill-day", 1488, 936, "Day and night", "Sill’s day and night screen, with one background split between a desert by day and a sea at dusk.", 0),
          ("sill-folders", 1488, 936, "Folder colors", "Sill’s folder color screen, with a large teal folder and twelve colors to pick from.", 0),
          ("sill-standby", 1488, 936, "Stand By", "Sill’s Stand By screen: a large clock over a mountain background.", 0)],
}
ZHT = {"Full screen": "全螢幕", "Poster look": "海報風格", "Menu bar": "選單列", "Floating lyrics": "浮動歌詞", "Settings": "設定", "Home": "首頁", "Map": "地圖", "Air trend": "空氣趨勢", "Wildlife": "野生動物", "Looks": "外觀", "Day and night": "日夜切換", "Folder colors": "資料夾顏色", "Stand By": "待機時鐘"}
ZHALT = {"lyricbar": "LyricBar 畫面", "ecoatlas": "臺灣環境與文化地圖畫面", "sill": "Sill 畫面"}

def shots(slug, one=None, first=False, zh=False):
    """The picture area of a project. More than one screen gets buttons to switch between them."""
    items = S.get(slug) or [(one[0].rsplit(".", 1)[0], one[1], one[2], "", one[3], 0)]
    imgs = ""
    for i, (f, w, h, t, alt, fit) in enumerate(items):
        if zh and t: alt = f"{ZHALT[slug]}：{ZHT[t]}"
        cls = " ".join(c for c in ("on" if i == 0 else "", "fit" if fit else "") if c)
        imgs += f'<img src="/img/{f}.avif" width="{w}" height="{h}" alt="{alt}"' + (f' class="{cls}"' if cls else "") + (' fetchpriority="high"' if first and i == 0 else ' loading="lazy"') + ">"
    label = "畫面" if zh else "Screens"
    tabs = "" if len(items) < 2 else f'<div class="tabs" role="tablist" aria-label="{label}" hidden>' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">{ZHT[x[3]] if zh else x[3]}</button>' for i, x in enumerate(items)) + "</div>"
    return f'<figure class="shots"><div class="stage" style="view-transition-name:shot-{slug}">{imgs}</div>{tabs}</figure>'

LD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","image":"%s/img/ethan-tall.avif","name":"Ethan Yen","alternateName":["顏名宣","Ming-Hsuan Yen"],"url":"%s/","email":"mailto:%s","jobTitle":"Electrical engineering and computer science student","affiliation":{"@type":"CollegeOrUniversity","name":"National Tsing Hua University"},"alumniOf":{"@type":"HighSchool","name":"Santa Clara High School"},"knowsLanguage":["en","zh-Hant","cs"],"award":["First place, National Taiwan Normal University hackathon 2026"],"sameAs":["https://github.com/ethanyen-nthu"]}</script>' % (SITE, SITE, MAIL)

ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" stroke="none"/></svg>'

def page(path, title, desc, main, share, zh=False, home=False, cls="", extra="", index=True):
    root = "" if home else ("/zh/" if zh else "/")
    nav = [("work", "作品"), ("experience", "經歷"), ("about", "關於我"), ("contact", "聯絡")] if zh else [("work", "Work"), ("experience", "Experience"), ("about", "About"), ("contact", "Contact")]
    links = "".join(f'<a href="{root}#{i}">{t}</a>' for i, t in nav)
    other = '<a href="/" lang="en" hreflang="en">English</a>' if zh else '<a href="/zh/" lang="zh-Hant" hreflang="zh-Hant">中文</a>'
    alt = f'<link rel="alternate" hreflang="en" href="{SITE}/"><link rel="alternate" hreflang="zh-Hant" href="{SITE}/zh/">' if home else ""
    html = f"""<!doctype html>
<html lang="{'zh-Hant' if zh else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'' if index else '<meta name="robots" content="noindex">'}
<meta name="theme-color" content="#f9fbfb" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e1518" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}/{path}">
{alt}
<meta property="og:type" content="{'profile' if home else 'article'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/img/{share}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/touch.png">
<link rel="preload" href="/familjen.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={V}">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra}
</head>
<body{f' class="{cls}"' if cls else ''}>
<a class="skip" href="#main">{'跳到內容' if zh else 'Skip to content'}</a>
<header class="bar"><div class="wrap">
  <a class="name" href="{'/zh/' if zh else '/'}">{'顏名宣' if zh else 'Ethan Yen'}</a>
  <nav aria-label="{'主選單' if zh else 'Main'}">{links}</nav>
  <div class="tools">{other}<button class="theme" type="button" hidden>{ICON}</button></div>
</div></header>
<main id="main">
{main}
</main>
{contact(zh)}
<script src="/site.js?v={V}" defer></script>
</body>
</html>
"""
    out = pathlib.Path(path if path.endswith(".html") else (path + "index.html"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(l for l in html.split("\n") if l.strip()) + "\n")
    print(out, len(html))

def contact(zh):
    mail = f'<p class="email"><a href="mailto:{MAIL}">ethanyen@<wbr>gapp.nthu.edu.tw</a></p>'
    if zh:
        return f"""<footer id="contact" class="contact"><div class="wrap">
  <h2>聯絡我</h2>
  <p class="lede">有實習、軟體工作或研究機會，或想一起做點什麼，都歡迎寫信給我。</p>
  {mail}
  <p class="go"><button class="button" id="copy" type="button" hidden>複製信箱</button> <a class="button" href="/Ethan_Yen_Resume.pdf" download>下載履歷（英文 PDF）</a> <a class="button" href="https://github.com/ethanyen-nthu">GitHub</a></p>
  <p id="copied" role="status"></p>
  <p class="fine"><span>顏名宣 Ethan Yen，新竹</span> <span>這個網站沒有使用框架，也不追蹤訪客。<a href="https://github.com/ethanyen-nthu/ethanyen-nthu.github.io">看原始碼</a></span></p>
</div></footer>"""
    return f"""<footer id="contact" class="contact"><div class="wrap">
  <h2>Get in touch</h2>
  <p class="lede">I’m looking for internships, remote software work and research. Email is the best way to reach me.</p>
  {mail}
  <p class="go"><button class="button" id="copy" type="button" hidden>Copy email address</button> <a class="button" href="/Ethan_Yen_Resume.pdf" download>Download résumé (PDF)</a> <a class="button" href="https://github.com/ethanyen-nthu">GitHub</a></p>
  <p id="copied" role="status"></p>
  <p class="fine"><span>Ethan Yen 顏名宣, Hsinchu, Taiwan</span> <span>This site uses no framework and doesn’t track you. <a href="https://github.com/ethanyen-nthu/ethanyen-nthu.github.io">See its code</a></span></p>
</div></footer>"""

def links(*l): return '<p class="links">' + " ".join(f'<a href="{u}">{t}</a>' for u, t in l) + "</p>"
def meta(*m): return '<dl class="meta">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in m) + "</dl>"
def proj(slug, name, text, facts, ls, one=None, wide=False, first=False, zh=False):
    about = f'<div><h3>{name}</h3>{text}{links(*ls)}</div>{meta(*facts)}' if wide else f'<h3>{name}</h3>{text}{meta(*facts)}{links(*ls)}'
    return f'<article id="{slug}" class="proj{" wide" if wide else ""}">{shots(slug, one, first, zh)}<div class="about">{about}</div></article>'
def small(img, url, name, text, alt, w=1200, h=750): return f'<article><a class="shot" href="{url}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="/img/{img}.avif" width="{w}" height="{h}" alt=""></a><h3><a href="{url}">{name}</a></h3>{text}</article>'
def row(a, b): return f'<div><dt>{a}</dt><dd>{b}</dd></div>'
def job(when, h, sub, body): return f'<li><p class="when">{when}</p><div><h3>{h}</h3><p class="muted">{sub}</p>{body}</div></li>'

FACE = '<img class="face" src="/img/ethan-tall.avif" width="1211" height="1514" alt="{}" fetchpriority="high">'

# ---------- English home page
home = f"""<section class="hero" style="margin-top:0"><div class="wrap">
  <div>
    <h1>I’m Ethan Yen. <span>I build apps, maps and websites, from the interface to the code behind it.</span></h1>
    <p class="intro">I’m a first-year student in electrical engineering and computer science at National Tsing Hua University in Taiwan, and I work remotely as a front-end intern for a company in Prague.</p>
    <p class="go"><a class="button main" href="#work">See my work</a> <a class="button" href="/Ethan_Yen_Resume.pdf" download>Download résumé (PDF)</a></p>
  </div>
  {FACE.format("Ethan Yen in a dark suit, tie and glasses, leaning on a stone balcony at dusk with a town and hills behind him.")}
  <dl class="facts"><div><dt>Looking for</dt><dd>Internships, remote software work and research</dd></div><div><dt>Studying</dt><dd>EECS at National Tsing Hua University, class of 2030</dd></div><div><dt>Based in</dt><dd>Hsinchu, Taiwan</dd></div><div><dt>Speaks</dt><dd>English, Mandarin and some Czech</dd></div></dl>
</div></section>

<section id="work" aria-labelledby="work-h"><div class="wrap">
  <h2 id="work-h">Selected work</h2>
  {proj("lyricbar", "LyricBar", "<p>A free Mac app that shows the lyrics of whatever is playing and lights up each word as it’s sung. It works with Spotify and Apple Music, with YouTube in beta. To time the words it listens to the song on your Mac: 95% land within 0.3 seconds on 16 songs timed by hand, against 55% when guessing from the line times.</p>", [("My part", "My project: design, decisions, testing and releases"), ("Built with", "Swift, AI coding tools"), ("Status", "Released. 100 versions since 2 December 2026")], [("https://ethanyen-nthu.github.io/LyricBar/", "Download LyricBar"), ("/work/lyricbar/", "Read the case study"), (LB, "LyricBar’s code")], wide=True)}
  {proj("ecoatlas", "Taiwan EcoAtlas", "<p>Taiwan’s public data on air, weather, forests, wildlife, culture and city trees on one map, in English and Chinese. I made it so professors could use it in class. Every layer says where its numbers came from and what they can’t tell you.</p>", [("My part", "My project, from sources to design"), ("Built with", "Next.js, MapLibre, AI coding tools")], [("https://taiwan-ecoatlas.vercel.app", "Open the atlas"), ("/work/ecoatlas/", "Read the case study")])}
  {proj("greenlights", "Hsinchu green lights", "<p>I couldn’t find Hsinchu’s traffic light timings published anywhere, so I work them out from public bus GPS: when a waiting bus sets off, the light just turned green. On workdays the program hadn’t seen, about nine in ten buses set off within 10 seconds of its prediction. Luck would get 15%.</p>", [("My part", "My project"), ("Built with", "Python, open transport data, AI coding tools"), ("Status", "Experiment, still being checked against real lights")], [("/work/greenlights/", "Read the case study")], one=P["greenlights"]["img"])}
  {proj("sill", "Sill", "<p>A Mac app that changes how your desktop looks and works: backgrounds, gadgets, folder colors, window snapping and a side panel. Fifteen ready-made looks change everything at once, and one button puts your Mac back.</p>", [("My part", "My project"), ("Built with", "Swift, HTML and CSS, AI coding tools"), ("Status", "Open source. No download yet, so you build it with one command")], [("https://github.com/ethanyen-nthu/sill", "Sill on GitHub")])}
  {proj("arsenal", "Handy Arsenal", "<p>A browser game where whatever you draw becomes your weapon. It won first place at a 2026 hackathon at National Taiwan Normal University, where three of us built it in 30 hours.</p>", [("My part", "The world: scenery, hero and camera, then the monsters’ looks and the forging scene"), ("Built with", "JavaScript, three.js, AI coding tools")], [("https://arsenal.looptw.com", "Play the game"), ("/work/arsenal/", "Read the case study")], one=P["arsenal"]["img"])}
</div></section>

<section aria-labelledby="more-h"><div class="wrap">
  <h2 id="more-h">More interfaces</h2>
  <div class="more">
    {small("walk", "https://taipei-walking-atlas.vercel.app", "Taipei Walking Map", "<p>Pick a train station and see which sights you can reach on foot. In Chinese.</p>", "")}
    {small("cuemesh", "https://github.com/Harry1667/CueMesh", "CueMesh", "<p>Point at something on a web page, say what you want done, and it splits the job between several AI models. <strong>My part:</strong> the website and the logo. A teammate built the extension and the server.</p>", "")}
    {small("codeta", "https://codeta.pages.dev", "CodeTA", "<p>Paste your C++ homework and practice the questions a teaching assistant might ask. Your code never leaves your browser.</p>", "")}
    {small("rush", "https://rush-order-desk-k01.vercel.app", "Rush Order Desk", "<p>Shows which orders slip when an urgent one jumps the queue at a made-up electronics factory. The proposal I built it for reached the second judging round of a 2026 business-AI competition in Taipei. In Chinese.</p>", "")}
  </div>
  <h3 class="sub">Experiments and team projects</h3>
  <dl class="rows tight">
    {row('<a href="/work/transform3d/">Transform3D</a>', "Turns one flat picture into a 3D model for a game. Open source, built on the AI model Stable Fast 3D.")}
    {row("Root Race", "An AI-coding contest: print as many digits of a square root as you can in two seconds. My entry printed 41.7 million correct digits on the test machine. C++, written with AI.")}
    {row("Trading strategy test", "I rebuilt a published crypto strategy from its public trades and tested it. Its settings looked too finely tuned to trust, so it now runs with pretend money only.")}
    {row("LINE planner bot", "Reads my course email, picks out assignments and deadlines, and answers “what class do I have now?” in chat.")}
    {row("News stock screener", "Collects daily news on S&amp;P 500 companies and scores each one by sentiment.")}
    {row('<a href="https://github.com/ethanyen-nthu/notepilot-ai">NotePilot</a>', "A study helper for handwritten notes that can give a hint before it gives an answer.")}
    {row("FITI startup competition", "Five of us are preparing a medical device idea for this national competition. <strong>My part:</strong> researching optical sensing and what already exists in other countries.")}
    {row("Etudo", "A tutoring marketplace where students who passed a course help those taking it. <strong>My part:</strong> co-founder. I built the website, and we pitched it to university staff.")}
  </dl>
</div></section>

<section id="experience" aria-labelledby="exp-h"><div class="wrap">
  <h2 id="exp-h">Experience</h2>
  <ol class="rows">
    {job("Mar 2024 to now", "Software engineering intern, M&amp;M Reality Holding", "Prague, remote", "<ul><li>Build and maintain the front end of websites and apps for a real-estate business.</li><li>Help with software and data tasks, including how back-end data is organized and statistical analysis.</li></ul>")}
    {job("Summer 2025", "Materials analysis intern, MSS Corps", "San Jose, California", "<ul><li>Helped examine semiconductors and other materials with scanning electron microscopes (SEM), focused ion beam (FIB) tools and some TEM work.</li><li>Supported ion beam milling and sample inspection, 40 hours a week for eight weeks.</li></ul>")}
    {job("Jan to Jun 2024", "Research assistant, NTHU Chemical Engineering", "With Prof. Sinn-Wen Chen, Hsinchu", "<ul><li>Analyzed data for a study of how bismuth, indium and selenium combine (the Bi-In-Se phase diagram).</li></ul>")}
  </ol>
  <h3 class="sub" id="education">Education</h3>
  <ol class="rows">
    {job("Sep 2026 to Jun 2030 (expected)", "National Tsing Hua University", "B.S. in Electrical Engineering and Computer Science, Hsinchu", "<p>First-year courses: Introduction to Programming (C++), Discrete Mathematics, Calculus I, General Physics B and Physics Laboratory I.</p>")}
    {job("Graduated Jun 2026", "Santa Clara High School", "California", "<p>GPA 3.91 out of 4.00, 4.34 weighted. AP exams: 5 in Chemistry, Physics 1, Computer Science Principles, World History and Calculus AB, and 4 in Calculus BC.</p>")}
  </ol>
  <h3 class="sub">Awards and leadership</h3>
  <ol class="rows">
    {job("Dec 2026", "First place, National Taiwan Normal University hackathon", "Team of three", '<p>For <a href="/work/arsenal/">Handy Arsenal</a>, a complete 3D game built in 30 hours.</p>')}
    {job("Mar 2025", "Gold medal, Enterprise Leadership Conference", "Team Chief Technology Officer, Silicon Valley West", "<p>Built the working website for our six-student company, and helped shape and pitch the business against nine other teams.</p>")}
    {job("2025", "Oxford Saïd Global Climate Change Challenge", "Team leader", "<p>Put together a four-student team and led our entry.</p>")}
    {job("Oct 2024 to now", "Junior NATEA", "Co-founder and vice-president, Bay Area", "<p>A community for young Taiwanese engineers. I help run its events, money and communication, and co-hosted the 2025 Kaohsiung Model United Nations.</p>")}
  </ol>
</div></section>

<section aria-labelledby="how-h"><div class="wrap">
  <h2 id="how-h">How I work</h2>
  <div class="four">
    <div><h3>I measure it</h3><p>LyricBar’s 95% comes from 16 songs with every word timed by hand, and the method is public.</p>{links((LB + "/tree/main/scripts/word-model", "How it was measured"))}</div>
    <div><h3>I test it</h3><p>LyricBar runs more than 700 automated tests on every change, then opens the real app and tries its features.</p>{links((LB + "/tree/main/Tests", "LyricBar’s tests"), (EA + "/tree/main/tests", "The atlas’s tests"))}</div>
    <div><h3>I say what doesn’t work</h3><p>Two years of Taiwan’s air data didn’t add up, so I left a gap in the chart. My projects list their limits.</p>{links(("https://taiwan-ecoatlas.vercel.app/environment/air-over-time", "The chart with the gap"), (LB + "#honest-status", "LyricBar’s status"))}</div>
    <div><h3>I say who did what</h3><p>Team projects name my part. I build with AI coding tools, Claude Code and Codex. I decide what to make, test it and keep pushing until it works.</p>{links(("https://github.com/ethanyen-nthu", "My code on GitHub"))}</div>
  </div>
  <h3 class="sub">Skills</h3>
  <dl class="rows tight">
    {row("Front end", "HTML, CSS, JavaScript, React Native, Next.js, interactive maps, accessibility, bilingual interfaces")}
    {row("Code", "Python, C++, Swift, Java, MATLAB")}
    {row("Tools", "GitHub, Visual Studio Code, Xcode, Claude Code, Codex")}
    {row("Lab", "SEM and FIB, TEM support, Auto Slice &amp; View 5")}
    {row("Networks", "Wi-Fi access points, VLANs, radio planning, diagnostics, UniFi, NetSpot, Wireshark")}
    {row("Languages", "English and Mandarin (fluent), Czech (conversational)")}
  </dl>
</div></section>

<section id="about" aria-labelledby="about-h"><div class="wrap">
  <h2 id="about-h">About me</h2>
  <p class="lede">I’ve been the new kid a lot: Taiwanese, American, British and international school systems, and three high schools on three continents. I got used to starting from zero, asking questions and catching up.</p>
  <dl class="rows tight" style="margin-top:40px">
    {row("Taichung, until 2018", "Where I started, in Taiwan.")}
    {row("Tampa, 2019", "Half a year of American elementary school.")}
    {row("Prague, 2019 to 2023", "Two international schools, and enough Czech to hold a conversation.")}
    {row("Hsinchu, 2023 to 2024", "A bilingual school in the science park, and my first research job.")}
    {row("Santa Clara, 2024 to 2026", "High school diploma, and a summer with electron microscopes.")}
    {row("Hsinchu, now", "Back in Taiwan at National Tsing Hua University.")}
  </dl>
</div></section>"""
page("", "Ethan Yen 顏名宣: apps, maps and interfaces", "Ethan Yen is a first-year electrical engineering and computer science student in Taiwan who builds apps, maps and websites. Open to internships, remote software work and research.", home, "share", home=True, extra=LD)

# ---------- Chinese home page
zh = f"""<section class="hero" style="margin-top:0"><div class="wrap">
  <div>
    <h1>我是顏名宣。<span>我做 App、地圖和網站，從介面到背後的程式。</span></h1>
    <p class="intro">我是清華大學電機資訊學院學士班的大一學生，也在一家布拉格的公司遠端實習，負責前端。</p>
    <p class="go"><a class="button main" href="#work">看作品</a> <a class="button" href="/Ethan_Yen_Resume.pdf" download>下載履歷（英文 PDF）</a></p>
  </div>
  {FACE.format("顏名宣穿著深色西裝、打領帶、戴眼鏡，傍晚靠在石造陽台邊，身後是小鎮和山。")}
  <dl class="facts"><div><dt>正在找</dt><dd>實習、遠端軟體工作、研究機會</dd></div><div><dt>就讀</dt><dd>清大電資院學士班，預計 2030 年畢業</dd></div><div><dt>所在地</dt><dd>新竹</dd></div><div><dt>語言</dt><dd>中文、英文，會一些捷克文</dd></div></dl>
</div></section>
<section id="work" aria-labelledby="zw"><div class="wrap">
  <h2 id="zw">精選作品</h2>
  {proj("lyricbar", "LyricBar", "<p>免費的 Mac App，歌詞會跟著歌聲一個字一個字亮起來。支援 Spotify 和 Apple Music，YouTube 是測試版。它會在你的 Mac 上聽歌來對時間：用 16 首人工標好時間的歌測試，95% 的字誤差在 0.3 秒內，只靠每行歌詞的時間去猜則是 55%。</p>", [("我負責", "個人專案：設計、決定功能、測試和發布"), ("技術", "Swift、AI 程式工具"), ("狀態", "已發布。2026 年 12 月 2 日至今共 100 個版本")], [("https://ethanyen-nthu.github.io/LyricBar/", "下載 LyricBar"), ("/work/lyricbar/", "製作過程（英文）")], wide=True, zh=True)}
  {proj("ecoatlas", "臺灣環境與文化地圖", "<p>Taiwan EcoAtlas 把臺灣的空氣、天氣、森林、野生動物、文化和臺北樹木的公開資料放在同一張地圖上，中英雙語，希望教授上課時能用。每個圖層都寫明資料來源，以及它不能說明什麼。</p>", [("我負責", "個人專案，從資料到設計"), ("技術", "Next.js、MapLibre、AI 程式工具")], [("https://taiwan-ecoatlas.vercel.app", "打開地圖"), ("/work/ecoatlas/", "製作過程（英文）")], zh=True)}
  {proj("greenlights", "新竹綠燈預測", "<p>我找不到新竹公開的紅綠燈秒數，所以用公車的公開 GPS 資料來推算：等紅燈的公車一起步，就代表剛變綠燈。用程式沒看過的上班日來測，大約九成的公車在預測時間的 10 秒內起步，亂猜只有 15%。</p>", [("我負責", "個人專案"), ("技術", "Python、交通部 TDX 開放資料、AI 程式工具"), ("狀態", "實驗中，還在和實際路口比對")], [("/work/greenlights/", "製作過程（英文）")], one=("lights-map.avif", 1800, 1125, "用公車位置的小點畫出的新竹道路圖，綠色標記是已經有預測的紅綠燈。"), zh=True)}
  {proj("sill", "Sill", "<p>讓 Mac 桌面更好看、更順手的 App：桌布、小工具、資料夾顏色、視窗排列和側邊面板。十五種現成外觀一鍵套用，也能一鍵復原。</p>", [("我負責", "個人專案"), ("技術", "Swift、HTML 和 CSS、AI 程式工具"), ("狀態", "開源，目前要自己編譯")], [("https://github.com/ethanyen-nthu/sill", "Sill 的 GitHub")], zh=True)}
  {proj("arsenal", "隨手神兵", "<p>畫什麼，什麼就變成你的武器。這個瀏覽器遊戲由三個人在 30 小時內做完，拿下 2026 年臺灣師範大學黑客松第一名。</p>", [("我負責", "遊戲世界：場景、主角和鏡頭，後來也做怪物外觀和鍛造的演出"), ("技術", "JavaScript、three.js、AI 程式工具")], [("https://arsenal.looptw.com", "玩玩看"), ("/work/arsenal/", "製作過程（英文）")], one=("arsenal.avif", 1200, 750, "隨手神兵遊戲畫面：紅髮主角扛著大鎚子，站在秋天樹林裡的熔爐旁。"), zh=True)}
</div></section>
<section aria-labelledby="zm"><div class="wrap">
  <h2 id="zm">更多介面</h2>
  <div class="more">
    {small("walk", "https://taipei-walking-atlas.vercel.app", "臺北步行圖", "<p>選一個車站，看看走路能到哪些地方。</p>", "")}
    {small("cuemesh", "https://github.com/Harry1667/CueMesh", "CueMesh", "<p>在網頁上指出想改的地方，它會把工作分給幾個 AI 模型。<strong>我負責：</strong>網站和標誌。擴充功能和伺服器由隊友完成。</p>", "")}
    {small("codeta", "https://codeta.pages.dev", "CodeTA", "<p>貼上你的 C++ 作業，練習回答助教可能會問的問題。程式碼不會離開你的瀏覽器。</p>", "")}
    {small("rush", "https://rush-order-desk-k01.vercel.app", "急單處理台", "<p>一家虛構電子廠的示範：插入急單後，哪些訂單會延誤。這個提案在 2026 年 AI 企業創新實戰營進入複選。</p>", "")}
  </div>
</div></section>
<section id="experience" aria-labelledby="ze"><div class="wrap">
  <h2 id="ze">經歷</h2>
  <ol class="rows">
    {job("2024 年 3 月至今", "軟體工程實習生，M&amp;M Reality Holding", "布拉格，遠端", "<p>開發和維護房地產公司的網站與 App 前端，也協助資料整理和統計分析。</p>")}
    {job("2025 年夏天", "材料分析實習生，汎銓科技 MSS Corps", "美國加州聖荷西", "<p>協助用掃描式電子顯微鏡（SEM）和聚焦離子束（FIB）觀察半導體等材料，也接觸部分 TEM 工作。每週 40 小時，為期八週。</p>")}
    {job("2024 年 1 月至 6 月", "研究助理，國立清華大學化學工程學系", "指導教授：陳信文", "<p>為鉍、銦、硒（Bi-In-Se）三元相圖的研究分析資料。</p>")}
  </ol>
  <h3 class="sub" id="education">學歷</h3>
  <ol class="rows">
    {job("2026 年 9 月至今", "國立清華大學", "電機資訊學院學士班", "<p>預計 2030 年 6 月畢業。</p>")}
    {job("2026 年 6 月畢業", "Santa Clara High School", "美國加州聖塔克拉拉", "<p>GPA 3.91／4.00（加權 4.34）。AP 五科滿分 5 分：化學、物理 1、計算機科學原理、世界史、微積分 AB；微積分 BC 4 分。</p>")}
  </ol>
  <h3 class="sub">得獎與社團</h3>
  <ol class="rows">
    {job("2026 年 12 月", "臺灣師範大學黑客松第一名", "三人團隊", "<p>30 小時內做出完整的 3D 遊戲「隨手神兵」。</p>")}
    {job("2025 年 3 月", "Enterprise Leadership Conference 金牌", "團隊技術長", "<p>六人團隊，我做了公司網站，也參與商業構想和簡報，和另外九隊競爭。</p>")}
    {job("2024 年 10 月至今", "Junior NATEA", "共同創辦人兼副會長", "<p>給年輕臺灣工程師的社群，協助活動、財務和對外溝通。</p>")}
  </ol>
</div></section>
<section id="about" aria-labelledby="zb"><div class="wrap">
  <h2 id="zb">關於我</h2>
  <p class="lede">我在台中、美國坦帕和布拉格長大，高中在三個洲讀了三所學校，很習慣從零開始、多問問題、慢慢跟上。</p>
  <dl class="rows tight" style="margin-top:40px">
    {row("前端", "HTML、CSS、JavaScript、React Native、Next.js、互動地圖、雙語介面")}
    {row("程式", "Python、C++、Swift、Java、MATLAB")}
    {row("實驗室", "SEM、FIB、TEM 協助、Auto Slice &amp; View 5")}
    {row("AI 工具", "我用 Claude Code 和 Codex 寫程式，也會直接說。要做什麼由我決定，由我測試，一直改到能用為止。")}
  </dl>
</div></section>"""
page("zh/", "顏名宣 Ethan Yen：App、地圖與介面", "顏名宣，國立清華大學電機資訊學院學士班大一學生，做 App、地圖和網站。正在找實習、遠端軟體工作與研究機會。", zh, "share", zh=True, home=True)

# ---------- Case studies
for slug, p in P.items():
    nx = P[p["next"]]
    go = " ".join(f'<a class="button{" main" if i == 0 else ""}" href="{u}">{t}</a>' for i, (u, t) in enumerate(p["links"]))
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    body = f"""<div class="top"><div class="wrap">
  <h1>{p['name']}</h1>
  <p class="lede">{p['lead']}</p>
  {f'<p class="go">{go}</p>' if go else ''}
  <div class="{'wide' if slug == 'lyricbar' else 'tri' if slug == 'transform3d' else ''}">{shots(slug, p['img'], first=True)}</div>
  <dl class="facts">{facts}</dl>
</div></div>
<section><div class="wrap">{p['a']}</div></section>
<section class="moment"><div class="wrap"><div>{p['moment']}</div></div></section>
<section><div class="wrap">{p['b']}</div></section>
<div class="next"><div class="wrap"><a href="/work/{p['next']}/"><span>Next project</span> <strong>{nx['name']}</strong></a></div></div>"""
    page(f"work/{slug}/", p["title"] + " | Ethan Yen", p["desc"], body, "share-" + slug, cls="case")

page("404.html", "Page not found | Ethan Yen", "This page doesn’t exist.", '<div class="lost"><div class="wrap"><h1>There’s nothing here.</h1><p class="lede">This page doesn’t exist, or it moved.</p><p class="go"><a class="button main" href="/">Go to the home page</a></p></div></div>', "share", index=False)
