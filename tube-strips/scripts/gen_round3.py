from xml.sax.saxutils import escape as e
W, H = 1080, 1350
SOLENT, BG = "#2c4f6e", "#faf9f7"
COL = {"Culture": "#7C3AED", "Sectors": "#2563EB", "Living": "#059669"}
F = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"
OUT = "/mnt/user-data/outputs/tube-strips-v3"
LW, TICK = 16, 30

def tw(t, s): return len(t) * s * 0.6

def head(line):
    c = COL[line]
    o = ['<defs><style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style>',
     '<radialGradient id="wash-tr" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="#f4a340" stop-opacity="0.30"/><stop offset="0.45" stop-color="#e8507a" stop-opacity="0.14"/><stop offset="1" stop-color="#e8507a" stop-opacity="0"/></radialGradient>',
     f'<radialGradient id="wash-bl" cx="0" cy="1" r="0.5"><stop offset="0" stop-color="{c}" stop-opacity="0.10"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>',
     f'<g id="warm-wash"><rect width="{W}" height="{H}" fill="url(#wash-tr)"/><rect width="{W}" height="{H}" fill="url(#wash-bl)"/></g>']
    t = f"{line} line"
    o.append(f'<g id="line-heading"><rect x="60" y="70" width="{tw(t,52)+60:.0f}" height="92" fill="{c}"/>'
             f'<text x="90" y="134" font-family="{F}" font-size="52" font-weight="700" fill="#ffffff">{e(t)}</text></g>')
    return o

def foot():
    return [f'<g id="branding"><text x="60" y="1272" font-family="{F}" font-size="26" font-weight="700" fill="{SOLENT}">The Solent Metropolitan</text>'
            f'<text x="60" y="1306" font-family="{F}" font-size="21" font-weight="400" fill="#444">Connecting the Greater Solent · thesolentmetropolitan.com</text></g>']

def current(x, y, line):
    return [f'<circle cx="{x}" cy="{y}" r="20" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>',
            f'<rect x="{x+44}" y="{y-38}" width="{tw(line,46)+44:.0f}" height="76" fill="{SOLENT}"/>',
            f'<text x="{x+66}" y="{y+16}" font-family="{F}" font-size="46" font-weight="700" fill="#ffffff">{e(line)}</text>']

def callout(x, y, blocks, sub, cfs, cid):
    """Solid block(s) in line colour, joined with no gap to an outline box holding the sub-term."""
    h, sw = cfs + 16, 2.5
    bws = [len(b)*cfs*0.55 + 22 for b in blocks]
    ow = len(sub)*cfs*0.55 + 24
    total = sum(bws) + ow
    oc = COL[blocks[0]] if len(blocks) == 1 else SOLENT
    o = [f'<g id="callout-{cid}">',
         f'<rect x="{x:.1f}" y="{y-h/2:.1f}" width="{total:.1f}" height="{h:.1f}" fill="#ffffff" stroke="{oc}" stroke-width="{sw}"/>']
    bx = x - sw/2
    for b, bw in zip(blocks, bws):
        o.append(f'<rect x="{bx:.1f}" y="{y-h/2-sw/2:.1f}" width="{bw+ (sw/2 if bx < x else 0):.1f}" height="{h+sw:.1f}" fill="{COL[b]}"/>')
        tx = bx + (sw/2 if bx < x else 0) + bw/2
        o.append(f'<text x="{tx:.1f}" y="{y+cfs*0.36:.1f}" text-anchor="middle" font-family="{F}" font-size="{cfs:.0f}" font-weight="700" fill="#ffffff">{e(b)}</text>')
        bx += bw + (sw/2 if bx < x else 0)
    o.append(f'<text x="{bx+12:.1f}" y="{y+cfs*0.36:.1f}" font-family="{F}" font-size="{cfs:.0f}" font-weight="700" fill="{oc}">{e(sub)}</text>')
    o.append('</g>')
    return o

def slug(s): return s.lower().replace(' & ', '-').replace(' ', '-')

