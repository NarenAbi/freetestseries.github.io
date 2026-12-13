# Extra drawing helpers (blocks, zener, op-amp circuits, CRO grid) used by the full-mock figure files.
from mockfig import Fig, INK, BLUE, RED, GREEN
import math

def hswitch(f, x1, x2, y, label="t = 0"):
    f.el.append(f'<circle cx="{x1 + 6}" cy="{y}" r="4" fill="#fff"/><circle cx="{x2 - 6}" cy="{y}" r="4" fill="#fff"/>')
    f.wire((x1, y), (x1 + 2, y)); f.wire((x2 - 2, y), (x2, y)); f.wire((x1 + 10, y - 2), (x2 - 12, y - 20))
    if label: f.text((x1 + x2) / 2, y - 26, label, size=13, italic=True)

def block(f, x, y, w, h, label):
    f.el.append(f'<rect x="{x}" y="{y - h / 2}" width="{w}" height="{h}" rx="6" fill="#eef3ff" stroke="{INK}" stroke-width="2"/>')
    f.text(x + w / 2, y + 6, label, size=16)

def summer(f, x, y, r=14, signs=("+", "−")):
    f.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>')
    f.wire((x - r * 0.7, y - r * 0.7), (x + r * 0.7, y + r * 0.7), w=1.5); f.wire((x - r * 0.7, y + r * 0.7), (x + r * 0.7, y - r * 0.7), w=1.5)
    f.text(x - r - 8, y - 6, signs[0], size=15, bold=True); f.text(x + 6, y + r + 16, signs[1], "start", 16, bold=True)

def zener_up(f, x, y1, y2, label=None):
    """Zener between (x,y1) top (cathode) and (x,y2) bottom (anode): reverse biased when top is +."""
    m = (y1 + y2) / 2
    f.wire((x, y1), (x, m - 9)); f.wire((x, m + 9), (x, y2))
    f.el.append(f'<polygon points="{x - 10},{m + 9} {x + 10},{m + 9} {x},{m - 9}" fill="#fff"/>')
    f.wire((x - 14, m - 14), (x - 10, m - 9), (x + 10, m - 9), (x + 14, m - 4), w=2.6)
    if label: f.text(x + 22, m + 5, label, "start", 15)

def gnd_all(f, *xs, y):
    for x in xs: f.ground(x, y)

def cro_grid(f, x0, y0, nx, ny, s):
    f.el.append(f'<rect x="{x0}" y="{y0}" width="{nx * s}" height="{ny * s}" fill="#0f2a22" stroke="{INK}" stroke-width="2" rx="4"/>')
    for i in range(1, nx):
        f.wire((x0 + i * s, y0), (x0 + i * s, y0 + ny * s), color="#2f6b55", w=1)
    for j in range(1, ny):
        f.wire((x0, y0 + j * s), (x0 + nx * s, y0 + j * s), color="#2f6b55", w=1)
