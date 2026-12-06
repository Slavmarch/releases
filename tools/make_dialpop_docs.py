"""Dial Pop guide pages (2026-12-06, AdSense 'low-value content' fix).

Writes dialpop/guide/, dialpop/strategy/, dialpop/make-10/, dialpop/faq/, dialpop/devlog/ and the
site's sitemap.xml. English first: lagoonworks.app/dialpop is a global page.

Use:  python tools/make_dialpop_docs.py .      (from the top of the releases repo)

Facts on these pages come from the game itself (dialpop/play/game.html): change them here when the
rules change. Keep the tone plain and useful; these pages are for players, not for search engines.
No ads on these pages (ads run only on dialpop/play/, decided 2026-11-26).
"""
import html, itertools, math, os, sys, datetime

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://lagoonworks.app"
TODAY = datetime.date.today().isoformat()
E = html.escape

NAV = [("guide", "How to play"), ("strategy", "Strategy"), ("make-10", "Make-10 math"),
       ("faq", "FAQ"), ("devlog", "Dev notes")]

CSS = """
*{box-sizing:border-box}
:root{--bg:#151c48;--bg2:#1b2356;--panel:#232d63;--line:rgba(185,196,230,.16);--fg:#fff;--txt:#d9def5;--faint:#9aa3cf;--brass:#ffc23d;--ink:#151c48}
html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--txt);font:400 16px/1.75 "Noto Sans KR",Lexend,system-ui,sans-serif}
a{color:var(--brass)}
:focus-visible{outline:2px solid var(--brass);outline-offset:3px;border-radius:4px}
.top{max-width:860px;margin:0 auto;padding:16px 20px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px}
.brand{display:flex;align-items:center;gap:10px;font:700 16px Lexend,sans-serif;color:var(--fg);text-decoration:none;margin-right:auto}
.brand img{width:30px;height:30px;border-radius:8px}
.top nav{display:flex;flex-wrap:wrap;gap:4px 14px;font:500 14px Lexend,sans-serif}
.top nav a{color:var(--faint);text-decoration:none}
.top nav a[aria-current]{color:var(--fg)}
.top nav a:hover{color:var(--fg)}
.playbtn{background:var(--brass);color:var(--ink)!important;font:700 14px Lexend,sans-serif;padding:7px 14px;border-radius:999px;text-decoration:none}
main{max-width:760px;margin:0 auto;padding:24px 20px 56px}
h1{font:800 clamp(28px,5vw,40px)/1.2 Lexend,"Noto Sans KR",sans-serif;color:var(--fg);margin:8px 0 10px;text-wrap:balance}
.lead{font-size:18px;color:var(--txt);margin:0 0 8px}
.meta{font-size:13px;color:var(--faint);margin:0 0 28px}
h2{font:700 22px/1.35 Lexend,"Noto Sans KR",sans-serif;color:var(--fg);margin:44px 0 10px;padding-top:20px;border-top:1px solid var(--line)}
h3{font:700 17px/1.4 Lexend,sans-serif;color:var(--fg);margin:26px 0 6px}
b,strong{color:var(--fg);font-weight:600}
li{margin:5px 0}
.toc{background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:14px 20px;margin:0 0 8px}
.toc ol{margin:6px 0 0;padding-left:20px}
.tw{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px;margin:12px 0}
th,td{border:1px solid #2b3570;padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--bg2);color:var(--fg);font-weight:600}
figure{margin:20px 0;background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:16px}
figure svg{display:block;width:100%;height:auto;max-width:520px;margin:0 auto}
figcaption{font-size:14px;color:var(--faint);margin-top:10px}
.note{background:var(--panel);border-left:3px solid var(--brass);border-radius:8px;padding:12px 16px;margin:16px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:14px 0}
.card{background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:14px 16px;text-decoration:none;color:var(--txt);display:block}
.card b{display:block;margin-bottom:4px}
.card span{font-size:14px;color:var(--faint)}
a.card:hover{border-color:var(--brass)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.chips span{font:600 14px Lexend,sans-serif;background:var(--panel);color:var(--fg);padding:4px 10px;border-radius:8px}
dl dt{color:var(--fg);font-weight:600;margin-top:22px}
dl dd{margin:4px 0 0}
article.entry{padding-top:8px}
article.entry time{font:600 13px Lexend,sans-serif;color:var(--brass);letter-spacing:.04em}
article.entry h2{border-top:0;padding-top:0;margin-top:6px}
.entries>article+article{border-top:1px solid var(--line);margin-top:36px;padding-top:28px}
footer{border-top:1px solid var(--line);max-width:860px;margin:0 auto;padding:20px 20px 40px;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;color:var(--faint)}
footer a{color:var(--faint);text-decoration:none}
footer a:hover{color:var(--fg)}
footer .c{margin-left:auto}
"""


