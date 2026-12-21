"""The Solent Metropolitan tube-strip social graphics — round 15 (section URL in the footer). Run: python3 gen_v15.py <output_dir> [logo-slnt-light.svg] <output_dir>"""
import sys, os
from xml.sax.saxutils import escape as e
W, H = 1200, 1350
SOLENT, BG = "#2c4f6e", "#faf9f7"
COL = {"Culture": "#7C3AED", "Sectors": "#2563EB", "Living": "#059669"}
F = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
LW, TICK, MARGIN = 16, 15, 22
LBL = LW/2 + TICK + 20   # label offset from line centre at a stub station

try:  # measure with the real font when available
    from fontTools.ttLib import TTFont
    _f = TTFont(os.path.expanduser("~/.fonts/AtkinsonHyperlegibleNext-700.ttf"))
    _cmap, _hm, _upm = _f.getBestCmap(), _f["hmtx"].metrics, _f["head"].unitsPerEm
    def tw(t, s): return sum(_hm[_cmap.get(ord(ch), "space")][0] for ch in t) * s / _upm
except Exception:
    def tw(t, s): return len(t) * s * 0.57
def slug(s): return s.lower().replace(' & ', '-').replace(' ', '-')

def head(line):
    c = COL[line]
    o = ['<defs><style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style>',
     '<radialGradient id="wash-tr" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="#f4a340" stop-opacity="0.30"/><stop offset="0.45" stop-color="#e8507a" stop-opacity="0.14"/><stop offset="1" stop-color="#e8507a" stop-opacity="0"/></radialGradient>',
     f'<radialGradient id="wash-bl" cx="0" cy="1" r="0.5"><stop offset="0" stop-color="{c}" stop-opacity="0.10"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>',
     f'<g id="warm-wash"><rect width="{W}" height="{H}" fill="url(#wash-tr)"/><rect width="{W}" height="{H}" fill="url(#wash-bl)"/></g>']
    t = f"{line} line"
    hw = tw(t, 52) + 60
    o.append(f'<g id="line-heading"><rect x="{(W-hw)/2:.0f}" y="60" width="{hw:.0f}" height="92" fill="{c}"/>'
             f'<text x="{W/2:.0f}" y="124" text-anchor="middle" font-family="{F}" font-size="52" font-weight="700" fill="#ffffff">{e(t)}</text></g>')
    return o

import re as _re
_LOGO_PATH = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo-slnt-light.svg")
_logo = open(_LOGO_PATH).read()
_LOGO_VB = _re.search(r'viewBox="([^"]+)"', _logo).group(1)
_LOGO_BODY = _logo[_logo.index(">") + 1 : _logo.rindex("</svg>")]

def foot(path=""):
    lh = 72; vb = [float(v) for v in _LOGO_VB.split()]; lw_ = lh * vb[2] / vb[3]
    x, y = 60, 1216
    wx = x + lw_ + 14
    o = [f'<g id="branding">',
         f'<svg id="logo" x="{x}" y="{y}" width="{lw_:.1f}" height="{lh}" viewBox="{_LOGO_VB}">{_LOGO_BODY}</svg>',
         f'<g id="wordmark" font-family="{F}" font-size="25" font-weight="700" fill="{SOLENT}">']
    for i, word in enumerate(["the", "solent", "metropolitan"]):
        o.append(f'<text x="{wx:.1f}" y="{y + 20 + i*24}">{word}</text>')
    o += ['</g>',
          f'<text x="{x}" y="{y+lh+38}" font-family="{F}" font-size="24" font-weight="400" fill="#444">The broader perspective, for a distinct region.</text>',
          f'<text x="{W-60}" y="{y+lh+38}" text-anchor="end" font-family="{F}" font-size="22" font-weight="700" fill="{SOLENT}">thesolentmetropolitan.com{path}</text>',
          '</g>']
    return o

def current(x, y, line, side="R"):
    bw = tw(line, 46) + 44
    bx = x + 44 if side == "R" else x - 44 - bw
    return [f'<circle cx="{x}" cy="{y}" r="20" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>',
            f'<rect x="{bx:.0f}" y="{y-38}" width="{bw:.0f}" height="76" fill="{SOLENT}"/>',
            f'<text x="{bx+22:.0f}" y="{y+16}" font-family="{F}" font-size="46" font-weight="700" fill="#ffffff">{e(line)}</text>']

def circ(x, y, r): return f'<circle cx="{x}" cy="{y:.1f}" r="{r:.0f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>'

