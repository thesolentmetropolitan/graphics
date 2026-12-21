"""Place each 1200x1350 design on a 1080x1350 (4:5) social canvas with safe margins.
Usage: python3 social_export.py <in_dir> <out_dir>"""
import sys, re, os
IN, OUT = sys.argv[1], sys.argv[2]
CW, CH = 1080, 1350
K = 0.84                         # scale: leaves >= ~55px either side for Instagram's 3:4 grid crop and LinkedIn's 50px margin
TX, TY = (CW - 1200*K)/2, (CH - 1350*K)/2
order = [("tube-strip-sectors", "slide-1-sectors-line"), ("tube-strip-culture", "slide-2-culture-line"),
         ("tube-strip-living", "slide-3-living-line"), ("line-status", "slide-4-line-status")]
os.makedirs(OUT, exist_ok=True)
for src, dst in order:
    svg = open(f"{IN}/{src}.svg").read()
    defs_end = svg.index("</defs>") + len("</defs>")
    head, body = svg[svg.index(">")+1:defs_end], svg[defs_end:svg.rindex("</svg>")]
    body = body.replace('<rect width="1200" height="1350" fill="#faf9f7"/>', "", 1)
    body = re.sub(r'<g id="warm-wash">.*?</g>', "", body, count=1, flags=re.S)
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}">{head}'
           f'<rect width="{CW}" height="{CH}" fill="#faf9f7"/>'
           f'<g id="warm-wash"><rect width="{CW}" height="{CH}" fill="url(#wash-tr)"/><rect width="{CW}" height="{CH}" fill="url(#wash-bl)"/></g>'
           f'<g id="design" transform="translate({TX:.1f},{TY:.1f}) scale({K})">{body}</g></svg>')
    open(f"{OUT}/{dst}.svg", "w").write(out)
    print(dst)
