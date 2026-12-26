"""Builds every page of the site. Run from the repository root: python3 src/build.py"""
import pathlib
V = "16"
SITE = "https://ethanyen-nthu.github.io"
MAIL = "ethanyen@gapp.nthu.edu.tw"
GH = "https://github.com/"
LB, EA, T3, HA = (GH + r for r in ("ethanyen-nthu/LyricBar", "ethanyen-nthu/taiwan-ecoatlas", "ethanyen-nthu/Transform3D", "Harry1667/haquaso-game"))

def part(title, body):
    return f'<div class="part"><h2>{title}</h2><div>{body}</div></div>'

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


def shots(slug, one=None, first=False, zh=False, shape=""):
    """A project's screens. More than one gets buttons to switch between them."""
    items = S.get(slug) or [(one[0].rsplit(".", 1)[0], one[1], one[2], "", one[3], 0)]
    imgs = ""
    for i, (f, w, h, t, alt, fit) in enumerate(items):
        if zh and t: alt = f"{ZHALT[slug]}：{ZHT[t]}"
        cls = " ".join(c for c in ("on" if i == 0 else "", "fit" if fit else "") if c)
        imgs += f'<img src="/img/{f}.avif" width="{w}" height="{h}" alt="{alt}"' + (f' class="{cls}"' if cls else "") + (' fetchpriority="high"' if first and i == 0 else ' loading="lazy"') + ">"
    tabs = "" if len(items) < 2 else f'<div class="tabs" role="tablist" aria-label="{"畫面" if zh else "Screens"}" hidden>' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">{ZHT[x[3]] if zh else x[3]}</button>' for i, x in enumerate(items)) + "</div>"
    return f'<figure class="shots"><div class="stage {shape}">{imgs}</div>{tabs}</figure>'

def links(*l): return '<p class="links">' + " ".join(f'<a href="{u}">{t}</a>' for u, t in l) + "</p>"

def page(path, title, desc, main, share, zh=False, home=False, cls="", extra="", index=True):
    root = "" if home else "/"
    nav = [("work", "作品"), ("experience", "經歷"), ("contact", "聯絡")] if zh else [("work", "Work"), ("experience", "Experience"), ("contact", "Contact")]
    items = " ".join(f'<a href="{root}#{i}">{t}</a>' for i, t in nav)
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
<meta name="theme-color" content="{'#9cbbe4' if home else '#0a1220'}">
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
<link rel="preload" href="/mona.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={V}">
{extra}
</head>
<body class="{cls}{' zhp' if zh else ''}">
<a class="skip" href="#work">{'跳到作品' if zh else 'Skip to my work'}</a>
<header class="bar"><a class="name" href="{'/zh/' if zh else '/'}">{'顏名宣' if zh else 'Ethan Yen'}</a>{items} {other}</header>
<main>
{main}
</main>
{contact(zh)}
<script src="/site.js?v={V}" defer></script>
</body>
</html>
"""
    if not home: html = html.replace('href="#work">Skip to my work', 'href="#main">Skip to content').replace("<main>", '<main id="main">')
    out = pathlib.Path(path if path.endswith(".html") else (path + "index.html"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(l for l in html.split("\n") if l.strip()) + "\n")
    print(out, len(html))

def contact(zh):
    t = dict(h="寫信給我", p="有實習、軟體工作或研究機會，或想一起做點什麼，都歡迎。", c="複製信箱", r="下載履歷（英文 PDF）", w="顏名宣 Ethan Yen，新竹", s="看這個網站的原始碼") if zh else dict(h="Write to me", p="I’m looking for internships, remote software work and research. I also like hearing from people who want to build something.", c="Copy email address", r="Download résumé (PDF)", w="Ethan Yen 顏名宣, Hsinchu, Taiwan", s="See this site’s code")
    return f"""<footer id="contact" class="contact dayc pad" data-ground="day">
  <h2>{t['h']}</h2>
  <p class="lede">{t['p']}</p>
  <p class="email"><a href="mailto:{MAIL}">{MAIL}</a></p>
  <p class="links"><button id="copy" type="button" hidden>{t['c']}</button> <a href="/Ethan_Yen_Resume.pdf" download>{t['r']}</a> <a href="https://github.com/ethanyen-nthu">GitHub</a> <span id="copied" role="status"></span></p>
  <p class="fine"><span>{t['w']}</span> <a href="https://github.com/ethanyen-nthu/ethanyen-nthu.github.io">{t['s']}</a></p>