def page(slug, title, desc, body, h1=None):
    nav = "".join(
        f'<a href="../{s}/"{" aria-current=\"page\"" if s == slug else ""}>{E(n)}</a>' for s, n in NAV)
    url = f"{SITE}/dialpop/{slug}/"
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/dialpop/play/icons/icon-512.png">
<meta name="theme-color" content="#151c48">
<link rel="icon" href="../icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;600;700&display=swap">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <a class="brand" href="../"><img src="../icon.png" alt="">Dial Pop</a>
  <nav aria-label="Dial Pop guides">{nav}</nav>
  <a class="playbtn" href="../play/">Play free</a>
</header>
<main>
<h1>{h1 or E(title)}</h1>
{body}
</main>
<footer>
  <a href="../">Dial Pop</a><a href="../play/">Play in browser</a><a href="https://apps.apple.com/app/id6833358949">App Store</a>
  <a href="../privacy.html">Privacy</a><a href="../terms.html">Terms</a><a href="mailto:support@lagoonworks.app">support@lagoonworks.app</a>
  <span class="c">© 2026 Lagoonworks</span>
</footer>
</body>
</html>
"""
    d = os.path.join(OUT, "dialpop", slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)
    return url


# ---------- drawings (plain SVG, the game's own number colours) ----------
COL = ["", "#cf5f5b", "#d9844c", "#d8ad4b", "#67a368", "#4a9ea6", "#5a80c6", "#7f69bf", "#a865b0", "#c96b8e"]


def dial(rings, hi=(), label=""):
    """rings: list (inner→outer) of 8 numbers (spoke 0 at the top, clockwise). hi: set of (ring, spoke)."""
    n = len(rings)
    cx = cy = 200
    r0, step = 46, (150 - 46) / n
    out = [f'<svg viewBox="0 0 400 400" role="img" aria-label="{E(label)}">',
           f'<circle cx="{cx}" cy="{cy}" r="{r0 + n * step + 10}" fill="#10163a" stroke="#3a4a88" stroke-width="3"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r0 - 6}" fill="#232d63" stroke="#3a4a88" stroke-width="2"/>']
    for k in range(n):
        ri, ro = r0 + k * step, r0 + (k + 1) * step
        for s in range(8):
            a0 = math.radians(-90 - 22.5 + s * 45) + 0.03
            a1 = math.radians(-90 + 22.5 + s * 45) - 0.03
            p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
            x1, y1 = p(ri + 2, a0); x2, y2 = p(ro - 2, a0); x3, y3 = p(ro - 2, a1); x4, y4 = p(ri + 2, a1)
            on = (k, s) in hi
            fill = "#ffc23d" if on else "#1b2356"
            out.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{ro-2:.1f},{ro-2:.1f} 0 0 1 {x3:.1f},{y3:.1f} '
                       f'L{x4:.1f},{y4:.1f} A{ri+2:.1f},{ri+2:.1f} 0 0 0 {x1:.1f},{y1:.1f} Z" fill="{fill}" '
                       f'stroke="#2b3570" stroke-width="1.5"/>')
            v = rings[k][s]
            if v:
                am = math.radians(-90 + s * 45)
                tx, ty = p((ri + ro) / 2, am)
                c = "#151c48" if on else COL[v]
                out.append(f'<text x="{tx:.1f}" y="{ty + 7:.1f}" text-anchor="middle" font-family="Lexend,sans-serif" '
                           f'font-weight="800" font-size="21" fill="{c}">{v}</text>')
    out.append("</svg>")
    return "".join(out)


def strip(vals, pop=None, label=""):
    """One spoke drawn as a row, centre on the left. pop = (start, end) inclusive to highlight."""
    w = 70
    W = 40 + w * len(vals) + 30
    out = [f'<svg viewBox="0 0 {W} 110" role="img" aria-label="{E(label)}">',
           f'<text x="8" y="16" font-family="Lexend,sans-serif" font-size="12" fill="#9aa3cf">centre</text>',
           f'<text x="{W - 8}" y="16" text-anchor="end" font-family="Lexend,sans-serif" font-size="12" fill="#9aa3cf">edge</text>']
    for i, v in enumerate(vals):
        x = 30 + i * w
        on = pop and pop[0] <= i <= pop[1]
        out.append(f'<rect x="{x}" y="28" width="{w - 8}" height="62" rx="12" fill="{"#ffc23d" if on else "#1b2356"}" stroke="#3a4a88"/>')
        out.append(f'<text x="{x + (w - 8) / 2}" y="72" text-anchor="middle" font-family="Lexend,sans-serif" font-weight="800" '
                   f'font-size="28" fill="{"#151c48" if on else COL[v]}">{v}</text>')
    out.append("</svg>")
    return "".join(out)


pages = []

# ---------------- How to play ----------------
d3 = [[2, 5, 8, 4, 1, 6, 3, 8], [8, 3, 6, 7, 2, 5, 5, 1], [4, 6, 1, 2, 9, 2, 7, 5]]
body = f"""
<p class="lead">Dial Pop is a calm number puzzle about one simple idea: <b>make 10</b>. You turn the rings of a vault dial until numbers that touch along a line add up to 10, and they pop. This page explains every rule, how scoring works and what you unlock along the way.</p>
<p class="meta">Updated {TODAY} · Applies to the iPhone app and the free <a href="../play/">browser version</a></p>
<div class="toc"><b>On this page</b><ol>
<li><a href="#board">The board</a></li><li><a href="#turn">A turn, step by step</a></li><li><a href="#pop">What counts as a pop</a></li>
<li><a href="#alarm">Alarms and the end of a run</a></li><li><a href="#score">Scoring</a></li><li><a href="#levels">Security levels and the six rooms</a></li>
<li><a href="#revive">Revives</a></li><li><a href="#loot">Loot, titles and the diamond</a></li><li><a href="#modes">Classic and Master</a></li></ol></div>

