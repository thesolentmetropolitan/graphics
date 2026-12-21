"""Generator for The Solent Metropolitan tube-strip social graphics (round 6: shared-track corridors).
Run: python3 gen_v4.py <output_dir>"""
import sys
from xml.sax.saxutils import escape as e
W, H = 1080, 1350
SOLENT, BG = "#2c4f6e", "#faf9f7"
COL = {"Culture": "#7C3AED", "Sectors": "#2563EB", "Living": "#059669"}
F = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
LW, TICK = 16, 30

import os
try:  # measure with the real font when available, else estimate
    from fontTools.ttLib import TTFont
    _f = TTFont(os.path.expanduser("~/.fonts/AtkinsonHyperlegibleNext-700.ttf"))
    _cmap, _hm, _upm = _f.getBestCmap(), _f["hmtx"].metrics, _f["head"].unitsPerEm
    def tw(t, s): return sum(_hm[_cmap.get(ord(ch), "space")][0] for ch in t) * s / _upm
except Exception:
    def tw(t, s): return len(t) * s * 0.6
def slug(s): return s.lower().replace(' & ', '-').replace(' ', '-')

def head(line):
    c = COL[line]
    o = ['<defs><style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style>',
     '<radialGradient id="wash-tr" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="#f4a340" stop-opacity="0.30"/><stop offset="0.45" stop-color="#e8507a" stop-opacity="0.14"/><stop offset="1" stop-color="#e8507a" stop-opacity="0"/></radialGradient>',
     f'<radialGradient id="wash-bl" cx="0" cy="1" r="0.5"><stop offset="0" stop-color="{c}" stop-opacity="0.10"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>',
     f'<g id="warm-wash"><rect width="{W}" height="{H}" fill="url(#wash-tr)"/><rect width="{W}" height="{H}" fill="url(#wash-bl)"/></g>']
    t = f"{line} line"
    o.append(f'<g id="line-heading"><rect x="60" y="60" width="{tw(t,52)+60:.0f}" height="92" fill="{c}"/>'
             f'<text x="90" y="124" font-family="{F}" font-size="52" font-weight="700" fill="#ffffff">{e(t)}</text></g>')
    return o

def foot():
    return [f'<g id="branding"><text x="60" y="1272" font-family="{F}" font-size="26" font-weight="700" fill="{SOLENT}">The Solent Metropolitan</text>'
            f'<text x="60" y="1306" font-family="{F}" font-size="21" font-weight="400" fill="#444">Connecting the Greater Solent · thesolentmetropolitan.com</text></g>']

def current(x, y, line):
    return [f'<circle cx="{x}" cy="{y}" r="20" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>',
            f'<rect x="{x+44}" y="{y-38}" width="{tw(line,46)+44:.0f}" height="76" fill="{SOLENT}"/>',
            f'<text x="{x+66}" y="{y+16}" font-family="{F}" font-size="46" font-weight="700" fill="#ffffff">{e(line)}</text>']

def cw(blocks, sub, cfs): return sum(tw(b, cfs) + 22 for b in blocks) + tw(sub, cfs) + 24

def callout(x, y, blocks, sub, cfs, cid):
    """Solid line-colour block(s) joined, with no gap, to an outline box holding the station name."""
    h, sw = cfs + 16, 2.5
    oc = COL[blocks[0]] if len(blocks) == 1 else SOLENT
    o = [f'<g id="callout-{cid}">',
         f'<rect x="{x:.1f}" y="{y-h/2:.1f}" width="{cw(blocks, sub, cfs):.1f}" height="{h:.1f}" fill="#ffffff" stroke="{oc}" stroke-width="{sw}"/>']
    bx = x - sw/2
    for i, b in enumerate(blocks):
        bw = tw(b, cfs) + 22 + (sw/2 if i == 0 else 0)
        o.append(f'<rect x="{bx:.1f}" y="{y-h/2-sw/2:.1f}" width="{bw:.1f}" height="{h+sw:.1f}" fill="{COL[b]}"/>')
        o.append(f'<text x="{bx+bw/2:.1f}" y="{y+cfs*0.36:.1f}" text-anchor="middle" font-family="{F}" font-size="{cfs:.0f}" font-weight="700" fill="#ffffff">{e(b)}</text>')
        bx += bw
    o.append(f'<text x="{bx+12:.1f}" y="{y+cfs*0.36:.1f}" font-family="{F}" font-size="{cfs:.0f}" font-weight="700" fill="{oc}">{e(sub)}</text>')
    return o + ['</g>']

def circ(x, y, r): return f'<circle cx="{x}" cy="{y:.1f}" r="{r:.0f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>'


