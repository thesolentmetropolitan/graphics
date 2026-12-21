"""Dancing feet from 2026 into 2027 — sunrise, steeper split, years in one row.
Run: python3 gen_dance_v4.py <out_dir>
The split runs from 1/8 of the way along the top edge to 1/8 in from the bottom-right
corner. 2026 is the dark side (lower left), 2027 the sunrise side (upper right)."""
import sys, math, os

W, H = 1080, 1350
F = "'Atkinson Hyperlegible Next', 'Helvetica Neue', Arial, sans-serif"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
ICON = len(sys.argv) > 2 and sys.argv[2] == 'icon'
TURN = "#ffffff"
CULTURE, LAVENDER, WHITE, DEEP_PURPLE, NAVY = "#7C3AED", "#c4a7ff", "#ffffff", "#4c1d95", "#14284a"

TOP_X, BOT_X = W/4, W - W/4                 # where the split meets the top and bottom edges
def split_x(y): return TOP_X + (BOT_X - TOP_X) * y / H

# Feet: local frame, the split passes from his feet's midpoint (-160,-15) to hers (160,-100)
LOCAL_TILT = math.degrees(math.atan2(-85, 320))
SPLIT = math.degrees(math.atan2(H, BOT_X - TOP_X))
ANGLE = SPLIT - LOCAL_TILT
SCALE = 1.25                                # shoes about a quarter bigger
P = (0, -57.5)                              # a point on the split, local frame
FEET_Y = 695                                # where that point sits on the canvas
th = math.radians(ANGLE)
px, py = split_x(FEET_Y), FEET_Y
CX = px - SCALE * (P[0]*math.cos(th) - P[1]*math.sin(th))
CY = py - SCALE * (P[0]*math.sin(th) + P[1]*math.cos(th))

def style(side, ghost):
    stroke = LAVENDER if side == "26" else DEEP_PURPLE
    if ghost:
        return f'fill="none" stroke="{stroke}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round" opacity="0.6"'
    return f'fill="{CULTURE}" fill-opacity="{0.30 if side == "26" else 0.55}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"'

def mens(x, y, rot, side, ghost=False):
    sole = "M-18,-34 C20,-45 70,-47 98,-32 C123,-18 123,18 98,32 C70,47 20,45 -18,34 C-8,16 -8,-16 -18,-34 Z"
    return f'<g transform="translate({x},{y}) rotate({rot})" {style(side, ghost)}><path d="{sole}"/><rect x="-106" y="-29" width="62" height="58" rx="11"/></g>'

def womens(x, y, rot, side, ghost=False):
    sole = "M-8,-27 C30,-37 82,-33 110,-11 C120,-3 120,3 110,11 C82,33 30,37 -8,27 C0,12 0,-12 -8,-27 Z"
    return f'<g transform="translate({x},{y}) rotate({rot})" {style(side, ghost)}><path d="{sole}"/><ellipse cx="-100" cy="0" rx="10" ry="12"/></g>'

def step_arc(x1, y1, x2, y2, bend, stroke, marker):
    mx, my = (x1 + x2)/2, (y1 + y2)/2
    qx, qy = mx - (y2 - y1)*bend, my + (x2 - x1)*bend
    return (f'<path d="M{x1},{y1} Q{qx:.1f},{qy:.1f} {x2},{y2}" fill="none" stroke="{stroke}" stroke-width="4" '
            f'stroke-dasharray="1 11" stroke-linecap="round" marker-end="url(#{marker})"/>')