<h2 id="board">1. The board</h2>
<p>The board is a round vault dial. It is made of <b>rings</b> stacked around a centre well: three rings in Classic mode, four in Master. Every ring has <b>eight cells</b>, and every cell holds a number from 1 to 9.</p>
<p>Cells that sit at the same angle form a <b>line</b> (we also call it a spoke) running from the centre to the edge. There are eight lines, like the eight points of a compass. Lines are the only direction that matters: numbers next to each other around a ring never pop together.</p>
<figure>{dial(d3, hi={(0, 0), (1, 0)}, label="A three-ring dial. On the top line, 2 and 8 touch and add up to 10.")}
<figcaption>A Classic board. On the top line, the 2 in the inner ring and the 8 in the middle ring touch and add up to 10, so they pop.</figcaption></figure>

<h2 id="turn">2. A turn, step by step</h2>
<ol>
<li><b>Grab a ring and drag.</b> The ring turns in steps of one cell (45 degrees). Its numbers move to new lines while the other rings stay still. If you change your mind, let go back where you started and nothing happens.</li>
<li><b>Release.</b> The game checks all eight lines.</li>
<li><b>Pops.</b> Every run of touching numbers that adds up to exactly 10 pops at the same time.</li>
<li><b>Refill.</b> Numbers further out on that line slide inward to fill the gap, and fresh numbers come in at the edge.</li>
<li><b>Chain.</b> If the slide creates a new 10, it pops too, with no extra move from you. This can repeat several times; each repeat is a chain step.</li>
</ol>
<p>There is no timer. You can look at the board for as long as you like before you turn.</p>

<h2 id="pop">3. What counts as a pop</h2>
<ul>
<li>At least <b>two</b> numbers, touching, on the <b>same line</b>.</li>
<li>Their sum is <b>exactly 10</b>. 9 + 2 = 11 does nothing, and neither does 3 + 4 = 7.</li>
<li>A run can be as long as the line: 1 + 2 + 7 across all three Classic rings pops all three cells.</li>
<li>Gaps are not allowed. On the line 3, 5, 7 the 3 and the 7 do not touch, so they do not make 10.</li>
<li>Several lines can pop on the same turn. That is called a <b>multi-line</b> pop and is worth a bonus.</li>
</ul>
<figure>{strip([1, 2, 7], pop=(0, 2), label="1, 2 and 7 on one line make 10")}
<figcaption>A full line in Classic: 1 + 2 + 7 = 10. Using every ring on a line is a <b>Full dial</b>.</figcaption></figure>
<figure>{strip([6, 4, 9, 3], pop=(0, 1), label="6 and 4 pop, 9 and 3 stay")}
<figcaption>In Master the 6 and 4 at the centre pop. The 9 and 3 slide inward, and a new number arrives at the edge.</figcaption></figure>

<h2 id="alarm">4. Alarms and the end of a run</h2>
<p>A turn that pops nothing switches on one <b>alarm lamp</b> at the top of the screen. Three lamps in a row and the vault's security catches you: the run is over. Any turn that pops at least once switches the lamps off again, so the danger is always "three misses in a row", never three misses in total.</p>
<div class="note">Tip: when two lamps are on, slow down. Count every pair on the board before you turn. The <a href="../strategy/">strategy page</a> has a quick checklist for this moment.</div>

<h2 id="score">5. Scoring</h2>
<p>Your score is shown as gold coins taken from the vault. It grows from four things.</p>
<div class="tw"><table>
<tr><th>What</th><th>Classic (3 rings)</th><th>Master (4 rings)</th></tr>
<tr><td>Each popped cell in a pair</td><td>100</td><td>100</td></tr>
<tr><td>Each popped cell in a run of 3</td><td>200</td><td>150</td></tr>
<tr><td>Each popped cell in a run of 4</td><td>—</td><td>200</td></tr>
<tr><td>Two lines at once</td><td colspan="2">+500 bonus</td></tr>
<tr><td>Three lines at once</td><td colspan="2">+1,500 bonus</td></tr>
<tr><td>Four or more lines at once</td><td colspan="2">+3,000 bonus</td></tr>
<tr><td>Straight: 1-2-3-4 along a full line (either direction)</td><td>—</td><td>+2,000 bonus</td></tr>
</table></div>
<p><b>Chains</b> add 10% to a pop for every chain step after the first, up to +50%. <b>Depth</b> multiplies everything: from security level 7 every pop is worth ×1.5, and from level 13 it is worth ×2.</p>
<p>Example: in Master you pop 1-2-3-4 down a whole line. That is 4 cells × 200 = 800, plus the 2,000 Straight bonus, so 2,800 coins. At level 13 or deeper the same move is worth 5,600.</p>

