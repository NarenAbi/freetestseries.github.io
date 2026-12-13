# Tiny SVG schematic kit for mock-test figures. Figures are rendered to PNG by
# tools/render-svgs.js (Chromium) and embedded in the test data as data: URIs.
import math, re, os, json, subprocess, base64, hashlib, html

INK = "#1b2333"; BLUE = "#1d4ed8"; RED = "#c2410c"; GREEN = "#15803d"

def _tx(s):
    """'V_{th}' / 'x^{2}' -> SVG tspans."""
    s = html.escape(s, quote=False)
    s = re.sub(r'_\{([^}]*)\}', r'<tspan baseline-shift="-28%" font-size="72%">\1</tspan>', s)
    s = re.sub(r'\^\{([^}]*)\}', r'<tspan baseline-shift="38%" font-size="72%">\1</tspan>', s)
    return s

class Fig:
    def __init__(self, w, h, dx=0):
        self.w, self.h, self.el, self.dx = w + dx, h, [], dx
    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                f'font-family="Inter, Arial, sans-serif" font-size="15" fill="none" stroke="{INK}" stroke-width="2" '
                f'stroke-linecap="round" stroke-linejoin="round"><rect width="100%" height="100%" fill="#fff" stroke="none"/>'
                + f'<g transform="translate({self.dx},0)">' + "".join(self.el) + "</g></svg>")
    # ---- primitives
    def wire(self, *p, dash=False, color=INK, w=2):
        d = " ".join(f"{x},{y}" for x, y in p)
        self.el.append(f'<polyline points="{d}" stroke="{color}" stroke-width="{w}"' + (' stroke-dasharray="6 5"' if dash else '') + '/>')
    def text(self, x, y, s, a="middle", size=15, color=INK, bold=False, italic=False):
        self.el.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" fill="{color}" stroke="none"'
                       + (' font-weight="700"' if bold else '') + (' font-style="italic"' if italic else '') + f'>{_tx(s)}</text>')
    def dot(self, x, y, r=3.5):
        self.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>')
    def term(self, x, y, label=None, side="right"):
        self.el.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#fff"/>')
        if label: self.text(x + (14 if side == "right" else -14), y + 5, label, "start" if side == "right" else "end", 16, bold=True)
    def arrow(self, x1, y1, x2, y2, color=INK, w=2, head=9):
        a = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
        p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
        self.el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"/>'
                       f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}" stroke="{color}" stroke-width="1"/>')
    def path(self, d, color=INK, w=2, dash=False, fill="none"):
        self.el.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"' + (' stroke-dasharray="6 5"' if dash else '') + '/>')
    def _seg(self, x1, y1, x2, y2, body, blen):
        L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); s = (L - blen) / 2
        self.el.append(f'<g transform="translate({x1},{y1}) rotate({a:.2f})"><line x1="0" y1="0" x2="{s:.1f}" y2="0"/>'
                       f'<line x1="{s + blen:.1f}" y1="0" x2="{L:.1f}" y2="0"/><g transform="translate({s:.1f},0)">{body}</g></g>')
    def _lab(self, x1, y1, x2, y2, label, off):
        if not label: return
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if abs(y1 - y2) < 1:   # horizontal: label above
            self.text(mx + off[0], my - 13 + off[1], label)
        else:                  # vertical: label to the right
            self.text(mx + 15 + off[0], my + 5 + off[1], label, "start")
    # ---- components between two points
    def res(self, x1, y1, x2, y2, label=None, off=(0, 0)):
        zz = "0,0 " + " ".join(f"{3 + 6 * i},{(-8 if i % 2 == 0 else 8)}" for i in range(6)) + " 36,0 40,0"
        self._seg(x1, y1, x2, y2, f'<polyline points="{zz}"/>', 40); self._lab(x1, y1, x2, y2, label, off)
    def cap(self, x1, y1, x2, y2, label=None, off=(0, 0)):
        self._seg(x1, y1, x2, y2, '<line x1="0" y1="0" x2="4" y2="0"/><line x1="4" y1="-13" x2="4" y2="13" stroke-width="2.6"/>'
                  '<line x1="12" y1="-13" x2="12" y2="13" stroke-width="2.6"/><line x1="12" y1="0" x2="16" y2="0"/>', 16)
        if abs(y1 - y2) < 1 and off == (0, 0): off = (0, -8)
        elif off == (0, 0): off = (6, 0)
        self._lab(x1, y1, x2, y2, label, off)
    def ind(self, x1, y1, x2, y2, label=None, off=(0, 0)):
        arcs = "M0,0 " + " ".join(f"a5,6 0 0 1 10,0" for _ in range(4))
        self._seg(x1, y1, x2, y2, f'<path d="{arcs}"/>', 40); self._lab(x1, y1, x2, y2, label, off)
    def diode(self, x1, y1, x2, y2, label=None, off=(0, 0)):
        self._seg(x1, y1, x2, y2, '<polygon points="0,-10 0,10 18,0" fill="#fff"/><line x1="18" y1="-10" x2="18" y2="10" stroke-width="2.6"/>', 18)
        self._lab(x1, y1, x2, y2, label, off)
    def vsrc(self, x, y1, y2, label=None, plus_top=True, lab_left=True):
        """Circle voltage source on a vertical wire from (x,y1) top to (x,y2) bottom."""
        m = (y1 + y2) / 2
        self.wire((x, y1), (x, m - 18)); self.wire((x, m + 18), (x, y2))
        self.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
        sp, sm = (m - 6, m + 11) if plus_top else (m + 11, m - 6)
        self.text(x, sp + 2, "+", size=17, bold=True); self.text(x, sm, "−", size=17, bold=True)
        if label: self.text(x - 26 if lab_left else x + 26, m + 5, label, "end" if lab_left else "start", 16)
    def batt(self, x, y1, y2, label=None, lab_left=True, plus_top=True):
        m = (y1 + y2) / 2
        self.wire((x, y1), (x, m - 5)); self.wire((x, m + 5), (x, y2))
        lt, st = (m - 5, m + 5) if plus_top else (m + 5, m - 5)
        self.el.append(f'<line x1="{x - 16}" y1="{lt}" x2="{x + 16}" y2="{lt}" stroke-width="2.4"/>'
                       f'<line x1="{x - 8}" y1="{st}" x2="{x + 8}" y2="{st}" stroke-width="4"/>')
        self.text(x + (22 if lab_left else -22), lt - 4, "+", size=15, bold=True)
        if label: self.text(x - 24 if lab_left else x + 24, m + 5, label, "end" if lab_left else "start", 16)
    def battH(self, x1, x2, y, label=None, plus_left=True):
        m = (x1 + x2) / 2
        self.wire((x1, y), (m - 5, y)); self.wire((m + 5, y), (x2, y))
        lx, sx = (m - 5, m + 5) if plus_left else (m + 5, m - 5)
        self.el.append(f'<line x1="{lx}" y1="{y - 16}" x2="{lx}" y2="{y + 16}" stroke-width="2.4"/>'
                       f'<line x1="{sx}" y1="{y - 8}" x2="{sx}" y2="{y + 8}" stroke-width="4"/>')
        if label: self.text(m, y + 36, label, size=16)
    def isrc(self, x, y1, y2, label=None, up=True, lab_left=True):
        m = (y1 + y2) / 2
        self.wire((x, y1), (x, m - 18)); self.wire((x, m + 18), (x, y2))
        self.el.append(f'<circle cx="{x}" cy="{m}" r="18" fill="#fff"/>')
        if up: self.arrow(x, m + 11, x, m - 11)
        else: self.arrow(x, m - 11, x, m + 11)
        if label: self.text(x - 26 if lab_left else x + 26, m + 5, label, "end" if lab_left else "start", 16)
    def switch(self, x1, y1, x2, y2, label="t = 0"):
        # vertical switch: open blade from bottom contact towards top
        self.wire((x1, y1), (x1, y1 + 4)); self.el.append(f'<circle cx="{x1}" cy="{y1 + 8}" r="4" fill="#fff"/>')
        self.el.append(f'<circle cx="{x2}" cy="{y2 - 8}" r="4" fill="#fff"/>'); self.wire((x2, y2 - 4), (x2, y2))
        self.wire((x2, y2 - 12), (x2 - 18, y1 + 16)); self.arrow(x2 - 24, (y1 + y2) / 2 + 6, x2 - 10, y1 + 12, w=1.6, head=7)
        if label: self.text(x2 + 12, (y1 + y2) / 2 + 4, label, "start", 14, italic=True)
    def ground(self, x, y):
        self.wire((x, y), (x, y + 8))
        for i, w in enumerate((14, 9, 4)): self.wire((x - w, y + 8 + 5 * i), (x + w, y + 8 + 5 * i))
    def opamp(self, x, y, size=60):
        """Triangle with inverting input at (x, y-15), non-inverting at (x, y+15), output at (x+size, y)."""
        self.el.append(f'<polygon points="{x},{y - size * 0.6} {x},{y + size * 0.6} {x + size},{y}" fill="#fff"/>')
        self.text(x + 11, y - 9, "−", size=18, bold=True); self.text(x + 11, y + 22, "+", size=16, bold=True)
    def npn(self, x, y):
        """Base lead enters at (x-28, y); collector at (x+12, y-30); emitter at (x+12, y+30)."""
        self.el.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#fff"/>')
        self.wire((x - 28, y), (x - 8, y)); self.wire((x - 8, y - 14), (x - 8, y + 14), w=3)
        self.wire((x - 8, y - 6), (x + 12, y - 20), (x + 12, y - 30))
        self.wire((x - 8, y + 6), (x + 12, y + 20), (x + 12, y + 30)); self.arrow(x + 1, y + 13, x + 10, y + 19, head=8)

# ---------------------------------------------------------------- rendering
def render(figs, tooldir, cachedir):
    """figs: dict name -> Fig. Returns dict name -> data:image/png;base64 URI."""
    os.makedirs(cachedir, exist_ok=True)
    jobs, out = [], {}
    for name, f in figs.items():
        s = f.svg(); h = hashlib.sha1(s.encode()).hexdigest()[:12]
        png = os.path.join(cachedir, f"{name}-{h}.png")
        if not os.path.exists(png):
            sv = png[:-4] + ".svg"; open(sv, "w").write(s); jobs.append([sv, png, f.w, f.h])
        out[name] = png
    if jobs:
        jf = os.path.join(cachedir, "jobs.json"); json.dump(jobs, open(jf, "w"))
        subprocess.run(["node", os.path.join(tooldir, "render-svgs.js"), jf], check=True)
    res = {}
    for name, png in out.items():
        res[name] = "data:image/png;base64," + base64.b64encode(open(png, "rb").read()).decode()
    return res