</footer>"""

LD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","image":"%s/img/ethan-tall.avif","name":"Ethan Yen","alternateName":["顏名宣","Ming-Hsuan Yen"],"url":"%s/","email":"mailto:%s","jobTitle":"Electrical engineering and computer science student","affiliation":{"@type":"CollegeOrUniversity","name":"National Tsing Hua University"},"alumniOf":{"@type":"HighSchool","name":"Santa Clara High School"},"knowsLanguage":["en","zh-Hant","cs"],"award":["First place, National Taiwan Normal University hackathon 2026"],"sameAs":["https://github.com/ethanyen-nthu"]}</script>' % (SITE, SITE, MAIL)


AIR = [(2013, 24.0), (2014, 23.6), (2015, 22.0), (2016, 20.0), (2017, 18.3), (2018, 17.5), (2019, 16.2), (2022, 12.4), (2023, 13.7), (2024, 12.8), (2025, 12.8)]
def pt(y, v): return f"{(y - 2013) * 100},{500 - v * 18.5:.1f}"
A, B = [pt(*q) for q in AIR if q[0] < 2020], [pt(*q) for q in AIR if q[0] > 2021]
CHART = f'''<svg viewBox="0 0 1200 500" preserveAspectRatio="none" aria-hidden="true"><clipPath id="ca"><rect x="-20" y="-20" width="1260" height="560"/></clipPath><g clip-path="url(#ca)"><path class="under" d="M0,500 L{" L".join(A)} L600,500 Z M900,500 L{" L".join(B)} L1200,500 Z"/><path class="ink" d="M{" L".join(A)}"/><path class="ink" d="M{" L".join(B)}"/></g></svg>'''

def song(lines): return "".join("<span>" + (" " if " " in l else "").join(f"<i>{w}</i>" for w in l.split(" " if " " in l else "|")) + "</span>" for l in lines)
def tell(id_, h, body, ls, fig="", cls=""): return f'<div class="tell pad {cls}"><div class="txt"><h3>{h}</h3>{body}{links(*ls)}</div>{fig}</div>'
def hung(img, url, name, text): return f'<article><a href="{url}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="/img/{img}.avif" width="1200" height="750" alt=""></a><h3><a href="{url}">{name}</a></h3><p>{text}</p></article>'
def year(y, *li, w=False): return f'<div class="yr"><p{" class=w" if w else ""}>{y}</p><ul>' + "".join(f'<li><h3>{h}</h3><p class="at">{at}</p>' + (f"<p>{t}</p>" if t else "") + "</li>" for h, at, t in li) + "</ul></div>"

def home(t, zh):
    name = "<span>顏名宣</span>" if zh else "<span>Ethan</span> <span>Yen</span>"
    return f"""<section class="dusk" data-ground="day"><div class="hold">
  <img src="/img/dusk.avif" width="1932" height="2576" alt="{t['photo']}" fetchpriority="high">
  <h1>{name}</h1>
  <img src="/img/dusk-front.webp" width="1932" height="2576" alt="" fetchpriority="high">
  <div class="dim"></div>
  <div class="say"><p>{t['say']}</p><div><p>{t['who']}</p><p><a class="main" href="mailto:{MAIL}">{t['mail']}</a> <a href="/Ethan_Yen_Resume.pdf" download>{t['cv']}</a></p></div></div>
</div></section>

<div id="work">
<h2 class="vh">{t['work']}</h2>
<section id="lyricbar" class="nightc" data-ground="night">
  <div class="scene sing"><div class="hold"><p class="vh">{t['song_vh']}</p><div class="words" aria-hidden="true">{song(t['song'])}</div></div></div>
  {tell("lyricbar", "LyricBar", t['lb'], t['lb_l'], shots("lyricbar", zh=zh, shape="wide"))}
</section>

<section id="greenlights" class="nightc" data-ground="night">
  <div class="scene city"><div class="hold"><canvas aria-hidden="true"></canvas><img class="still" loading="lazy" src="/img/lights-map.avif" width="1800" height="1125" alt="{t['map_alt']}">
    <p class="count" aria-hidden="true"><b>0</b><span></span></p>{"".join(f'<p class="cap{" on" if i == 0 else ""}">{c}</p>' for i, c in enumerate(t['city']))}</div></div>
  {tell("greenlights", t['gl_h'], t['gl'], t['gl_l'], cls="solo")}
