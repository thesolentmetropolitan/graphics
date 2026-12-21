from xml.sax.saxutils import escape as e
W, H = 1080, 1350
SOLENT, BG, TXT = "#2c4f6e", "#faf9f7", "#2c4f6e"
COL = {"Culture": "#7C3AED", "Sectors": "#2563EB", "Living": "#059669"}
F = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"

CULTURE = ["Art & Design","Community","Dance","Faith","Food & Drink","Games","Heritage & History",
 "Identity & Belonging","Language","Maritime & Marine","Music","Active & Outdoor","Photography",
 "Radio & Podcast","Science & Nature","Screen","Sport","Stage","Style","Technology","Writing","Volunteering"]
SECTORS = ["Arts & Culture","Business Community","Construction","Consulting","Creative","Defence & Military",
 "Democracy","Design","Education","Engineering","Environment","Farming","Finance","Health & Care",
 "Hospitality","Legal","Lifestyle","Logistics","Manufacturing","Maritime & Marine","Marketing & Advertising",
 "Media & Publishing","Non-profit","Property","Public Sector","Regional Development","Retail","Science",
 "Sport & Fitness","Technology","Tourism","Trades","Transport","Utilities","Workspace & Venues"]
LIVING = ["Advice","Community","Countryside & Rural Life","Disability","Family","Home & Garden","Housing",
 "Learning & Skills","Mental Health","Outreach","Transport","Wellbeing","Work & Career"]

# station -> list of (connecting station text, line)
STRIPS = [
 ("culture", "Culture", CULTURE, {
   "Art & Design": [("Arts & Culture","Sectors")], "Community": [("Community","Living")],
   "Dance": [("Wellbeing","Living")], "Technology": [("Technology","Sectors")]}, None),
 ("sectors-1", "Sectors", SECTORS[:18], {
   "Arts & Culture": [("Art & Design","Culture")], "Education": [("Learning & Skills","Living")],
   "Health & Care": [("Wellbeing","Living")]}, "continues"),
 ("sectors-2", "Sectors", SECTORS[18:], {
   "Maritime & Marine": [("Maritime & Marine","Culture")], "Property": [("Housing","Living")],
   "Technology": [("Technology","Culture")], "Transport": [("Transport","Living")]}, "continued"),
 ("living", "Living", LIVING, {
   "Community": [("Community","Culture")], "Disability": [("All lines","Culture"),("All lines","Sectors")],
   "Housing": [("Property","Sectors")], "Wellbeing": [("Dance","Culture")]}, None),
]

def tw(t, s): return len(t) * s * 0.6