<h2 id="levels">6. Security levels and the six rooms</h2>
<p>Every <b>50,000 coins</b> you break through one more layer of the vault's security, and the <b>security level</b> (LV) at the top of the screen goes up by one. When that happens the board is cleared and refilled with a fresh set of numbers: you have opened a new vault door.</p>
<p>As you go deeper, the background changes. The six rooms are one long way down through the same vault:</p>
<div class="tw"><table>
<tr><th>Room</th><th>Levels</th><th>Coins</th><th>What it looks like</th></tr>
<tr><td>Entrance</td><td>1</td><td>0 to 49,999</td><td>A painted steel door with chunky plastic buttons</td></tr>
<tr><td>Security corridor</td><td>2 to 3</td><td>50,000 to 149,999</td><td>Blueprint grid with pencil and set-square marks</td></tr>
<tr><td>Server room</td><td>4 to 6</td><td>150,000 to 299,999</td><td>Dark glass, quiet neon and blinking server racks</td></tr>
<tr><td>Vault room</td><td>7 to 12</td><td>300,000 to 599,999</td><td>Art deco wine-red and gold lines (pops ×1.5)</td></tr>
<tr><td>Bullion store</td><td>13 to 20</td><td>600,000 to 999,999</td><td>Polished metal with gold trim (pops ×2)</td></tr>
<tr><td>Heart of the vault</td><td>21 and up</td><td>1,000,000+</td><td>Gold (pops ×2)</td></tr>
</table></div>
<p>The number colours never change between rooms, so a 7 always looks like a 7. Only the materials around them change.</p>

<h2 id="revive">7. Revives</h2>
<p>When the third alarm goes off you can choose to continue instead of ending the run. In the app and in the browser this is done by watching a short ad. A revive:</p>
<ul>
<li>blows away the inner rings, which almost always opens up new pops,</li>
<li>switches the alarms off, and</li>
<li>adds a revive bonus of at least 10% of your current score.</li>
</ul>
<p>You can revive up to four times in one run, and reaching a new security level gives back one used revive, up to six in total. If you would rather not watch an ad, just let the timer run out and the run ends normally. Revives are always optional.</p>

<h2 id="loot">8. Loot, titles and the diamond</h2>
<p>At the end of a run the vault opens and shows the loot your score was worth. There are thirteen pieces to collect on your loot shelf:</p>
<div class="chips"><span>Coin pouch</span><span>Coin tower</span><span>Cash bundle</span><span>Briefcase</span><span>Master key</span><span>Hard drive</span><span>Access card</span><span>Gold bar</span><span>Gold pile</span><span>Treasure chest</span><span>Gold pocket watch</span><span>Ruby</span><span>Heart of the vault</span></div>
<p>Your best score also gives you a <b>title</b>, from Explorer through Superstar and Legend up to Mythic. And on the pedestal in the middle of the open vault there is always a grey outline of a diamond. It only becomes real on a run that passes <b>1,000,000 coins</b>.</p>

<h2 id="modes">9. Classic and Master</h2>
<div class="cards">
<div class="card"><b>Classic · 3 rings</b><span>Bigger cells that are easy to hit with a thumb. Runs are at most three long, and a run of three is worth double per cell. The best place to start.</span></div>
<div class="card"><b>Master · 4 rings</b><span>Thirty-two numbers on the board. More to read, more ways to make 10, and the Straight bonus. Harder to survive.</span></div>
</div>
<p>Each mode keeps its own best score and its own leaderboard, so a Classic record never competes with a Master one.</p>
<p>Ready? <a href="../play/">Play Dial Pop in your browser</a>, or read the <a href="../strategy/">strategy guide</a> first.</p>
"""
pages.append(page("guide", "How to play Dial Pop: rules, scoring and levels",
                  "The complete Dial Pop guide: how rings and lines work, what pops, alarms, scoring, security levels, the six vault rooms, revives and loot.",
                  body, h1="How to play Dial Pop"))

# ---------------- Strategy ----------------
body = f"""
<p class="lead">Dial Pop has no timer and no luck you need to wait for: every turn is a small puzzle you can read. These are the habits that separate a 30,000-coin run from a 300,000-coin run.</p>
<p class="meta">Updated {TODAY} · New to the game? Start with <a href="../guide/">How to play</a></p>

<h2>1. Learn the five pairs by heart</h2>
<p>Almost every pop starts with a pair. There are only five ways two numbers can make 10:</p>
<div class="chips"><span>1 + 9</span><span>2 + 8</span><span>3 + 7</span><span>4 + 6</span><span>5 + 5</span></div>
<p>Once these are automatic, you stop adding and start <i>seeing</i>. A 7 on the board should make your eyes look for a 3 on a neighbouring ring. The <a href="../make-10/">make-10 page</a> lists every longer combination too.</p>

