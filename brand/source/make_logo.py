"""Build Final Dimension logo files. Usage: make_logo.py <inter-500.ttf> <outdir>"""
import sys, math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, OUT = sys.argv[1], sys.argv[2]
INK, BORDEAUX, PAPER, BORDEAUX_ON_DARK = "#1C1919", "#8E1B1F", "#F7F6F5", "#C8373D"

# ---------- Mark geometry (units: ring centreline radius = 40) ----------
R, STROKE = 40.0, 6.8
OPEN = 110.0                      # opening angle, centred on the left (180°)
BAR_H = 11.4; BAR_W = 3 * BAR_H; BAR_RX = BAR_H / 4

def mark_parts(cx, cy, scale=1.0, stroke=STROKE, bar_h=BAR_H):
    r = R * scale; sw = stroke * scale
    bh = bar_h * scale; bw = 3 * bh; rx = bh / 4
    a = OPEN / 2
    t1, t2 = math.radians(180 + a), math.radians(180 - a)
    x1, y1 = cx + r * math.cos(t1), cy + r * math.sin(t1)
    x2, y2 = cx + r * math.cos(t2), cy + r * math.sin(t2)
    ring = (f'<path d="M{x1:.3f} {y1:.3f}A{r:.3f} {r:.3f} 0 1 1 {x2:.3f} {y2:.3f}" '
            f'fill="none" stroke="{{ink}}" stroke-width="{sw:.3f}"/>')
    bar = (f'<rect x="{cx - r - bw/2:.3f}" y="{cy - bh/2:.3f}" width="{bw:.3f}" height="{bh:.3f}" '
           f'rx="{rx:.3f}" fill="{{acc}}"/>')
    # bounding box
    left = cx - r - bw / 2
    right = cx + r + sw / 2
    top, bottom = cy - r - sw / 2, cy + r + sw / 2
    return ring + bar, (left, top, right, bottom)

# ---------- Wordmark outlines ----------
font = TTFont(FONT)
gs = font.getGlyphSet(); cmap = font.getBestCmap(); hmtx = font["hmtx"]
UPM = font["head"].unitsPerEm; CAP = font["OS/2"].sCapHeight
TRACK = 0.42 * UPM

def wordmark(text="FINAL DIMENSION"):
    """Return (path_d, width, cap) in font units, baseline at y=CAP (y down), top of caps at 0."""
    ds = []; x = 0.0; first_left = None; last_right = 0
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]; adv = hmtx[g][0]
        if ch != " ":
            pen = SVGPathPen(gs)
            tpen = TransformPen(pen, (1, 0, 0, -1, x, CAP))
            gs[g].draw(tpen)
            ds.append(pen.getCommands())
            bp = BoundsPen(gs); gs[g].draw(bp)
            xmin, _, xmax, _ = bp.bounds
            if first_left is None: first_left = x + xmin
            last_right = x + xmax
        x += adv + (TRACK if i < len(text) - 1 else 0)
    # shift so ink starts at x=0
    d = " ".join(ds)
    return d, first_left, last_right - first_left

WM_D, WM_SHIFT, WM_W = wordmark()

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

def colorize(s, ink, acc): return s.replace("{ink}", ink).replace("{acc}", acc)

def write(name, content):
    with open(os.path.join(OUT, name), "w") as f: f.write(content)

# ---------- Mark only (tight box + small padding) ----------
def mark_svg(ink, acc, stroke=STROKE, bar_h=BAR_H, pad=4):
    parts, (l, t, r, b) = mark_parts(0, 0, 1, stroke, bar_h)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    body = f'<g transform="translate({pad - l:.3f} {pad - t:.3f})">{colorize(parts, ink, acc)}</g>'
    return svg(w, h, body, "Final Dimension")

# ---------- Lockups ----------
# Cap height H is the base unit. Ring outer diameter = 3H. Gap mark→word = 1.6H.
def lockup_h(ink, acc, word_fill):
    H = 100.0                                   # cap height in output units
    s = H / CAP                                 # font units -> output
    ring_outer = 3 * H
    scale = ring_outer / (2 * R + STROKE)
    cy = H * 1.5                                # ring centre = middle of the caps (caps from H to 2H)
    parts, (l, t, r, b) = mark_parts(0, 0, scale)
    pad = H * 0.5
    mx = pad - l                                 # ring centre x
    mark = f'<g transform="translate({mx:.3f} {cy + pad:.3f})">{colorize(parts, ink, acc)}</g>'
    word_x = mx + r + 1.6 * H
    word = (f'<path transform="translate({word_x:.3f} {H + pad:.3f}) scale({s:.6f}) translate({-WM_SHIFT:.3f} 0)" '
            f'd="{WM_D}" fill="{word_fill}"/>')
    W = word_x + WM_W * s + pad
    Ht = (b - t) + 2 * pad
    return svg(W, Ht, mark + word, "Final Dimension")