def corridor_svg(x_line, y_first, y_last, s_, side, colour, cid):
    """A second line that fades in, joins alongside the trunk, runs beside it, then peels away with an arrow."""
    R, tail, fade = s_*0.42, 70, 120
    y_in, y_out = y_first - s_*0.12 - R, y_last + s_*0.12 + R
    d = 1 if side == "right" else -1
    sw = 0 if side == "right" else 1
    x0 = x_line + d*R
    o = [f'<g id="{cid}">',
         f'<linearGradient id="{cid}-fade" gradientUnits="userSpaceOnUse" x1="{x0+d*fade:.1f}" y1="0" x2="{x0:.1f}" y2="0">'
         f'<stop offset="0" stop-color="{colour}" stop-opacity="0"/><stop offset="1" stop-color="{colour}"/></linearGradient>',
         f'<line x1="{x0+d*fade:.1f}" y1="{y_in:.1f}" x2="{x0:.1f}" y2="{y_in:.1f}" stroke="url(#{cid}-fade)" stroke-width="{LW}"/>',
         f'<path d="M{x0:.1f},{y_in:.1f} A{R:.1f},{R:.1f} 0 0 {sw} {x_line},{y_in+R:.1f} V{y_out-R:.1f} '
         f'A{R:.1f},{R:.1f} 0 0 {sw} {x0:.1f},{y_out:.1f} H{x0+d*tail:.1f}" fill="none" stroke="{colour}" stroke-width="{LW}" stroke-linecap="butt"/>']
    ax = x0 + d*tail
    o.append(f'<path d="M{ax:.1f},{y_out-18:.1f} L{ax+d*24:.1f},{y_out:.1f} L{ax:.1f},{y_out+18:.1f} Z" fill="{colour}"/>')
    o.append('</g>')
    return o, (ax + d*24, y_out)

