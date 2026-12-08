"""Generate the hero background patchwork (logos, geometric shapes, code snippets) and inject it into index.html.

Re-run after editing ITEMS:  python3 tools/make_deco.py
Positions are in % of the hero panel; the central text zone (x 27-76 %, y 15-90 %) is kept almost empty.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(ROOT, "assets", "icons")


def logo(name):
    svg = open(os.path.join(ICONS, name + ".svg")).read()
    path = re.search(r'<path d="([^"]+)"', svg).group(1)
    return f'<svg viewBox="0 0 24 24"><path d="{path}"/></svg>'


def shape(kind):
    if kind == "stripes":   # striped disc
        lines = "".join(f'<rect x="0" y="{y}" width="24" height="1.3"/>' for y in range(1, 24, 2))
        return f'<svg viewBox="0 0 24 24"><clipPath id="cs"><circle cx="12" cy="12" r="11"/></clipPath><g clip-path="url(#cs)">{lines}</g></svg>'
    if kind == "burst":     # starburst
        r = "".join(f'<rect x="11" y="1" width="2" height="10" rx="1" transform="rotate({a} 12 12)"/>' for a in range(0, 360, 30))
        return f'<svg viewBox="0 0 24 24">{r}</svg>'
    if kind == "arcs":      # nested quarter arcs
        a = "".join(f'<path d="M2 22 A{r} {r} 0 0 1 {2 + r} {22 - r}" fill="none" stroke="currentColor" stroke-width="1.6"/>' for r in (5, 9, 13, 17, 20))
        return f'<svg viewBox="0 0 24 24">{a}</svg>'
    if kind == "dots4":     # 4-dot cluster
        return '<svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="4"/><circle cx="5" cy="15" r="4"/><circle cx="19" cy="15" r="4"/><circle cx="12" cy="20" r="2.5"/></svg>'
    if kind == "diamond":   # diamond of dots
        d = "".join(f'<circle cx="{12 + x * 3}" cy="{12 + y * 3}" r="1.1"/>' for x in range(-3, 4) for y in range(-3, 4) if abs(x) + abs(y) <= 3)
        return f'<svg viewBox="0 0 24 24">{d}</svg>'
    if kind == "waves":
        w = "".join(f'<path d="M1 {y} q2.75 -3 5.5 0 t5.5 0 t5.5 0 t5.5 0" fill="none" stroke="currentColor" stroke-width="1.4"/>' for y in (7, 12, 17))
        return f'<svg viewBox="0 0 24 24">{w}</svg>'
    if kind == "rings":
        c = "".join(f'<circle cx="12" cy="12" r="{r}" fill="none" stroke="currentColor" stroke-width="1"/>' for r in (3, 6, 9, 11.5))
        return f'<svg viewBox="0 0 24 24">{c}</svg>'
    if kind == "star4":
        return '<svg viewBox="0 0 24 24"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0Z"/></svg>'
    if kind == "grid":      # tensor / matrix
        g = "".join(f'<rect x="{2 + x * 5.2}" y="{2 + y * 5.2}" width="4" height="4" rx=".8" opacity="{0.35 + ((x * 3 + y * 5) % 7) / 10}"/>' for x in range(4) for y in range(4))
        return f'<svg viewBox="0 0 24 24">{g}</svg>'
    if kind == "nn":        # tiny neural net
        nodes = [(3, 6), (3, 12), (3, 18), (12, 4), (12, 10), (12, 16), (12, 21), (21, 9), (21, 15)]
        edges = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="currentColor" stroke-width=".5"/>'
                        for a in nodes[:3] for b in nodes[3:7]) + "".join(
            f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="currentColor" stroke-width=".5"/>' for a in nodes[3:7] for b in nodes[7:])
        return f'<svg viewBox="0 0 24 24">{edges}' + "".join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x, y in nodes) + "</svg>"
    raise ValueError(kind)


# (kind, value, x%, y%, size px, rotation deg, opacity)
ITEMS = [
    # left margin
    ("logo", "python", 4, 12, 38, -8, .22), ("code", "def fit(X, y):", 9, 30, 15, -4, .30),
    ("shape", "stripes", 17, 8, 34, 0, .16), ("logo", "docker", 3, 52, 40, 0, .20),
    ("shape", "nn", 14, 50, 48, 0, .22), ("code", "SELECT * FROM", 5, 75, 14, 3, .26),
    ("logo", "postgresql", 19, 80, 32, 10, .18), ("shape", "burst", 23, 34, 26, 15, .15),
    ("code", "{ }", 22, 62, 26, 0, .22), ("shape", "arcs", 1, 90, 36, 0, .14),
    ("logo", "git", 12, 92, 24, -12, .2),
    # right margin
    ("logo", "huggingface", 80, 10, 36, 6, .22), ("code", "softmax(QKᵀ / √d)", 84, 28, 15, 3, .30),
    ("shape", "grid", 93, 12, 34, 0, .2), ("logo", "amazonwebservices", 91, 44, 42, 0, .2),
    ("shape", "rings", 79, 48, 40, 0, .16), ("code", "λ", 88, 62, 30, 0, .22),
    ("logo", "scikitlearn", 95, 70, 34, -6, .2), ("shape", "star4", 79, 74, 24, 0, .2),
    ("code", "$ docker compose up", 82, 90, 13, -2, .26), ("logo", "react", 96, 92, 26, 12, .18),
    ("shape", "waves", 87, 80, 32, 0, .16), ("logo", "apachekafka", 77, 28, 22, 0, .16),
    # sparse, very faint touches in the middle strip (top and bottom edges only)
    ("code", "</>", 36, 5, 18, 0, .16), ("shape", "dots4", 60, 4, 20, 20, .13),
    ("logo", "fastapi", 47, 94, 20, 0, .14), ("code", "∇L", 66, 93, 18, 0, .16),
    ("shape", "diamond", 30, 93, 26, 0, .14), ("logo", "pandas", 72, 6, 20, -10, .14),
]


def build():
    out = ['<div class="deco" aria-hidden="true">']
    for i, (kind, val, x, y, size, rot, op) in enumerate(ITEMS):
        depth = 4 + (i * 7) % 11   # parallax depth in px
        style = f"left:{x}%;top:{y}%;--r:{rot}deg;opacity:{op};--d:{depth}"
        if kind == "code":
            out.append(f'<span class="d code" style="{style};font-size:{size}px">{html.escape(val)}</span>')
        else:
            inner = logo(val) if kind == "logo" else shape(val)
            if kind == "shape" and val == "stripes":
                inner = inner.replace('id="cs"', f'id="cs{i}"').replace("url(#cs)", f"url(#cs{i})")
            out.append(f'<span class="d" style="{style};width:{size}px;height:{size}px">{inner}</span>')
    out.append("</div>")
    return "\n".join(out)


p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf8").read()
block = "<!-- deco:start -->\n" + build() + "\n<!-- deco:end -->"
if "<!-- deco:start -->" in s:
    s = re.sub(r"<!-- deco:start -->.*?<!-- deco:end -->", lambda m: block, s, flags=re.S)
else:
    s = s.replace('<div class="hero-wrap">', '<div class="hero-wrap">\n' + block, 1)
open(p, "w", encoding="utf8").write(s)
print(f"{len(ITEMS)} items")
