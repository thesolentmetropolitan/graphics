# Tube-strip social graphics

Vertical "platform strip" diagrams of the Culture, Sectors and Living lines, styled after
London Underground in-tunnel line maps. 1200×1350 from round 11 (1080×1350 before) for Instagram and LinkedIn.

- `round-1` – first drafts, dark (Solent blue) and light backgrounds
- `round-2` – live site terms, line heading blocks, warm background, outline callouts
- `round-3` – joined line/station callouts; Sectors on one page with branches
- `round-4` – more interchanges, Culture Community branch, Sectors trunk in alphabetical order
- `round-5` – Culture interchanges on nearly every station
- `round-6` – shared-track corridors, fewer single interchanges
- `round-7` – round 4 base, more interchanges, callouts beside circles, left/right placement
- `round-8` – Culture parallel Sectors line with bridging stubs; "All stations" branch callouts
- `round-9` – touching parallel line with stubs set into the trunk, half-length stubs, names hugging circles, Advice interchange
- `round-10` – grey edge on set-in stubs, left-only stub at Writing, Music/Photography left, Sectors Science interchange
- `round-11` – 1200×1350, centred headings, "X line" blocks, top station block beside the labels, named shared line, boat icon
- `round-12` – Sport & Fitness links, Active & Outdoor callouts both sides, line status page
- `round-13` – logo footer with the site slogan; includes a light-background SLNT logo
- `round-14` – stacked lowercase wordmark beside the logo, slogan beneath; Culture Science & Nature also links to Environment
- `round-15` – footer web address includes each section path (/culture, /sectors, /living)
- `round-16` – **current / final**: status page without chevrons
- `social-carousel` – 4:5 (1080×1350) slides for Instagram/LinkedIn: SVG, 2160×2700 PNG, and a 4-page PDF for LinkedIn. Rebuild with `python3 scripts/social_export.py round-16 social-carousel`

## Editing
Install Atkinson Hyperlegible Next locally before opening in Inkscape. Each callout, branch,
heading, warm wash and branding block is its own named group. Before exporting to PNG,
convert text to paths (Path → Object to Path) so the image doesn't depend on fonts.

## Regenerating
`python3 scripts/gen_round16.py <output_dir>` – edit the station lists, branches and
interchanges at the bottom of the script. It measures text with the real font if
`~/.fonts/AtkinsonHyperlegibleNext-700.ttf` exists and fontTools is installed.