<h2>2. Scan by number, not by line</h2>
<p>Beginners read each of the eight lines one at a time. It is faster to pick a number and ask "where are its partners?" Start with the 5s (they pair with each other), then the 9s and 1s, which have only one partner each and are the hardest to clear. Numbers like 2, 3 and 4 fit into many triples and will usually find a home later.</p>

<h2>3. You only ever move one ring</h2>
<p>When you turn a ring, every number on it moves, but numbers on the other rings stay put. So for any pair you want to join, ask: which of the two rings is easier to turn without wrecking something good? Usually it is the ring with fewer existing near-misses on it.</p>
<p>A ring has only eight positions. If you are stuck, it costs nothing to drag a ring all the way round slowly and watch the lines; just return it to where it started before you let go.</p>

<h2>4. Count steps both ways</h2>
<p>A number three cells clockwise is also five cells anticlockwise. Before you drag, decide which direction is shorter, so you do not drag past the spot you wanted.</p>

<h2>5. Pop near the centre to start chains</h2>
<figure>{strip([5, 3, 7, 5], pop=(1, 2), label="3 and 7 pop; the outer 5 slides in next to the inner 5 and they pop as a chain")}
<figcaption>The 3 and 7 pop. The outer 5 slides inward and lands next to the inner 5. Now they touch, they make 10, and they pop on their own: a chain.</figcaption></figure>
<p>When a pop happens, only the numbers <b>further out</b> on that line move. So a pop near the centre moves the most numbers and has the best chance of creating a new 10 by itself. Before you take an easy pair at the edge, check whether there is one near the centre instead.</p>
<p>Look one step ahead: after the pop, which two numbers will become neighbours? If they make 10, you have found a chain.</p>

<h2>6. Line up two pops with one turn</h2>
<p>Because a ring touches all eight lines at once, one turn can complete two or three lines together. Multi-line pops score a bonus of 500, 1,500 or 3,000, and, just as important, every turn that pops keeps the alarm lamps off. When you have two half-made pairs on the same ring, look for the turn that finishes both.</p>

<h2>7. Prefer long runs in Classic</h2>
<p>In Classic, a run of three is worth 200 coins per cell instead of 100, so 1 + 2 + 7 across a whole line is worth 600 against 200 for a pair. If a pair and a triple are both available, take the triple, unless the pair keeps a chain going.</p>

<h2>8. Hunt the Straight in Master</h2>
<p>In Master, the line 1-2-3-4 from the centre outward (or 4-3-2-1) pops all four cells and pays a 2,000-coin Straight bonus on top. When you see a 1 and a 2 on neighbouring inner rings at the same angle, it is worth a turn or two to bring a 3 and a 4 into line behind them.</p>

<h2>9. With two alarms on, play safe</h2>
<p>Two lamps lit means the next miss ends the run. This is not the moment for a clever setup. Use this checklist:</p>
<ol>
<li>Is there any pair anywhere I can complete with one turn? Take it.</li>
<li>If not, is there a triple I can complete? Take it.</li>
<li>If not, slowly turn each ring a full circle before letting go, watching every line.</li>
</ol>
<p>One pop of any size turns all the lamps off. A big score is worth nothing if the run ends.</p>

<h2>10. Use the new board after a level-up</h2>
<p>Every 50,000 coins the board is refilled. A fresh board usually has several ready pops, so it is a good moment to build chains and multi-line turns and bank a few thousand coins before things get tight again.</p>

<h2>11. From level 7, every pop counts more</h2>
<p>From the Vault room (security level 7, 300,000 coins) pops are worth ×1.5, and from the Bullion store (level 13, 600,000) ×2. That is why the last stretch to a big score goes faster than the first. Surviving to level 7 matters more than squeezing extra points out of the early levels.</p>

<h2>12. Take breaks</h2>
<p>Most runs end on a turn played too fast. There is no timer, and on the app and the web version you can <b>save and exit</b> from the pause menu and come back to the same board later.</p>

<p><a class="playbtn" href="../play/">Try it now in your browser</a></p>
"""
pages.append(page("strategy", "Dial Pop strategy: 12 tips for bigger scores",
                  "Twelve practical Dial Pop tips: scanning for pairs, building chains near the centre, multi-line turns, the Straight bonus and surviving two alarms.",
                  body, h1="Dial Pop strategy: 12 tips for bigger scores"))

# ---------------- Make-10 math ----------------
def combos(n):
    seqs = [s for s in itertools.product(range(1, 10), repeat=n) if sum(s) == 10]
    return seqs, sorted(set(tuple(sorted(s)) for s in seqs))
s2, m2 = combos(2); s3, m3 = combos(3); s4, m4 = combos(4)
chip = lambda ms: "".join(f"<span>{' + '.join(map(str, m))}</span>" for m in ms)
body = f"""
<p class="lead">Dial Pop is built on one of the first things children learn in maths: <b>number bonds to 10</b>, the pairs of numbers that add up to ten. This page lists every way to make 10 with the digits 1 to 9, explains why the skill is so useful, and suggests a few ways to practise it, in the game and away from it.</p>
<p class="meta">Updated {TODAY}</p>

