import re
#!/usr/bin/env python3
"""Builds the static site into ../dist.  Usage: python3 build.py"""
import html, shutil, pathlib, json, re
from site_data import *

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "dist"
import hashlib
VER = hashlib.md5(((HERE / "style.css").read_bytes() + (HERE / "build.py").read_bytes())).hexdigest()[:8]
e = html.escape
C = CLUB

NAV = [
    ("Club Info", None, [("We Are United", "club.html"), ("Coaches", "coaches.html"),
                         ("Leadership & Staff", "leadership.html"), ("Board of Directors", "board.html")]),
    ("Programs", None, [("Competitive", "competitive.html"), ("Roots (Futures & Rec)", "roots.html"), ("Team Assignments", "team-assignments.html")]),
    ("Resources", None, [("Everything You Need", "resources.html"), ("Club & Team Fees", "fees.html"), ("Uniforms", "uniforms.html"), ("Age Groups", "age-groups.html"),
                         ("Volunteer Program", "volunteer.html"), ("Facilities", "facilities.html"), ("Weather Policy", "weather.html"), ("Become a Sponsor", "sponsor.html")]),
    ("Events", None, [("Play6 Winter League", "play6.html"), ("Legacy Cup", "legacy-cup.html")]),
    ("Blog", "blog.html", []),
    ("Contact", "contact.html", []),
]

def crest(cls="mark", text=True):
    src = "img/crest.png" if cls == "hero-crest" else "img/crest-sm.png"
    dims = ("480", "685") if cls == "hero-crest" else ("160", "228")
    return f'<img class="{cls}" src="{src}" alt="Seminole United crest" width="{dims[0]}" height="{dims[1]}">'

MARK = crest("mark")

PITCH = '<svg class="pitch" viewBox="0 0 400 260" fill="none" stroke="#fff" stroke-width="3" aria-hidden="true"><rect x="2" y="2" width="396" height="256"/><line x1="200" y1="2" x2="200" y2="258"/><circle cx="200" cy="130" r="36"/><rect x="2" y="70" width="64" height="120"/><rect x="334" y="70" width="64" height="120"/><rect x="2" y="102" width="24" height="56"/><rect x="374" y="102" width="24" height="56"/></svg>'



ICONS = {
 "Facebook": '<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/>',
 "Instagram": '<path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.2 5.8a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2z"/>',
 "X": '<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.3l-4.9-6.4L5.2 21H2.1l7.3-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.3 4.7H5.5l11.2 14.5z"/>',
 "YouTube": '<path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3L10 15z"/>',
 "Blog": '<path d="M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm1 2v14h14V5H5zm2 3h10v2H7V8zm0 4h10v2H7v-2zm0 4h6v2H7v-2z"/>',
 "TikTok": '<path d="M16.6 2h-3.2v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .8.1V9.3a6.1 6.1 0 1 0 5.3 6.1V8.8a7.5 7.5 0 0 0 4.4 1.4V7a4.4 4.4 0 0 1-4.4-5z"/>',
}
def social_links():
    out = ""
    for name, handle, url, show in SOCIAL:
        if not url and not show:
            continue
        ic = ICONS.get(name, "")
        inner = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><span><b>{e(name)}</b><small>{e(handle)}</small></span>'
        if not url:
            out += f'<span class="soc off" title="{e(name)}: coming soon" aria-label="{e(name)} (coming soon)">{inner}</span>'
        elif url.startswith("http"):
            out += f'<a class="soc" href="{e(url)}" target="_blank" rel="noopener" aria-label="{e(name)}">{inner}</a>'
        else:
            out += f'<a class="soc" href="{e(url)}" aria-label="{e(name)}">{inner}</a>'
    return out

