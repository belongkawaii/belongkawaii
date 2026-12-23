"""Build the README and self-contained SVGs. Python 3.10+, no packages required."""
import argparse
import base64
import json
import math
import random
import textwrap
from datetime import date, timedelta
from html import escape
from pathlib import Path
from xml.etree import ElementTree

from activity import USER, load

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
ASSETS = ROOT / "assets"
ICONS = json.loads((ASSETS / "icons.json").read_text(encoding="utf8"))
URL = f"https://github.com/{USER}"
CREAM, ROSE, MUTED = "#fff5f2", "#ff909b", "#dca7af"
RED, CHERRY, TILE, DARK = "#ff4258", "#c71333", "#42101e", "#2b0813"
HEAT = ["#48101c", "#82152c", "#be1836", "#f93250", "#ff7785", "#ffceca"]
STROKE = "#832035"
ALT = {}
MARKUP = ["<!-- Built by profile/render.py. See profile/BUILD.md for editing instructions. -->", ""]


def encoded(name):
    return base64.b64encode((ASSETS / name).read_bytes()).decode("ascii")


def face(font, subset):
    return (f'@font-face{{font-family:{font};font-weight:100 800;'
            f'src:url(data:font/woff2;base64,{encoded(subset + ".woff2")}) format("woff2")}}')


STYLE = face("JB", "latin") + """
text{font-family:JB,JV,Consolas,"DejaVu Sans Mono",monospace;font-variant-ligatures:none;text-rendering:geometricPrecision}
@media (prefers-reduced-motion:no-preference){
.glint{animation:glint 5s ease-in-out infinite}
@keyframes glint{0%,16%,100%{opacity:0}7%{opacity:.62}}
.blink{animation:blink 1.25s steps(1) infinite}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:.12}}
.appear{animation:appear .55s ease-out backwards}
@keyframes appear{0%{opacity:.86;transform:translateY(6px)}100%{opacity:1;transform:translateY(0)}}
}
"""
DEFS = """<defs>
<linearGradient id="bg" x1="0" x2="1" y1="0" y2=".35">
<stop stop-color="#390813"/><stop offset=".62" stop-color="#25060e"/><stop offset="1" stop-color="#21050d"/>
</linearGradient>
<linearGradient id="bar"><stop stop-color="#a80e2c"/><stop offset="1" stop-color="#650c22"/></linearGradient>
</defs>"""


def rect(x, y, w, h, color, r=0, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            f'fill="{color}" rx="{r:g}" {extra}/>')


def txt(x, y, value, size=22, color=CREAM, weight=550, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def center(x, y, value, size=22, color=CREAM, weight=650):
    return txt(x, y, value, size, color, weight, "middle")


def icon(slug, cx, cy, size, color=CREAM):
    return (f'<path transform="translate({cx-size/2:g} {cy-size/2:g}) scale({size/24:.5f})" '
            f'fill="{color}" d="{ICONS[slug]}"/>')


def reveal(items, delay):
    return f'<g class="appear" style="animation-delay:{delay:.2f}s">{items}</g>'


def pixel(x, y, size, color, delay=None, gap=3):
    tile = rect(x, y, size-gap, size-gap, color, size*.15)
    if delay is not None:
        tile += rect(x, y, size-gap, size-gap, "#fff5e8", size*.15,
                     f'opacity="0" class="glint" style="animation-delay:{delay:.2f}s"')
    return tile


def mosaic(lines, x, y, step, seed):
    rng = random.Random(seed)
    result = ""
    for j, line in enumerate(lines):
        for i, value in enumerate(line):
            on = value == "#"
            fill = rng.choice(HEAT[2:5]) if on else rng.choice([TILE, TILE, "#571127"])
            result += pixel(x+i*step, y+j*step, step, fill, -5+i*.085 if on else None, step*.15)
    return result


def card(name, height, alt, body, width=1200):
    style = STYLE + (face("JV", "vietnamese") if name.startswith("header") else "")
    surface = rect(1, 1, width-2, height-2, "url(#bg)", 16, f'stroke="{STROKE}" stroke-width="2"')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="{escape(alt)}"><title>{escape(alt)}</title>\n'
           f'<style>{style}</style>{DEFS}\n{surface}\n{body}</svg>\n')
    ElementTree.fromstring(svg)
    (CARDS / (name + ".svg")).write_text(svg, encoding="utf-8", newline="\n")
    ALT[name] = alt