def lockup_v(ink, acc, word_fill):
    H = 100.0; s = H / CAP
    ring_outer = 4.2 * H
    scale = ring_outer / (2 * R + STROKE)
    parts, (l, t, r, b) = mark_parts(0, 0, scale)
    pad = H * 0.6
    word_w = WM_W * s
    W = max(word_w, r - l) + 2 * pad
    ring_cx = W / 2 - (l + r) / 2               # centre the mark's bounding box
    mark = f'<g transform="translate({ring_cx:.3f} {pad - t:.3f})">{colorize(parts, ink, acc)}</g>'
    word_y = pad + (b - t) + 1.8 * H
    word = (f'<path transform="translate({(W - word_w)/2:.3f} {word_y:.3f}) scale({s:.6f}) translate({-WM_SHIFT:.3f} 0)" '
            f'd="{WM_D}" fill="{word_fill}"/>')
    Ht = word_y + H + pad
    return svg(W, Ht, mark + word, "Final Dimension")

def wordmark_svg(fill):
    H = 100.0; s = H / CAP; pad = H * 0.4
    word = (f'<path transform="translate({pad:.3f} {pad:.3f}) scale({s:.6f}) translate({-WM_SHIFT:.3f} 0)" '
            f'd="{WM_D}" fill="{fill}"/>')
    return svg(WM_W * s + 2 * pad, H + 2 * pad, word, "Final Dimension")

# ---------- App icon & favicon ----------
def app_icon(bg, ink, acc, size=1024, radius_ratio=0.2237):
    # small-size weights: heavier stroke and bar so it holds at 32px and below
    parts, (l, t, r, b) = mark_parts(0, 0, 1, stroke=8.2, bar_h=13.2)
    target = size * 0.56
    sc = target / (r - l)
    cx = size / 2 - (l + r) / 2 * sc
    cy = size / 2 - (t + b) / 2 * sc
    rad = size * radius_ratio
    body = (f'<rect width="{size}" height="{size}" rx="{rad:.1f}" fill="{bg}"/>'
            f'<g transform="translate({cx:.3f} {cy:.3f}) scale({sc:.5f})">{colorize(parts, ink, acc)}</g>')
    return svg(size, size, body, "Final Dimension")

def favicon():
    parts, (l, t, r, b) = mark_parts(0, 0, 1, stroke=9.0, bar_h=14.0)
    size = 64; sc = (size - 4) / max(r - l, b - t)
    cx = size / 2 - (l + r) / 2 * sc; cy = size / 2 - (t + b) / 2 * sc
    body = (f'<style>.i{{stroke:{INK}}}.a{{fill:{BORDEAUX}}}'
            f'@media (prefers-color-scheme:dark){{.i{{stroke:{PAPER}}}.a{{fill:{BORDEAUX_ON_DARK}}}}}</style>'
            f'<g transform="translate({cx:.3f} {cy:.3f}) scale({sc:.5f})">'
            + parts.replace('stroke="{ink}"', 'class="i"').replace('fill="{acc}"', 'class="a"') + '</g>')
    return svg(size, size, body, "Final Dimension")

os.makedirs(OUT, exist_ok=True)
write("logo-horizontal.svg", lockup_h(INK, BORDEAUX, INK))
write("logo-horizontal-on-dark.svg", lockup_h(PAPER, BORDEAUX_ON_DARK, PAPER))
write("logo-horizontal-black.svg", lockup_h(INK, INK, INK))
write("logo-stacked.svg", lockup_v(INK, BORDEAUX, INK))
write("logo-stacked-on-dark.svg", lockup_v(PAPER, BORDEAUX_ON_DARK, PAPER))
write("mark.svg", mark_svg(INK, BORDEAUX))
write("mark-on-dark.svg", mark_svg(PAPER, BORDEAUX_ON_DARK))
write("mark-black.svg", mark_svg(INK, INK))
write("mark-white.svg", mark_svg("#FFFFFF", "#FFFFFF"))
write("wordmark.svg", wordmark_svg(INK))
write("wordmark-on-dark.svg", wordmark_svg(PAPER))
write("app-icon.svg", app_icon("#FFFFFF", INK, BORDEAUX))
write("app-icon-dark.svg", app_icon(INK, PAPER, BORDEAUX_ON_DARK))
write("favicon.svg", favicon())
print("ok", sorted(os.listdir(OUT)))
# Full-bleed square for App Store / Play Store (platform applies its own mask)
write("app-icon-store.svg", app_icon("#FFFFFF", INK, BORDEAUX, radius_ratio=0))