COUPLE = (f'<g id="dancing-couple" opacity="0.9">'
          f'<g id="man-dancing" transform="translate(690,58) scale(3)"><circle cx="33.9688" cy="8.0938" r="3" fill="none" stroke="{NAVY}" stroke-miterlimit="10" stroke-width="2"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-miterlimit="10" stroke-width="2" d="M12.875,12l4.6963,4.6006c0.7861,0.7695,2.3115,1.2231,3.3896,1.0073l6.0782-1.2158c1.0781-0.2158,2.8584-0.4609,3.955-0.5454 l9.0118-0.6934c1.0966-0.0845,2.8808,0.003,3.9638,0.1944L59,18"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-miterlimit="10" stroke-width="2" d="M29,20c0,0,0.4502,0.4502,1,1c0.5498,0.5498,1.1758,1.8823,1.3926,2.9609l1.2148,6.0782c0.2168,1.0781,0.0381,2.788-0.3945,3.7988 l-4.4258,10.3242c-0.4326,1.0108-0.5019,2.6914-0.1543,3.7354l2.7344,8.205C30.7148,57.1465,31.6748,58,32.5,58 c0.8252,0,1.3389-0.8857,1.1426-1.9678l-1.2852-7.0644c-0.1963-1.0821,0.0801-2.7549,0.6133-3.7158l3.0576-5.504 C36.5625,38.7871,37.4492,38,38,38c0.5498,0,1,0.9004,1,2v9c0,1.0996-0.0342,2.8994-0.0752,3.999l-0.4492,12.002 C38.4346,66.1006,39.1426,67,40.0508,67c0.9072,0,1.7705-0.8916,1.918-1.9824l1.7626-13.0352 c0.1475-1.0908,0.3331-2.8799,0.4112-3.9775l0.7148-10.0098c0.0781-1.0976-0.0136-2.8818-0.2051-3.9648L42,19"/></g>'
          f'<g id="woman-dancing" transform="translate(800,58) scale(3)"><circle cx="33.9193" cy="9.8664" r="2.8598" fill="none" stroke="{NAVY}" stroke-miterlimit="10" stroke-width="2"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M42.4987,33.8888,32.68,37.6065c-.9532.3813-2.5738.858-3.6224,1.144L14.7585,42.5636a1.8051,1.8051,0,0,1-2.2878-.9533c-.286-.7626.286-1.7159,1.3346-2.1925l10.7719-4.3851a22.5882,22.5882,0,0,0,3.3365-1.8112l6.3869-4.3851c.8579-.5719,2.1925-1.62,2.86-2.1925a3.2033,3.2033,0,0,0,.6673-2.9551l-.286-.858a6.0828,6.0828,0,0,0-1.62-2.3831,6.8574,6.8574,0,0,1-.9533-.572"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M38.6856,35.5093l2.0972,10.2c.1907,1.0486.4767,2.7645.572,3.8131l.7626,10.772c.0953,1.0486.7626,1.9065,1.5253,1.9065a1.81,1.81,0,0,0,1.5252-1.9065l.9533-12.3925c.0953-1.0486.0953-2.7645.0953-3.8131V33.6028c0-1.0486-.0953-2.7645-.0953-3.8131l-.6673-9.5327a6.6691,6.6691,0,0,0-1.43-3.2411l-2.4785-2.5738"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M55.5585,6.9112l-5.72,3.7178a22.0593,22.0593,0,0,1-3.3364,1.7159l-3.5271,1.3345c-.9533.3813-2.5739.9533-3.6225,1.2393l-2.5738.7626a14.1834,14.1834,0,0,0-3.4318,1.6206l-2.6691,1.9065a22.0512,22.0512,0,0,1-3.3365,1.7159L18.667,24.07"/> <path fill="none" stroke="{NAVY}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M29.9217,9.5206s-.6578-.0243-.8721.3876c-.2526.4839-.0105,1.7943-.25,2.5063a3.3636,3.3636,0,0,1-1.2931,1.7449"/></g>'
          '</g>') if ICON else ''