# ── Single trunk, labels to the right (Living) ──
def simple(line, stations, inter, fname, corridor=None, fs_cap=40, cfs_cap=24):
    c = COL[line]; n = len(stations)
    LX, TOP_Y, Y0, Y1 = 190, 275, 385, 1190
    step = (Y1 - Y0) / (n - 1); fs = min(fs_cap, step*0.72); cfs = max(17, min(cfs_cap, fs*0.6))
    ys = [Y0 + i*step for i in range(n)]; yy = dict(zip(stations, ys))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    if corridor:
        cs = corridor["stations"]
        cor, _ = corridor_svg(LX-LW, yy[cs[0]], yy[cs[-1]], step, "left", COL[corridor["line"]], "shared-" + corridor["line"].lower())
        o += cor
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt"><line x1="{LX}" y1="{TOP_Y}" x2="{LX}" y2="{Y1}"/>')
    for i, (st, y) in enumerate(zip(stations, ys)):
        if st in inter: continue
        if i == n-1: o.append(f'<line x1="{LX-TICK}" y1="{y:.1f}" x2="{LX+TICK}" y2="{y:.1f}"/>')
        else: o.append(f'<line x1="{LX}" y1="{y:.1f}" x2="{LX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')
    o += current(LX, TOP_Y, line)
    tx = LX + 58
    for st, y in zip(stations, ys):
        o.append(f'<text x="{tx}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in inter:
            o.append(circ(LX, y, min(17, step*0.36)))
            b, sub = inter[st]; o += callout(tx + tw(st, fs) + 18, y, b, sub, cfs, slug(st))
    if corridor:
        cs = corridor["stations"]; ym = (yy[cs[0]] + yy[cs[-1]]) / 2
        o += callout(tx + max(tw(x, fs) for x in cs) + 18, ym, corridor["blocks"], corridor["sub"], cfs, "shared-" + corridor["line"].lower())
    o += foot() + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

# ── Trunk (labels left) with branches to the right (Culture, Sectors) ──
def branched(line, trunk, branches, inter, fname, TX, corridor=None, cfs=17):
    c = COL[line]; BX = TX + 95; TOP_Y = 260
    n = len(trunk); Y0, Y1 = 345, 1200
    s = (Y1 - Y0) / (n - 1); fs = min(34, s*0.73); r = s*0.8; cr = min(17, s*0.42)
    ty = {st: Y0 + i*s for i, st in enumerate(trunk)}
    bpos = {}
    for j, sts in branches.items():
        for k, st in enumerate(sts): bpos[st] = ty[j] + s*(k+1)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    if corridor:
        cs = corridor["stations"]
        cor, cor_exit = corridor_svg(TX+LW, ty[cs[0]], ty[cs[-1]], s, "right", COL[corridor["line"]], "shared-" + corridor["line"].lower())
        o += cor
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt" fill="none">')
    o.append(f'<line x1="{TX}" y1="{TOP_Y}" x2="{TX}" y2="{Y1}"/>')
    for i, st in enumerate(trunk):
        if st in inter or st in branches: continue
        y = ty[st]
        if i == n-1: o.append(f'<line x1="{TX-TICK}" y1="{y:.1f}" x2="{TX+TICK}" y2="{y:.1f}"/>')
        else: o.append(f'<line x1="{TX}" y1="{y:.1f}" x2="{TX-LW/2-TICK}" y2="{y:.1f}"/>')
    for j, sts in branches.items():
        yj = ty[j]; yl = yj + s*len(sts)
        o.append(f'<path id="branch-{slug(j)}" d="M{TX},{yj:.1f} H{BX-r:.1f} A{r:.1f},{r:.1f} 0 0 1 {BX},{yj+r:.1f} V{yl:.1f}"/>')
        for k, st in enumerate(sts):
            if st in inter: continue
            y = bpos[st]
            if k == len(sts)-1: o.append(f'<line x1="{BX-TICK}" y1="{y:.1f}" x2="{BX+TICK}" y2="{y:.1f}"/>')
            else: o.append(f'<line x1="{BX}" y1="{y:.1f}" x2="{BX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')
    o += current(TX, TOP_Y, line)
    busy = list(bpos.values())
    for st in trunk:
        y = ty[st]; lw = tw(st, fs)
        o.append(f'<text x="{TX-58}" y="{y+fs*0.35:.1f}" text-anchor="end" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in branches or st in inter: o.append(circ(TX, y, cr))
        if st in inter:
            b, sub = inter[st]
            if not any(abs(by - y) < s*0.7 for by in busy):
                o += callout(BX + 58, y, b, sub, cfs, slug(st))
            else:
                f = cfs
                while f > 14 and TX - 58 - lw - 14 - cw(b, sub, f) < 24: f -= 1
                o += callout(TX - 58 - lw - 14 - cw(b, sub, f), y, b, sub, f, slug(st))
    for st, y in bpos.items():
        o.append(f'<text x="{BX+58}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in inter:
            o.append(circ(BX, y, cr))
            b, sub = inter[st]; o += callout(BX + 58 + tw(st, fs) + 14, y, b, sub, cfs, slug(st))
    if corridor:
        o += callout(cor_exit[0] + 14, cor_exit[1], corridor["blocks"], corridor["sub"], cfs + 2, "shared-callout")
    o += foot() + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

# ── Culture ──
branched("Culture",
  ["Active & Outdoor", "Community", "Dance", "Faith", "Food & Drink",
   "Art & Design", "Music", "Photography", "Stage", "Style",
   "Games", "Heritage & History", "Maritime & Marine", "Radio & Podcast", "Science & Nature",
   "Screen", "Sport", "Technology", "Volunteering", "Writing"],
  {"Community": ["Identity & Belonging", "Language"]},
  {"Community": (["Living"], "Community"), "Dance": (["Living"], "Wellbeing"),
   "Heritage & History": (["Sectors"], "Tourism"), "Maritime & Marine": (["Sectors"], "Maritime & Marine"),
   "Technology": (["Sectors"], "Technology"), "Volunteering": (["Sectors"], "Non-profit")},
  "tube-strip-culture.svg", TX=460,
  corridor={"line": "Sectors", "stations": ["Art & Design", "Music", "Photography", "Stage", "Style"],
            "blocks": ["Sectors"], "sub": "Arts & Culture"})

# ── Sectors ──
branched("Sectors",
  ["Arts & Culture", "Creative", "Design", "Business Community", "Consulting", "Environment", "Farming",
   "Engineering", "Hospitality", "Lifestyle", "Logistics", "Maritime & Marine",
   "Marketing & Advertising", "Media & Publishing", "Non-profit", "Property", "Public Sector",
   "Retail", "Science", "Sport & Fitness", "Technology", "Tourism", "Trades", "Transport",
   "Workspace & Venues"],
  {"Consulting": ["Finance", "Legal"],
   "Engineering": ["Construction", "Manufacturing", "Utilities"],
   "Public Sector": ["Defence & Military", "Democracy", "Education", "Health & Care", "Regional Development"]},
  {"Maritime & Marine": (["Culture"], "Maritime & Marine"), "Property": (["Living"], "Housing"),
   "Technology": (["Culture"], "Technology"), "Transport": (["Living"], "Transport"),
   "Education": (["Living"], "Learning & Skills"), "Health & Care": (["Living"], "Mental Health")},
  "tube-strip-sectors.svg", TX=460,
  corridor={"line": "Culture", "stations": ["Arts & Culture", "Creative", "Design"],
            "blocks": ["Culture"], "sub": "Art & Design"})

# ── Living ──
simple("Living",
  ["Advice", "Community", "Countryside & Rural Life", "Disability", "Family", "Home & Garden", "Housing",
   "Learning & Skills", "Mental Health", "Outreach", "Transport", "Wellbeing", "Work & Career"],
  {"Community": (["Culture"], "Community"), "Countryside & Rural Life": (["Sectors"], "Farming"),
   "Disability": (["Culture", "Sectors"], "All stations"),
   "Mental Health": (["Sectors"], "Health & Care"), "Wellbeing": (["Culture"], "Dance")},
  "tube-strip-living.svg", fs_cap=38, cfs_cap=21,
  corridor={"line": "Sectors", "stations": ["Home & Garden", "Housing"], "blocks": ["Sectors"], "sub": "Property"})
print("ok")
