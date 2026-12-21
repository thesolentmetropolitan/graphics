from xml.sax.saxutils import escape

W, H = 1080, 1350
SOLENT = "#2c4f6e"
COL = {"Culture": "#7C3AED", "Sectors": "#2563EB", "Living": "#059669"}
FONT = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"

LINES = {
  "Culture": ["Art & Design", "Community", "Dance", "Faith", "Festivals", "Food & Drink",
              "Games", "Heritage & History", "Music", "Photography", "Radio & Podcast",
              "Screen", "Stage", "Technology", "Workshops", "Writing"],
  "Sectors": ["Arts & Culture", "Defence & Military", "Education", "Engineering", "Finance",
              "Health & Care", "Hospitality", "Maritime", "Non-profit", "Public Sector",
              "Regional Development", "Retail", "Technology", "Tourism"],
  "Living":  ["Advice", "Community", "Disability", "Education", "Family", "Health & Fitness",
              "Home & Garden", "Housing", "Mental Health", "Outreach", "Transport",
              "Wellbeing", "Work"],
}
# (line, station) -> connecting line
INTERCHANGES = {
  ("Culture", "Technology"): "Sectors", ("Sectors", "Technology"): "Culture",
  ("Culture", "Community"): "Living",   ("Living", "Community"): "Culture",
  ("Culture", "Art & Design"): "Sectors", ("Sectors", "Arts & Culture"): "Culture",
  ("Living", "Wellbeing"): "Culture",   ("Culture", "Dance"): "Living",
}

LX, LW, TICK = 180, 16, 30
TOP_Y, Y0, Y1 = 230, 350, 1180

def est(text, size):  # rough text width for Atkinson Hyperlegible bold
    return len(text) * size * 0.60

def build(line, theme):
    dark = theme == "dark"
    bg = SOLENT if dark else "#ffffff"
    txt = "#ffffff" if dark else SOLENT
    sub = "rgba(255,255,255,0.75)" if dark else "#444444"
    c = COL[line]
    stations = LINES[line]
    n = len(stations)
    step = (Y1 - Y0) / (n - 1)
    ys = [Y0 + i * step for i in range(n)]
    fs = 40 if n <= 14 else 37

    shapes = []  # (x1,y1,x2,y2) segments drawn in line colour
    shapes.append((LX, TOP_Y, LX, Y1))  # the trunk
    for i, (s, y) in enumerate(zip(stations, ys)):
        last = i == n - 1
        if (line, s) in INTERCHANGES:
            continue
        if last:
            shapes.append((LX - TICK, y, LX + TICK, y))           # terminus: both sides
        else:
            shapes.append((LX, y, LX + LW / 2 + TICK, y))        # one-sided tick toward label

    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    o.append('<defs><style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="{bg}"/>')

    # Branding strap
    o.append(f'<text x="{LX - 60}" y="110" font-family="{FONT}" font-size="30" font-weight="700" fill="{txt}">The Solent Metropolitan</text>')
    o.append(f'<text x="{LX - 60}" y="148" font-family="{FONT}" font-size="22" font-weight="400" fill="{sub}">Connecting the Greater Solent</text>')

    # Optional white casing on dark backgrounds — delete group "casing" in Inkscape if unwanted
    if dark:
        o.append('<g id="casing" stroke="#ffffff" stroke-linecap="butt">')
        for (x1, y1, x2, y2) in shapes:
            if y1 == y2:   # tick: extend casing a little beyond the end
                ex = 3 if x2 > x1 else -3
                o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2 + 2}" y2="{y2}" stroke-width="{LW + 4}"/>' if x1 == LX else
                         f'<line x1="{x1 - 2}" y1="{y1}" x2="{x2 + 2}" y2="{y2}" stroke-width="{LW + 4}"/>')
            else:
                o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2 + 2}" stroke-width="{LW + 4}"/>')
        o.append('</g>')

    # Line and station ticks — same thickness as the line, square ends
    o.append(f'<g id="line-{line.lower()}" stroke="{c}" stroke-width="{LW}" stroke-linecap="butt">')
    for (x1, y1, x2, y2) in shapes:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    o.append('</g>')

    # Current (top) station: circle + block-out label
    tfs = 50
    bw = est(line, tfs) + 44
    blk_fill, blk_txt = ("#ffffff", SOLENT) if dark else (SOLENT, "#ffffff")
    o.append(f'<circle cx="{LX}" cy="{TOP_Y}" r="20" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>')
    o.append(f'<rect x="{LX + 44}" y="{TOP_Y - 40}" width="{bw:.0f}" height="80" fill="{blk_fill}"/>')
    o.append(f'<text x="{LX + 66}" y="{TOP_Y + 17}" font-family="{FONT}" font-size="{tfs}" font-weight="700" fill="{blk_txt}">{escape(line)}</text>')

    # Stations
    for i, (s, y) in enumerate(zip(stations, ys)):
        tx = LX + 58
        o.append(f'<text x="{tx}" y="{y + fs * 0.35:.1f}" font-family="{FONT}" font-size="{fs}" font-weight="700" fill="{txt}">{escape(s)}</text>')
        if (line, s) in INTERCHANGES:
            other = INTERCHANGES[(line, s)]
            o.append(f'<circle cx="{LX}" cy="{y:.1f}" r="16" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>')
            bx = tx + est(s, fs) + 26
            bfs = 24
            bwid = est(other, bfs) + 22
            o.append(f'<g id="badge-{other.lower()}-{escape(s).lower().replace(" ", "-").replace("&amp;", "and")}">')
            o.append(f'<rect x="{bx:.0f}" y="{y - 18:.1f}" width="{bwid:.0f}" height="36" rx="3" fill="{COL[other]}"' + (' stroke="#ffffff" stroke-width="2"' if dark else '') + '/>')
            o.append(f'<text x="{bx + bwid / 2:.0f}" y="{y + 8:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{bfs}" font-weight="700" fill="#ffffff">{other}</text>')
            o.append('</g>')

    o.append(f'<text x="{LX - 60}" y="{H - 60}" font-family="{FONT}" font-size="24" font-weight="700" fill="{txt}">thesolentmetropolitan.com</text>')
    o.append('</svg>')
    return "\n".join(o)

for line in LINES:
    for theme in ("dark", "light"):
        path = f"/mnt/user-data/outputs/tube-strips/tube-strip-{line.lower()}-{theme}.svg"
        open(path, "w").write(build(line, theme))
        print(path)
