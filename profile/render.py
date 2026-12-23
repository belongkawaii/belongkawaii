"""Build the README and self-contained SVGs. Python 3.10+, no packages required."""
import argparse
import textwrap
from datetime import date, timedelta

from activity import USER, load
from theme import (
    ALT, CARDS, INK, LINE, MUTED, PAPER, PINK, RED, WINE,
    card, center, circle, encoded, envelope, flower, group, heading, heart, icon,
    img, motion, path, petal, rect, reveal, row, sparkle, star, txt, wipe, write_pages,
)

URL = f"https://github.com/{USER}"
HEAT = ["#f8c1d0", "#fc829e", "#ef456b", "#db1c4a", "#b30c34", "#810c2e"]
SIZES = [("", 1200), ("-sm", 600)]


def portrait():
    """The original animation sits behind the opening of a paper photo frame."""
    frame = rect(8,12,376,408,"#b51943",16,'opacity=".28"')
    frame += rect(0,0,376,408,PAPER,16)
    frame += ('<clipPath id="photo"><rect x="15" y="15" width="346" height="344" rx="8"/></clipPath>'
              f'<image x="15" y="-17" width="346" height="615" clip-path="url(#photo)" '
              f'preserveAspectRatio="xMidYMid slice" xlink:href="data:image/gif;base64,{encoded("itsuki.gif")}"/>')
    frame += path("M78 384Q120 379 162 384M214 384Q256 379 298 384", stroke=LINE, w=3)
    frame += motion(heart(188,382,.8),"pulse",1.25)
    tape = rect(-74,-21,148,42,"#ed3458",2,'opacity=".92"') + rect(-74,-21,148,42,"url(#dots)")
    frame += group(181,1,tape,1,-9)
    frame += star(-7,292,1.31,-19) + star(32,335,.81,12)
    frame += sparkle(5,239,1.25,PAPER,1.2) + sparkle(305,60,.78,PAPER,.2)
    frame += flower(362,312,1.42,"#ff88a9",7) + flower(337,342,.83,RED,-20)
    return frame


def header():
    role = "Full-stack Developer"
    alt = f"Hi, I’m Nguyễn Hoàng Long (@belongkawaii), a {role.lower()}. Itsuki Nakano in a pink postcard."
    photo = motion(portrait(),"photo")
    # Plaid stationery, a sweep of red ribbon and the two stars from Itsuki's hair clips.
    ribbon = path("M-30 408C245 620 630 488 813 331S1129 205 1240 -55V550H-30Z","url(#red)")
    ribbon += path("M-30 408C245 620 630 488 813 331S1129 205 1240 -55V550H-30Z","url(#dots)")
    ribbon += path("M-30 425C245 637 635 504 823 343S1141 219 1250 -41",stroke="#ffe4e9",w=3,extra='stroke-dasharray="9 10"')
    ribbon += path("M-20 378C210 590 596 478 792 313S1121 194 1217 -70",stroke=PAPER,w=6)
    # Script wordmark with a cream sticker edge and a heart-shaped flourish.
    label = "Hi, I'm Long!"
    script = center(0,9,label,108,"#ec8ba3",400,
                    'class="script" stroke="#ec8ba3" stroke-width="16"')
    script += center(0,0,label,108,"url(#red)",400,
                     'class="script" stroke="#fffaf5" stroke-width="16"')
    script = wipe(script,-380,-171,760,300,.08)
    pen = 'class="pen" pathLength="100"'
    script += path("M-255 66Q-149 43 -15 61M-221 77Q-175 69 -130 70",stroke="#f8466b",w=6,extra=pen)
    script += path("M151 82C216 70 251 77 270 95C309 57 271 56 270 75C253 51 238 88 283 94",
                   stroke="#db1944",w=4,extra=pen)
    handle = icon("github",0,0,32,WINE) + txt(27,8,"@belongkawaii",26,WINE,900)
    name = center(0,0,"Nguyễn Hoàng Long",39,INK,1000)
    name += center(0,44,role,27,MUTED,750)
    name = reveal(name,.53)
    handle = reveal(handle,.13)
    body = ribbon + group(754,28,photo,1,6)
    body += group(245,72,handle) + group(367,213,script,1,-5) + group(366,350,name)
    body += motion(star(637,57,.8,13),"pop",.73) + motion(star(673,76,.45,-10),"pop",.85)
    body += flower(56,53,1.3,"#fb6a8d",-10) + flower(93,32,.74,RED,18)
    body += flower(1149,421,1.2,"#ff98b4",17) + flower(1111,450,.7,PAPER,-6)
    body += heart(642,371,.78,RED,21,PAPER) + heart(1152,189,1.23,"#ff90ab",15,PAPER)
    for x,y,scale,a in [(120,94,.85,-35),(690,267,1.15,48),(516,56,.7,65),(123,384,1,26),(1136,55,1.1,42)]:
        body += petal(x,y,scale,a,"#fa6386",y*.01)
    for i,(x,y,s) in enumerate([(48,280,1.1),(125,343,.68),(672,138,1.4),(1170,310,1.7),(689,60,.8),(595,401,1.15)]):
        body += sparkle(x,y,s,PAPER,i*.6)
    card("header",498,alt,body,1200,"pink")
    small = group(0,99,ribbon,.55) + group(366,28,photo,.565,5)
    small += group(104,62,handle,.76) + group(178,148,script,.48,-5)
    small += group(174,236,name,.73) + star(304,44,.63,13)
    small += flower(32,32,1,"#ff6182") + sparkle(316,189,1.2) + heart(45,274,.72,RED,-20,PAPER)
    small += sparkle(563,282,.96) + flower(539,302,.7,"#ffa8c1",12)
    card("header-sm",323,alt,small,600,"pink")
    row(img("header"))