<h2>What is a number bond to 10?</h2>
<p>A number bond is a pair (or group) of numbers that join to make a whole. Bonds to 10 are the pairs 1 + 9, 2 + 8, 3 + 7, 4 + 6 and 5 + 5, plus the same pairs the other way round. They are taught early because so much mental arithmetic leans on them: to add 8 + 5 in your head, most people quietly turn it into 8 + 2 + 3 = 10 + 3 = 13.</p>

<h2>Every way to make 10 with digits 1 to 9</h2>
<p>In Dial Pop the numbers on the board are always 1 to 9 (no zeros), and a pop needs at least two numbers. Here is the full list of combinations, ignoring order.</p>
<h3>Two numbers: {len(m2)} combinations</h3>
<div class="chips">{chip(m2)}</div>
<h3>Three numbers: {len(m3)} combinations</h3>
<div class="chips">{chip(m3)}</div>
<h3>Four numbers: {len(m4)} combinations</h3>
<div class="chips">{chip(m4)}</div>
<p>Order matters on a real line, because the numbers have to sit in a row. Counting every order separately there are <b>{len(s2)}</b> ordered pairs, <b>{len(s3)}</b> ordered triples and <b>{len(s4)}</b> ordered groups of four that make 10. For example 1, 2, 7 and 7, 2, 1 and 2, 7, 1 are three different lines that all pop.</p>

<h2>Patterns worth noticing</h2>
<ul>
<li><b>9 and 1 are the loners.</b> 9 can only ever pop with a single 1 beside it. A 9 next to anything else is stuck until a 1 arrives.</li>
<li><b>8 needs 2, or 1 + 1.</b> It appears in just two combinations.</li>
<li><b>Small numbers are flexible.</b> 1, 2 and 3 appear in most of the three- and four-number groups, so they are rarely dead weight.</li>
<li><b>5 + 5 is the only pair of equal numbers.</b> Two 5s next to each other always pop.</li>
<li><b>Four numbers means small numbers.</b> The biggest number in a group of four is 7 (1 + 1 + 1 + 7), and 1 + 2 + 3 + 4 is the only group with four different numbers. In Dial Pop's Master mode, that exact line is the Straight bonus.</li>
<li><b>Odd and even.</b> Ten is even, so a group always contains an even count of odd numbers: zero, two or four.</li>
</ul>

<h2>Why practise it with a game?</h2>
<p>Knowing that 3 + 7 = 10 is one thing; spotting a 3 and a 7 in a busy picture is another. Recognising bonds quickly, without counting, is what teachers call fluency, and fluency comes from many short, low-pressure repetitions. A puzzle with no timer is a good fit: you can take as long as you need, and you get the reward of the pop each time you find one.</p>
<p>Dial Pop is a game for everyone, not a school product, and it contains ads. If you use it with children, the <a href="../play/">browser version</a> needs no account or install; please play together and keep an eye on the ads.</p>

