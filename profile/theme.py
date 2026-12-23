"""Reusable SVG elements for the pink stationery theme."""
import base64
import json
from functools import lru_cache
from html import escape
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
ASSETS = ROOT / "assets"
ICONS = json.loads((ASSETS / "icons.json").read_text(encoding="utf8"))
INK, MUTED, RED, WINE = "#542031", "#844055", "#d21b45", "#941335"
PINK, PAPER, LINE, GOLD = "#ffd3df", "#fffaf7", "#f7a6ba", "#ffbf44"
ALT = {}
MARKUP = ["<!-- Built by profile/render.py. See profile/BUILD.md for editing instructions. -->", ""]


@lru_cache(None)
def encoded(name):
    return base64.b64encode((ASSETS / name).read_bytes()).decode("ascii")


def face(font, subset, weights="200 1000"):
    return (f'@font-face{{font-family:{font};font-weight:{weights};'
            f'src:url(data:font/woff2;base64,{encoded(subset + ".woff2")}) format("woff2")}}')


STYLE = face("Nunito", "nunito") + """
text{font-family:Nunito,NunitoVN,"Segoe UI",Arial,sans-serif;text-rendering:geometricPrecision}
.script{font-family:Pacifico,"Brush Script MT",cursive;font-weight:400;paint-order:stroke fill;stroke-linejoin:round}
@media (prefers-reduced-motion:no-preference){
.shine{animation:shine 3.8s ease-in-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes shine{0%,100%{opacity:.95;transform:scale(1)}44%{opacity:.5;transform:scale(.68)}}
.sway{animation:sway 5s ease-in-out infinite}
@keyframes sway{50%{transform:translate(-6px,9px) rotate(12deg)}}
.rise{animation:rise .6s ease-out backwards}
@keyframes rise{0%{opacity:.8;transform:translateY(6px)}}
}
"""
DEFS = """<defs>
<linearGradient id="paper" x2="1" y2=".45">
<stop stop-color="#fff0f4"/><stop offset=".6" stop-color="#ffe4ec"/><stop offset="1" stop-color="#ffd4e0"/></linearGradient>
<linearGradient id="pink" x2="1" y2=".35">
<stop stop-color="#ffb8ce"/><stop offset=".42" stop-color="#ffdce6"/><stop offset="1" stop-color="#ff91ad"/></linearGradient>
<linearGradient id="red" x2="1" y2=".3">
<stop stop-color="#ad1035"/><stop offset=".7" stop-color="#df1640"/><stop offset="1" stop-color="#f03c58"/></linearGradient>
<linearGradient id="gold" x1=".4" x2=".7" y2="1">
<stop stop-color="#ffe287"/><stop offset=".84" stop-color="#ffad2e"/></linearGradient>
<pattern id="gingham" width="44" height="44" patternUnits="userSpaceOnUse">
<path fill="#fff" opacity=".23" d="M0 0H22V44H0Z"/><path fill="#fff" opacity=".23" d="M0 0H44V22H0Z"/>
</pattern>
<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
<circle cx="5" cy="5" r="2" fill="#fff" opacity=".4"/></pattern>
</defs>"""


def rect(x, y, w, h, color, r=0, extra=""):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            f'fill="{color}" rx="{r:g}" {extra}/>')


def circle(x, y, r, color, extra=""):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{color}" {extra}/>'


def txt(x, y, value, size=23, color=INK, weight=650, anchor="start", extra=""):
    return (f'<text x="{x:g}" y="{y:g}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')


def center(x, y, value, size=23, color=INK, weight=750, extra=""):
    return txt(x, y, value, size, color, weight, "middle", extra)


def icon(slug, cx, cy, size, color=RED):
    return (f'<path transform="translate({cx-size/2:g} {cy-size/2:g}) scale({size/24:.5f})" '
            f'fill="{color}" d="{ICONS[slug]}"/>')