def subs_of(sub): return sub if isinstance(sub, list) else [sub]
def cw(blocks, sub, f): return sum(tw(b + ' line', f) + 22 for b in blocks) + sum(tw(x, f) + 24 for x in subs_of(sub))

def callout(x, y, blocks, sub, f, h, cid):
    """Solid line-colour block(s) joined, with no gap, to one or more outline boxes holding station names."""
    sw = 2.5; oc = COL[blocks[0]] if len(blocks) == 1 else SOLENT
    o = [f'<g id="callout-{cid}">']
    bx = x
    for b in blocks:
        bw = tw(b + ' line', f) + 22
        o.append(f'<rect x="{bx-sw/2:.1f}" y="{y-h/2-sw/2:.1f}" width="{bw+sw/2:.1f}" height="{h+sw:.1f}" fill="{COL[b]}"/>')
        o.append(f'<text x="{bx+bw/2:.1f}" y="{y+f*0.36:.1f}" text-anchor="middle" font-family="{F}" font-size="{f:.0f}" font-weight="700" fill="#ffffff">{e(b)} line</text>')
        bx += bw
    for x2 in subs_of(sub):
        ow = tw(x2, f) + 24
        o.append(f'<rect x="{bx:.1f}" y="{y-h/2:.1f}" width="{ow:.1f}" height="{h:.1f}" fill="#ffffff" stroke="{oc}" stroke-width="{sw}"/>')
        o.append(f'<text x="{bx+12:.1f}" y="{y+f*0.36:.1f}" font-family="{F}" font-size="{f:.0f}" font-weight="700" fill="{oc}">{e(x2)}</text>')
        bx += ow
    return o + ['</g>']

def left_callout(x_end, y, blocks, sub, f, h, cid):
    """Right-aligned so it ends at x_end; shrinks the text if needed to stay inside the page."""
    while f > 13 and x_end - cw(blocks, sub, f) < MARGIN: f -= 1
    return callout(x_end - cw(blocks, sub, f), y, blocks, sub, f, h, cid)

def corridor_svg(x_line, y_first, y_last, s_, colour, cid, name=None, f=17, h=30):
    R, tail, fade = s_*0.42, 70, 120
    y_in, y_out = y_first - s_*0.8, y_last + s_*0.12 + R
    x0 = x_line + R
    o = [f'<g id="{cid}">',
         f'<linearGradient id="{cid}-fade" gradientUnits="userSpaceOnUse" x1="{x0+fade:.1f}" y1="0" x2="{x0:.1f}" y2="0">'
         f'<stop offset="0" stop-color="{colour}" stop-opacity="0"/><stop offset="1" stop-color="{colour}"/></linearGradient>',
         f'<line x1="{x0+fade:.1f}" y1="{y_in:.1f}" x2="{x0:.1f}" y2="{y_in:.1f}" stroke="url(#{cid}-fade)" stroke-width="{LW}"/>',
         f'<path d="M{x0:.1f},{y_in:.1f} A{R:.1f},{R:.1f} 0 0 0 {x_line},{y_in+R:.1f} V{y_out-R:.1f} '
         f'A{R:.1f},{R:.1f} 0 0 0 {x0:.1f},{y_out:.1f} H{x0+tail:.1f}" fill="none" stroke="{colour}" stroke-width="{LW}" stroke-linecap="butt"/>',
         f'<path d="M{x0+tail:.1f},{y_out-18:.1f} L{x0+tail+24:.1f},{y_out:.1f} L{x0+tail:.1f},{y_out+18:.1f} Z" fill="{colour}"/>']
    if name:
        nx = x0 + tail + 24 + 12; nw = tw(name, f) + 24
        o += [f'<rect x="{nx:.1f}" y="{y_out-h/2:.1f}" width="{nw:.1f}" height="{h:.1f}" fill="{colour}"/>',
              f'<text x="{nx+12:.1f}" y="{y_out+f*0.36:.1f}" font-family="{F}" font-size="{f:.0f}" font-weight="700" fill="#ffffff">{e(name)}</text>']
    return o + ['</g>']

BOAT = (  # 48 x 30 river-boat symbol, drawn in Solent blue
    '<path d="M2,16 H46 L40,24 H8 Z"/>'
    '<rect x="10" y="8" width="26" height="8"/><rect x="15" y="3" width="15" height="5"/>'
    '<g fill="#ffffff"><rect x="13" y="10" width="4" height="4"/><rect x="19.5" y="10" width="4" height="4"/>'
    '<rect x="26" y="10" width="4" height="4"/></g>'
    '<path d="M0,28.5 q3,-3 6,0 t6,0 t6,0 t6,0 t6,0 t6,0 t6,0 t6,0" fill="none" stroke="#2c4f6e" stroke-width="2"/>')