<h2>Practice ideas away from the screen</h2>
<ul>
<li><b>Card pairs.</b> Take the 1 to 9 cards from a deck (plus the 10s as "already ten"). Lay out twelve face up and take away pairs that make 10. Refill and repeat.</li>
<li><b>Dice race.</b> Roll one die and say its partner to 10 as fast as you can.</li>
<li><b>Ten frames.</b> Draw a 2 × 5 grid, fill some boxes with dots and ask how many are empty.</li>
<li><b>Number plates and price tags.</b> On a walk, find two digits next to each other that make 10.</li>
</ul>
<p>Once pairs are easy, move to threes: the eight three-number groups above are a good next step, and they are exactly what you need to find longer pops in the game. See the <a href="../strategy/">strategy page</a> for how this turns into bigger scores.</p>
"""
pages.append(page("make-10", "Every way to make 10 with digits 1 to 9 (number bonds to 10)",
                  "All combinations of the digits 1 to 9 that add up to 10, with two, three or four numbers, patterns worth noticing and ideas for practising number bonds.",
                  body, h1="Every way to make 10 with digits 1 to 9"))

# ---------------- FAQ ----------------
body = f"""
<p class="lead">Answers to the questions players ask us most. Something missing? Write to <a href="mailto:support@lagoonworks.app">support@lagoonworks.app</a>.</p>
<p class="meta">Updated {TODAY}</p>
<h2>Playing</h2>
<dl>
<dt>Is Dial Pop free?</dt><dd>Yes. The game is free on iPhone and in the browser. It is paid for by ads: a small banner on the web page, an occasional ad between runs in the app, and optional ads you can choose to watch to revive.</dd>
<dt>Where can I play?</dt><dd>On iPhone and iPad from the <a href="https://apps.apple.com/app/id6833358949">App Store</a>, and on any phone, tablet or computer in a modern browser at <a href="../play/">lagoonworks.app/dialpop/play</a>. An Android version is on the way.</dd>
<dt>Is there a time limit?</dt><dd>No. There is no clock on any turn. A run only ends after three turns in a row that pop nothing.</dd>
<dt>Do I have to be good at maths?</dt><dd>No. You only ever need to spot numbers that add up to 10, and after a few runs you start to see the pairs without adding. The <a href="../make-10/">make-10 page</a> lists every combination if you want a cheat sheet.</dd>
<dt>Why didn't my numbers pop?</dt><dd>The numbers must touch along the same line from the centre to the edge, and add up to exactly 10. Numbers next to each other around a ring never pop together, and a gap between two numbers breaks the run. See <a href="../guide/#pop">what counts as a pop</a>.</dd>
<dt>What is the difference between Classic and Master?</dt><dd>Classic has three rings, Master has four. Master shows more numbers and adds the Straight bonus, but it is harder to keep alive. Each mode has its own best score and leaderboard.</dd>
<dt>Can I stop in the middle of a run?</dt><dd>Yes. Open the pause menu and choose <b>Save &amp; exit</b>. The run is kept on your device and you can continue it from the lobby later.</dd>
<dt>Does the browser version work offline?</dt><dd>Once it has loaded, yes. On a phone, use your browser's "Add to Home Screen" and it opens like an app, even without a connection. Leaderboards and ads need a connection.</dd>
</dl>
<h2>Revives and ads</h2>
<dl>
<dt>What does a revive do?</dt><dd>It clears the inner rings, switches off the alarm lamps and adds a bonus of at least 10% of your current score. You get up to four per run, and reaching a new security level can give one back.</dd>
<dt>Do I have to watch ads?</dt><dd>Revive ads are always your choice; if you skip, the run simply ends. The web page shows one banner next to or below the game.</dd>
<dt>Can I control ad personalisation?</dt><dd>In the European Economic Area, UK and Switzerland you are asked for consent and can change it any time from the game's settings. On iPhone, Apple's tracking prompt decides whether the advertising identifier can be used. Details are in the <a href="../privacy.html">privacy policy</a>.</dd>
</dl>
<h2>Scores and leaderboards</h2>
<dl>
<dt>How do security levels work?</dt><dd>Every 50,000 coins your security level goes up by one, the board refills with fresh numbers and you move a step deeper into the vault. From level 7 pops are worth ×1.5, and from level 13 ×2. The full table is in the <a href="../guide/#levels">guide</a>.</dd>
<dt>How do I get on the leaderboard?</dt><dd>In the app, scores go to Apple Game Center. In the browser, anyone can see the weekly and all-time boards, and if you want your own score listed you sign in with Google on the Ranking screen. You appear under an automatic name like Hunter#1234, never your real name.</dd>
<dt>Will my best score carry over from the browser to the app?</dt><dd>No. Best scores and saved runs are stored on each device. The browser leaderboard and Game Center are separate.</dd>
<dt>I cleared my browser data and lost my best score. Can you restore it?</dt><dd>Sorry, no. Dial Pop has no accounts, so we cannot tell which scores belong to you. Your web leaderboard entry stays, though, if you signed in with Google.</dd>
</dl>
<h2>Privacy</h2>
<dl>
<dt>What data do you collect?</dt><dd>No name, email or phone number. The game sends anonymous play data (scores, run length, device model) to help us tune difficulty and fix bugs, and you can switch this off on the How to Play screen. The <a href="../privacy.html">privacy policy</a> lists everything.</dd>
<dt>Who makes Dial Pop?</dt><dd>Lagoonworks, a one-person studio that also makes desktop apps at <a href="https://lagoonworks.app/">lagoonworks.app</a>. Read the <a href="../devlog/">dev notes</a> for how the game is made.</dd>
</dl>
"""
pages.append(page("faq", "Dial Pop FAQ: playing, revives, leaderboards and privacy",
                  "Answers about Dial Pop: where to play, why numbers didn't pop, saving a run, offline play, revives, ads, leaderboards and privacy.",
                  body, h1="Dial Pop FAQ"))

# ---------------- Dev notes ----------------
ENTRIES = [
("2026-12-06", "Guides for players",
 """<p>We added this set of pages: a full <a href="../guide/">how-to-play guide</a> with the exact scoring table, a <a href="../strategy/">strategy page</a>, a list of <a href="../make-10/">every way to make 10</a> and a <a href="../faq/">FAQ</a>. If something is unclear, tell us and we will add it.</p>"""),
("2026-12-04", "Six rooms, six materials",
 """<p>The background of the board changes as you go deeper into the vault, and this week every room got a full redesign. The rule we held to: <b>you should know which room you are in from one glance</b>, without reading a label. Pretty patterns that could be anywhere were thrown out.</p>
