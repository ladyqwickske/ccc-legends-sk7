# Recolour the clan icons (from the cCc 276 SK7 originals) to "Fresh Greens":
# emerald -> hunter / sage green, gold -> Champagne Mist. tb-tools.png is left as it is.
#   python3 tools-notes/fresh-greens-icons.py <ccc-sk7 folder> <this site's folder>
import sys, glob, os, numpy as np
from PIL import Image
def recolour(im):
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, alpha = a[..., :3].astype(np.uint8), a[..., 3:]
    hsv = np.asarray(Image.fromarray(rgb).convert('HSV')).astype(np.float32)
    h, s, v = hsv[..., 0] * 360 / 255, hsv[..., 1], hsv[..., 2]
    green = (h >= 70) & (h <= 175) & (s > 25)
    gold = (h >= 25) & (h < 70) & (s > 25)
    h2, s2, v2 = h.copy(), s.copy(), v.copy()
    # greens: dark parts toward Hunter Green (131deg), light parts toward Yellow Green (79deg)
    t = np.clip(v / 255, 0, 1)
    h2[green] = (131 - 40 * t ** 1.5)[green]; s2[green] = s[green] * 0.72; v2[green] = v[green] * 0.95
    # gold: Champagne Mist (43deg, soft)
    h2[gold] = 43; s2[gold] = s[gold] * 0.42; v2[gold] = np.minimum(255, v[gold] * 1.04)
    out = np.stack([h2 * 255 / 360, s2, v2], -1).clip(0, 255).astype(np.uint8)
    rgb2 = np.asarray(Image.fromarray(out, 'HSV').convert('RGB'))
    return Image.fromarray(np.concatenate([rgb2, alpha.astype(np.uint8)], -1), 'RGBA')
src, dst = sys.argv[1], sys.argv[2]
for f in sorted(glob.glob(src + '/*.png')):
    n = os.path.basename(f)
    if n == 'tb-tools.png': continue
    recolour(Image.open(f)).save(os.path.join(dst, n), optimize=True); print('recoloured', n)