def boat(x_right, y, scale=1.0):
    return [f'<g id="icon-boat" fill="{SOLENT}" transform="translate({x_right-48*scale:.1f},{y-15*scale:.1f}) scale({scale})">{BOAT}</g>']

def unpack(v): return (v[0], v[1], v[2] if len(v) > 2 else None)

# ── Single trunk, labels to the right (Living) ──
def simple(line, stations, inter, fname, LX=170, fs_cap=40, cfs=21):
    c = COL[line]; n = len(stations)
    TOP_Y, Y0, Y1 = 275, 385, 1190
    step = (Y1 - Y0) / (n - 1); fs = min(fs_cap, step*0.72); h = min(cfs + 16, step*0.75); cr = min(17, step*0.36)
    ys = [Y0 + i*step for i in range(n)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt"><line x1="{LX}" y1="{TOP_Y}" x2="{LX}" y2="{Y1}"/>')
    for i, (st, y) in enumerate(zip(stations, ys)):
        if st in inter: continue
        if i == n-1: o.append(f'<line x1="{LX-TICK}" y1="{y:.1f}" x2="{LX+TICK}" y2="{y:.1f}"/>')
        else: o.append(f'<line x1="{LX}" y1="{y:.1f}" x2="{LX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')
    o += current(LX, TOP_Y, line)
    for st, y in zip(stations, ys):
        tx = LX + (cr + 20 if st in inter else LBL)
        o.append(f'<text x="{tx}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in inter:
            o.append(circ(LX, y, cr))
            b, sub, side = unpack(inter[st])
            if side == "L": o += left_callout(LX - cr - 12, y, b, sub, cfs, h, slug(st))
            else: o += callout(tx + tw(st, fs) + 16, y, b, sub, cfs, h, slug(st))
    o += foot('/' + line.lower()) + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

# ── Trunk (labels left) with branches to the right (Culture, Sectors) ──
def branched(line, trunk, branches, inter, fname, TX, cfs=17, corridor=None, branch_callouts=None, GAP=0, icons=(), BOFF=95):
    c = COL[line]; BX = TX + BOFF; TOP_Y = 260
    n = len(trunk); Y0, Y1 = 345, 1200
    s = (Y1 - Y0) / (n - 1); fs = min(34, s*0.73); r = s*0.8; cr = min(17, s*0.42); h = min(cfs + 16, s*0.76)
    ty = {st: Y0 + i*s for i, st in enumerate(trunk)}
    bpos = {}
    for j, sts in branches.items():
        for k, st in enumerate(sts): bpos[st] = ty[j] + s*(k+1)
    cor = set(); CX = TX + LW + GAP
    if corridor:
        i0, i1 = trunk.index(corridor["from"]), trunk.index(corridor["to"])
        cor = set(trunk[i0:i1+1])
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt" fill="none">')
    o.append(f'<line x1="{TX}" y1="{TOP_Y}" x2="{TX}" y2="{Y1 + (LW/2 if trunk[-1] in cor else 0)}"/>')
    for i, st in enumerate(trunk):
        if st in branches or (st in inter and st not in cor): continue
        y = ty[st]
        if i == n-1 and st not in cor: o.append(f'<line x1="{TX-TICK}" y1="{y:.1f}" x2="{TX+TICK}" y2="{y:.1f}"/>')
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
    if corridor:
        o += corridor_svg(CX, ty[corridor["from"]], ty[corridor["to"]], s, COL[corridor["line"]], "shared-" + corridor["line"].lower(),
                          name=corridor["line"] + " line", f=cfs + 2, h=h + 2)
        EDGE, GREY = 1.6, "#d6d3ce"
        o.append('<g id="bridging-stubs">')
        for st in trunk:
            specs = inter.get(st) if isinstance(inter.get(st), list) else [inter.get(st)]
            if st in cor and st in inter and any(sp and sp[0] == [corridor["line"]] for sp in specs):
                y = ty[st]; x0 = CX - LW/2 - TICK
                o.append(f'<rect x="{x0-EDGE:.1f}" y="{y-LW/2-EDGE:.1f}" width="{TICK+EDGE:.1f}" height="{LW+2*EDGE:.1f}" fill="{GREY}"/>')
                o.append(f'<rect x="{x0:.1f}" y="{y-LW/2:.1f}" width="{TICK+LW/2:.1f}" height="{LW}" fill="{COL[corridor["line"]]}"/>')
        o.append('</g>')
    o += current(TX, TOP_Y, line, "L")
    busy = list(bpos.values())
    for st in trunk:
        y = ty[st]; lw = tw(st, fs)
        off = cr + 20 if (st in branches or st in inter) and st not in cor else LBL
        if st in icons: o += boat(TX - off - lw - 14, y, fs / 34)
        o.append(f'<text x="{TX-off}" y="{y+fs*0.35:.1f}" text-anchor="end" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if (st in branches or st in inter) and st not in cor: o.append(circ(TX, y, cr))
        for k, spec in enumerate(inter[st] if isinstance(inter.get(st), list) else ([inter[st]] if st in inter else [])):
            b, sub, side = unpack(spec); cid = slug(st) + (f"-{k}" if k else "")
            right_free = not any(abs(by - y) < s*0.7 for by in busy) and st not in branches
            if st in cor and side != "L":
                o += callout(CX + LW/2 + 12, y, b, sub, cfs, h, cid)     # beside the parallel line
            elif side == "R" or (side is None and right_free):
                o += callout(TX + cr + 12, y, b, sub, cfs, h, cid)       # beside the circle
            else:
                o += left_callout(TX - off - lw - 14, y, b, sub, cfs, h, cid)
    for st, y in bpos.items():
        boff = cr + 20 if st in inter else LBL
        o.append(f'<text x="{BX+boff}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in inter:
            o.append(circ(BX, y, cr))
            b, sub, _ = unpack(inter[st]); o += callout(BX + boff + tw(st, fs) + 14, y, b, sub, cfs, h, slug(st))
    for j, (b, sub) in (branch_callouts or {}).items():   # one callout for a whole branch, on the junction row
        o += callout(BX + LBL, ty[j], b, sub, cfs, h, "branch-" + slug(j))
    o += foot('/' + line.lower()) + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

# ── Culture ── ("L" / "R" forces a side; otherwise right when free)
branched("Culture",
  ["Active & Outdoor", "Art & Design", "Community", "Dance", "Faith", "Food & Drink", "Games",
   "Heritage & History", "Maritime & Marine", "Music", "Photography", "Radio & Podcast",
   "Science & Nature", "Screen", "Sport", "Stage", "Style", "Technology", "Volunteering", "Writing"],
  {"Community": ["Identity & Belonging", "Language"]},
  {"Active & Outdoor": [(["Living"], "Wellbeing", "L"), (["Sectors"], "Sport & Fitness", "R")],
   "Art & Design": (["Sectors"], "Arts & Culture"),
   "Community": (["Living"], "Community", "L"),
   "Dance": (["Living"], "Wellbeing", "L"),
   "Food & Drink": (["Sectors"], "Hospitality"),
   "Heritage & History": (["Sectors"], "Tourism"),
   "Maritime & Marine": (["Sectors"], "Maritime & Marine"),
   "Music": (["Sectors"], "Arts & Culture", "L"),
   "Photography": (["Sectors"], "Arts & Culture", "L"),
   "Radio & Podcast": (["Sectors"], "Media & Publishing"),
   "Science & Nature": (["Sectors"], ["Science", "Environment"]),
   "Screen": (["Sectors"], "Media & Publishing"),
   "Sport": (["Sectors"], "Sport & Fitness"),
   "Stage": (["Sectors"], "Arts & Culture", "L"),
   "Style": (["Sectors"], "Design", "L"),
   "Technology": (["Sectors"], "Technology"),
   "Volunteering": (["Sectors"], "Non-profit")},
  "tube-strip-culture.svg", TX=600,
  corridor={"line": "Sectors", "from": "Heritage & History", "to": "Writing"},
  branch_callouts={"Community": (["Sectors", "Living"], "All stations")}, icons=("Maritime & Marine",))

# ── Sectors ──
branched("Sectors",
  ["Arts & Culture", "Business Community", "Consulting", "Creative", "Design", "Engineering",
   "Environment", "Farming", "Hospitality", "Lifestyle", "Logistics", "Maritime & Marine",
   "Marketing & Advertising", "Media & Publishing", "Non-profit", "Property", "Public Sector",
   "Retail", "Science", "Sport & Fitness", "Technology", "Tourism", "Trades", "Transport",
   "Workspace & Venues"],
  {"Consulting": ["Finance", "Legal"],
   "Engineering": ["Construction", "Manufacturing", "Utilities"],
   "Public Sector": ["Defence & Military", "Democracy", "Education", "Health & Care", "Regional Development"]},
  {"Arts & Culture": (["Culture"], "Art & Design"),
   "Creative": (["Culture"], "Art & Design", "L"),
   "Environment": (["Culture"], "Science & Nature", "L"),
   "Farming": (["Living"], "Countryside & Rural Life", "L"),
   "Hospitality": (["Culture"], "Food & Drink", "L"),
   "Maritime & Marine": (["Culture"], "Maritime & Marine"),
   "Media & Publishing": (["Culture"], ["Radio & Podcast", "Screen"]),
   "Property": (["Living"], "Housing"),
   "Science": (["Culture"], "Science & Nature", "L"),
   "Sport & Fitness": (["Culture"], ["Sport", "Active & Outdoor"], "L"),
   "Technology": (["Culture"], "Technology", "L"),
   "Tourism": (["Culture"], "Heritage & History", "L"),
   "Transport": (["Living"], "Transport"),
   "Education": (["Living"], "Learning & Skills"),
   "Health & Care": (["Living"], "Mental Health")},
  "tube-strip-sectors.svg", TX=600, cfs=16, BOFF=82,
  branch_callouts={"Consulting": (["Culture", "Living"], "All stations")}, icons=("Maritime & Marine",))

# ── Living ── (Culture connections on the left of the line, Sectors on the right)
simple("Living",
  ["Advice", "Community", "Countryside & Rural Life", "Disability", "Family", "Home & Garden", "Housing",
   "Learning & Skills", "Mental Health", "Outreach", "Transport", "Wellbeing", "Work & Career"],
  {"Advice": (["Culture", "Sectors"], "All stations"),
   "Community": (["Culture"], "Community", "L"),
   "Countryside & Rural Life": (["Sectors"], "Farming"),
   "Disability": (["Culture", "Sectors"], "All stations"),
   "Family": (["Culture", "Sectors"], "All stations"),
   "Home & Garden": (["Sectors"], "Property"),
   "Housing": (["Sectors"], "Property"),
   "Learning & Skills": (["Sectors"], "Education"),
   "Mental Health": (["Sectors"], "Health & Care"),
   "Outreach": (["Culture"], "Volunteering", "L"),
   "Transport": (["Sectors"], "Transport"),
   "Wellbeing": (["Culture"], "Dance", "L"),
   "Work & Career": (["Sectors"], "Business Community")},
  "tube-strip-living.svg", LX=390, fs_cap=34, cfs=19)
def status_page(fname):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    o += head("Culture")[:-1]          # background + warm wash only
    hw = tw("Line status", 52) + 60
    o.append(f'<g id="heading"><rect x="{(W-hw)/2:.0f}" y="60" width="{hw:.0f}" height="92" fill="{SOLENT}"/>'
             f'<text x="{W/2:.0f}" y="124" text-anchor="middle" font-family="{F}" font-size="52" font-weight="700" fill="#ffffff">Line status</text></g>')
    o.append(f'<text x="{W/2:.0f}" y="232" text-anchor="middle" font-family="{F}" font-size="32" font-weight="400" fill="#444">Across the Greater Solent network</text>')
    X0, X1, NAMEW, Y, RH = 120, 1080, 430, 320, 245
    o.append(f'<g id="status-board"><rect x="{X0}" y="{Y}" width="{X1-X0}" height="{RH*3}" fill="#fdf8ec"/>')
    for i, ln in enumerate(["Culture", "Sectors", "Living"]):
        y = Y + i*RH
        o.append(f'<g id="status-{ln.lower()}"><rect x="{X0}" y="{y}" width="{NAMEW}" height="{RH}" fill="{COL[ln]}"/>'
                 f'<text x="{X0+36}" y="{y+RH/2+19}" font-family="{F}" font-size="54" font-weight="700" fill="#ffffff">{ln} line</text>'
                 f'<text x="{X0+NAMEW+44}" y="{y+RH/2+15}" font-family="{F}" font-size="50" font-weight="400" fill="{SOLENT}">Good service</text>'
                 f'<path d="M{X1-70},{y+RH/2-18} l18,18 l-18,18" fill="none" stroke="{SOLENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')
        if i: o.append(f'<line x1="{X0+NAMEW}" y1="{y}" x2="{X1}" y2="{y}" stroke="#e4ddc9" stroke-width="2"/>')
    o.append('</g>')
    o.append(f'<text x="{W/2:.0f}" y="{Y + RH*3 + 100}" text-anchor="middle" font-family="{F}" font-size="34" font-weight="700" fill="{SOLENT}">Change here for everything happening in the Solent</text>')
    o += foot() + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

status_page("line-status.svg")
open(f"{OUT}/icon-boat.svg", "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 30" width="96" height="60"><g fill="{SOLENT}">{BOAT}</g></svg>')
print("ok")