<ul>
<li><b>Entrance</b> is a toy safe: a chunky door frame with cross-head screws, and cells that look like plastic buttons that click.</li>
<li><b>Security corridor</b> is a blueprint: a fine grid with pencil lines and a set square scattered in the corners.</li>
<li><b>Server room</b> is black glass and quiet neon. Server-rack lights blink at irregular times, and roughly every fifteen seconds there is a tiny glitch.</li>
<li><b>Vault room</b> is art deco: deep wine red with gold lines that all point to the centre.</li>
<li><b>Bullion store</b> and the <b>Heart of the vault</b> move to polished metal and gold.</li>
</ul>
<p>Two things never change between rooms: the dial itself, and the number colours. A 7 has to look like a 7 on every floor. Sound came last, once all six pictures were settled, so each room sounds like the place it shows.</p>"""),
("2026-12-02", "Dial Pop is on the App Store",
 """<p>Dial Pop for iPhone and iPad is <a href="https://apps.apple.com/app/id6833358949">live on the App Store</a>. It is the same game as the browser version, with Game Center leaderboards, haptics and the vault-opening screen at the end of each run. Building and signing an iOS app without owning a Mac took some creative use of cloud build machines, but it got there. An Android version is on the way.</p>"""),
("2026-11-16", "Playing in the browser",
 """<p>Dial Pop now runs in any modern browser at <a href="../play/">lagoonworks.app/dialpop/play</a>. On phones it fills the screen; on wide screens the board takes the full height and the page puts a single ad column beside it instead of under it. It also works offline once loaded, and can be added to the home screen.</p>
<p>The browser version has its own weekly and all-time leaderboards. We did not want a name field (people type things into name fields), so everyone gets an automatic tag like Hunter#1234, and only players who choose to sign in with Google can post a score. That keeps the board honest without asking anyone for personal details.</p>"""),
("2026-11-07", "Save and exit, and a diamond you have to earn",
 """<p>Two changes from playtesting. First, runs got long enough that people needed to stop in the middle, so the pause menu has <b>Save &amp; exit</b>: the board is kept exactly as it is and continues from the lobby.</p>
<p>Second, the end of a run. The vault opens and shows the loot your score was worth, from a coin pouch to the Heart of the vault. In the middle there is a pedestal with a grey outline of a diamond and a small 1M under it. The diamond only drops into place on a run past one million coins. We like that it is there from your very first run: you always know what the top looks like.</p>"""),
("2026-11-06", "Why three rings is the default",
 """<p>Dial Pop was first designed with four rings. On a real phone, though, the cells of a four-ring dial are about 37 points wide, and with three rings they are about 49. That difference is the gap between hitting the ring you meant and grabbing its neighbour. Three rings simply felt much better under a thumb.</p>
<p>So Classic (three rings) became the default and every difficulty setting was retuned for it, while four rings stayed as Master for players who want more on the board. The two modes keep separate best scores and leaderboards, because comparing a three-ring score with a four-ring score is not fair to either.</p>"""),
("2026-11", "Fair by design",
 """<p>Some rules we set before writing any code, and still hold to:</p>
<ul>
<li><b>Numbers already on the board are never changed.</b> What you see is what is there. New numbers only appear at the edge, after a pop, or when a new vault door opens.</li>
<li><b>No timer.</b> Every turn is a puzzle you can read at your own pace.</li>
<li><b>Calm effects.</b> A pop should feel solid within a third of a second, and feel the same the hundredth time. Big light effects are saved for chains.</li>
<li><b>Easy colours.</b> The nine number colours are toned down so long runs do not tire your eyes, and every number keeps its colour in every room.</li>
</ul>"""),
]
arts = "".join(f'<article class="entry"><time datetime="{d}">{d}</time><h2>{E(t)}</h2>{b}</article>' for d, t, b in ENTRIES)
body = f"""
<p class="lead">Notes from building Dial Pop: what changed, and why. Dial Pop is made by Lagoonworks, a one-person studio.</p>
<p class="meta">Newest first · Updated {TODAY}</p>
<div class="entries">{arts}</div>
"""
pages.append(page("devlog", "Dial Pop dev notes: how the game is made",
                  "Development notes from Dial Pop: the six vault rooms, the App Store launch, the browser version, why three rings is the default, and fair design rules.",
                  body, h1="Dial Pop dev notes"))

# ---------------- sitemap ----------------
urls = [f"{SITE}/", f"{SITE}/en/", f"{SITE}/dialpop/", f"{SITE}/dialpop/play/"] + pages + [
    f"{SITE}/dialpop/privacy.html", f"{SITE}/dialpop/terms.html",
    f"{SITE}/apps/overmind/", f"{SITE}/apps/ovi-family/", f"{SITE}/apps/parser/", f"{SITE}/apps/optic/", f"{SITE}/apps/glen/",
    f"{SITE}/en/apps/overmind/", f"{SITE}/en/apps/ovi-family/", f"{SITE}/en/apps/parser/", f"{SITE}/en/apps/optic/", f"{SITE}/en/apps/glen/",
    f"{SITE}/notes/", f"{SITE}/en/notes/", f"{SITE}/download/", f"{SITE}/en/download/",
    f"{SITE}/legal/privacy-en.html", f"{SITE}/legal/terms-en.html", f"{SITE}/legal/privacy-ko.html", f"{SITE}/legal/terms-ko.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{u}</loc></url>\n")
    f.write("</urlset>\n")
print("wrote", len(pages), "pages and sitemap.xml")