def bio():
    intro = ("I build web apps with React and Laravel. In my latest Python project, I use CLIP "
             "to identify objects and relationships in classroom videos.")
    log = [
        ("Dec 2026", "Simulated FCFS and Round Robin scheduling in React"),
        ("Nov 2026", "Matched 31 concepts to classroom videos with CLIP"),
        ("Jun 2026", "Built the Laravel API for Shopmee"),
        ("Dec 2025", "Mapped flight routes with Dijkstra’s algorithm"),
        ("Apr 2025", "Joined GitHub"),
    ]
    for suffix,w in SIZES:
        mobile = w==600
        lines = textwrap.wrap(intro, 43 if mobile else 80)
        h = 102+len(lines)*33
        body = heading("About me")
        for i, line in enumerate(lines):
            body += reveal(txt(38,96+i*33,line,23),.14+.1*i)
        if mobile:
            body += heart(547,43,1.15,RED,14,PAPER) + sparkle(508,42,.85,RED)
        else:
            body += path("M902 114C963 162 1029 76 981 65C931 54 994 145 1058 97",stroke=RED,
                         w=2.5,extra='stroke-dasharray="6 8"')
            body += motion(envelope(1091,82,.89,10),"drift") + star(1009,48,.56,-12) + sparkle(1166,51,1)
        card("intro"+suffix,h,intro,body,w)
        body = heading("My journey")
        y = 111
        for i,(when,event) in enumerate(log):
            desc = textwrap.wrap(event, 34 if mobile else 74)
            step = len(desc)*30 + 21
            if i != len(log)-1:
                body += path(f"M52 {y-7}v{step}",stroke=LINE,w=4,extra='stroke-dasharray="5 7"')
            item = heart(52,y-8,.86,RED,0,PAPER) if not i else circle(52,y-7,8,RED,'stroke="white" stroke-width="3"')
            item += txt(82,y,when,21,RED,950)
            for j, line in enumerate(desc):
                item += txt(204 if mobile else 248,y+j*30,line,21 if mobile else 23)
            body += reveal(item,.1+.115*i)
            y += step
        if not mobile:
            body += path("M868 356Q1176 189 1248 289V400H868Z",PINK)
            body += path("M967 295Q1175 255 1119 208T1073 194T1189 89",stroke="#ea899c",
                         w=3,extra='stroke-dasharray="6 9"')
            body += star(1125,229,1.4,17) + star(1069,258,.76,-13) + sparkle(1158,162,1.3)
        alt = "My journey. " + ". ".join(f"{when} – {event}" for when,event in log)
        card("about"+suffix,y-9,alt,body,w)
    row(img("intro"))
    row(img("about"))