def group(x, y, body, scale=1, angle=0):
    return f'<g transform="translate({x:g} {y:g}) rotate({angle:g}) scale({scale:g})">{body}</g>'


def path(d, fill="none", stroke="none", w=2, extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round" {extra}/>')


def heart(x, y, scale=1, color=RED, angle=0, outline="none"):
    return group(x, y, path("M0 15C-31 -4 -10 -22 0 -9C10 -22 31 -4 0 15Z",
                            color, outline, 3), scale, angle)


def star(x, y, scale=1, angle=0):
    shape = "M0 -26L8 -9L26 -6L13 7L16 25L0 16L-16 25L-13 7L-26 -6L-8 -9Z"
    body = path(shape, "url(#gold)", PAPER, 8) + path(shape, "url(#gold)", "#f08231", 2)
    body += path("M-14 -3L-6 -5L-3 -11", stroke="#fff6bb", w=3)
    return group(x, y, body, scale, angle)


def sparkle(x, y, size=1, color=PAPER, delay=0):
    return group(x, y, path("M0 -18Q1 -1 14 0Q1 1 0 18Q-1 1 -14 0Q-1 -1 0 -18Z",
                            color, color, 1, f'class="shine" style="animation-delay:-{delay}s"'), size)


def flower(x, y, scale=1, color=RED, angle=0, outline=PAPER):
    body = "".join(path("M0 2C-13 -5 -12 -20 -3 -22L0 -18L3 -22C12 -20 13 -5 0 2Z",
                        color, outline, 1.7, f'transform="rotate({angle})"') for angle in range(0, 360, 72))
    body += circle(0, 0, 5, GOLD, 'stroke="#fff1ca" stroke-width="2"')
    return group(x, y, body, scale, angle)


def petal(x, y, size, angle, color, delay):
    return group(x, y, path("M0 10Q-14 1 -6 -11L-2 -8L0 -13Q13 -6 0 10Z", color, extra=
                 f'class="sway" style="animation-delay:-{delay}s"'), size, angle)


def envelope(x, y, scale=1, angle=0):
    body = rect(-68,-42,144,98,"#e988a1",10)
    body += rect(-72,-49,144,98,PAPER,10,f'stroke="{RED}" stroke-width="3"')
    body += path("M-71 41L-16 -1Q0 -11 16 -1L71 41Q71 49 61 49H-61Q-71 49 -71 41Z","#ffd2df",RED,3)
    body += path("M-70 -41L-9 6Q0 13 9 6L70 -41Q69 -49 62 -49H-62Q-70 -49 -70 -41Z","#ffeff2",RED,3)
    body += heart(0,6,1.45,RED,-5,PAPER)
    return group(x,y,body,scale,angle)


def heading(label, x=38, y=53, size=32):
    return flower(x+15,y-11,.78,RED,12) + txt(x+48,y,label,size,WINE,1000)


def reveal(items, delay):
    return f'<g class="rise" style="animation-delay:{delay:.2f}s">{items}</g>'


def card(name, height, alt, body, width=1200, theme="paper"):
    style = STYLE
    if name.startswith(("header","footer")):
        style += face("Pacifico","pacifico","400")
    if name.startswith("header"):
        style += face("NunitoVN","nunito-vi")
    radius = 26 if width > 450 else 17
    base = rect(0,0,width,height,f"url(#{theme})")
    if theme == "pink":
        base += rect(0,0,width,height,"url(#gingham)")
    edge = rect(1,1,width-2,height-2,"none",radius, 'stroke="#ff94ad" stroke-width="2"')
    clip = f'<clipPath id="card">{rect(0,0,width,height,"white",radius)}</clipPath>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="{escape(alt)}"><title>{escape(alt)}</title>\n'
           f'<style>{style}</style>{DEFS}{clip}\n<g clip-path="url(#card)">{base}\n{body}</g>{edge}</svg>\n')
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