def build(slug, line, stations, inter, cont):
    c = COL[line]; n = len(stations)
    LX, LW, TICK = 170, 16, 30
    TOP_Y = 285
    Y0 = 395 if cont != "continued" else 470
    Y1 = 1185
    step = (Y1 - Y0) / (n - 1)
    fs = min(40, max(28, step * 0.72))
    ys = [Y0 + i * step for i in range(n)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
     '<defs><style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style>',
     '<radialGradient id="wash-tr" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="#f4a340" stop-opacity="0.30"/><stop offset="0.45" stop-color="#e8507a" stop-opacity="0.14"/><stop offset="1" stop-color="#e8507a" stop-opacity="0"/></radialGradient>',
     '<radialGradient id="wash-bl" cx="0" cy="1" r="0.5"><stop offset="0" stop-color="' + c + '" stop-opacity="0.10"/><stop offset="1" stop-color="' + c + '" stop-opacity="0"/></radialGradient>',
     '</defs>',
     f'<rect width="{W}" height="{H}" fill="{BG}"/>',
     f'<g id="warm-wash"><rect width="{W}" height="{H}" fill="url(#wash-tr)"/><rect width="{W}" height="{H}" fill="url(#wash-bl)"/></g>']

    # Line heading block
    head = f"{line} line"
    o.append(f'<g id="line-heading"><rect x="60" y="70" width="{tw(head,52)+60:.0f}" height="92" fill="{c}"/>'
             f'<text x="90" y="134" font-family="{F}" font-size="52" font-weight="700" fill="#ffffff">{e(head)}</text></g>')

    # Track
    end_y = Y1 + (40 if cont == "continues" else 0)
    o.append(f'<g id="track" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt">')
    if cont == "continued":
        o.append(f'<line x1="{LX}" y1="{TOP_Y}" x2="{LX}" y2="{TOP_Y+60}"/>')
        o.append(f'<line x1="{LX}" y1="{TOP_Y+60}" x2="{LX}" y2="{Y0-50}" stroke-dasharray="10 9"/>')
        o.append(f'<line x1="{LX}" y1="{Y0-50}" x2="{LX}" y2="{end_y}"/>')
    else:
        o.append(f'<line x1="{LX}" y1="{TOP_Y}" x2="{LX}" y2="{end_y}"/>')
    for i, (s, y) in enumerate(zip(stations, ys)):
        if s in inter: continue
        if i == n - 1 and cont != "continues":
            o.append(f'<line x1="{LX-TICK}" y1="{y:.1f}" x2="{LX+TICK}" y2="{y:.1f}"/>')
        else:
            o.append(f'<line x1="{LX}" y1="{y:.1f}" x2="{LX+LW/2+TICK}" y2="{y:.1f}"/>')
    o.append('</g>')
    if cont == "continues":
        o.append(f'<path d="M{LX-20},{end_y} L{LX+20},{end_y} L{LX},{end_y+26} Z" fill="{c}"/>')
        o.append(f'<text x="{LX+40}" y="{end_y+22}" font-family="{F}" font-size="24" font-weight="400" fill="#444">continues to Workspace &amp; Venues</text>')
    if cont == "continued":
        o.append(f'<text x="{LX+40}" y="{(TOP_Y+60+Y0-50)/2+8:.0f}" font-family="{F}" font-size="24" font-weight="400" fill="#444">via Arts &amp; Culture … Logistics</text>')

    # Current station (top)
    o.append(f'<circle cx="{LX}" cy="{TOP_Y}" r="20" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>')
    o.append(f'<rect x="{LX+44}" y="{TOP_Y-38}" width="{tw(line,46)+44:.0f}" height="76" fill="{SOLENT}"/>')
    o.append(f'<text x="{LX+66}" y="{TOP_Y+16}" font-family="{F}" font-size="46" font-weight="700" fill="#ffffff">{e(line)}</text>')

    # Stations, interchanges, callouts
    tx = LX + 58
    for s, y in zip(stations, ys):
        o.append(f'<text x="{tx}" y="{y+fs*0.35:.1f}" font-family="{F}" font-size="{fs:.0f}" font-weight="700" fill="{TXT}">{e(s)}</text>')
        if s in inter:
            o.append(f'<circle cx="{LX}" cy="{y:.1f}" r="{min(17, step*0.36):.0f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>')
            x = tx + tw(s, fs) + 14
            cfs = max(18, fs * 0.6); ch = cfs + 14
            slug_s = s.lower().replace(' & ', '-').replace(' ', '-')
            o.append(f'<g id="callout-{slug_s}">')
            o.append(f'<line x1="{x:.0f}" y1="{y:.1f}" x2="{x+18:.0f}" y2="{y:.1f}" stroke="#1a1a1a" stroke-width="2"/>')
            x += 18
            for (st, ln) in inter[s]:
                lab = f"{st} · {ln}" if st != "All lines" else ln
                bw = tw(lab, cfs) + 22
                o.append(f'<rect x="{x:.0f}" y="{y-ch/2:.1f}" width="{bw:.0f}" height="{ch:.0f}" rx="4" fill="#ffffff" stroke="{COL[ln]}" stroke-width="2.5"/>')
                o.append(f'<text x="{x+11:.0f}" y="{y+cfs*0.36:.1f}" font-family="{F}" font-size="{cfs:.0f}" font-weight="700" fill="{COL[ln]}">{e(lab)}</text>')
                x += bw + 8
            o.append('</g>')

    # Branding footer
    o.append(f'<g id="branding"><text x="60" y="1272" font-family="{F}" font-size="26" font-weight="700" fill="{SOLENT}">The Solent Metropolitan</text>'
             f'<text x="60" y="1306" font-family="{F}" font-size="21" font-weight="400" fill="#444">Connecting the Greater Solent · thesolentmetropolitan.com</text></g>')
    o.append('</svg>')
    return "\n".join(o)

for slug, line, st, inter, cont in STRIPS:
    p = f"/mnt/user-data/outputs/tube-strips-v2/tube-strip-{slug}.svg"
    open(p, "w").write(build(slug, line, st, inter, cont)); print(p)