# Year row: the arrow sits on the split
ROW_Y, YFS = 215, 88
CAP_Y = 1175
CAP_SPLIT = split_x(CAP_Y - 18)
ax = split_x(ROW_Y - YFS*0.35)
A0, A1 = ax - 44, ax + 44

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', '<defs>',
     '<style>@import url(\'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&amp;display=swap\');</style>',
     '<radialGradient id="night" cx="0.25" cy="0.8" r="0.9"><stop offset="0" stop-color="#1d3660"/><stop offset="1" stop-color="#0a1428"/></radialGradient>',
     '<linearGradient id="new-year" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f6a23c"/><stop offset="1" stop-color="#f08aa8"/></linearGradient>',
     '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>'
     '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.05 0"/></filter>',
     f'<marker id="arrow-light" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{WHITE}"/></marker>',
     f'<marker id="arrow-dark" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{DEEP_PURPLE}"/></marker>',
     f'<linearGradient id="turn" gradientUnits="userSpaceOnUse" x1="-70" y1="235" x2="5" y2="-45"><stop offset="0.35" stop-color="{WHITE}"/><stop offset="0.75" stop-color="{DEEP_PURPLE}"/></linearGradient>',
     f'<linearGradient id="year-arrow" gradientUnits="userSpaceOnUse" x1="{A0:.0f}" y1="0" x2="{A1:.0f}" y2="0"><stop offset="0.3" stop-color="{WHITE}"/><stop offset="0.7" stop-color="{NAVY}"/></linearGradient>',
     f'<marker id="arrow-turn" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{TURN}"/></marker>',
     '</defs>',
     f'<polygon id="triangle-2026" points="{TOP_X:.0f},0 0,0 0,{H} {BOT_X:.0f},{H}" fill="url(#night)"/>',
     f'<polygon id="triangle-2027" points="{TOP_X:.0f},0 {W},0 {W},{H} {BOT_X:.0f},{H}" fill="url(#new-year)"/>',
     f'<rect id="concrete-grain" width="{W}" height="{H}" filter="url(#grain)"/>',
     COUPLE,
     # 2026 → 2027
     f'<g id="year-row" font-family="{F}" font-size="{YFS}" font-weight="700">',
     f'<text x="{A0 - 18:.0f}" y="{ROW_Y}" text-anchor="end" fill="{LAVENDER}">2026</text>',
     f'<line x1="{A0:.0f}" y1="{ROW_Y - YFS*0.35:.0f}" x2="{A1 - 14:.0f}" y2="{ROW_Y - YFS*0.35:.0f}" stroke="url(#year-arrow)" stroke-width="9"/>',
     f'<path d="M{A1 - 18:.0f},{ROW_Y - YFS*0.35 - 17:.0f} L{A1 + 6:.0f},{ROW_Y - YFS*0.35:.0f} L{A1 - 18:.0f},{ROW_Y - YFS*0.35 + 17:.0f} Z" fill="{NAVY}"/>',
     f'<text x="{A1 + 22:.0f}" y="{ROW_Y}" fill="{NAVY}">2027</text>', '</g>',
     # feet
     f'<g id="dance-floor" transform="translate({CX:.1f},{CY:.1f}) rotate({ANGLE:.2f}) scale({SCALE})">',
     '<g id="his-feet">', mens(-205, 262, 6, "26", ghost=True), mens(-150, -118, -6, "27"), mens(-170, 88, 8, "26"), '</g>',
     '<g id="her-feet">', womens(150, 2, 186, "26"), womens(170, -203, 172, "27"), womens(195, -300, 186, "27", ghost=True), '</g>',
     '<g id="step-annotations">',
     step_arc(-238, 228, -218, 142, 0.45, WHITE, "arrow-light"),
     step_arc(274, -237, 287, -266, 0.4, DEEP_PURPLE, "arrow-dark"),
     step_arc(-70, 235, 5, -45, 0.32, TURN, "arrow-turn"),
     '</g>', '</g>',
     # caption and address
     f'<g id="caption" font-family="{F}" font-size="44" font-weight="700">',
     f'<text x="{CAP_SPLIT - 16:.0f}" y="{CAP_Y}" text-anchor="end" fill="{WHITE}">When half of you is already in</text>',
     f'<text x="{CAP_SPLIT + 16:.0f}" y="{CAP_Y}" fill="{NAVY}">2027</text>', '</g>',
     f'<text id="web-address" x="{W/2 - 120:.0f}" y="1255" text-anchor="middle" font-family="{F}" font-size="32" font-weight="700" fill="{LAVENDER}">thesolentmetropolitan.com/culture/dance</text>',
     '</svg>']
open(os.path.join(OUT, "dancing-feet-sunrise-v6" + ("-couple" if ICON else "") + ".svg"), "w").write("\n".join(o))
print("ok", round(ANGLE, 1), round(CX), round(CY), "arrow at", round(ax))