</section>

<section id="ecoatlas" class="deepc" data-ground="night">
  <div class="scene line"><div class="hold"><div class="head"><p class="cap">{t['air']}</p><p class="now" aria-hidden="true"><b>12.8</b><span>2025</span></p></div><div class="chart">{CHART}<p class="gap">{t['gap']}</p></div></div></div>
  {tell("ecoatlas", t['ea_h'], t['ea'], t['ea_l'], shots("ecoatlas", zh=zh), "flip")}
</section>

<section id="sill" class="deepc" data-ground="night">
  <div class="scene wake" data-ground="night"><div class="hold"><p class="cap">{t['wake']}</p><div class="pics"><img loading="lazy" src="/img/sill-looks.avif" width="1488" height="936" alt="{t['sill_alt']}"><img loading="lazy" src="/img/sill-dusk.avif" width="1488" height="936" alt=""><img loading="lazy" src="/img/sill-dawn.avif" width="1488" height="936" alt=""></div></div></div>
</section>
<section class="dayc" data-ground="day">
  {tell("sill", "Sill", t['sill'], t['sill_l'], shots("sill", zh=zh))}
</section>

<section id="arsenal" class="dayc" data-ground="day">
  <div class="scene thirty"><div class="hold"><p class="big">{"".join(f"<span>{x}</span>" for x in t['thirty'])}</p><img loading="lazy" src="/img/arsenal.avif" width="1200" height="750" alt="{t['ha_alt']}"></div></div>
  {tell("arsenal", t['ha_h'], t['ha'], t['ha_l'], cls="solo")}
</section>

<section class="wall dayc pad" data-ground="day">
  <h2>{t['more']}</h2>
  <div class="hang">{"".join(hung(*x) for x in t['hang'])}</div>
  <div class="also">{"".join(f"<p><b>{a}</b> {b}</p>" for a, b in t['also'])}</div>
</section>
</div>

<section id="experience" class="years dayc pad" data-ground="day">
  <h2>{t['exp']}</h2>
  {"".join(year(*y[:1], *y[1], w=len(y) > 2) for y in t['years'])}
</section>

<section id="about" class="how dayc pad" data-ground="day">
  <h2>{t['how_h']}</h2>
  <p class="lede">{t['how']}</p>
  <div class="kit">{"".join(f"<p><b>{a}</b> {b}</p>" for a, b in t['kit'])}</div>