# ── Single-trunk strips (Culture, Living) ──
def simple(line, stations, inter, fname):
    c = COL[line]; n = len(stations)
    LX, TOP_Y, Y0, Y1 = 170, 285, 395, 1190
    step = (Y1 - Y0) / (n - 1); fs = min(40, step * 0.72); cfs = max(17, min(24, fs * 0.6))
    ys = [Y0 + i*step for i in range(n)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt"><line x1="{LX}" y1="{TOP_Y}" x2="{LX}" y2="{Y1}"/>')
    for i, (s, y) in enumerate(zip(stations, ys)):
        if s in inter: continue
        if i == n-1: o.append(f'<line x1="{LX-TICK}" y1="{y:.1f}" x2="{LX+TICK}" y2="{y:.1f}"/>')
        else: o.append(f'<line x1="{LX}" y1="{y:.1f}" x2="{LX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')
    o += current(LX, TOP_Y, line)
    tx = LX + 58
    for s, y in zip(stations, ys):
        o.append(f'<text x="{tx}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(s)}</text>')
        if s in inter:
            o.append(f'<circle cx="{LX}" cy="{y:.1f}" r="{min(17, step*0.36):.0f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>')
            blocks, sub = inter[s]
            o += callout(tx + tw(s, fs) + 20, y, blocks, sub, cfs, slug(s))
    o += foot() + ['</svg>']
    open(f"{OUT}/{fname}", "w").write("\n".join(o))

# ── Sectors: trunk + three branches ──
def sectors():
    line, c = "Sectors", COL["Sectors"]
    TX, BX, TOP_Y = 430, 525, 285
    trunk = ["Arts & Culture", "Property", "Consulting", "Business Community", "Creative", "Design",
             "Engineering", "Farming", "Hospitality", "Lifestyle", "Logistics", "Maritime & Marine",
             "Media & Publishing", "Public Sector", "Non-profit", "Retail", "Sport & Fitness",
             "Tourism", "Trades", "Transport", "Workspace & Venues"]
    branches = {
        "Consulting":   ["Finance", "Legal", "Marketing & Advertising"],
        "Engineering":  ["Utilities", "Technology", "Construction", "Manufacturing", "Science", "Environment"],
        "Public Sector":["Defence & Military", "Democracy", "Regional Development", "Education", "Health & Care"],
    }
    inter = {  # station -> (blocks, sub-term)
        "Arts & Culture": (["Culture"], "Art & Design"),
        "Property":       (["Living"], "Housing"),
        "Transport":      (["Living"], "Transport"),
        "Technology":     (["Culture"], "Technology"),
        "Education":      (["Living"], "Learning & Skills"),
        "Health & Care":  (["Living"], "Wellbeing"),
    }
    n = len(trunk); Y0, Y1 = 380, 1195
    s = (Y1 - Y0) / (n - 1); fs = min(34, s * 0.73); cfs = 18; r = s * 0.8
    ty = {st: Y0 + i*s for i, st in enumerate(trunk)}

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'] + head(line)
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt" fill="none">')
    o.append(f'<line x1="{TX}" y1="{TOP_Y}" x2="{TX}" y2="{Y1}"/>')
    for i, st in enumerate(trunk):
        y = ty[st]
        if st in inter or st in branches: continue
        if i == n-1: o.append(f'<line x1="{TX-TICK}" y1="{y:.1f}" x2="{TX+TICK}" y2="{y:.1f}"/>')
        else: o.append(f'<line x1="{TX}" y1="{y:.1f}" x2="{TX-LW/2-TICK}" y2="{y:.1f}"/>')   # tick toward left-hand label
    bpos = {}
    for j, stations in branches.items():
        yj = ty[j]; ylast = yj + s*len(stations)
        o.append(f'<path id="branch-{slug(j)}" d="M{TX},{yj:.1f} H{BX-r:.1f} A{r:.1f},{r:.1f} 0 0 1 {BX},{yj+r:.1f} V{ylast:.1f}"/>')
        for k, st in enumerate(stations):
            y = yj + s*(k+1); bpos[st] = y
            if st in inter: continue
            if k == len(stations)-1: o.append(f'<line x1="{BX-TICK}" y1="{y:.1f}" x2="{BX+TICK}" y2="{y:.1f}"/>')
            else: o.append(f'<line x1="{BX}" y1="{y:.1f}" x2="{BX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')

    # Current station at top — block to the right (branch column is empty here)
    o += current(TX, TOP_Y, line)

    def circ(x, y): return f'<circle cx="{x}" cy="{y:.1f}" r="{min(17, s*0.4):.0f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>'
    # Trunk labels (right-aligned, left of track)
    for st in trunk:
        y = ty[st]
        o.append(f'<text x="{TX-58}" y="{y+fs*0.35:.1f}" text-anchor="end" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in branches or st in inter: o.append(circ(TX, y))
        if st in inter:  # trunk callouts sit in the free branch column
            b, sub = inter[st]; o += callout(BX + 40, y, b, sub, cfs, slug(st))
    # Branch labels (left of text at branch column)
    for st, y in bpos.items():
        o.append(f'<text x="{BX+58}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{SOLENT}">{e(st)}</text>')
        if st in inter:
            o.append(circ(BX, y))
            b, sub = inter[st]; o += callout(BX + 58 + tw(st, fs) + 14, y, b, sub, cfs, slug(st))
    o += foot() + ['</svg>']
    open(f"{OUT}/tube-strip-sectors.svg", "w").write("\n".join(o))

CULTURE = ["Art & Design","Community","Dance","Faith","Food & Drink","Games","Heritage & History",
 "Identity & Belonging","Language","Maritime & Marine","Music","Active & Outdoor","Photography",
 "Radio & Podcast","Science & Nature","Screen","Sport","Stage","Style","Technology","Writing","Volunteering"]
LIVING = ["Advice","Community","Countryside & Rural Life","Disability","Family","Home & Garden","Housing",
 "Learning & Skills","Mental Health","Outreach","Transport","Wellbeing","Work & Career"]

simple("Culture", CULTURE, {
  "Art & Design": (["Sectors"], "Arts & Culture"), "Community": (["Living"], "Community"),
  "Dance": (["Living"], "Wellbeing"), "Technology": (["Sectors"], "Technology")}, "tube-strip-culture.svg")
simple("Living", LIVING, {
  "Community": (["Culture"], "Community"), "Disability": (["Culture", "Sectors"], "All stations"),
  "Housing": (["Sectors"], "Property"), "Wellbeing": (["Culture"], "Dance")}, "tube-strip-living.svg")
sectors()
print("ok")