def img(name, width="100%", url=None):
    src = f"profile/cards/{name}"
    small = f'<source media="(max-width: 600px)" srcset="{src}-sm.svg">' if name+"-sm" in ALT else ""
    tag = f'<picture>{small}<img src="{src}.svg" width="{width}" alt="{escape(ALT[name])}"></picture>'
    return f'<a href="{escape(url)}">{tag}</a>' if url else tag


def row(*parts):
    MARKUP.extend(['<p align="center">', *parts, "</p>", ""])


def heading(title, prompt=False):
    if prompt:
        return txt(30, 46, "$", 24, RED, 800) + txt(60, 46, title, 24, CREAM, 750)
    return txt(30, 46, title, 24, CREAM, 750)


LETTERS = {
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
}


def name_grid():
    rng = random.Random(26)
    grid = ""
    # 27 columns echo the square cells in the GitHub contribution graph.
    for j in range(9):
        line = ".." + ".".join(LETTERS[c][j-1] for c in "LONG") + ".." if 0 < j < 8 else "."*27
        for i, bit in enumerate(line):
            if bit == "#":
                color = rng.choice([["#ffb3ae","#ff8c94","#ffd3c7"], ["#ff5666","#ff7580","#ff8088"],
                                    ["#ff4f63","#ff234a","#ff394c"]][(j-1)*3//7])
                delay = -4.9 + i*.058 + j*.025
            else:
                color = rng.choice(["#470c1b", "#490d1a", "#390b17", "#5a0d1e", "#620f24", "#85132b"])
                delay = None
            grid += pixel(404+i*28.5, 28+j*28, 28, color, delay, 3)
    return grid


def header():
    # The original GIF is embedded unchanged. Only its viewport is square.
    art = ('<defs><clipPath id="portrait"><rect x="32" y="30" width="338" height="338" rx="12"/></clipPath>'
           '<linearGradient id="edge" x2="0" y2="1"><stop stop-color="#b60824" stop-opacity=".08"/>'
           '<stop offset=".7" stop-color="#9f0420" stop-opacity="0"/>'
           '<stop offset="1" stop-color="#60021e" stop-opacity=".52"/></linearGradient></defs>'
           f'<g clip-path="url(#portrait)"><image x="32" y="-4" width="338" height="601" '
           f'preserveAspectRatio="xMidYMid slice" xlink:href="data:image/gif;base64,{encoded("itsuki.gif")}"/>'
           + rect(32, 30, 338, 338, "url(#edge)") + "</g>"
           + rect(32, 30, 338, 338, "none", 12, 'stroke="#ff7584" stroke-width="2"')
           + '<path d="M24 63V22H65 M337 22H378V63 M24 335V376H65 M337 376H378V335" '
             'fill="none" stroke="#ff4258" stroke-width="5" stroke-linejoin="round"/>')
    grid = name_grid()
    alt = "Nguyễn Hoàng Long (@belongkawaii) · IT student in Việt Nam. Animated portrait of Itsuki Nakano."
    line = txt(404, 323, "Nguyễn Hoàng Long", 29, CREAM, 790)
    line += txt(722, 323, "/ IT student", 27, ROSE, 600)
    line += icon("github", 418, 355, 25, ROSE) + txt(444, 364, "@belongkawaii", 23, MUTED)
    line += rect(655, 349, 12, 12, RED, 3) + txt(682, 364, "Việt Nam", 23, MUTED)
    card("header", 398, alt, art + grid + line)
    small = '<g transform="translate(0 3) scale(.54)">' + art + "</g>"
    small += '<g transform="translate(23 18) scale(.485)">' + grid + "</g>"
    small += txt(220, 183, "Nguyễn Hoàng Long", 28, CREAM, 750)
    small += center(300, 254, "@belongkawaii  /  IT student  /  Việt Nam", 21, ROSE)
    card("header-sm", 283, alt, small, 600)
    row(img("header"))


def bio():
    intro = ("I build web apps with React and Laravel. My latest Python project uses CLIP "
             "to spot objects and relationships in classroom videos.")
    log = [
        ("a96476c", "Simulated FCFS and Round Robin scheduling in React", "Dec 2026"),
        ("625aacc", "Matched 31 concepts to classroom videos with CLIP", "Nov 2026"),
        ("f164cc4", "Built the Laravel API for Shopmee", "Jun 2026"),
        ("72e31a5", "Mapped flight routes with Dijkstra’s algorithm", "Dec 2025"),
        ("", "Joined GitHub", "Apr 2025"),
    ]
    for mobile in (False, True):
        suffix, width = ("-sm", 600) if mobile else ("", 1200)
        lines = textwrap.wrap(intro, 40 if mobile else 84)
        body = heading("whoami", True) + rect(160, 26, 13, 23, RED, 2, 'class="blink"')
        for i, line in enumerate(lines):
            body += reveal(txt(30, 88+i*32, line, 22), i*.15)
        card("intro"+suffix, 87+len(lines)*32, intro, body, width)

        body = heading("git log --graph", True)
        alt = "Project history. "
        top = 98
        for i, (sha, event, when) in enumerate(log):
            lines = textwrap.wrap(event, 37 if mobile else 74)
            step = 46 if not mobile else (len(lines)+1)*30 + 15
            if i < len(log)-1:
                body += f'<path d="M42 {top}v{step}" stroke="{CHERRY}" stroke-width="6" stroke-dasharray="5 6"/>'
            body += rect(33, top-17, 18, 18, ROSE if i == 0 else RED, 4)
            if sha:
                body += txt(71, top, sha, 21, ROSE, 700)
            body += txt(width-30, top, when, 20, MUTED, 500, "end")
            for n, line in enumerate(lines):
                body += txt(71 if mobile or not sha else 190, top+(n+1)*30 if mobile and sha else top, line, 21)
            alt += f"{when} – {event}. "
            if i < len(log)-1:
                top += step
        card("about"+suffix, top+34, alt.strip(), body, width)
    row(img("intro"))
    row(img("about"))


STACK = [("javascript","JavaScript"), ("typescript","TypeScript"), ("react","React"), ("vite","Vite"),
         ("html5","HTML5"), ("css3","CSS3"), ("expo","Expo"), ("python","Python"),
         ("php","PHP"), ("laravel","Laravel"), ("swagger","Swagger"), ("dotnet",".NET"),
         ("docker","Docker"), ("nginx","NGINX"), ("git","Git"), ("github","GitHub")]


def stack():
    for cols in [8, 4]:
        step = 144 if cols == 8 else 138
        body = heading("Tech stack")
        for i, (slug, label) in enumerate(STACK):
            x, y = 30+(i % cols)*step, 72+(i//cols)*140
            cx = x+(step-12)/2
            tile = rect(x, y, step-12, 126, TILE, 12)
            tile += icon(slug, cx, y+48, 47) + center(cx, y+104, label, 18)
            body += reveal(tile, .038*i)
        card("stack" if cols == 8 else "stack-sm", 90+140*(16//cols),
             "Tech stack · " + ", ".join(n for _, n in STACK), body, 1200 if cols == 8 else 600)
    row(img("stack"))


def flow_arrow(x, y):
    return (f'<path d="M{x} {y}v26m-10 -10 10 10 10 -10" fill="none" stroke="{RED}" '
            'stroke-width="5" stroke-linejoin="round"/>')


def shopmee():
    alt = ("Shopmee. Buyers, sellers and admins use a React storefront connected to a Laravel 12 API. "
           "The API handles products, carts, orders, payments and reviews. Checkout runs in a database transaction.")
    modules = [("Products", "Variants", "and prices"), ("Cart", "Items and", "quantities"),
               ("Orders", "Checkout", "and history"), ("Payments", "MoMo and", "cash on delivery"),
               ("Reviews", "Ratings", "and comments")]
    for mobile in (False, True):
        name, width = ("featured-sm", 600) if mobile else ("featured", 1200)
        body = heading("Shopmee")
        body += txt(width-30, 46, "React + Laravel" if mobile else "Featured project  /  React + Laravel", 20, MUTED, 500, "end")
        for i, role in enumerate(["Buyer", "Seller", "Admin"]):
            step = (width-60)/3
            mid = 30+step*(i+.5)
            body += rect(mid-step*.42, 80, step*.84, 50, TILE, 10)
            body += center(mid, 113, role, 22) + flow_arrow(mid, 137)
        body += rect(30, 172, width-60, 56, "url(#bar)", 9)
        body += icon("laravel", 63, 200, 30) + txt(92, 208, "Laravel 12 API", 22, CREAM, 750)
        body += txt(width-48, 207, "Sanctum" if mobile else "Sanctum authentication  /  Swagger docs", 19, CREAM, 500, "end")
        if mobile:
            for i, (head, a, b) in enumerate(modules):
                y = 244+i*56
                body += rect(30, y, 540, 48, TILE, 8) + txt(48, y+31, head, 20, ROSE, 700)
                body += txt(550, y+31, a+" "+b, 19, CREAM, 500, "end")
            bottom = 562
        else:
            for i, (head, a, b) in enumerate(modules):
                x = 30+i*231
                body += flow_arrow(x+108, 236)
                box = rect(x, 273, 216, 130, TILE, 10) + rect(x, 273, 216, 43, CHERRY, 9)
                box += center(x+108, 302, head, 21, CREAM, 750)
                box += center(x+108, 352, a, 19) + center(x+108, 379, b, 19)
                body += reveal(box, .13*i)
            bottom = 453
        body += txt(30, bottom, "Checkout", 23, CREAM, 750)
        if not mobile:
            body += txt(1170, bottom, "One database transaction", 19, MUTED, 500, "end")
        for i, label in enumerate(["Check stock", "Save order", "Update stock", "Remove bought items"]):
            step = 276 if mobile else 288
            x = 30+(i % 2 if mobile else i)*step
            y = bottom+22+(i//2*72 if mobile else 0)
            box = rect(x, y, step-12, 60, TILE, 9)
            box += txt(x+14, y+37, f"{i+1}", 20, ROSE, 800)
            box += txt(x+44, y+37, label, 18 if i==3 else 20)
            body += reveal(box, .15*i)
        card(name, bottom+(184 if mobile else 112), alt, body, width)
    row(img("featured", url=URL+"/Shopmee"))


def details():
    choices = [
        (["##.......", ".#######.", "..#####..", "..####...", "...#..#.."],
         "Buy just the selected items",
         "Select two of three items at checkout. The third stays in the cart for later."),
        ([".#####...", ".#.#..#..", ".##....#.", "..#...#..", "...###..."],
         "Keep the original price",
         "Each order item stores its unit price. A later price change leaves the receipt intact."),
        ([".......#.", "......#..", ".#...#...", "..#.#....", "...#....."],
         "Save the order and stock changes together",
         "If a database write fails, Laravel rolls back the order, stock updates and cart changes."),
    ]
    for mobile in (False, True):
        body = heading("How checkout works")
        if not mobile:
            body += txt(1170, 46, "Shopmee  /  OrderService.php", 20, MUTED, 500, "end")
        y = 85
        for i, (glyph, title, copy) in enumerate(choices):
            step = 12 if mobile else 23
            x = 166 if mobile else 274
            title_lines = textwrap.wrap(title, 29 if mobile else 60)
            lines = textwrap.wrap(copy, 32 if mobile else 67)
            height = 34*len(title_lines) + len(lines)*30 + 6
            body += mosaic(glyph, 30, y+(height-5*step)/2, step, i+21)
            for j, line in enumerate(title_lines):
                body += txt(x, y+24+j*34, line, 22 if mobile else 23, CREAM, 750)
            for j, line in enumerate(lines):
                body += txt(x, y+31+len(title_lines)*34+j*30, line, 20 if mobile else 21, "#efbdc2")
            y += height+40
        alt = "Shopmee checkout. " + " ".join(c[2] for c in choices)
        card("checkout-sm" if mobile else "checkout", y, alt, body, 600 if mobile else 1200)
    row(img("checkout", url=URL+"/Shopmee/blob/main/app/Services/OrderService.php"))


def metrics(data):
    stats = data["stats"]
    body = heading("GitHub stats")
    body += txt(558, 46, "log scale", 17, MUTED, 500, "end")
    scale = max(1, math.log1p(max(stats.values())))
    for i, (key, count) in enumerate(stats.items()):
        x = 83+i*105
        height = round(9*math.log1p(count)/scale)
        if count:
            height = max(1, height)
        for j in range(height):
            color = HEAT[1+round(3*j/8)]
            for k in range(3):
                body += pixel(x-34+k*24, 294-j*24, 24, color, -5+(j+k+i)*.07)
        body += center(x, 302-height*24, count, 23, CREAM, 800)
        body += center(x, 352, key, 19, MUTED)
    card("stats", 380, "Public GitHub activity · "+", ".join(f"{n} {k}" for k,n in stats.items()), body, 588)
    small = txt(20, 38, "GitHub stats", 22, CREAM, 760)
    for i, (key, count) in enumerate(stats.items()):
        y = 79+i*51
        small += txt(20, y, key, 20) + txt(270, y, count, 21, ROSE, 750, "end")
        level = max(int(count>0), round(18*math.log1p(count)/scale))
        for j in range(18):
            small += rect(20+j*14, y+9, 11, 9, HEAT[1+j//5] if j < level else TILE, 2)
    card("stats-sm", 324, ALT["stats"], small, 292)

    # Largest remainder rounding keeps both the labels and the 100 tiles in sync.
    langs = list(data["languages"].items())
    if len(langs) > 7:
        langs = langs[:6] + [("Other", sum(v for _,v in langs[6:]))]
    shares = [v*100/sum(data["languages"].values()) for _,v in langs]
    counts = [int(v) for v in shares]
    for i in sorted(range(len(langs)), key=lambda i: shares[i]-counts[i], reverse=True)[:100-sum(counts)]:
        counts[i] += 1
    palette = {"HTML":"#ff4c55", "PHP":"#a58af5", "JavaScript":"#ffd76e", "C#":"#ea8db8",
               "Python":"#73b7ff", "CSS":"#df476f", "Other":"#c5acb3"}
    body = heading("Languages")
    body += txt(558, 46, "by code size", 17, MUTED, 500, "end")
    small = txt(20, 38, "Languages", 22, CREAM, 760)
    alt = "Languages in public projects by bytes. "
    index = 0
    for i, ((lang, _), count) in enumerate(zip(langs, counts)):
        color = palette.get(lang, ["#e14b64","#e89181","#cb75da","#d29d69","#6bd6ba","#88ade2","#c5acb3"][i])
        for _ in range(count):
            body += pixel(30+index%10*28, 75+index//10*28, 28, color, None, 3)
            index += 1
        y = 100+40*i
        body += rect(330, y-16, 16, 16, color, 4) + txt(358, y, lang, 19)
        body += txt(562, y, str(count)+"%", 18, MUTED, 500, "end")
        small += rect(20+(index-count)*2.52, 61, count*2.52, 17, color, 1)
        small += rect(20, 99+31*i, 14, 14, color, 3) + txt(45, 113+31*i, lang, 19)
        small += txt(272, 113+31*i, str(count)+"%", 19, MUTED, 500, "end")
        alt += f"{lang} {count}%. "
    card("languages", 380, alt.strip(), body, 588)
    card("languages-sm", 324, alt.strip(), small, 292)
    row(img("stats", "49%", URL+"?tab=overview"), img("languages", "49%", URL+"?tab=repositories"))


def heatmap(data):
    days = {date.fromisoformat(d): n for d, n in data["calendar"].items()}
    start, end = min(days), max(days)
    origin = start-timedelta(days=(start.weekday()+1)%7)
    total, active = sum(days.values()), sum(n > 0 for n in days.values())
    current, longest = 0, 0
    for d in sorted(days):
        current = current+1 if days[d] else 0
        longest = max(current, longest)
    summary = [(total,"contributions"), (active,"active days"), (longest,"day streak" if longest==1 else "days in a row")]
    period = f"{start:%d %b %Y} – {end:%d %b %Y}"
    alt = f"{period}. {total} contributions on {active} days. Longest streak of {longest} days."
    for mobile in (False, True):
        w = 600 if mobile else 1200
        body = heading("Last 12 months")
        body += txt(w-30, 46, period, 17 if mobile else 19, MUTED, 500, "end")
        step = 540/53 if mobile else 15
        grid_y = 88 if mobile else 108
        last_label = -90
        for d, count in sorted(days.items()):
            column, dow = divmod((d-origin).days, 7)
            x = 30+column*step
            if d.day == 1 and column < 52 and x-last_label > 40:
                body += txt(x, grid_y-12, d.strftime("%b"), 13 if mobile else 15, MUTED)
                last_label = x
            color = HEAT[min(5, count)]
            body += pixel(x, grid_y+dow*step, step, color, (-5+.07*column) if count else None, 2)
        for i, (value, label) in enumerate(summary):
            if mobile:
                body += center(120+i*180, 209, value, 30, ROSE, 780)
                body += center(120+i*180, 238, label, 18, CREAM)
            else:
                body += txt(879, 104+i*53, value, 31, ROSE, 800)
                body += txt(960, 102+i*53, label, 21)
        card("calendar-sm" if mobile else "calendar", 266 if mobile else 247, alt, body, w)
    row(img("calendar", url=URL+"?tab=overview"))


PROJECTS = [
    ("ShopmeeUI", "Shopmee UI", "A React storefront with a shopping cart, order history and seller dashboards.",
     "JavaScript", "React", "#ffd76e", [".###.", "#.#.#", "#####", ".###.", ".#.#."]),
    ("OperatingSystemHCMUE", "CPU scheduling", "Compare FCFS and Round Robin, then follow each process on a Gantt chart.",
     "JavaScript", "Vite", "#ffd76e", ["###..", "..###", "##...", "..##.", "....#"]),
    ("Stage2B-xAiForBehavior-2627", "Classroom video AI", "Match 31 object and relation concepts to 350 classroom clips using CLIP.",
     "Python", "VideoMAE", "#73b7ff", ["##.##", "#...#", "..#..", "#...#", "##.##"]),
    ("Flight-Dijkstra", "Flight routes", "Find the shortest route between cities with Dijkstra’s algorithm.",
     "C#", "WinForms", "#ea8db8", ["...##", "..##.", "####.", "..#..", "##..."]),
]


def projects():
    rng = random.Random(32)
    strip = heading("Projects")
    for i in range(40):
        strip += pixel(183+i*24.7, 26, 24, rng.choice(HEAT[:5]), -5+i*.055)
    card("projects", 74, "Selected projects", strip)
    card("projects-sm", 74, "Selected projects", heading("Projects") +
         "".join(pixel(177+i*25, 26, 24, rng.choice(HEAT[1:5]), -5+i*.055) for i in range(16)), 600)
    row(img("projects"))
    links = []
    for i, (repo, name, description, lang, tag, color, glyph) in enumerate(PROJECTS):
        key = f"project-{i+1}"
        body = txt(29, 50, name, 26, CREAM, 780) + mosaic(glyph, 472, 29, 18, 41+i)
        for j, line in enumerate(textwrap.wrap(description, width=35)):
            body += txt(29, 94+j*28, line, 20, "#efbdc2")
        body += rect(30, 185, 16, 16, color, 4) + txt(58, 201, lang, 20)
        offset = 76+len(lang)*12
        body += rect(offset, 175, len(tag)*11+26, 36, TILE, 7)
        body += txt(offset+13, 200, tag, 18, ROSE, 650)
        body += txt(554, 202, "↗", 27, ROSE, 700, "end")
        card(key, 234, f"{name} · {description} {lang}, {tag}.", body, 588)
        small = txt(19, 39, name, 21, CREAM, 760)
        small += txt(271, 38, "↗", 24, ROSE, 750, "end")
        for j, line in enumerate(textwrap.wrap(description, width=23)):
            small += txt(19, 77+j*27, line, 18, "#efbdc2")
        small += rect(19, 197, 13, 13, color, 3) + txt(41, 210, lang, 17)
        small += txt(273, 210, tag, 17, ROSE, 600, "end")
        card(key+"-sm", 235, ALT[key], small, 292)
        links.append(img(key, "49%", URL+"/"+repo))
    row(*links[:2])
    row(*links[2:])


def contacts():
    items = [("github", "GitHub", URL), ("git", "Repositories", URL+"?tab=repositories"),
             ("gmail", "Email", "mailto:binlun291006@gmail.com")]
    group = []
    for slug, title, href in items:
        body = icon(slug, 170-len(title)*7, 41, 34) + txt(202-len(title)*7, 50, title, 23, CREAM, 720)
        for i in range(20):
            body += pixel(22+i*18, 76, 8, HEAT[1+i%4], -5+i*.13, 2)
        card("link-"+slug, 96, title, body, 392)
        small = icon(slug, 98, 33, 31) + center(98, 77, title, 21)
        card("link-"+slug+"-sm", 98, title, small, 196)
        group.append(img("link-"+slug, "32%", href))
    row(*group)
    for name, width, cells in [("footer", 1200, 50), ("footer-sm", 600, 23)]:
        body = heading('echo "Thanks for visiting!"', True)
        body += rect(451, 26, 13, 23, RED, 2, 'class="blink"')
        step = (width-57)/cells
        for i in range(cells):
            body += pixel(30+i*step, 73, step, HEAT[1+(i%24)//6], -5+i*.065)
        card(name, 122, "Thanks for visiting!", body, width)
    row(img("footer"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Fetch current public stats from GitHub")
    args = parser.parse_args()
    data = load(args.refresh)
    CARDS.mkdir(exist_ok=True)
    header()
    bio()
    stack()
    shopmee()
    details()
    metrics(data)
    heatmap(data)
    projects()
    contacts()
    (ROOT.parent/"README.md").write_text("\n".join(MARKUP), encoding="utf-8", newline="\n")
    print(f"Rendered {len(ALT)} cards for @{USER}.")


if __name__ == "__main__":
    main()
