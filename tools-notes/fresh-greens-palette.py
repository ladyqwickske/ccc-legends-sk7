# "Fresh Greens", light, for the cCc Legends SK7 site (from the cCc Main SK7 site's dark
# "Subtle Earthy Tones"): Hunter Green #386641, Sage Green #6a994e, Yellow Green #a7c957,
# Champagne Mist #f2e8cf, Blushed Brick #bc4749.
# Champagne pages fading from a pale yellow-green dawn to a blush corner, cream cards, a Hunter
# Green menu bar (its colours in config.js), Hunter Green titles and buttons, Blushed Brick
# headings, Sage lines, deep green text. Kept on purpose: status colours, troop tier colours and
# the calendar's event colours. Shared files (evolution.js, member-transfers.js) are not touched.
#   python3 tools-notes/fresh-greens-palette.py <site folder>
import re, glob, sys
HEX = {  # Subtle Earthy Tones -> Fresh Greens (light)
  '#221e21': '#f2e8cf',  # bg-page: Champagne Mist
  '#2f2b36': '#e4ecc8',  # page gradient: pale yellow-green dawn ...
  '#1f2b27': '#f1d8cc',  # ... to a blushed corner
  '#2a2529': '#fffcf3',  # inputs, panels
  '#2c272b': '#fbf6e9',  # cards
  '#383136': '#efe6cb',  # bg-card-soft
  '#423a40': '#e3eacd',  # accent-light
  '#4d4449': '#d3dbb2',  # panel lines
  '#1a1619': '#2c5234',  # bg-dark: dark Hunter Green
  '#63585e': '#b5c48e',  # border: light sage
  '#998da0': '#6a994e',  # accent, gold-deep: Sage Green
  '#557f6d': '#386641',  # primary (buttons): Hunter Green
  '#476b5c': '#2c5234',  # primary-hover, accent-strong
  '#c4e7d4': '#386641',  # titles, stat values, gold: Hunter Green
  '#b9c0da': '#bc4749',  # headings (primary-soft): Blushed Brick
  '#e6ece8': '#22382a',  # text: deep green
  '#b9b0be': '#5b684f',  # muted text
  '#c4dacf': '#4b7a32',  # accent-deep
  '#9fd4b6': '#4b7a32',  # success
  '#ffb74d': '#a8383a',  # --danger: deep Blushed Brick
  '#e3918f': '#b03a3c',  # dashboard progress: behind
  '#e3b98a': '#9a6a12',  # dashboard progress: close
  '#a8d5b5': '#3f7a2c',  # dashboard progress: on target
  '#a3b4e8': '#4a5fa8',  # dashboard: new members
}
RGB = {(28, 24, 27): (44, 82, 52),        # menu bar: dark Hunter Green
       (12, 10, 12): (56, 102, 65),       # card shadows
       (44, 39, 43): (251, 246, 233),     # bg-card
       (85, 127, 109): (106, 153, 78),    # primary tints: Sage
       (185, 192, 218): (106, 153, 78),   # hover tints: Sage
       (153, 141, 160): (167, 201, 87)}   # selected text: Yellow Green
SHARED = {'evolution.js', 'member-transfers.js'}
for f in glob.glob(sys.argv[1] + '/*.html') + glob.glob(sys.argv[1] + '/*.js'):
    if f.split('/')[-1] in SHARED: continue
    s = o = open(f).read()
    s = re.sub('|'.join(map(re.escape, HEX)), lambda m: HEX[m.group(0).lower()], s, flags=re.I)
    for a, b in RGB.items():
        s = re.sub(r'rgba?\(\s*%d\s*,\s*%d\s*,\s*%d(\s*[,)])' % a, lambda x: 'rgba(%d, %d, %d' % b + x.group(1), s)
    if s != o: open(f, 'w').write(s); print('recoloured', f.split('/')[-1])