STACK = [("javascript","JavaScript"), ("typescript","TypeScript"), ("react","React"), ("vite","Vite"),
         ("html5","HTML5"), ("css3","CSS3"), ("expo","Expo"), ("python","Python"),
         ("php","PHP"), ("laravel","Laravel"), ("swagger","Swagger"), ("dotnet",".NET"),
         ("docker","Docker"), ("nginx","NGINX"), ("git","Git"), ("github","GitHub")]


def stack():
    for suffix,w in SIZES:
        cols = 8 if not suffix else 4
        step = (w-60)/cols
        body = heading("Tech stack")
        for i, (slug,label) in enumerate(STACK):
            x, y = 30+i%cols*step, 79+i//cols*125
            cx = x+step/2
            tile = rect(x+6,y+4,step-12,112,"#f6afc1",19)
            tile += rect(x+6,y,step-12,112,PAPER,19)
            tile += icon(slug,cx,y+41,44,RED if i%3 else WINE) + center(cx,y+93,label,19,INK,850)
            body += reveal(motion(tile,"wave",2.4+.115*i),.08+.044*i)
        card("stack"+suffix,100+125*(16//cols),"Tech stack · "+", ".join(v for _,v in STACK),body,w)
    row(img("stack"))


def symbol(slug,x,y,s=1,color=RED):
    icons = {
        "bag":"M-25 -13H25L30 27H-30ZM-12 -5V-19A12 12 0 0 1 12 -19V-5",
        "cart":"M-30 -23H-20L-11 12H21L29 -12H-16M-3 24a3 3 0 1 0 0 .1M18 24a3 3 0 1 0 0 .1",
        "tag":"M-25 -25H1L28 2L2 28L-25 1ZM-10 -9a3 3 0 1 0 0 .1",
        "check":"M0 -30L25 -21V-3Q25 17 0 30Q-25 17 -25 -3V-21ZM-11 -1L-2 9L13 -9",
        "chart":"M-26 -27V26H29M-15 -14H11M-5 0H24M-15 14H0",
        "video":"M-29 -20H9V20H-29ZM9 -6L28 -18V18L9 6Z",
        "plane":"M-29 -3L-6 -12L24 -28Q31 -30 27 -22L12 1L15 24L7 28L-4 9L-18 18L-20 28L-28 26L-26 13L-13 1Z",
    }
    shape = path(icons[slug],stroke=color,w=4.5)
    if slug=="bag":
        shape += heart(0,8,.55,color)
    return group(x,y,shape,s)


def shopmee():
    alt = ("Shopmee. Buyers, sellers and admins use a React storefront connected to a Laravel 12 API. "
           "The API handles products, carts, orders, payments and reviews. Checkout runs in a database transaction.")
    modules = [("Products","Variants and prices"), ("Cart","Items and quantities"),
               ("Orders","Checkout and history"), ("Payments","MoMo and cash on delivery"), ("Reviews","Ratings and comments")]
    for suffix,w in SIZES:
        body = rect(0,0,w,136,"url(#red)") + rect(w-266,0,266,136,"url(#dots)")
        body += txt(36,43,"FEATURED PROJECT",18,"#ffe4e8",950,extra='letter-spacing="3"')
        body += txt(34,105,"Shopmee",55,PAPER,1000)
        if not suffix:
            body += txt(323,101,"A marketplace built with React and Laravel",24,PAPER,800)
        body += symbol("bag",w-114,68,1.34,PAPER) + star(w-171,89,.65,-19)
        body += sparkle(w-54,43,1.18,PAPER,.6) + sparkle(w-77,108,.7)
        for i, role in enumerate(["Buyer","Seller","Admin"]):
            step = (w-60)/3
            mid = 30+step*(i+.5)
            body += rect(mid-step*.45,164,step*.9,50,PAPER,25)
            body += center(mid,197,role,23,WINE,900)
            body += path(f"M{mid} 222v21m-8 -8 8 8 8 -8",stroke=RED,w=3)
        body += rect(31,251,w-62,60,"url(#red)",15)
        body += icon("laravel",66,280,31,PAPER) + txt(96,290,"Laravel 12 API",24,PAPER,900)
        body += txt(w-53,288,"Sanctum" if suffix else "Sanctum authentication  ·  Swagger docs",20,PAPER,750,"end")
        if suffix:
            for i,(head,desc) in enumerate(modules):
                y = 325+i*53
                body += rect(31,y,w-62,45,PAPER,12) + txt(49,y+30,head,21,RED,900)
                body += txt(w-49,y+30,desc,20,INK,650,"end")
            bottom = 628
        else:
            for i,(head,desc) in enumerate(modules):
                x = 31+i*230
                body += path(f"M{x+109} 311v20",stroke=RED,w=3)
                body += rect(x,330,218,117,PAPER,16)
                body += center(x+109,368,head,24,RED,950)
                for j,line in enumerate(textwrap.wrap(desc,18)):
                    body += center(x+109,403+j*25,line,20,INK,700)
            bottom = 499
        body += txt(34,bottom,"One checkout, one database transaction",24,WINE,950)
        for i,label in enumerate(["Check stock","Save order","Update stock","Remove bought items"]):
            step = (w-50)/(2 if suffix else 4)
            x = 31+(i%2 if suffix else i)*step
            y = bottom+18+(i//2*64 if suffix else 0)
            box = rect(x,y,step-12,54,PAPER,15) + circle(x+29,y+27,17,PINK)
            box += center(x+29,y+34,i+1,19,WINE,950) + txt(x+56,y+34,label,19,INK,800)
            body += reveal(box,.12*i)
        card("featured"+suffix,bottom+(166 if suffix else 102),alt,body,w)
    row(img("featured",url=URL+"/Shopmee",hint="Open the Shopmee API on GitHub"))


def details():
    choices = [
        ("cart","Choose what to buy","Buy two of three items and the third stays in the cart for later."),
        ("tag","Keep the original price","Each order item records its unit price, so a later change leaves the receipt intact."),
        ("check","Roll back a failed order","If a write fails, Laravel rolls back the order, stock updates and cart changes."),
    ]
    for suffix,w in SIZES:
        body = heading("How checkout works")
        if not suffix:
            body += txt(w-38,53,"OrderService.php",21,MUTED,800,"end")
        y = 82
        for i,(slug,title,copy) in enumerate(choices):
            x = 32 if suffix else 30+i*384
            lines = textwrap.wrap(copy,40 if suffix else 30)
            h = 65+len(lines)*28 if suffix else 262
            body += rect(x,y,536 if suffix else 372,h,PAPER,20)
            body += motion(symbol(slug,x+48,y+43,.72),"pop",.15+.12*i)
            tx,ty = (x+92,y+39) if suffix else (x+24,y+106)
            body += txt(tx,ty,title,24,WINE,950)
            for j,line in enumerate(lines):
                body += txt(tx,ty+34+j*28,line,21)
            if suffix:
                y += h+14
        alt = "Shopmee checkout. " + " ".join(c[2] for c in choices)
        card("checkout"+suffix,y+18 if suffix else 374,alt,body,w)
    row(img("checkout",url=URL+"/Shopmee/blob/main/app/Services/OrderService.php",
            hint="Read the checkout code in OrderService.php"))


def metrics(data):
    stats = data["stats"]
    alt = "Public GitHub activity · "+", ".join(f"{n} {k}" for k,n in stats.items())
    for suffix,w in [("",588),("-sm",292)]:
        if suffix:
            body = txt(20,42,"GitHub stats",25,WINE,950)
            for i,(key,n) in enumerate(stats.items()):
                y = 66+i*51
                body += rect(16,y,260,43,PAPER,13)
                body += reveal(txt(31,y+29,key,21) + txt(260,y+29,n,23,RED,1000,"end"),.12+i*.08)
        else:
            body = heading("GitHub stats",30)
            for i,(key,n) in enumerate(stats.items()):
                x = 27+i*107
                h = 162*n/max(max(stats.values()),1)
                body += rect(x+26,118,54,162,"#fff7f8",24)
                bar = rect(x+26,280-h,54,h,"url(#red)",min(24,h/2))
                body += motion(bar,"grow",.14+.085*i)
                body += center(x+53,104,n,26,RED,1000)
                body += center(x+53,316,key,20,INK,800)
        card("stats"+suffix,336 if suffix else 346,alt,body,w)

    # Round the percentage labels and the arcs together.
    langs = list(data["languages"].items())
    if len(langs)>7:
        langs = langs[:6] + [("Other",sum(v for _,v in langs[6:]))]
    shares = [v*100/sum(data["languages"].values()) for _,v in langs]
    counts = [int(v) for v in shares]
    for i in sorted(range(len(langs)),key=lambda i: shares[i]-counts[i],reverse=True)[:100-sum(counts)]:
        counts[i] += 1
    palette = ["#d51942","#fa6480","#f3a03c","#963058","#eb8cb7","#b77dca","#925c70"]
    body = heading("Languages",30)
    body += txt(556,52,"by code size",18,MUTED,700,"end")
    small = txt(20,42,"Languages",25,WINE,950)
    alt = "Languages in public projects by bytes. "
    arcs, strip = "", ""
    index = 0
    for i,((lang,_),count) in enumerate(zip(langs,counts)):
        color = palette[i]
        if count:
            arcs += circle(151,201,88,"none",f'pathLength="100" stroke="{color}" stroke-width="40" '
                           f'stroke-dasharray="{count-.34:g} {100-count+.34:g}" stroke-dashoffset="-{index}" '
                           'transform="rotate(-90 151 201)"')
        y = 104+34*i
        body += circle(303,y-7,8,color) + txt(323,y,lang,20)
        body += txt(550,y,f"{count}%",19,WINE,850,"end")
        strip += rect(20+index*2.52,64,count*2.52,17,color,2)
        small += circle(26,106+33*i,7,color) + txt(44,113+33*i,lang,20)
        small += txt(272,113+33*i,f"{count}%",20,WINE,850,"end")
        alt += f"{lang} {count}%. "
        index += count
    body += motion(arcs,"ring",.14)
    small += wipe(strip,18,61,256,24,.16)
    body += center(151,202,str(counts[0])+"%",33,WINE,1000) + center(151,230,langs[0][0],17,MUTED)
    card("languages",346,alt.strip(),body,588)
    card("languages-sm",336,alt.strip(),small,292)
    row(img("stats","49%",URL+"?tab=overview","See my GitHub overview"),
        img("languages","49%",URL+"?tab=repositories","Browse my repositories"))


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
        body = heading("Last 12 months", 29, 50, 28)
        body += txt(w-30, 49, period, 17 if mobile else 19, MUTED, 500, "end")
        step = 540/53 if mobile else 15
        grid_y = 100 if mobile else 108
        grid = ""
        last_label = -90
        for d, count in sorted(days.items()):
            column, dow = divmod((d-origin).days, 7)
            x = 30+column*step
            if d.day == 1 and column < 52 and x-last_label > 40:
                body += txt(x, grid_y-12, d.strftime("%b"), 13 if mobile else 15, MUTED)
                last_label = x
            color = HEAT[min(5, count)]
            grid += rect(x,grid_y+dow*step,step-2,step-2,color,step*.28)
        body += wipe(grid,28,grid_y-2,step*53+4,step*7+4,.19)
        for i, (value, label) in enumerate(summary):
            if mobile:
                body += center(120+i*180, 209, value, 30, RED, 1000)
                body += center(120+i*180, 238, label, 18, INK)
            else:
                body += txt(879, 104+i*53, value, 31, RED, 1000)
                body += txt(960, 102+i*53, label, 21)
        card("calendar-sm" if mobile else "calendar", 266 if mobile else 247, alt, body, w)
    row(img("calendar", url=URL+"?tab=overview", hint="View my contribution history"))


PROJECTS = [
    ("ShopmeeUI","Shopmee UI","A React storefront with a shopping cart, order history and seller dashboards.",
     "JavaScript","React","bag"),
    ("OperatingSystemHCMUE","CPU scheduling","Compare FCFS and Round Robin, then follow each process on a Gantt chart.",
     "JavaScript","Vite","chart"),
    ("Stage2B-xAiForBehavior-2627","Classroom video AI","Match 31 object and relation concepts to 350 classroom clips using CLIP.",
     "Python","VideoMAE","video"),
    ("Flight-Dijkstra","Flight routes","Find the shortest route between cities with Dijkstra’s algorithm.",
     "C#","WinForms","plane"),
]


def projects():
    for suffix,w in SIZES:
        body = path(f"M38 43H{w/2-175}M{w/2+175} 43H{w-38}",stroke=PINK,w=2.5,extra='stroke-dasharray="8 9"')
        body += center(w/2,54,"Selected projects",32,PAPER,950)
        body += star(w/2-164,41,.63,-12) + star(w/2+164,41,.63,16)
        card("projects"+suffix,86,"Selected projects",body,w,"red")
    row(img("projects"))
    links = []
    for i,(repo,name,description,lang,tag,slug) in enumerate(PROJECTS):
        key = f"project-{i+1}"
        body = circle(60,58,36,PAPER) + symbol(slug,60,58,.7)
        body += txt(115,68,name,31,WINE,950)
        body += motion(path("M520 70l27 -27m-24 0h24v24",stroke=RED,w=4),"nudge",.8+.35*i)
        for j,line in enumerate(textwrap.wrap(description,width=46)):
            body += txt(30,128+j*29,line,22)
        body += heart(40,203,.63) + txt(62,210,lang,20,INK,900) + txt(554,210,tag,20,MUTED,800,"end")
        card(key,239,f"{name} · {description} {lang}, {tag}.",body,588)
        small = txt(19,40,name,22,WINE,950)
        small += motion(path("M251 41l17 -17m-16 0h16v16",stroke=RED,w=3),"nudge",.8+.35*i)
        for j,line in enumerate(textwrap.wrap(description,width=25)):
            small += txt(19,79+j*26,line,19)
        small += txt(19,211,lang,18,RED,900) + txt(273,211,tag,18,MUTED,800,"end")
        card(key+"-sm",235,ALT[key],small,292)
        links.append(img(key,"49%",URL+"/"+repo,f"Open {name} on GitHub"))
    row(*links[:2])
    row(*links[2:])


def contacts():
    items = [("github","GitHub",URL), ("git","Repositories",URL+"?tab=repositories"),
             ("gmail","Email","mailto:binlun291006@gmail.com")]
    group_links = []
    for slug,title,href in items:
        cx = 173-len(title)*6.1
        body = icon(slug,cx,44,33,PAPER) + txt(cx+31,53,title,25,PAPER,900)
        card("link-"+slug,88,title,body,392,"red")
        small = icon(slug,98,33,31,PAPER) + center(98,77,title,22,PAPER,900)
        card("link-"+slug+"-sm",98,title,small,196,"red")
        tip = {"github":"Visit @belongkawaii", "git":"Browse all repositories", "gmail":"Email Long"}
        group_links.append(img("link-"+slug,"32%",href,tip[slug]))
    row(*group_links)
    for suffix,w in SIZES:
        body = center(w/2,81,"Thanks for visiting!",44,RED,400,
                      'class="script" stroke="#fff9f2" stroke-width="8"')
        hearts = heart(w/2-224,62,1.14,RED,-15,PAPER) + heart(w/2+226,62,1.14,RED,15,PAPER)
        body += motion(hearts,"drift")
        if not suffix:
            body += envelope(127,68,.73,-8) + envelope(w-127,68,.73,8)
            body += star(201,34,.6,16) + star(w-201,34,.6,-16)
        card("footer"+suffix,130,"Thanks for visiting!",body,w,"pink")
    row(img("footer"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Fetch current public stats from GitHub")
    parser.add_argument("--standalone", metavar="FILE", help="Also write a portable HTML file with embedded cards")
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
    write_pages(args.standalone)
    print(f"Rendered {len(ALT)} cards for @{USER}.")


if __name__ == "__main__":
    main()