</section>"""

EN = dict(
 photo="Ethan Yen in a dark suit and glasses, leaning on a stone balcony at sunset with a town and hills behind him.",
 say="I build apps, maps and websites, and I like finding out why they’re wrong.",
 who="First-year electrical engineering and computer science student at National Tsing Hua University, Taiwan. Front-end intern for a company in Prague. Looking for internships, remote software work and research.",
 mail="Email me", cv="Résumé (PDF)", work="Selected work",
 song_vh="LyricBar listens to the song playing on your Mac and lights up every word the moment it’s sung.",
 song=["It listens to the song", "playing on your Mac", "and lights up every word", "the moment it’s sung."],
 lb="<p>A free Mac app for Spotify and Apple Music, with YouTube in beta. Most lyrics only know when a line starts, so the words in between are a guess. LyricBar listens instead. On 16 songs I had timed word by word, guessing got 55% of the words within 0.3 seconds. Listening got 95%.</p><p>It’s my project. I decide what goes in, test it and release it, building with Swift and AI coding tools. It has gone through 100 versions since 2 December 2026.</p>",
 lb_l=[("https://ethanyen-nthu.github.io/LyricBar/", "Download LyricBar"), ("/work/lyricbar/", "How it hears each word"), (LB, "Code")],
 map_alt="Map of Hsinchu drawn from bus positions, with green dots at the traffic lights that have a prediction.",
 city=["Hsinchu’s buses drew this map.", "At 61 of these lights, they also give away when it turns green.", "Take one junction. Each dot is a bus setting off. Each row is a morning.", "Every 130 seconds, they line up. That’s the green light."],
 gl_h="Hsinchu green lights",
 gl="<p>I couldn’t find the city’s traffic light timings published anywhere, so I work them out from public bus GPS. On workdays the program hadn’t seen, about nine in ten buses set off within 10 seconds of its prediction. Luck would get 15%.</p><p>On the 25 December holiday that fell to 44%, because the lights seem to follow another schedule. It’s still an experiment, and two of the three lights I checked by camera didn’t match yet.</p>",
 gl_l=[("/work/greenlights/", "How it works, and what isn’t proven")],
 air="Taiwan’s air got cleaner. I can’t show you two of the years.", gap="2020 and 2021 didn’t match the ministry’s final numbers, so I left them out.",
 ea_h="Taiwan EcoAtlas",
 ea="<p>Taiwan’s public data on air, weather, forests, wildlife, culture and city trees, on one map in English and Chinese. I made it so professors could use it in class.</p><p>Every layer says where its numbers came from and what they can’t tell you. It’s my project, from the sources to the design, built with Next.js, MapLibre and AI coding tools. The line above is yearly average PM2.5, in µg/m³.</p>",
 ea_l=[("https://taiwan-ecoatlas.vercel.app", "Open the atlas"), ("/work/ecoatlas/", "Why it shows its gaps"), (EA, "Code")],
 wake="Midnight to morning, in two clicks.", sill_alt="Sill, a Mac app, changing a desktop from a rainy night to a sunrise over mountains.",
 sill="<p>A Mac app that changes how your desktop looks and works: backgrounds, gadgets, folder colors, window snapping and a side panel. One button puts everything back.</p><p>My newest project, open source, built with Swift, web code and AI coding tools. There’s no download yet, so for now you build it with one command.</p>",
 sill_l=[("https://github.com/ethanyen-nthu/sill", "Sill on GitHub")],
 thirty=["30 hours.", "Three people.", "First place."], ha_h="Handy Arsenal", ha_alt="Handy Arsenal, a browser game: a hero with a large hammer beside a glowing brick forge in an autumn forest.",
 ha="<p>A browser game where whatever you draw becomes your weapon. We made it at a 2026 hackathon at National Taiwan Normal University.</p><p>I built the world: the scenery, the hero and how he moves, the monsters’ looks and the forging scene. One teammate led the team and built the forging and the server. Another built the fighting.</p>",
 ha_l=[("https://arsenal.looptw.com", "Play the game"), ("/work/arsenal/", "The bug that kept the hero spinning"), (HA, "Code")],
 more="Other things I’ve made",
 hang=[("walk", "https://taipei-walking-atlas.vercel.app", "Taipei Walking Map", "Pick a train station and see what you can reach on foot. In Chinese."),
       ("cuemesh", "https://github.com/Harry1667/CueMesh", "CueMesh", "Point at part of a web page, say what to change, and several AI models share the job. I made the website and the logo. A teammate built the rest."),
       ("codeta", "https://codeta.pages.dev", "CodeTA", "Paste your C++ homework and practice the questions a teaching assistant might ask. Your code stays in your browser."),
       ("rush", "https://rush-order-desk-k01.vercel.app", "Rush Order Desk", "Which orders slip when an urgent one jumps the queue? Built for a 2026 business-AI competition in Taipei, where the proposal reached the second round. In Chinese.")],
 also=[('<a href="/work/transform3d/">Transform3D</a>', "turns one flat picture into a 3D model for a game. Open source."),
       ("Root Race", "was an AI-coding contest: print as many digits of a square root as you can in two seconds. My entry printed 41.7 million correct ones on the test machine."),
       ("Trading strategy test.", "I rebuilt someone’s published crypto strategy and tested it. It looked too finely tuned to trust, so it runs with pretend money only."),
       ("LINE planner bot", "reads my course email and answers “what class do I have now?”"),
       ('<a href="https://github.com/ethanyen-nthu/notepilot-ai">NotePilot</a>', "gives a hint before it gives an answer, for handwritten notes."),
       ("News stock screener", "scores S&amp;P 500 companies by the mood of the day’s news."),
       ("FITI.", "Five of us are preparing a medical device idea for this national startup competition. I research the optical sensing."),
       ("Etudo", "is a tutoring marketplace I co-founded. I built the website, and we pitched it to university staff.")],
 exp="Where I’ve been",
 years=[("Now", [("M&amp;M Reality Holding", "Software engineering intern, Prague (remote), since March 2024", "I build and maintain the front end of websites and apps for a real-estate business, and help with data and back-end tasks."),
                 ("National Tsing Hua University", "B.S. in Electrical Engineering and Computer Science, Hsinchu, class of 2030", ""),
                 ("Junior NATEA", "Co-founder and vice-president, since October 2024", "A community for young Taiwanese engineers. I help run events, money and communication.")]),
        ("2026", [("First place, NTNU hackathon", "December, team of three", ""), ("Santa Clara High School", "Graduated in June, California", "GPA 3.91 out of 4.00, 4.34 weighted. AP exams: 5 in Chemistry, Physics 1, Computer Science Principles, World History and Calculus AB, and 4 in Calculus BC.")]),
        ("2025", [("MSS Corps", "Materials analysis intern, San Jose, summer", "I helped examine semiconductors with electron microscopes and ion beams (SEM, FIB and some TEM), 40 hours a week for eight weeks."),
                  ("Gold medal, Enterprise Leadership Conference", "Team Chief Technology Officer, March", "I built our six-student company’s website and helped pitch it against nine other teams."),
                  ("Oxford Saïd Global Climate Change Challenge", "Team leader", "")]),
        ("2024", [("NTHU Chemical Engineering", "Research assistant with Prof. Sinn-Wen Chen, January to June", "I analyzed data for a study of how bismuth, indium and selenium combine."), ("Moved to Santa Clara", "My third high school on a third continent", "")]),
        ("2019", [("Tampa, then Prague", "Until 2023", "Half a year of American elementary school, then two international schools and enough Czech to hold a conversation.")]),
        ("2018", [("Taichung", "Where I started", "")])],
 how_h="How I work",
 how=f"I measure before I claim. LyricBar’s 95% has <a href=\"{LB}/tree/main/scripts/word-model\">a public method</a>, and its <a href=\"{LB}/tree/main/Tests\">700-plus tests</a> run on every change. I say what doesn’t work, <a href=\"{LB}#honest-status\">in writing</a>. I build with AI tools, Claude Code and Codex, and I’m the one who decides what to make, tests it and keeps going until it works.",
 kit=[("Front end:", "HTML, CSS, JavaScript, React Native, Next.js, interactive maps, accessibility."), ("Code:", "Python, C++, Swift, Java, MATLAB."), ("Lab:", "SEM and FIB, TEM support, Auto Slice &amp; View 5."), ("Networks:", "Wi-Fi, VLANs, radio planning, UniFi, Wireshark."), ("Languages:", "English and Mandarin, fluent. Czech, conversational.")])

ZH = dict(
 photo="顏名宣穿著深色西裝、戴眼鏡，傍晚靠在石造陽台邊，身後是小鎮和山。",
 say="我做 App、地圖和網站，也喜歡找出它們哪裡不對。",
 who="清華大學電機資訊學院學士班大一，也在布拉格一家公司遠端實習，負責前端。正在找實習、遠端軟體工作和研究機會。",
 mail="寫信給我", cv="履歷（英文 PDF）", work="精選作品",
 song_vh="LyricBar 會聽 Mac 正在播的歌，每個字一唱出來就亮。",
 song=["它|會|聽|你|的|Mac", "正|在|播|的|歌，", "每|個|字|一|唱|出|來", "就|亮。"],
 lb="<p>免費的 Mac App，支援 Spotify 和 Apple Music，YouTube 是測試版。一般歌詞只知道每一行什麼時候開始，中間的字只能用猜的，LyricBar 則是直接聽歌。用 16 首標好每個字時間的歌來測，用猜的有 55% 的字誤差在 0.3 秒內，用聽的有 95%。</p><p>這是我的個人專案：決定功能、測試和發布都由我負責，用 Swift 和 AI 程式工具開發。2026 年 12 月 2 日到現在已經有 100 個版本。</p>",
 lb_l=[("https://ethanyen-nthu.github.io/LyricBar/", "下載 LyricBar"), ("/work/lyricbar/", "它怎麼聽出每個字（英文）")],
 map_alt="用公車位置畫出的新竹地圖，綠點是已經有預測的紅綠燈。",
 city=["這張地圖，是新竹的公車畫出來的。", "其中 61 個路口，公車還透露了什麼時候變綠燈。", "看其中一個路口：每個點是一班公車起步，每一排是一個早上。", "以 130 秒為一圈，它們就對齊了。那就是綠燈。"],
 gl_h="新竹綠燈預測",
 gl="<p>我找不到新竹公開的紅綠燈秒數，所以用公車的公開 GPS 資料來推算。用程式沒看過的上班日來測，大約九成的公車在預測時間的 10 秒內起步，亂猜只有 15%。</p><p>12 月 25 日放假那天只剩 44%，看來紅綠燈在假日用的是另一套時間。這還是實驗，用攝影機比對的三個路口，有兩個還對不上。</p>",
 gl_l=[("/work/greenlights/", "原理，和還沒證實的部分（英文）")],
 air="臺灣的空氣變乾淨了，但有兩年我沒辦法給你看。", gap="2020 和 2021 年的數字和環境部最後公布的對不起來，所以我留白。",
 ea_h="臺灣環境與文化地圖",
 ea="<p>Taiwan EcoAtlas 把空氣、天氣、森林、野生動物、文化和臺北樹木的公開資料放在同一張中英雙語地圖上，希望教授上課時能用。</p><p>每個圖層都寫明資料從哪裡來、不能說明什麼。從資料到設計都是我的個人專案，用 Next.js、MapLibre 和 AI 程式工具開發。上面的線是 PM2.5 年平均，單位是 µg/m³。</p>",
 ea_l=[("https://taiwan-ecoatlas.vercel.app", "打開地圖"), ("/work/ecoatlas/", "為什麼要留白（英文）")],
 wake="從半夜到早晨，只要點兩下。", sill_alt="Mac App Sill 把桌面從下雨的夜晚換成山上的日出。",
 sill="<p>讓 Mac 桌面更好看、更順手的 App：桌布、小工具、資料夾顏色、視窗排列和側邊面板，也能一鍵復原。</p><p>這是我最新的專案，開源，用 Swift、網頁技術和 AI 程式工具開發。目前要自己編譯。</p>",
 sill_l=[("https://github.com/ethanyen-nthu/sill", "Sill 的 GitHub")],
 thirty=["30 小時。", "三個人。", "第一名。"], ha_h="隨手神兵", ha_alt="隨手神兵遊戲畫面：主角扛著大鎚子，站在秋天樹林裡的熔爐旁。",
 ha="<p>畫什麼，什麼就變成你的武器。這是我們在 2026 年臺灣師範大學黑客松做的瀏覽器遊戲。</p><p>我負責遊戲世界：場景、主角和他的動作、怪物外觀，還有鍛造的演出。一位隊友帶隊，並負責鍛造和伺服器，另一位負責戰鬥。</p>",
 ha_l=[("https://arsenal.looptw.com", "玩玩看"), ("/work/arsenal/", "主角轉個不停的 bug（英文）")],
 more="我還做過這些",
 hang=[("walk", "https://taipei-walking-atlas.vercel.app", "臺北步行圖", "選一個車站，看看走路能到哪些地方。"),
       ("cuemesh", "https://github.com/Harry1667/CueMesh", "CueMesh", "在網頁上指出想改的地方，幾個 AI 模型一起分工。我負責網站和標誌，其他由隊友完成。"),
       ("codeta", "https://codeta.pages.dev", "CodeTA", "貼上你的 C++ 作業，練習回答助教可能會問的問題。程式碼不會離開你的瀏覽器。"),
       ("rush", "https://rush-order-desk-k01.vercel.app", "急單處理台", "插入急單後，哪些訂單會延誤？為 2026 年 AI 企業創新實戰營製作，提案進入複選。")],
 also=[('<a href="/work/transform3d/">Transform3D</a>', "把一張平面圖變成遊戲用的 3D 模型，開源。"), ("Root Race", "是一個 AI 寫程式比賽：兩秒內印出最多位數的平方根。我的作品在測試機上印出 4,170 萬位，全部正確。"),
       ("LINE 課程機器人", "會讀我的課程信件，回答「我現在有什麼課？」"), ("FITI 創新創業激勵計畫", "五人團隊，正在準備醫療器材的構想，我負責研究光學感測。")],
 exp="我走過的路",
 years=[("現在", [("M&amp;M Reality Holding", "軟體工程實習生，布拉格（遠端），2024 年 3 月至今", "開發和維護房地產公司的網站與 App 前端，也協助資料和後端工作。"), ("國立清華大學", "電機資訊學院學士班，預計 2030 年畢業", ""), ("Junior NATEA", "共同創辦人兼副會長，2024 年 10 月至今", "給年輕臺灣工程師的社群，協助活動、財務和對外溝通。")], 1),
        ("2026", [("臺灣師範大學黑客松第一名", "12 月，三人團隊", ""), ("Santa Clara High School", "6 月畢業，美國加州", "GPA 3.91／4.00（加權 4.34）。AP 五科滿分 5 分：化學、物理 1、計算機科學原理、世界史、微積分 AB；微積分 BC 4 分。")]),
        ("2025", [("汎銓科技 MSS Corps", "材料分析實習生，美國聖荷西，夏天", "協助用電子顯微鏡和離子束（SEM、FIB 和部分 TEM）觀察半導體，每週 40 小時，為期八週。"), ("Enterprise Leadership Conference 金牌", "團隊技術長，3 月", "我做了六人公司的網站，也一起簡報，和另外九隊競爭。")]),
        ("2024", [("清華大學化學工程學系", "研究助理，指導教授陳信文，1 月至 6 月", "為鉍、銦、硒三元相圖的研究分析資料。"), ("搬到聖塔克拉拉", "第三個洲的第三所高中", "")]),
        ("2019", [("坦帕，然後布拉格", "到 2023 年", "在美國讀了半年小學，之後在布拉格讀了兩所國際學校，學會用捷克文聊天。")]),
        ("2018", [("台中", "出發的地方", "")])],
 how_h="我怎麼做事",
 how=f"先量，再說。LyricBar 的 95% 有<a href=\"{LB}/tree/main/scripts/word-model\">公開的測量方法</a>，每次修改都會跑 <a href=\"{LB}/tree/main/Tests\">700 多個測試</a>。哪裡還不行，我會<a href=\"{LB}#honest-status\">寫清楚</a>。我用 Claude Code 和 Codex 這些 AI 工具寫程式，但要做什麼由我決定，由我測試，一直改到能用為止。",
 kit=[("前端：", "HTML、CSS、JavaScript、React Native、Next.js、互動地圖。"), ("程式：", "Python、C++、Swift、Java、MATLAB。"), ("實驗室：", "SEM、FIB、TEM 協助、Auto Slice &amp; View 5。"), ("語言：", "中文、英文流利，捷克文可以聊天。")])

page("", "Ethan Yen 顏名宣: apps, maps and interfaces", "Ethan Yen is a first-year electrical engineering and computer science student in Taiwan who builds apps, maps and websites. Open to internships, remote software work and research.", home(EN, False), "share", home=True, extra=LD)
page("zh/", "顏名宣 Ethan Yen：App、地圖與介面", "顏名宣，國立清華大學電機資訊學院學士班大一學生，做 App、地圖和網站。正在找實習、遠端軟體工作與研究機會。", home(ZH, True), "share", zh=True, home=True)

for slug, p in P.items():
    nx = P[p["next"]]
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    page(f"work/{slug}/", p["title"] + " | Ethan Yen", p["desc"], f"""<section class="top nightc pad" data-ground="night">
  <h1>{p['name']}</h1>
  <p class="lede">{p['lead']}</p>
  {links(*p['links']) if p['links'] else ''}
  {shots(slug, p['img'], first=True, shape={"lyricbar": "wide", "transform3d": "tri"}.get(slug, ""))}
  <dl class="facts">{facts}</dl>
</section>
<section class="body dayc pad" data-ground="day">{p['a']}</section>
<section class="moment nightc pad" data-ground="night">{p['moment']}</section>
<section class="body dayc pad" data-ground="day">{p['b']}</section>
<a class="next deepc pad" data-ground="night" href="/work/{p['next']}/">Next <strong>{nx['name']}</strong></a>""", "share-" + slug, cls="case")

page("404.html", "Page not found | Ethan Yen", "This page doesn’t exist.", '<section class="lost nightc pad" data-ground="night"><h1>Wrong turn.</h1><p class="lede" style="margin-top:20px">This page doesn’t exist, or it moved.</p><p class="links" style="margin-top:20px"><a href="/">Go to the home page</a></p></section>', "share", cls="case", index=False)