def header(active):
    items = []
    for label, href, subs in NAV:
        pages = {href} | {h.split("#")[0] for _, h in subs}
        cur = ' aria-current="page"' if active in pages else ""
        sub = ""
        if subs:
            sub = f'<ul class="dd{" dd-first" if href is None and label not in ("Programs", "Events") else ""}{" dd-last" if label == "Resources" else ""}">' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in subs) + "</ul>"
        if href is None:
            items.append(f'<li class="hasdd"><button class="top" type="button" aria-haspopup="true" aria-expanded="false"{cur}>{e(label)}<span class="car" aria-hidden="true"></span></button>{sub}</li>')
        else:
            items.append(f'<li><a class="top" href="{href}"{cur}>{e(label)}</a>{sub}</li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap bar">
<a class="brand" href="index.html">{MARK}<span>{e(C["name"])}<small>since {C["since"]}</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main"><ul>{"".join(items)}</ul>
<div class="footsoc hsoc">{social_links()}</div>
<a class="btn sm" href="{e(C["register_url"])}" rel="noopener">Register</a></nav>
<a class="wxnav" id="wxnav" href="weather.html" aria-label="Current weather at the soccer complex"></a>
</div></header>'''


def footer():
    return f'''<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div><div class="fbrand">{crest("foot-crest")}<div class="ftxt"><h4>{e(C["name"])}</h4><p class="ftag">Built on Legacy. Rooted in Community.<br>Driven by Purpose.<br><span>Sanford, Florida · Since {C["since"]}</span></p></div></div>
<p class="footsoc">{social_links()}</p></div>
<div><h4>Programs</h4><ul><li><a href="competitive.html">Competitive</a></li><li><a href="roots.html">Roots</a></li><li><a href="play6.html">Play6 Winter League</a></li><li><a href="legacy-cup.html">Legacy Cup</a></li></ul></div>
<div><h4>Resources</h4><ul><li><a href="fees.html">Fees</a></li><li><a href="facilities.html">Facilities</a></li><li><a href="weather.html">Weather policy</a></li><li><a href="club.html">Coaches &amp; staff</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{C["phone"].replace("-","")}">{C["phone"]}</a></li><li><a href="mailto:{C["email"]}">{C["email"]}</a></li><li>{e(C["address"])}</li></ul></div>
</div>
<div class="legal"><span>&copy; 2026 {e(C["legal"])}</span><a href="privacy.html">Privacy Policy</a></div>
</div></footer>'''


def page(fname, title, desc, body, active=None):
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" type="image/png" href="favicon.png"><meta property="og:type" content="website"><meta property="og:site_name" content="{e(C["name"])}"><meta property="og:title" content="{e(title)} | {e(C["name"])}">
<title>{e(title)} | {e(C["name"])}</title><meta name="claude:search" content="Website for a youth soccer club, one page of a multi-page site with a sticky navigation bar, mint, black and silver design, program information, fees, events and contact details. Also known as a club or sports organization website."><meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;600;700&family=Alex+Brush&family=Bebas+Neue&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={VER}"></head><body>
{header(active or fname)}
<main id="main">{body}</main>
{footer()}
<script src="js/site.js?v={VER}"></script><script src="js/social.js?v={VER}"></script><script src="js/weather.js?v={VER}" defer></script></body></html>'''
    (OUT / fname).write_text(doc, encoding="utf-8")


def phero(eyebrow, h1, lead):
    return f'<section class="hero page-hero on-dark">{PITCH}<div class="wrap"><span class="eyebrow">{e(eyebrow)}</span><h1>{e(h1)}</h1><p class="lead">{e(lead)}</p></div></section>'


def todo(msg):
    return f'<div class="todo"><strong>To fill in:</strong> {e(msg)}</div>'


# ---------- EVENT DATES ----------
# Reusable date marker. Anything wrapped with ev() is checked in the visitor's browser on every page load,
# so past dates update themselves with no rebuild or republish.
#   ev("2027-01-16")                                  -> "Jan 16" (text is filled in automatically)
#   ev("2027-01-16", "Sat, Jan 16 at 9am")            -> custom text, still auto-marked when past
#   ev("2027-02-06", end="2027-02-08")                -> a range; marked past only after the end date
#   ev("2026-10-03", fmt="long")                      -> "October 3, 2026" (fmt: short, long, weekday)
#   ev(..., past_text="Registration closed")          -> replaces the text once the date has passed
#   ev(..., hide_past=True)                           -> hides it once the date has passed
# Wrap a group in <div data-dates="next"> to also highlight the first upcoming date in that group.
def ev(date, text="", end="", fmt="", past_text="", hide_past=False, tag="span", cls=""):
    a = f' data-date="{e(date)}"'
    if end: a += f' data-end="{e(end)}"'
    if fmt: a += f' data-fmt="{e(fmt)}"'
    if past_text: a += f' data-past-text="{e(past_text)}"'
    if hide_past: a += " data-hide-past"
    if cls: a += f' class="{e(cls)}"'
    return f"<{tag}{a}>{e(text)}</{tag}>"

# Latest blog posts (up to 3, newest first) show as cards in the home page carousel automatically.
BLOG_CARDS = [{"platform": "blog", "url": f'blog-{p["slug"]}.html', "caption": p["title"], "date": p["date"], "sample": bool(p.get("sample")), "img": ""}
              for p in sorted(BLOG_POSTS, key=lambda p: p["date"], reverse=True)[:3]]

# ---------- HOME ----------
chips = "".join(ev(d, cls="chip") for d in PLAY6["dates"])
stats = "".join(f'<div class="stat"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
def _lg(t):
    n, u = t[0], t[1]
    img = f'<img src="{t[2]}" alt="" height="26" loading="lazy">' if len(t) > 2 else ""
    inner = f'{img}<span class="lgn">{e(n)}</span>' if img else e(n)
    cls = ' class="hasimg"' if img else ""
    return f'<a{cls} href="{e(u)}" target="_blank" rel="noopener">{inner}</a>' if u else f'<span{cls}>{inner}</span>'
leagues = "".join(_lg(t) for t in LEAGUES)
home = f'''
<section class="hero on-dark">{PITCH}{crest("hero-crest")}<div class="wrap">
<span class="badge">Legacy since {C["since"]} &middot; Sanford, FL</span>
<h1>Built on legacy.<br>Rooted in community.<br><span>Driven by purpose.</span></h1>
<p class="lead">Competitive and recreational youth soccer, from first kicks at 18 months to college and pro pathways.</p>
<div class="cta"><a class="btn" href="{e(C["register_url"])}" rel="noopener">Register now</a><a class="btn ghost" href="#programs">Find your program</a></div>
<a class="wxpill" id="wx" href="weather.html" hidden aria-live="polite"></a>
</div></section>

<section><div class="wrap"><div class="promo">
<div><span class="eyebrow" style="color:var(--black)">Now open &middot; Winter 6v6 League</span><h2>Seminole United Play6</h2>
<p>For players {e(PLAY6["ages"])}. Sign up on your own or tell us your team preference and teammates.</p>
<div class="chips" id="play6-chips" data-dates="next">{chips}</div>
<a class="btn dark" href="{e(C["register_url"])}" rel="noopener">Register here</a> <a class="btn dark" style="background:transparent;color:var(--black)" href="play6.html">Details</a></div>
<div><p><strong>Times:</strong> {e(PLAY6["times"])}</p><p><strong>Weather:</strong> {e(PLAY6["weather"])}</p></div>
</div></div></section>

<section class="alt"><div class="wrap split">
<div><span class="eyebrow">About the club</span><h2>More than a soccer club. A pathway to greatness.</h2>
<p class="lead">A professional-style environment where players are trained our way, with a mission that goes beyond the game.</p>
<p>We build confident, disciplined and respectful athletes who thrive in every area of life. With a proven pathway to collegiate and professional opportunities, we help each player unlock their full potential.</p>
<a class="btn dark" href="club.html">Meet the club</a></div>
<div class="on-dark" style="border-radius:24px;padding:36px;background:var(--black)"><div class="stats" style="grid-template-columns:1fr 1fr;row-gap:28px">{stats}</div></div>
</div></section>

<section id="programs"><div class="wrap"><span class="eyebrow">Find the right program</span><h2>Every age. Every level.</h2>
<div class="grid g4" style="margin-top:28px">
<a class="card" href="roots.html#futures"><span class="age">18 months &ndash; 3 years</span><h3>Roots Futures</h3><p>A first introduction to the ball, movement and fun.</p><span class="more">Learn more &rarr;</span></a>
<a class="card" href="roots.html#recreational"><span class="age">Pre-K &ndash; 5th grade</span><h3>Roots Recreational</h3><p>Fundamentals, teamwork and fun at any skill level.</p><span class="more">Learn more &rarr;</span></a>
<a class="card" href="competitive.html#boys"><span class="age">Ages 8+</span><h3>Boys Competitive</h3><p>From Pre-MLS through MLS NEXT, with a college pathway.</p><span class="more">Learn more &rarr;</span></a>
<a class="card" href="competitive.html#girls"><span class="age">Ages 8+</span><h3>Girls Competitive</h3><p>Elite and ECNL environments built for development.</p><span class="more">Learn more &rarr;</span></a>
</div></div></section>

<section class="on-dark"><div class="wrap"><span class="eyebrow">Player pathway</span><h2>From first touch to the next level</h2>
<div class="path" style="margin-top:32px">
<div class="step"><h3>Futures</h3><p>Ages 18 months to 3.</p><a href="roots.html#futures">Explore</a></div>
<div class="step"><h3>Recreational</h3><p>Pre-K to 5th grade.</p><a href="roots.html#recreational">Explore</a></div>
<div class="step"><h3>Competitive</h3><p>Ages 8 and up, boys and girls.</p><a href="competitive.html">Explore</a></div>
<div class="step"><h3>College &amp; Pro</h3><p>200+ commitments and 8 pro alumni.</p><a href="club.html">Our story</a></div>
</div></div></section>

<section><div class="wrap" style="text-align:center"><span class="eyebrow">Where we compete</span><h2>Top leagues in the country</h2>
<div class="logos" style="margin-top:24px">{leagues}</div></div></section>

<section class="alt" id="feed"><div class="wrap"><span class="eyebrow">Latest from the club</span><h2>On the feed</h2>
<div class="ptabs" role="tablist" aria-label="Filter posts"><button role="tab" aria-selected="true" data-f="all">All</button><button role="tab" aria-selected="false" data-f="instagram">Instagram</button><button role="tab" aria-selected="false" data-f="blog">Blog</button></div>
<div class="car"><button class="cbtn prev" aria-label="Previous posts">&#8249;</button><div class="track" id="posts" tabindex="0" aria-label="Recent social posts"></div><button class="cbtn next" aria-label="Next posts">&#8250;</button></div>
<script type="application/json" id="posts-data">{json.dumps({"posts": POSTS + BLOG_CARDS, "feeds": FEEDS}).replace("</", "<\\/")}</script>
</div></section>

<section><div class="wrap split">
<div><span class="eyebrow">Come see us</span><h2>Visit the Seminole Soccer Complex</h2><p class="lead">{e(C["address"])}</p>
<p>Call <a href="tel:{C["phone"].replace("-","")}"><strong>{C["phone"]}</strong></a> or email <a href="mailto:{C["email"]}">{C["email"]}</a>.</p>
<a class="btn dark" href="contact.html">Contact us</a></div>
<div class="card"><h3>Not sure where to start?</h3><p>Tell us your child's age and experience and we'll point you to the right program.</p><a class="btn" href="contact.html" style="align-self:flex-start;margin-top:12px">Ask the club</a></div>
</div></section>'''
page("index.html", "Youth Soccer in Sanford, FL", "Join Seminole United for competitive and recreational youth soccer programs. Develop skills and confidence. Sign up today!", home, "index.html")

# ---------- CLUB ----------
def initials(n):
    parts = [p for p in n.replace("'", "").split() if p]
    return (parts[0][0] + parts[-1][0]).upper()

def avatar(c):
    src = PHOTOS.get(c["name"])
    if src:
        return f'<div class="avatar photo"><img src="{e(src)}" alt="{e(c["name"])}" loading="lazy" width="72" height="72"></div>'
    return f'<div class="avatar" aria-hidden="true">{initials(c["name"])}</div>'

def coach_card(c):
    chips = "".join(f'<span class="cchip">{e(x)}</span>' for x in (c["lic"], c["yrs"]) if x)
    bio = f'<p>{e(c["bio"])}</p>' if c["bio"] else ""
    cls = "coach girls" if c["group"] == "girls" else "coach"
    return (f'<article class="{cls}" data-g="{c["group"]}">{avatar(c)}'
            f'<div><h3>{e(c["name"])}</h3><span class="crole">{e(c["role"])}</span><span class="cteams">{e(c["teams"])}</span>'
            f'<div class="cchips">{chips}</div>{bio}</div></article>')

is_dir = lambda c: "director" in c["role"].lower()
by_last = lambda c: c["name"].split()[-1].lower()
leaders = sorted([c for c in COACHES if is_dir(c)], key=by_last)
coaches_only = sorted([c for c in COACHES if not is_dir(c)], key=by_last)
coach_cards = "".join(coach_card(c) for c in coaches_only)
leader_cards = "".join(coach_card(c) for c in leaders)

board_cards = "".join(
    f'<article class="coach{" girls" if n in ("Meg Bonos", "Judy Garber") else ""}"><div class="avatar" aria-hidden="true">{initials(n)}</div><div><h3>{e(n)}</h3><span class="crole">{e(r)}</span></div></article>'
    for n, r in BOARD)

def roster(blocks):
    out = ""
    for prog, director, rows in blocks:
        dtxt = f'<small>Director: {e(director)}</small>' if director else ""
        def sched(a):
            u = SCHEDULES.get((prog, re.sub(r"\s*\(.*\)", "", a)), "")
            return f'<a class="sched" href="{e(u)}" target="_blank" rel="noopener">View &rarr;</a>' if u else ""
        has = any(SCHEDULES.get((prog, re.sub(r"\s*\(.*\)", "", a))) for a, n in rows)
        trs = "".join(f"<tr><td>{e(a)}</td><td>{e(n)}</td>" + (f'<td class="sc">{sched(a)}</td>' if has else "") + "</tr>" for a, n in rows)
        head = '<thead><tr><th scope="col">Age</th><th scope="col">Coach</th>' + ('<th scope="col" class="sc">Schedule</th>' if has else '') + '</tr></thead>'
        out += f'<div class="rost"><h3>{e(prog)}</h3>{dtxt}<table>{head}<tbody>{trs}</tbody></table></div>'
    return out

club = phero("Club info", "The people behind the badge", "Coaches, staff and volunteers who carry on a legacy that began in 1975.") + f'''
<section><div class="wrap">
<div class="subnav"><a href="#coaches">Coaches</a><a href="#staff">Leadership &amp; Staff</a><a href="#board">Board of Directors</a></div>
<div class="block" id="coaches"><h2>Coaches</h2><p class="lead">{len(coaches_only)} coaches across the boys, girls and goalkeeping programs.</p>
<div class="ptabs" role="tablist" aria-label="Filter coaches"><button role="tab" aria-selected="true" data-g="all">All</button><button role="tab" aria-selected="false" data-g="boys">Boys</button><button role="tab" aria-selected="false" data-g="girls">Girls</button><button role="tab" aria-selected="false" data-g="gk">Goalkeeping</button></div>
<div class="coaches" id="coach-grid">{coach_cards}</div>
</div>
<div class="block" id="rosters"><h2>Team assignments, 2026&ndash;27</h2>
<h3 style="margin-top:24px">Boys</h3><div class="rgrid">{roster(ROSTER_BOYS)}</div>
<h3 class="gh" style="margin-top:32px">Girls</h3><div class="rgrid">{roster(ROSTER_GIRLS)}</div></div>
<div class="block" id="staff"><h2>Leadership &amp; Staff</h2><p class="lead">Program directors and technical staff.</p><div class="coaches">{leader_cards}</div></div>
<div class="block" id="board"><h2>Board of Directors</h2><p class="lead">The board guides Seminole United, a 501(c)(3) nonprofit youth soccer club, as it builds talent, sportsmanship and community spirit.</p>
<div class="coaches">{board_cards}</div>
<p style="margin-top:22px">Questions for the board? Email <a href="mailto:{BOARD_EMAIL}">{BOARD_EMAIL}</a>.</p></div>
</div></section>
<script>(function(){{var t=document.querySelectorAll("#coaches .ptabs button"),c=document.querySelectorAll("#coach-grid .coach");t.forEach(function(b){{b.addEventListener("click",function(){{t.forEach(function(x){{x.setAttribute("aria-selected",x===b);}});c.forEach(function(el){{var g=el.dataset.g,f=b.dataset.g;el.hidden=!(f==="all"||g===f||g==="gk"&&(f==="boys"||f==="girls"));}});}});}});}})();</script>'''
_rs = club.index('<div class="block" id="rosters">'); _re = club.index('<div class="block" id="staff">')
_roster_block = club[_rs:_re]
club = club[:_rs] + club[_re:]
page("club.html", "We Are United", "Meet the coaches, leadership, staff and board of Seminole United.", club)

# ---- one page per club section ("We Are United" keeps them all together) ----
_cids = ["coaches", "staff", "board"]
_cpos = [club.index(f'<div class="block" id="{i}">') for i in _cids]
_cscript = club[club.rindex("<script>"):]
_cend = club.rindex("\n</div></section>")
_cblocks = {i: club[p:(_cpos[k + 1] if k + 1 < len(_cids) else _cend)] for k, (i, p) in enumerate(zip(_cids, _cpos))}
CLUB_PAGES = [
    ("coaches", "coaches.html", "Coaches", "Coaches", "Meet the coaches across our boys, girls and goalkeeping programs."),
    ("staff", "leadership.html", "Leadership & Staff", "Leadership & staff", "Program directors and technical staff."),
    ("board", "board.html", "Board of Directors", "Board of directors", "The volunteer board guiding Seminole United."),
]
for _id, _f, _label, _h1, _lead in CLUB_PAGES:
    _b = re.sub(r"<h2>.*?</h2>", "", _cblocks[_id], count=1, flags=re.S)
    _nav = '<div class="subnav"><a href="club.html">We Are United</a>' + "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == _f else ""}>{e(l)}</a>' for _i, f, l, _h, _ld in CLUB_PAGES) + "</div>"
    page(_f, _label, _lead, phero("Club info", _h1, _lead) + f'<section class="single"><div class="wrap">{_nav}{_b}</div></section>' + (_cscript if _id == "coaches" else ""), active=_f)

_tb = re.sub(r"<h2>.*?</h2>", "", _roster_block, count=1, flags=re.S)
page("team-assignments.html", "Team Assignments", "Who coaches which team this season, with schedule links.",
     phero("Programs", "Team assignments, 2026–27", "Who coaches which team this season, with schedule links.") + f'<section class="single"><div class="wrap">{_tb}</div></section>', active="team-assignments.html")

# ---------- COMPETITIVE ----------
comp = phero("Programs", "Competitive soccer", "Training and league play for players ages 8 and up, with a clear path to college and beyond.") + f'''
<section class="pathway"><div class="wrap"><div class="pw pw-solo">
<div class="pw-text"><h2>Player Success Pathway</h2>
<p class="lead">As the premier soccer academy in the greater Orlando area, we pride ourselves on offering the best training and development programs for aspiring young athletes.</p>
<p>We provide a clear pathway to both professional soccer and collegiate levels, ensuring that our players are equipped with the skills and knowledge needed to succeed in their athletic pursuits. Our teams compete in the highest leagues, offering a platform for growth and exposure to elite competition.</p>
<p>With multiple teams per age group, we tailor our approach to each player's skill level, allowing them to thrive and excel in an environment that challenges and supports their individual growth. At all levels, our academy provides the perfect platform for players to reach their full potential and achieve their soccer dreams.</p>
<p><strong>Join us at Seminole United and experience the difference in soccer excellence.</strong></p></div>

</div></section>
<section><div class="wrap">
<div class="subnav"><a href="#boys">Boys</a><a href="#girls">Girls</a><a href="fees.html">Fees</a></div>
<div class="block" id="boys"><h2>Boys Competitive</h2><div class="boys-split"><div class="grid g1">
<div class="card"><span class="age">U13 &ndash; U19</span><h3>MLS NEXT &amp; NAL</h3><p>MLS NEXT Homegrown and Academy teams train at least four days a week and play a league of 26+ games in Florida. Older teams attend at least two college showcases starting at U15. NAL teams train at least three days a week and travel to showcases.</p></div>
<div class="card"><span class="age">U9 &ndash; U12</span><h3>Pre-MLS</h3><p>9v9 format at U11&ndash;U12 in FAL, CFPL and GCF leagues; U9&ndash;U10 Youth teams play in CFPL and GCF leagues.</p></div>
<div class="card"><span class="age">U8</span><h3>Futures</h3><p>Starts in the club's in-house league at the complex, then moves to GCF when ready.</p></div>
</div><figure class="pw-img"><img src="img/boys-player-pathway.jpg" alt="Boys player pathway pyramid: Roots recreational at the base, then developmental, juniors leagues (FAL, FCL, CFPL, GCF), NAL, MLS NEXT Academy and Homegrown, competitive, college, MLS NEXT Pro, MLS and USL, and the national team at the top" width="1400" height="1361" loading="lazy"></figure></div></div>
<div class="block" id="girls"><h2>Girls Competitive</h2><div class="boys-split"><div class="grid g1">
<div class="card"><span class="age">U13 &ndash; U19</span><h3>ECNL, ECNL RL &amp; Elite</h3><p>Top national and regional girls' leagues plus Elite teams.</p></div>
<div class="card"><span class="age">U9 &ndash; U12</span><h3>Pre-ECNL</h3><p>Our Pre-ECNL Academy gears up U11 and U12 girls&rsquo; teams for success in a 9v9 format, while our U9 and U10 Youth Development teams prime younger girls for soccer excellence. Competing in leagues such as CFPL and GCF, we provide a supportive, nurturing environment tailored to players of every skill level.</p></div>
<div class="card"><span class="age">U6 &ndash; U12</span><h3>Junior Girls &amp; Futures</h3><p>Early competitive development in a supportive environment.</p></div></div><figure class="pw-img"><img src="img/girls-player-pathway.jpg" alt="Girls player pathway pyramid: Roots recreational at the base, then developmental, junior leagues (FCL, CFPL, FGL), FGL, ECNL Regional League, ECNL, competitive, college, NWSL and USL W, and the national team at the top" width="1400" height="1372" loading="lazy"></figure></div></div>
<div class="promo"><div><h2>Ready to join?</h2><p>Fees are on the resources page. Questions about placement go to the club office.</p></div><div><a class="btn dark" href="{e(C["register_url"])}" rel="noopener">Register</a> <a class="btn dark sm" style="background:transparent;color:var(--black)" href="contact.html">Ask a question</a></div></div>
</div></section>'''
page("competitive.html", "Competitive Programs", "Boys and girls competitive soccer at Seminole United: MLS NEXT, ECNL, NAL and more.", comp)

# ---------- ROOTS ----------
roots = phero("Programs", "Roots", "Where every Seminole United player starts: Futures for the youngest, Recreational for Pre-K to 5th grade.") + f'''
<section><div class="wrap"><div class="grid g2 flow">
<div class="card" id="futures"><span class="age">Birth years: 2021&ndash;2024</span><h3>Roots Futures</h3>
<p><strong>A Family Friendly Soccer Experience for Players and Parents!</strong></p>
<h4 style="margin:18px 0 6px;font-size:1.25rem">Kick Off your Soccer Experience!</h4>
<p>Our Seminole Roots program is the perfect first step onto the field for players born in 2021 through 2024. This 6-week experience is all about movement, imagination, and joy&mdash;while gently introducing the building blocks of the game.</p>
<p>Each 45-minute session is packed with exciting, game-based activities and engaging games that are designed to teach ball control as well as improve your child&rsquo;s balance, coordination, and basic motor skills. All sessions take place Saturday mornings at Seminole Soccer Complex.</p></div>
<span class="flowarrow" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
<div class="card" id="recreational"><span class="age">Pre-K &ndash; 5th grade &middot; Coed</span><h3>Roots Recreational</h3>
<p>Fundamentals, teamwork and fun for players at any skill level. Practices Monday evenings, games on Fridays, at the Seminole Soccer Complex.</p>
<ul class="notes"><li>Fall season runs roughly August to October.</li><li>Fall 2026 fee was $225 (Pre-K and Kindergarten) and $235 (1st&ndash;5th grade). Confirm current pricing at registration.</li><li>No refunds after the season starts, except for a season-ending injury.</li></ul></div>
</div><p style="margin-top:28px"><a class="btn dark" href="{e(C["register_url"])}" rel="noopener">Register on PlayMetrics</a></p></div></section>
<section class="rfaq" id="faq"><div class="wrap"><h2>Roots Recreational FAQ</h2>
<div class="qa"><p><strong>Q: What is the new program structure?</strong><br>A: Our Seminole Roots Recreational Program is designed to provide every player with a fun, organized, and development-focused soccer experience. Each training session and game is built to maximize touches on the ball, encourage teamwork, build confidence, and foster a love for the game. Our age-appropriate curriculum ensures players continue to learn while enjoying every moment on the field.<br><br>Additional information regarding age groups, schedules, and team formation will be shared prior to the start of the season.</p></div>
<div class="qa"><p><strong>Q: Will there be referees?</strong><br>A: Yes. Referees will be assigned for game days where appropriate based on the age group.<br><br>For our youngest divisions, games may be officiated by coaches or trained volunteers who will help guide play while teaching the Laws of the Game in a positive, encouraging, and age-appropriate manner. The focus at these ages is on learning, development, and creating an enjoyable experience for every player.</p></div>
<div class="qa"><p><strong>Q: What coaching and curriculum will be used?</strong><br>A: Our recreational program is supported by a team of dedicated volunteer coaches, experienced former players, and Seminole United&rsquo;s Junior and Senior Staff Coaches, all working together to provide the best possible experience for every child. Every volunteer coach receives our age-appropriate curriculum and coaching resources, ensuring a consistent and engaging learning environment across all teams. Throughout the season, our staff coaches will be actively involved on the fields, assisting with training sessions, mentoring volunteer coaches, and supporting player development. This collaborative coaching model helps create a fun, positive, and player-centered environment where every child can grow in confidence, develop new skills, and enjoy the game.</p></div>
<div class="qa"><p><strong>Q: What is the weather policy?</strong><br>A: Player safety is always our top priority. In the event of lightning, severe weather, heavy rain, or unsafe field conditions, practices and games may be delayed, postponed, or canceled. If changes to the schedule become necessary, families will be notified as quickly as possible through our club communication platform.<br><br>Please do not assume activities have been canceled unless you receive official communication from Seminole United.</p></div>
<div class="qa"><p><strong>Q: Why has the club changed its name, and what is Seminole Roots?</strong><br>A: Our club has officially rebranded and is now known as <strong>Seminole United</strong>. As part of this exciting new chapter, our recreational program has been renamed <strong>Seminole Roots</strong>.<br><br>The name <em>Seminole Roots</em> reflects our belief that our youngest players are the foundation of our club. Just as strong roots provide the support for a tree to grow and thrive, our recreational program helps players build the skills, confidence, friendships, and love for the game that will support their future&mdash;both on and off the field.<br><br>Whether a player chooses to continue into our competitive pathway or simply enjoys playing recreational soccer, Seminole Roots is committed to providing a welcoming, fun, and development-focused environment where every child has the opportunity to learn, grow, and develop a lifelong passion for the game.</p></div>
<p class="rfaq-note">If you have any additional questions, please don&rsquo;t hesitate to reach out. We look forward to a fantastic season and appreciate your support!</p></div></section>'''
page("roots.html", "Roots: Futures and Recreational", "Roots Futures for ages 18 months to 3 and Roots Recreational for Pre-K to 5th grade.", roots)


# ---------- SPONSOR ----------
SP_TIERS = [("Field Sponsor","$2,000","per year","2-year term","Field naming rights on club platforms and a place on the large field map."),
("Pavilion Sponsor","$7,500","per year","3-year term","Included on the large field map."),
("Light Building","$7,500","per year","3-year term",""),
("Concession Stand","$10,000","per year","3-year term",""),
("Concession Poster","$1,500","per year","2-year term",""),
("Stadium Fence Banner","$1,000","per year","2-year term","")]
sp_cards = "".join(f'<div class="card tier"><h3>{n}</h3><div class="tprice"><b>{p}</b><span>{u}</span></div><span class="age">{t}</span></div>' for n,p,u,t,d in SP_TIERS)
sp_rows = "".join(f'<tr><td>{n}</td><td>{p}</td></tr>' for n,p in [("Digital board for the complex entrance","$20,000"),("Perimeter fencing","$50,000"),("Lights for Field #4","$200,000"),("Turf for the stadium field","$800,000")])
sponsor = phero("Resources", "Become a Sponsor", "Partner with a non-profit youth soccer club that has served Central Florida families since 1975.") + f'''
<section class="single"><div class="wrap">
<div class="block"><h2>Why partner with Seminole United</h2>
<p>Our complex draws more than 100,000 visitors a year, with an estimated $11.79 million economic impact on Seminole County. Between tournaments, a breast cancer awareness event, 5Ks, a golf tournament and other fundraisers, your support is seen by families from across the region all year long.</p>
<div class="sponsor-facts"><div><b>1975</b><span>Founded</span></div><div><b>~1,000</b><span>Players, ages 2&ndash;19</span></div><div><b>11</b><span>Full-size fields</span></div><div><b>$33,000+</b><span>Financial aid each year</span></div></div>
<p>Seminole United is a 501(c)(3) non-profit, so your sponsorship supports the players and the facility they train on.</p></div>
<div class="block"><h2>What your support has built</h2><div class="bagrid"><figure class="ba"><div class="bawrap" style="--pos:50%"><img class="baa" src="img/sponsor/pavilion-before.jpg" alt="Pavilion before renovation" loading="lazy"><img class="bab" src="img/sponsor/pavilion-after.jpg" alt="Pavilion after renovation" loading="lazy"><span class="balab l">Before</span><span class="balab r">After</span><span class="bah" aria-hidden="true"></span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare: Before and After"></div><figcaption>3 newly renovated pavilions</figcaption></figure><figure class="ba"><div class="bawrap" style="--pos:50%"><img class="baa" src="img/sponsor/turf-before.jpg" alt="Performance area before turf" loading="lazy"><img class="bab" src="img/sponsor/turf-after.jpg" alt="Performance area with turf" loading="lazy"><span class="balab l">Before</span><span class="balab r">After</span><span class="bah" aria-hidden="true"></span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare: Before and After"></div><figcaption>Turfed Performance area</figcaption></figure><figure class="ba"><div class="bawrap" style="--pos:50%"><img class="baa" src="img/sponsor/lights-before.jpg" alt="Fields with lights off" loading="lazy"><img class="bab" src="img/sponsor/lights-after.jpg" alt="Fields with lights on" loading="lazy"><span class="balab l">Lights off</span><span class="balab r">Lights on</span><span class="bah" aria-hidden="true"></span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare: Lights off and Lights on"></div><figcaption>Lights installed on fields #1, #2 &amp; #3</figcaption></figure></div><script>(function(){{document.querySelectorAll(".bawrap input").forEach(function(r){{var w=r.parentNode;function u(){{w.style.setProperty("--pos",r.value+"%")}}r.addEventListener("input",u);u()}})}})();</script></div>
<div class="block"><h2>Sponsorship Opportunities</h2><div class="grid g3">{sp_cards}</div></div>
<div class="block"><h2>Seminole United Wish List</h2><p>Larger gifts can fund projects that improve the complex for every player.</p>
<table><caption class="sr">Capital projects and estimated costs</caption><thead><tr><th scope="col">Project</th><th scope="col">Estimated cost</th></tr></thead><tbody>{sp_rows}</tbody></table></div>
<div class="block"><h2>What sponsors receive</h2><ul class="notes"><li>A partnership announcement to about 2,000 club members.</li><li>Inclusion in the club newsletter.</li><li>Your logo on the club website.</li><li>Sponsor appreciation posts in June and December.</li><li>Field naming rights on club platforms (Field Sponsor).</li><li>A place on the large field map (Pavilion and Field Sponsors).</li><li>Naming rights, signage and custom packages, including priority access to club events, are available for larger donations.</li></ul></div>
<div class="volcta"><div><b>Ready to partner with us?</b><span>Call <a href="tel:{C["phone"].replace("-","")}">{C["phone"]}</a> or email <a href="mailto:{C["email"]}">{C["email"]}</a>.</span></div><a class="btn dark" href="contact.html">Contact the club</a></div>
</div></section>'''
page("sponsor.html", "Become a Sponsor", "Sponsor Seminole United: field, pavilion, concession and banner sponsorships at the Seminole Soccer Complex in Sanford, FL.", sponsor, active="sponsor.html")

# ---------- PLAY6 ----------
play6 = phero("Event", "Play6 Winter 6v6 League", "Play Futbol. " + PLAY6["ages"] + ".") + f'''
<section><div class="wrap split"><div>
<h2>Game dates</h2><div class="chips" id="play6-chips" data-dates="next">{chips}</div>
<div class="p6facts"><div><b>Ages</b><span>U8 &ndash; U12</span></div><div><b>Who</b><span>Girls and boys, all skill levels</span></div><div><b>Format</b><span>6v6, one-hour sessions</span></div><div><b>Where</b><span>Seminole Soccer Complex, Sanford</span></div></div>
<p>{e(PLAY6["times"])}</p><p>{e(PLAY6["weather"])}</p>
<p>Sign up individually or indicate your team preference in the responses. You can also name teammates you want to play with.</p>
<a class="btn dark" href="{e(C["register_url"])}" rel="noopener">Register here</a></div>
<div class="p6side"><figure class="p6flyer"><img src="img/play6-flyer.jpg" alt="Seminole United Play 6 flyer: 6v6 winter futbol, join with your team or individually, junior boys and girls, with game dates December through February at the Seminole Soccer Complex turf field" width="1000" height="1250" loading="lazy"></figure></div></div></section>'''
page("play6.html", "Play6 Winter League", "Seminole United Play6: a winter 6v6 league for U8 to U12 girls and boys of all skill levels.", play6)

# ---------- LEGACY CUP ----------
cup = phero("Event", "Legacy Cup", "Guaranteed games at the Seminole Soccer Complex.") + f'''
<section><div class="wrap split"><div>{ev(LEGACY_CUP["deadline_date"], "Register by " + LEGACY_CUP["deadline"], tag="h2", past_text="Registration has closed for this year")}
<p>Tournament details, divisions and registration are managed on the event site.</p>
<a class="btn dark" href="{e(LEGACY_CUP["info_url"])}" rel="noopener">Tournament info</a></div>
<div class="p6side"><figure class="lclogo"><img src="img/legacy-cup-logo.png" alt="Legacy Cup, Columbus Day weekend tournament, with the Seminole United crest" width="1000" height="636" loading="lazy"></figure><div class="card"><h3>Location</h3><p>Seminole Soccer Complex<br>{e(C["address"])}</p></div></div></div></section>'''
page("legacy-cup.html", "Legacy Cup", "The Seminole United Legacy Cup tournament, with guaranteed games.", cup)

# ---------- RESOURCES ----------
rows = ""
for grp, items in FEES:
    rows += f'<tr class="grp"><td colspan="2">{e(grp)}</td></tr>'
    for prog, price, note in items:
        n = f"<br><small>{e(note)}</small>" if note else ""
        rows += f'<tr><td>{e(prog)}{n}</td><td class="price">{price}</td></tr>'
notes = "".join(f"<li>{e(n)}</li>" for n in FEE_NOTES)
MAPS = {"Seminole Soccer Complex": "img/maps/seminole-soccer-complex.png", "Trotters Park": "img/maps/trotters-park.png", "Sylvan Lake Park": "img/maps/sylvan-lake-park.png", "Boombah Sports Complex": "img/maps/boombah-sports-complex.png"}
def _fac(n, a):
    d = f'https://www.google.com/maps/search/?api=1&query={e(a.replace(" ", "+"))}'
    m = MAPS.get(n)
    body = f'<img class="{"tall" if m and m.endswith("trotters-park.png") else ""}" src="{m}" alt="Field map of {e(n)}" loading="lazy">' if m else '<p class="nomap">Field map coming soon.</p>'
    return f'<details class="fac"><summary><span class="ft"><b>{e(n)}</b><span>{e(a)}</span></span><span class="chev" aria-hidden="true"></span></summary><div class="facbody">{body}<a class="more" href="{d}" rel="noopener">Directions &rarr;</a></div></details>'
fac = "".join(_fac(n, a) for n, a, _ in FACILITIES)
res = phero("Resources", "Everything parents and players need", "Fees, facilities, policies and ways to get involved.") + f'''
<section><div class="wrap">
<div class="subnav"><a href="#fees">Fees</a><a href="#uniforms">Uniforms</a><a href="#age-groups">Age Groups</a><a href="#volunteer">Volunteer Program</a><a href="#facilities">Facilities</a><a href="#weather">Weather</a></div>
<div class="block" id="fees"><h2>Club &amp; team fees, 2026&ndash;27</h2>
<table><caption class="sr">Club fees by program</caption><thead><tr><th scope="col">Program</th><th scope="col">Club fee</th></tr></thead><tbody>{rows}</tbody></table><ul class="notes">{notes}</ul></div>
<div class="block" id="uniforms"><h2>Uniforms</h2>
<h3 class="unih">MLS NEXT</h3>
<div class="uni">
<figure><img src="img/uniforms/mls-next-field.jpg" alt="MLS NEXT field player kit: black, white, mint and gray jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Field players<a class="buy" href="https://team10soccer.com/collections/seminole-mlsnext" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
<figure><img src="img/uniforms/mls-next-goalkeeper.jpg" alt="MLS NEXT goalkeeper kit: green and blue goalkeeper jerseys, field jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Goalkeepers<a class="buy" href="https://team10soccer.com/collections/seminole-mlsnext" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
</div>
<h3 class="unih">ECNL</h3>
<div class="uni">
<figure><img src="img/uniforms/ecnl-field.jpg" alt="ECNL field player kit: black, white, mint and gray jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Field players<a class="buy" href="https://team10soccer.com/collections/seminole-united-ecnl" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
<figure><img src="img/uniforms/ecnl-goalkeeper.jpg" alt="ECNL goalkeeper kit: light green and dark green goalkeeper jerseys, field jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Goalkeepers<a class="buy" href="https://team10soccer.com/collections/seminole-united-ecnl" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
</div>
<h3 class="unih">NAL, Elite and All Juniors</h3>
<div class="uni">
<figure><img src="img/uniforms/competitive-field.jpg" alt="Competitive field player kit: black, white and gray jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Field players<a class="buy" href="https://team10soccer.com/collections/seminole-united-comp" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
<figure><img src="img/uniforms/competitive-goalkeeper.jpg" alt="Competitive goalkeeper kit: light green and dark green goalkeeper jerseys, gray field jerseys, shorts, socks, training top, pants and backpack" loading="lazy"><figcaption>Goalkeepers<a class="buy" href="https://team10soccer.com/collections/seminole-united-comp" target="_blank" rel="noopener">Purchase</a></figcaption></figure>
</div></div>
<div class="block" id="age-groups"><h2>Age Groups</h2>
<div class="prose">
<p>As part of a nationwide initiative, U.S. Soccer, US Club Soccer, and US Youth Soccer have aligned on new age group formation standards. Aligning with their guidance, our goal is to ensure that all players and families are well-informed and prepared for potential shifts that may impact player placement and team assignments for the 2026&ndash;2027 season.</p>
<p>Beginning with the upcoming season, many clubs across the country will transition from a birth-year model to a seasonal school year structure, with age groups formed based on an August 1 &ndash; July 31 timeline. This approach better aligns players with their classmates and school calendars while supporting long-term development.</p>
<h3>What this means at Seminole United</h3>
<ul class="notes">
<li><strong>Junior Programs</strong> (U12 and younger boys &amp; girls, see chart below for revised alignment): will move to a school-year structure.</li>
<li><strong>Senior Girls Programs</strong> (U13&ndash;U19, see chart below for revised alignment): will move to a school-year structure.</li>
<li><strong>Senior Boys Programs</strong> (U13&ndash;U19): will continue under a birth-year structure to maintain alignment with competitive pathways and higher-level playing opportunities.</li>
<li>The new structure will begin with team formation for the 2026&ndash;2027 season.</li>
</ul>
<h3>Why this change is being made</h3>
<ul class="notes">
<li>Helps align players with their school peers</li>
<li>Creates a more consistent yearly schedule for families</li>
<li>Reduces conflicts between school and soccer commitments</li>
<li>Brings consistency across leagues and clubs nationwide</li>
</ul>
<p>Most importantly, this change allows us to continue focusing on providing the best possible experience and development pathway for every player.</p>
<h3>Commonly asked questions</h3>
<div class="qa"><p><strong>Q: Will my player be on a different team next year?</strong><br>A: It&rsquo;s possible. Some players may shift age groups under the new structure. We will work to place every player in the best developmental environment.</p>
<p><strong>Q: Why are senior boys staying birth-year?</strong><br>A: This ensures alignment with high-level competition platforms, identification opportunities, and established development pathways.</p>
<p><strong>Q: What should we expect at tryouts?</strong><br>A: Tryouts will be the starting point for forming teams under the new school-year structure for 2026&ndash;2027.</p>
<p><strong>Q: Is this just our club making this change?</strong><br>A: No. This is a nationwide change that clubs across the country are implementing. Clubs have the choice in how to implement the changes.</p></div>
</div></div>
<div class="block" id="volunteer"><h2>Volunteer program</h2><div class="todo notice"><span><strong>Notice:</strong> Volunteer hours for the 2026&ndash;2027 season must be submitted via point app by 11:59pm on May 15, 2027</span><a class="btn dark sm" href="https://dash.pointapp.org/" target="_blank" rel="noopener">Track Hours in Point</a></div>
<div class="prose vol">
<h3>Parent Volunteers</h3>
<p>At Seminole United, we believe in building not just great players&mdash;but a great community. Our Volunteer Program plays a vital role in making that happen.</p>
<p>To ensure every player has a positive, well-supported experience, we rely on families to contribute their time throughout the year. From tryouts to tournaments, your involvement helps us provide the best possible environment for all athletes.</p>
<h3>The Volunteer Fee (Reimbursable)</h3>
<p>All competitive registrations include a $200 Volunteer Fee. This fee is reimbursable for families who complete 10 volunteer hours over the course of the program year.</p>
<p>Once you&rsquo;ve completed your hours, simply log them using the <a href="https://dash.pointapp.org/" target="_blank" rel="noopener">Point App</a>. Once there, you will select &ldquo;search for organizations to join,&rdquo; find &ldquo;Seminole United&rdquo; and click the button to join.</p>
<p>You&rsquo;ll be eligible to receive either:</p>
<ul class="notes"><li>A refund to your account, or</li><li>A credit toward a future program.</li></ul>
<p>This updated structure replaces our previous opt-out model. It was created to improve accountability and eliminate the need for the club to chase down unfulfilled commitments.</p>
<h3>How you can help</h3>
<p>Volunteering is easy and there are opportunities for every schedule and skill set. Examples include:</p>
<ul class="notes">
<li><strong>Tryouts</strong><br>Assist with player check-in, field setup, or equipment coordination</li>
<li><strong>Club-Hosted Tournaments</strong><br>Help with parking, concessions, scorekeeping, or serve as a field marshall</li>
<li><strong>Charity Club Golf Tournament</strong><br>Support event setup, planning, or operations on the day of the event</li>
</ul>
<h3>What if we have multiple players?</h3>
<p>Once your family has completed your obligation of 10 hours, you can submit a request and you will be credited or refunded $200 for each player you registered.</p>
<div class="volcta"><div><b>Ready to log your hours?</b><span>Track and submit your volunteer hours in Point.</span></div><a class="btn dark" href="https://dash.pointapp.org/" target="_blank" rel="noopener">Track Hours on Point</a></div>
<p>We&rsquo;re grateful for your partnership and support. The energy and dedication of our families is what makes Seminole United such a special place to play and grow.</p>
<p><strong><em>Volunteer hours for the 2026&ndash;2027 season must be submitted by 11:59pm on May 15, 2027</em></strong></p>
<p>If you have any questions about volunteering with Seminole United, please send us an email at <a href="mailto:admin@seminole-united.com">admin@seminole-united.com</a></p>
</div></div>
<div class="block" id="facilities"><h2>Facilities</h2><div class="facs">{fac}</div><p style="margin-top:16px">Field status and weather closures are posted in real time through PlayMetrics and your team chat.</p></div>
<div class="block" id="weather"><h2>Weather policy</h2>
<div class="wx"><div class="wx-text">
<p>Directors may cancel sessions for weather. Check PlayMetrics and your team chat for live field status before you travel.</p>
<div class="prose">
<h3>Your Safety is Our Top Priority!</h3>
<p><strong>All Members, Staff and Visitors to Seminole Soccer Complex:</strong></p>
<p>To ensure the safety of all during lightning storms within a ten-mile radius of the Seminole United facility at Seminole Soccer Complex.</p>
<ul class="notes">
<li><strong>Weather Forecast:</strong> Check local weather forecasts and radar updates before all scheduled activities. Have an idea and plan for what weather may be heading your way.</li>
<li><strong>Lightning Alert:</strong> When the lightning alert system detects a lightning strike within a ten-mile radius, the warning sound will activate.
<ul class="notes"><li><strong>1 horn notification</strong> = lightning detected, seek shelter immediately.</li></ul></li>
<li><strong>Seek Shelter Immediately:</strong> This shelter should be a substantial and fully enclosed structure (<strong>DO NOT use the pavilions</strong>). Please go directly to your vehicles or seek shelter in the main office.</li>
<li><strong>Avoid High-Risk Areas:</strong> In the absence of a suitable shelter, avoid high-risk areas like open fields, bodies of water, and isolated structures.</li>
<li><strong>Wait for Safety: Wait for 30-Minute All-Clear:</strong> After the last observed lightning strike within a ten-mile radius, wait for a minimum of 30 minutes before resuming outdoor activities. The weather monitor should keep track of this period.</li>
<li><strong>No Outdoor Activities:</strong> During the waiting period, NO outdoor activities should take place, and participants and staff should remain indoors or in their vehicles. This includes the parking spaces in-between fields.</li>
<li><strong>Provide Updates:</strong> Please continuously monitor the weather conditions and check your devices for updates. Updates will be given in a timely basis directly from your coach.</li>
<li><strong>All-Clear Signal:</strong> The weather monitor will give an all-clear signal when it&rsquo;s safe to resume activities. Only then should outdoor activities be resumed.
<ul class="notes"><li><strong>3 horn notification</strong> = all clear, it is safe to resume activities.</li></ul></li>
<li>Should the Seminole Soccer Complex be closed for the evening, a PlayMetrics message/email (or equivalent) will be sent ASAP to inform you.</li>
</ul>
<p>By following this lightning procedure, Seminole United can help ensure the safety of everyone involved when lightning is a potential threat within a ten-mile radius of the facility.</p>
<p><strong>Everyone&rsquo;s safety is our top priority during adverse weather conditions.</strong></p>
</div></div>
<aside class="wx-widget" aria-label="Live weather">
<div class="wx-head"><span>Live weather</span><small>Seminole Soccer Complex</small></div>
<iframe id="pwIframe-705f1fdb-62b7-4e1f-bbc1-74ca27b2d319" title="Live weather and lightning radar for Seminole Soccer Complex" src="https://widget.perryweather.com/?id=705f1fdb-62b7-4e1f-bbc1-74ca27b2d319&amp;host=https://www.seminole-united.com/weather" allow="fullscreen" loading="lazy"></iframe>
</aside></div></div>
</div></section>'''
page("resources.html", "Resources", "Club and team fees, uniforms, facilities, weather policy and volunteering at Seminole United.", res)

# ---- one page per resource section (the "Everything You Need" page keeps them all together) ----
_ids = ["fees", "uniforms", "age-groups", "volunteer", "facilities", "weather"]
_pos = [res.index(f'<div class="block" id="{i}">') for i in _ids]
_end = res.rindex("\n</div></section>")
_blocks = {i: res[p:(_pos[k + 1] if k + 1 < len(_ids) else _end)] for k, (i, p) in enumerate(zip(_ids, _pos))}
RES_PAGES = [
    ("fees", "fees.html", "Club & Team Fees", "Club & team fees, 2026–27", "Program fees, deposits and payment plans for the season."),
    ("uniforms", "uniforms.html", "Uniforms", "Uniforms", "Kits for every program, with direct purchase links."),
    ("age-groups", "age-groups.html", "Age Groups", "Age groups", "How age groups are changing and what it means for your player."),
    ("volunteer", "volunteer.html", "Volunteer Program", "Volunteer program", "Volunteer hours, how to log them and how to get your fee back."),
    ("facilities", "facilities.html", "Facilities", "Facilities", "Where we play, with field maps and directions."),
    ("weather", "weather.html", "Weather Policy", "Weather policy", "Lightning procedure and live weather for Seminole Soccer Complex."),
]
for _id, _f, _label, _h1, _lead in RES_PAGES:
    _b = re.sub(r"<h2>.*?</h2>", "", _blocks[_id], count=1, flags=re.S)
    _nav = '<div class="subnav"><a href="resources.html">Everything You Need</a>' + "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == _f else ""}>{e(l)}</a>' for _i, f, l, _h, _ld in RES_PAGES) + "</div>"
    page(_f, _label, _lead, phero("Resources", _h1, _lead) + f'<section class="single"><div class="wrap">{_nav}{_b}</div></section>', active=_f)


# ---------- CONTACT ----------
contact = phero("Contact us", "Let's talk soccer", "Questions about programs, fees or registration? We are happy to help.") + f'''
<section><div class="wrap split"><div class="cpanel">
<h2>Reach the club</h2>
<a class="crow" href="tel:{C["phone"].replace("-","")}"><span class="cic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg></span><span><small>Call us</small><b>{C["phone"]}</b></span></a>
<a class="crow" href="mailto:{C["email"]}"><span class="cic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg></span><span><small>Email us</small><b>{C["email"]}</b></span></a>
<a class="crow" href="https://www.google.com/maps/search/?api=1&amp;query={e(C["address"].replace(" ", "+"))}" target="_blank" rel="noopener"><span class="cic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg></span><span><small>Visit the complex</small><b>{e(C["address"])}</b><em>Get directions &rarr;</em></span></a>
<a class="btn dark" href="{e(C["register_url"])}" rel="noopener">Register on PlayMetrics</a>
</div>
<form class="contact" id="contact-form" action="mailto:{C["email"]}" method="post" enctype="text/plain">
<label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label>
<label>I'm asking about<select name="topic"><option>Competitive</option><option>Roots (Futures / Recreational)</option><option>Play6</option><option>Legacy Cup</option><option>Sponsorship</option><option>Other</option></select></label>
<label>Message<textarea name="message" rows="5" required></textarea></label>
<button class="btn dark" type="submit">Send message</button>
<p style="font-size:.85rem;color:var(--muted)">This opens your email app. To send directly from the site, connect the form to a service such as Formspree.</p></form></div></section>'''
page("contact.html", "Contact Us", "Contact Seminole United in Sanford, Florida.", contact)

# ---------- PRIVACY ----------
priv = phero("Legal", "Privacy policy", "How we handle your information.") + f'<section><div class="wrap">{todo("Paste the current policy text from seminole-united.com/privacy here.")}</div></section>'
page("privacy.html", "Privacy Policy", "Seminole United privacy policy.", priv)


# ---------- BLOG ----------
def fmt_date(iso):
    import datetime
    return datetime.date.fromisoformat(iso).strftime("%B %-d, %Y")

cards = ""
for p in BLOG_POSTS:
    tag = '<span class="psample" style="position:static;align-self:flex-start;margin-bottom:8px">Sample</span>' if p.get("sample") else ""
    cards += f'<a class="card" href="blog-{e(p["slug"])}.html">{tag}<span class="age">{fmt_date(p["date"])}</span><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p><span class="more">Read more &rarr;</span></a>'
if not cards:
    cards = '<div class="todo">No posts yet.</div>'
blog_idx = phero("Club news", "The Seminole United blog", "Updates, stories and announcements from the club.") + f'<section><div class="wrap"><div class="grid g3">{cards}</div></div></section>'
page("blog.html", "Blog", "News, updates and stories from Seminole United youth soccer in Sanford, Florida.", blog_idx, "blog.html")
for p in BLOG_POSTS:
    paras = "".join(f"<p>{e(t)}</p>" for t in p["body"])
    note = '<div class="todo" style="margin-bottom:24px">This is a sample post.</div>' if p.get("sample") else ""
    body = phero("Blog", p["title"], fmt_date(p["date"])) + f'<section><div class="wrap" style="max-width:760px">{note}<article class="prose">{paras}</article><p style="margin-top:32px"><a class="btn dark" href="blog.html">&larr; All posts</a></p></div></section>'
    page(f'blog-{p["slug"]}.html', p["title"], p["summary"], body, "blog.html")

# ---------- assets ----------
shutil.copy(HERE / "style.css", OUT / "css" / "style.css")
(OUT / "js" / "site.js").write_text('''(function(){
var b=document.querySelector(".menu-btn"),n=document.getElementById("nav");
(function(){var l=document.querySelector(".logos");if(!l)return;
function fit(){if(innerWidth<=1100){l.style.fontSize="";return;}
l.style.fontSize="16px";var w=l.scrollWidth||l.getBoundingClientRect().width;var avail=Math.min(1700,innerWidth-40);
l.style.fontSize=Math.min(18,(avail/w*16*0.995))+"px";}
fit();addEventListener("resize",fit);addEventListener("load",fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);})();
document.querySelectorAll(".hasdd > button").forEach(function(btn){var li=btn.parentNode;
btn.addEventListener("click",function(){var o=li.classList.toggle("open");btn.setAttribute("aria-expanded",o);});
document.addEventListener("click",function(ev){if(!li.contains(ev.target)){li.classList.remove("open");btn.setAttribute("aria-expanded","false");}});
li.addEventListener("keydown",function(ev){if(ev.key==="Escape"){li.classList.remove("open");btn.setAttribute("aria-expanded","false");btn.focus();}});});
if(b){b.addEventListener("click",function(){var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o);b.textContent=o?"Close":"Menu";});}
document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&n&&n.classList.contains("open")){n.classList.remove("open");b.setAttribute("aria-expanded","false");b.textContent="Menu";b.focus();}});
/* Event dates. Put data-date="YYYY-MM-DD" on any element (optional data-end for ranges).
   Past dates get class "past"; see the notes in build.py for all options. */
var now=new Date();now.setHours(0,0,0,0);
function pd(s){var p=s.split("-");return new Date(+p[0],+p[1]-1,+p[2]);}
var FM={short:{month:"short",day:"numeric"},long:{month:"long",day:"numeric",year:"numeric"},weekday:{weekday:"short",month:"short",day:"numeric"}};
var seen=[];
document.querySelectorAll("[data-date]").forEach(function(el){
  var d=pd(el.dataset.date),e=el.dataset.end?pd(el.dataset.end):d;
  if(!el.textContent.trim()){el.textContent=d.toLocaleDateString("en-US",FM[el.dataset.fmt]||FM.short);}
  if(e<now){
    el.classList.add("past");
    if(el.dataset.pastText){el.textContent=el.dataset.pastText;}
    if(el.hasAttribute("data-hide-past")){el.hidden=true;}
  }else{
    var g=el.closest("[data-dates]");
    if(g&&g.dataset.dates==="next"&&seen.indexOf(g)<0){seen.push(g);el.classList.add("next");}
  }
});
/* Prev / Next crumbs: every section listed in a .subnav gets arrows beside its heading. */
document.querySelectorAll(".subnav").forEach(function(nav){
  var secs=[];
  nav.querySelectorAll('a[href^="#"]').forEach(function(a){var s=document.getElementById(a.getAttribute("href").slice(1));if(s)secs.push({el:s,name:a.textContent});});
  secs.forEach(function(s,i){
    var h=s.el.querySelector("h2");if(!h)return;
    var wrap=document.createElement("div");wrap.className="sechead";
    h.parentNode.insertBefore(wrap,h);wrap.appendChild(h);
    var c=document.createElement("nav");c.className="crumbs";c.setAttribute("aria-label","Move between sections");
    function add(t,sec,cls,label){var a=document.createElement("a");a.href="#"+sec.el.id;a.className=cls;a.textContent=t;a.title=sec.name;a.setAttribute("aria-label",label+": "+sec.name);c.appendChild(a);}
    if(i>0)add("\u2191 Prev",secs[i-1],"prev","Previous section");
    if(i<secs.length-1)add("Next \u2193",secs[i+1],"next","Next section");
    wrap.appendChild(c);
  });
});
})();''', encoding="utf-8")
(OUT / "js" / "weather.js").write_text(r'''(function(){
/* Current temperature and conditions for the Seminole Soccer Complex,
   from the National Weather Service (free, no key). */
var LAT=28.7946,LON=-81.3885;
var pill=document.getElementById("wx"),nav=document.getElementById("wxnav");
if(!pill&&!nav)return;
var Y="#f5b301",G="#c4cad1",D="#1c1f24";
var CL='<path d="M7.5 19a4.2 4.2 0 0 1-.4-8.38A5.8 5.8 0 0 1 18.2 9.4 4.8 4.8 0 0 1 17.5 19z" fill="'+G+'"/>';
var SUN='<circle cx="12" cy="12" r="4.2" fill="'+Y+'"/><g stroke="'+Y+'" stroke-width="2" stroke-linecap="round"><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></g>';
var ICON={
sun:SUN,
moon:'<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z" fill="#dfe6ee"/>',
part:'<g transform="translate(-2.5 -3.5) scale(.78)">'+SUN+'</g><g transform="translate(3 4) scale(.8)">'+CL+'</g>',
partn:'<path d="M14 11A6 6 0 0 1 8 3.5 6 6 0 1 0 14 11z" fill="#dfe6ee" transform="translate(-1 -1)"/><g transform="translate(3 4) scale(.8)">'+CL+'</g>',
cloud:CL,
rain:CL+'<g stroke="#4aa3e8" stroke-width="2" stroke-linecap="round"><path d="M8.5 21l-.8 2M12.5 21l-.8 2M16.5 21l-.8 2"/></g>',
storm:CL+'<path d="M12.8 14.5 9.8 19h2.6l-.9 4 3.6-5h-2.6z" fill="'+Y+'"/>',
fog:CL+'<g stroke="'+G+'" stroke-width="2" stroke-linecap="round"><path d="M5 22h14"/></g>',
snow:CL+'<g fill="#dfe6ee"><circle cx="8.5" cy="22" r="1.2"/><circle cx="12.5" cy="22" r="1.2"/><circle cx="16.5" cy="22" r="1.2"/></g>'};
function pick(t,day){t=(t||"").toLowerCase();
  if(/thunder|t-storm/.test(t))return"storm";
  if(/rain|shower|drizzle/.test(t))return"rain";
  if(/snow|sleet|flurr|ice/.test(t))return"snow";
  if(/fog|haze|mist|smoke/.test(t))return"fog";
  if(/partly|mostly sunny|mostly clear|few clouds|scattered/.test(t))return day?"part":"partn";
  if(/cloud|overcast/.test(t))return"cloud";
  if(/clear|sunny|fair/.test(t))return day?"sun":"moon";
  return"cloud"}
function svg(k,px){return'<svg viewBox="0 0 24 24" width="'+px+'" height="'+px+'" aria-hidden="true">'+ICON[k]+'</svg>'}
function esc(t){return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function draw(temp,unit,text,day){
  var k=pick(text,day);
  if(nav){nav.innerHTML=svg(k,30)+'<b>'+temp+'&deg;</b>';nav.title=text+" \u00b7 "+temp+"\u00b0"+unit;nav.setAttribute("aria-label","Current weather: "+temp+" degrees, "+text)}
  if(pill){var ic={sun:1,part:1,moon:1,partn:1}[k];
    pill.innerHTML='<span class="wxi">'+svg(k,24)+'</span><span class="wxt"><b>'+temp+'&deg;'+unit+'</b><span class="wxc">Conditions &amp; lightning status &rarr;</span></span>';pill.title=text;pill.hidden=false}}
function fallback(){
  if(nav)nav.innerHTML=svg("part",30)+'<b>--&deg;</b>';
  if(pill){pill.innerHTML='<span class="wxi">'+svg("part",24)+'</span><span class="wxt"><b>--&deg;</b><span class="wxc">Conditions &amp; lightning status &rarr;</span></span>';pill.hidden=false}}
var m=location.search.match(/[?&]wx=(\w+)/);
if(m){draw(m[1]==="storm"?74:64,"F",m[1]==="storm"?"Thunderstorm":"Partly Cloudy",true);return}
function load(){
  fetch("https://api.weather.gov/points/"+LAT+","+LON).then(function(r){return r.json()})
  .then(function(j){return fetch(j.properties.forecastHourly)}).then(function(r){return r.json()})
  .then(function(j){var p=j.properties.periods[0];draw(p.temperature,p.temperatureUnit,p.shortForecast,p.isDaytime!==false)})
  .catch(function(){})}
fallback();load();setInterval(load,600000);
})();
''')
(OUT / "js" / "social.js").write_text(r"""(function(){
var el=document.getElementById("posts");if(!el)return;
var cfg;try{cfg=JSON.parse(document.getElementById("posts-data").textContent);}catch(e){return;}
var posts=cfg.posts||[],filter="all";
var NAMES={facebook:"Facebook",instagram:"Instagram",blog:"Blog"};
function norm(p,k){return{platform:k,url:p.permalink||p.url||"",img:p.mediaUrl||p.thumbnailUrl||p.image||"",caption:p.caption||p.text||"",date:p.timestamp||p.date||"",sample:false};}
function fmt(d){if(!d)return"";var x=new Date(d);return isNaN(x)?"":x.toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric"});}
function card(p){
 if(p.embed){var d=document.createElement("div");d.className="post fbembed";
  var fr=document.createElement("iframe");fr.src=p.embed;fr.title="Seminole United on "+(NAMES[p.platform]||"social media");fr.loading="lazy";fr.setAttribute("allow","encrypted-media");fr.setAttribute("scrolling","no");d.appendChild(fr);
  var l=document.createElement("a");l.href=p.url;l.target="_blank";l.rel="noopener";l.textContent="Open on "+(NAMES[p.platform]||"site")+" \u2192";d.appendChild(l);return d;}
 var a=document.createElement("a");a.className="post "+p.platform;a.href=p.url||"#";if(/^https?:/.test(p.url||"")){a.target="_blank";a.rel="noopener";}
 var m=document.createElement("div");m.className="pmedia";
 if(p.img){var i=document.createElement("img");i.src=p.img;i.alt="";i.loading="lazy";m.appendChild(i);}
 var b=document.createElement("span");b.className="pbadge";b.textContent=NAMES[p.platform]||p.platform;m.appendChild(b);
 if(p.sample){var s=document.createElement("span");s.className="psample";s.textContent="Sample";m.appendChild(s);}
 var t=document.createElement("div");t.className="ptext";
 var c=document.createElement("p");c.textContent=p.caption;t.appendChild(c);
 var f=document.createElement("small");f.textContent=(fmt(p.date)?fmt(p.date)+" \u00b7 ":"")+(p.platform==="blog"?"Read the post":"View on "+(NAMES[p.platform]||"site"))+" \u2192";t.appendChild(f);
 a.appendChild(m);a.appendChild(t);return a;}
function render(){el.innerHTML="";posts.filter(function(p){return filter==="all"||p.platform===filter;}).forEach(function(p){el.appendChild(card(p));});el.scrollLeft=0;}
render();
var tabs=document.querySelectorAll(".ptabs button");
tabs.forEach(function(t){t.addEventListener("click",function(){filter=t.dataset.f;tabs.forEach(function(x){x.setAttribute("aria-selected",x===t);});render();});});
function step(d){var c=el.querySelector(".post");var w=c?c.getBoundingClientRect().width+18:300;
 var max=el.scrollWidth-el.clientWidth;
 if(d>0&&el.scrollLeft>=max-4){el.scrollTo({left:0,behavior:"smooth"});return;}
 if(d<0&&el.scrollLeft<=4){el.scrollTo({left:max,behavior:"smooth"});return;}
 el.scrollBy({left:d*w,behavior:"smooth"});}
document.querySelector(".cbtn.prev").addEventListener("click",function(){step(-1);});
document.querySelector(".cbtn.next").addEventListener("click",function(){step(1);});
el.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){step(1);e.preventDefault();}if(e.key==="ArrowLeft"){step(-1);e.preventDefault();}});
var feeds=cfg.feeds||{},keys=Object.keys(feeds).filter(function(k){return feeds[k];});
if(keys.length){Promise.all(keys.map(function(k){return fetch(feeds[k]).then(function(r){return r.json();}).then(function(j){var arr=j.posts||j.data||j;return{k:k,posts:arr.map(function(p){return norm(p,k);})};}).catch(function(){return null;});})).then(function(res){
 res.forEach(function(r){if(r&&r.posts.length){posts=posts.filter(function(p){return p.platform!==r.k;}).concat(r.posts.slice(0,10));}});
 posts.sort(function(a,b){return(new Date(b.date)||0)-(new Date(a.date)||0);});render();});}
})();""",encoding="utf-8")
print("built", len(list(OUT.glob("*.html"))), "pages")
