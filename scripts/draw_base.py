#!/usr/bin/env python3
"""Draw the whole lamp inside its base (docs/assembly.md section 2) and compute every wire's length.

    scripts/draw_base.py             # writes docs/img/base-top.svg and docs/img/base-section.svg
    scripts/draw_base.py --ascii     # prints the ASCII top view (0.5 mm per character, 1 mm per line)
    scripts/draw_base.py --lengths   # prints the wire table (path length, cut length)

Python standard library only. The coordinates below are the single source for the drawings and for the tables
of docs/assembly.md section 2; change both together. Units: mm. Origin: centre of the base, on the inner floor.
x = east, y = north (south = the XIAO side), z = height above the inner floor.
"""

import math
import os
import sys

R_IN = 36.5 / 2          # inner radius of the base
H_IN = 19.5              # inner height, floor to rim
FLOOR = 2.0              # floor thickness drawn in the section (ASSUMED, to be measured)
SINK = 1.5               # the XIAO stands 1.5 mm into the floor opening so its top is flush with the rim
STRIP = 2.0              # stripped and tinned end, counted in the cut length

# --- parts: (name, x0, x1, y0, y1, z0, z1) --------------------------------------------------------------------
XIAO = (-8.9, 8.9, -12.3, -11.1, -SINK, 21.0 - SINK)          # PCB; inner (pad) face at y = -11.1
XIAO_COMP = (-8.9, 8.9, -15.5, -12.3, -SINK, 21.0 - SINK)     # component side, towards the south wall
USB = (-4.5, 4.5, -15.5, -12.3, -SINK, 7.5 - SINK)            # USB-C receptacle at the bottom end
CELL = (-12.5, 12.5, -8.1, 11.9, 0.0, 9.0)                    # Liter Energy 902025, flat, leads/PCM end west
JST_CELL = (-6.0, 0.0, 13.0, 16.3, 0.0, 4.5)                  # cell's own plug (west half of the mated pair)
JST_PIG = (0.0, 6.0, 13.0, 16.3, 0.0, 4.5)                    # pigtail plug, the one soldered on BAT+/BAT-
BUTTON = (12.9, 16.4, -6.0, 0.0, 0.0, 3.5)                    # 3.5 x 6 mm 2-pin switch, upside down
BOARD = (-15.24, 15.24, -5.08, 5.08, 11.5, 13.1)              # perfboard 30.5 x 10.2, copper side down
LED = (0.0, 0.0, 2.5, 13.1, 21.7)                             # x, y, radius, z0, z1 (flange r 2.9)
POSTS = [(-14.4, 3.2), (14.4, 3.2)]                           # board posts, diameter 2.5, 0..11.5
POST_R = 1.25
USB_WINDOW = (-6.5, 6.5, -17.65, -10.15)                      # floor opening for the cable plug
PCB_SLOT = (-9.2, 9.2, -12.5, -10.9)                          # floor opening for the XIAO's bottom edge
BUTTON_HOLE = (14.65, -3.0, 1.75)                             # floor hole for the plunger, diameter 3.5
LID_HOLE = (0.0, 0.0, 2.75)                                   # hole in what sits on top, diameter 5.5
BAT_PADS = (0.0, -11.1, 4.5)                                  # ASSUMED centre of BAT+/BAT- (measure yours)


def pad(edge, n):
    """Castellated pad n (1 = USB-C end) on the east (D0..D6) or west (5V, GND, 3V3, D10, D9...) edge."""
    x = 8.9 if edge == "E" else -8.9
    return (x, -10.9, -SINK + 2.88 + 2.54 * (n - 1))


def hole(name):
    col = "ABCDEFGHIJKL".index(name[0])
    row = int(name[1:])
    return (-13.97 + 2.54 * col, 3.81 - 2.54 * (row - 1), 11.5)


# --- wires: (key, colour, label, from, to, waypoints, slack) --------------------------------------------------------
# slack: extra length on top of the path, so the joint can be made and the board lifted out (see assembly.md 2.4)
WIRES = [
    ("P", "#e65100", "pigtail (both wires)", "BAT+ / BAT- pads", "back of the pigtail plug",
     [BAT_PADS, (0.0, -9.6, 2.0), (12.0, -9.6, 2.0), (14.65, -7.5, 5.0), (14.65, -6.5, 8.0), (14.65, 0.5, 8.0),
      (16.7, 1.8, 8.0), (16.7, 4.6, 8.0), (15.0, 8.5, 10.5), (12.2, 12.8, 10.5), (11.0, 14.4, 4.0),
      (6.6, 14.65, 2.25)], 6),
    ("C", "#6d4c41", "cell leads (factory)", "cell, west end", "back of the cell's plug",
     [(-12.5, 6.0, 4.5), (-14.6, 6.5, 6.0), (-14.2, 9.5, 10.5), (-12.2, 12.8, 10.5), (-11.0, 14.4, 4.0),
      (-6.6, 14.65, 2.25)], 0),
    ("0", "#d32f2f", "wire 0", "board A4", "XIAO D0",
     [hole("A4"), (-13.97, -5.6, 11.0), (-8.0, -10.2, 11.0), (7.5, -10.2, 11.0), (8.6, -10.6, 3.0), pad("E", 1)], 20),
    ("2", "#2e7d32", "wire 2", "board J4", "XIAO D2",
     [hole("J4"), (8.89, -5.6, 11.0), (8.2, -10.3, 9.0), pad("E", 3)], 20),
    ("3", "#1565c0", "wire 3", "board L4", "XIAO D3",
     [hole("L4"), (13.97, -5.6, 11.0), (9.6, -10.3, 10.0), pad("E", 4)], 20),
    ("N", "#212121", "wire N", "board F4", "XIAO GND",
     [hole("F4"), (-1.27, -5.6, 11.0), (-7.6, -10.3, 8.0), pad("W", 2)], 20),
    ("S", "#9e9e9e", "wire S", "board E4", "button pin 1",
     [hole("E4"), (-3.81, -5.6, 11.0), (-3.81, -9.75, 4.0), (12.0, -9.75, 3.0), (14.65, -7.6, 5.0),
      (14.65, -6.3, 6.5)], 15),
    ("9", "#f9a825", "wire D9", "button pin 2", "XIAO D9",
     [(14.65, 0.3, 6.5), (14.65, -3.0, 8.5), (14.65, -7.6, 5.0), (12.0, -9.85, 3.0), (-8.0, -9.85, 3.0),
      (-8.6, -10.6, 8.0), pad("W", 5)], 10),
    ("1", "#8e24aa", "D1 lead", "XIAO D1", "free end, capped",
     [pad("E", 2), (7.0, -9.8, 1.5), (4.0, -9.8, 1.0)], 0),
]
D1_LENGTH = 40
LABELS = {  # where each wire's "key: cut length" goes on the top view (x, y, anchor)
    "P": (17.0, 9.0, "start"), "0": (-14.0, -7.6, "end"), "2": (9.6, -6.2, "start"), "3": (14.2, -8.6, "start"),
    "N": (-0.6, -7.0, "start"), "S": (-4.2, -6.2, "end"), "9": (-9.4, -9.4, "end"), "1": (5.0, -8.8, "start"),
}  # fixed: the recovery lead, coiled next to the USB-C window


def path_len(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def round_up5(v):
    return int(math.ceil(v / 5.0) * 5)


def cut_len(w):
    key, _, _, _, _, pts, slack = w
    if key == "1":
        return D1_LENGTH
    if key == "C":
        return None
    return round_up5(path_len(pts) + STRIP + slack)


# --- SVG helpers --------------------------------------------------------------------------------------------------
FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

    def add(self, s):
        self.items.append(s)

    def text(self, x, y, s, size=12, anchor="middle", weight="normal", fill="#222"):
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" '
                 f'font-weight="{weight}" fill="{fill}">{s}</text>')

    def rect(self, x0, y0, x1, y1, fill, stroke="#333", width=1.2, extra=""):
        x, y = min(x0, x1), min(y0, y1)
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{abs(x1 - x0):.1f}" height="{abs(y1 - y0):.1f}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>')

    def circle(self, x, y, r, fill, stroke="#333", width=1.2, extra=""):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{width}" {extra}/>')

    def poly(self, pts, stroke, width=2.4, extra=""):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{width}" '
                 f'stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                    f'viewBox="0 0 {self.w} {self.h}">\n<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n')
            f.write("\n".join(self.items))
            f.write("\n</svg>\n")


DASH = 'stroke-dasharray="5,3"'


def legend(svg, x, y):
    svg.text(x, y, "Wires (cut length = from the joint to the plug or pad, stripped end included)", 13, "start",
             "bold")
    y += 22
    for w in WIRES:
        key, colour, label, a, b, pts, _ = w
        svg.poly([(x, y - 4), (x + 26, y - 4)], colour, 4)
        c = cut_len(w)
        tail = (f"path {path_len(pts):.0f} mm, cut {c} mm" if key not in ("C", "1") else
                (f"factory, path {path_len(pts):.0f} mm: extra folded in the NW corner" if key == "C" else
                 f"{D1_LENGTH} mm, coiled by the USB-C window"))
        svg.text(x + 34, y, f"{label}: {a} -> {b}, {tail}", 12, "start")
        y += 19
    return y


def top_view(path):
    S = 15.0
    W, H = 1420, 700
    cx, cy = 330, 360
    svg = Svg(W, H)

    def P(x, y):
        return cx + x * S, cy - y * S

    def R(box, fill, stroke="#333", width=1.2, extra=""):
        x0, y0 = P(box[0], box[2])
        x1, y1 = P(box[1], box[3])
        svg.rect(x0, y0, x1, y1, fill, stroke, width, extra)

    svg.text(W / 2, 30, "Lamp base, top view (to scale, 1 square = 5 mm)", 20, weight="bold")
    svg.text(W / 2, 52, "Inner Ø 36.5 mm. Nothing in the wall: every opening is in the floor or in what sits on top.",
             13, fill="#555")
    for g in range(-20, 21, 5):
        a, b = P(g, -20), P(g, 20)
        svg.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#eeeeee"/>')
        a, b = P(-20, g), P(20, g)
        svg.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#eeeeee"/>')
        svg.text(*P(g, -21.4), str(g), 10, fill="#888")
        svg.text(P(-21.2, g)[0], P(0, g)[1] + 4, str(g), 10, "end", fill="#888")
    svg.circle(cx, cy, R_IN * S, "#fafafa", "#555", 3)
    # floor openings
    R(USB_WINDOW, "#ffe0e0", "#c62828", 1.5, DASH)
    R(PCB_SLOT, "#ffe0e0", "#c62828", 1.5, DASH)
    svg.circle(*P(BUTTON_HOLE[0], BUTTON_HOLE[1]), BUTTON_HOLE[2] * S, "#ffe0e0", "#c62828", 1.5, DASH)
    # parts, bottom to top
    R(CELL, "#cfd8dc", "#455a64", 1.5)
    svg.text(*P(0, 7.6), "cell 902025 (9 mm thick, on the floor)", 12, fill="#37474f")
    svg.text(*P(-9.5, 1.5), "leads / PCM end", 10, fill="#37474f")
    R(JST_CELL, "#fff3e0", "#6d4c41")
    R(JST_PIG, "#ffe0b2", "#e65100")
    svg.text(*P(-3.0, 17.3), "cell plug", 10)
    svg.text(*P(3.2, 17.3), "pigtail plug", 10, fill="#e65100")
    R(BUTTON, "#e1bee7", "#6a1b9a", 1.5)
    R(XIAO_COMP, "#c8e6c9", "#2e7d32")
    R(XIAO, "#1b5e20", "#1b5e20")
    R(USB, "#9e9e9e", "#424242")
    svg.text(*P(0, -14.4), "USB-C", 11, fill="#fff")
    svg.text(*P(-13.5, -14.5), "XIAO MG24 upright", 11, "end", fill="#1b5e20")
    for px, py in POSTS:
        svg.circle(*P(px, py), POST_R * S, "#bdbdbd", "#424242")
    R(BOARD, "rgba(230,215,168,0.55)", "#8d6e63", 2, 'fill-opacity="0.55" stroke-dasharray="8,4"')
    svg.text(*P(-8.5, -1.6), "perfboard (z 11.5-13.1)", 11, fill="#5d4037")
    svg.circle(*P(LED[0], LED[1]), LED[2] * S, "#fff8e1", "#f57f17", 2)
    svg.circle(*P(LID_HOLE[0], LID_HOLE[1]), LID_HOLE[2] * S, "none", "#c62828", 1.5, DASH)
    svg.text(*P(0, 0.4), "LED", 10, weight="bold")
    # BAT pads
    bx, by = P(BAT_PADS[0], BAT_PADS[1])
    svg.rect(bx - 22, by - 4, bx - 4, by + 4, "#ffcc80", "#e65100")
    svg.rect(bx + 4, by - 4, bx + 22, by + 4, "#ffcc80", "#e65100")
    svg.text(bx - 13, by + 18, "BAT-", 9, fill="#e65100")
    svg.text(bx + 13, by + 18, "BAT+", 9, fill="#e65100")
    # wires
    for w in WIRES:
        key, colour, label, _, _, pts, _ = w
        svg.poly([P(p[0], p[1]) for p in pts], colour, 3.0 if key == "P" else 2.2,
                 'stroke-dasharray="2,3"' if key == "1" else "")
        c = cut_len(w)
        if c:
            lx, ly, anchor = LABELS[key]
            svg.text(*P(lx, ly), f"{key}: {c}", 11, anchor, "bold", colour)
    # north arrow
    svg.add(f'<line x1="{cx + 300}" y1="130" x2="{cx + 300}" y2="90" stroke="#333" stroke-width="2.5"/>')
    svg.add(f'<polygon points="{cx + 300},80 {cx + 293},94 {cx + 307},94" fill="#333"/>')
    svg.text(cx + 300, 74, "N", 14, weight="bold")
    # key
    x, y = 690, 100
    keys = [("#ffe0e0", "#c62828", "floor openings: USB-C window 13 x 7.5, XIAO edge slot 18.4 x 1.6, button hole Ø 3.5"),
            ("none", "#c62828", "LED hole Ø 5.5 in what sits on top (dashed circle)"),
            ("#bdbdbd", "#424242", "two posts Ø 2.5 x 11.5 mm, glued to the floor, carry the perfboard"),
            ("#e1bee7", "#6a1b9a", "button 3.5 x 6 mm, plunger down through the floor"),
            ("#ffe0b2", "#e65100", "mated 1.25 mm plug pair, on its side in the north gap")]
    for fill, stroke, t in keys:
        svg.rect(x, y - 11, x + 22, y + 3, fill, stroke, 1.5)
        svg.text(x + 30, y, t, 12, "start")
        y += 21
    y = legend(svg, x - 0, y + 22)
    svg.text(x, y + 14, "Wire labels on the drawing: key: cut length in mm.", 12, "start", fill="#555")
    svg.text(x, y + 32, "BAT pad position is assumed (x 0, 4.5 mm up): measure yours, assembly.md 2.4.", 12,
             "start", fill="#555")
    svg.save(path)


def section(path):
    S = 15.0
    W, H = 1180, 560
    ox, oz = 340, 420   # screen position of (y = 0, z = 0)
    svg = Svg(W, H)

    def P(y, z):
        return ox + y * S, oz - z * S

    def R(y0, y1, z0, z1, fill, stroke="#333", width=1.2, extra=""):
        a, b = P(y0, z0), P(y1, z1)
        svg.rect(a[0], a[1], b[0], b[1], fill, stroke, width, extra)

    svg.text(W / 2, 30, "Side section, south (XIAO) to north (plug), seen from the east (to scale)", 20, weight="bold")
    svg.text(W / 2, 52, "Button and posts are off-centre (x ≈ ±14.5): drawn dashed, projected onto this plane.",
             13, fill="#555")
    for z in range(0, 25, 5):
        svg.text(P(-21, z)[0], P(0, z)[1] + 4, f"z {z}", 10, "end", fill="#888")
    # base: floor (thickness assumed) and walls
    R(-R_IN - 2, R_IN + 2, -FLOOR, 0, "#eceff1", "#607d8b", 1.2, 'stroke-dasharray="4,2"')
    R(-R_IN - 2, -R_IN, -FLOOR, H_IN, "#eceff1", "#607d8b")
    R(R_IN, R_IN + 2, -FLOOR, H_IN, "#eceff1", "#607d8b")
    a, b = P(-R_IN - 2, H_IN), P(R_IN + 2, H_IN)
    svg.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#c62828" '
            f'stroke-width="1.5" {DASH}/>')
    svg.text(b[0] + 8, b[1] + 4, "rim, z 19.5: lid / shade sits here", 11, "start", fill="#c62828")
    # openings in the floor (cut through)
    R(USB_WINDOW[2], USB_WINDOW[3], -FLOOR, 0, "#ffffff", "#c62828", 1.5, DASH)
    R(BUTTON_HOLE[1] - BUTTON_HOLE[2], BUTTON_HOLE[1] + BUTTON_HOLE[2], -FLOOR, 0, "#ffffff", "#c62828", 1.5, DASH)
    # parts
    R(CELL[2], CELL[3], 0, 9, "#cfd8dc", "#455a64", 1.5)
    svg.text(*P(2, 4.2), "cell, 9 mm", 12, fill="#37474f")
    R(JST_PIG[2], JST_PIG[3], 0, 4.5, "#ffe0b2", "#e65100")
    svg.text(*P(14.6, 5.6), "plugs", 10, fill="#e65100")
    R(BUTTON[2], BUTTON[3], 0, BUTTON[5], "none", "#6a1b9a", 1.5, DASH)
    svg.text(*P(-3.0, -3.6), "button (x 14.7), plunger in its floor hole", 10, fill="#6a1b9a")
    for _, py in POSTS:
        R(py - POST_R, py + POST_R, 0, 11.5, "none", "#424242", 1.2, DASH)
    svg.text(*P(5.6, 7.0), "posts (x ±14.4)", 10, "start", fill="#424242")
    svg.text(*P(9.0, -1.4), f"floor: {FLOOR:g} mm drawn, measure yours", 10, "start", fill="#607d8b")
    R(XIAO_COMP[2], XIAO_COMP[3], XIAO[4], XIAO[5], "#c8e6c9", "#2e7d32")
    R(XIAO[2], XIAO[3], XIAO[4], XIAO[5], "#1b5e20", "#1b5e20")
    R(USB[2], USB[3], USB[4], USB[5], "#9e9e9e", "#424242")
    svg.text(*P(-14, 21.0), "XIAO top = rim", 11, fill="#1b5e20")
    R(USB_WINDOW[2] + 0.3, USB_WINDOW[3] - 0.6, -FLOOR - 9, -SINK, "#eeeeee", "#757575", 1.2, DASH)
    svg.text(*P(-13.9, -FLOOR - 10.2), "USB-C cable plug from underneath", 11, fill="#424242")
    R(BOARD[2], BOARD[3], BOARD[4], BOARD[5], "#e6d7a8", "#8d6e63", 1.5)
    svg.text(*P(8.5, 12.0), "perfboard z 11.5-13.1", 11, "start", fill="#5d4037")
    R(-LED[2], LED[2], LED[3], LED[4] - 2.5, "#fff8e1", "#f57f17", 1.5)
    svg.add(f'<path d="M {P(-2.5, 19.2)[0]:.1f} {P(-2.5, 19.2)[1]:.1f} A {2.5 * S:.1f} {2.5 * S:.1f} 0 0 1 '
            f'{P(2.5, 19.2)[0]:.1f} {P(2.5, 19.2)[1]:.1f}" fill="#fff8e1" stroke="#f57f17" stroke-width="1.5"/>')
    R(-2.9, 2.9, LED[3], LED[3] + 1.0, "#fff8e1", "#f57f17", 1.5)
    R(-LID_HOLE[2], LID_HOLE[2], H_IN, H_IN + 2.0, "none", "#c62828", 1.5, DASH)
    svg.text(*P(0, 23.2), "LED out through a Ø 5.5 hole on the axis", 11, fill="#c62828")
    # gaps
    def dim(y, z0, z1, t):
        a, b = P(y, z0), P(y, z1)
        svg.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#000" '
                f'stroke-width="1"/>')
        svg.text(a[0] + 6, (a[1] + b[1]) / 2 + 4, t, 10, "start")
    dim(-1.0, 9.0, 11.5, "≥ 1.9 free")
    # wires, projected on (y, z)
    for key, colour, _, _, _, pts, _ in WIRES:
        if key in ("C",):
            continue
        svg.poly([P(p[1], p[2]) for p in pts], colour, 2.0, 'stroke-opacity="0.85"')
    bx, bz = P(BAT_PADS[1], BAT_PADS[2])
    svg.circle(bx, bz, 4, "#ffcc80", "#e65100")
    svg.text(bx - 8, bz + 4, "BAT pads", 10, "end", fill="#e65100")
    svg.save(path)


def ascii_top():
    cols = [x / 2.0 for x in range(-40, 41)]
    rows = list(range(20, -21, -1))
    grid = [[" "] * len(cols) for _ in rows]

    def put(x, y, ch):
        j = int(round((x + 20) * 2))
        i = int(round(20 - y))
        if 0 <= i < len(rows) and 0 <= j < len(cols):
            grid[i][j] = ch

    def box(b, ch, outline=False):
        for i, y in enumerate(rows):
            for j, x in enumerate(cols):
                if b[0] <= x <= b[1] and b[2] - 0.5 <= y <= b[3] + 0.5:
                    edge = x - b[0] < 0.5 or b[1] - x < 0.5 or y - b[2] < 0.5 or b[3] - y < 0.5
                    if not outline or edge:
                        grid[i][j] = ch

    def seg(a, b, ch):
        n = int(math.dist(a[:2], b[:2]) * 4) + 1
        for k in range(n + 1):
            t = k / n
            put(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, ch)

    for i, y in enumerate(rows):
        for j, x in enumerate(cols):
            r = math.hypot(x, y)
            if abs(r - R_IN) < 0.6:
                grid[i][j] = "o"
    box(USB_WINDOW, "=", outline=True)
    box(PCB_SLOT, "=", outline=True)
    box(CELL, "C", outline=True)
    box((JST_CELL[0], JST_PIG[1], JST_CELL[2], JST_CELL[3]), "J")
    box(BUTTON, "T")
    box(XIAO_COMP, "X")
    box(XIAO, "X")
    box(USB, "U")
    for px, py in POSTS:
        put(px, py, "#")
        put(px - 0.5, py, "#")
        put(px + 0.5, py, "#")
    for key, _, _, _, _, pts, _ in sorted(WIRES, key=lambda w: w[0] == "P"):
        ch = {"P": "~", "C": "*", "9": "9", "S": "s", "1": "1"}.get(key)
        if ch:
            for a, b in zip(pts, pts[1:]):
                seg(a, b, ch)
    put(LED[0], LED[1], "+")
    put(BUTTON_HOLE[0], BUTTON_HOLE[1], "@")
    ruler = "     " + "".join("|" if (x * 2) % 10 == 0 else " " for x in cols)
    out = [ruler]
    for i, y in enumerate(rows):
        lab = f"{y:+d}" if y % 5 == 0 else ""
        out.append(f"{lab:>4} " + "".join(grid[i]).rstrip())
    out.append(ruler)
    out.append("     x: -20                -10                0                 +10                +20 mm")
    return "\n".join(out)


def lengths_table():
    lines = ["| Wire | From → to | Path (mm) | Cut length (mm) |", "|---|---|---|---|"]
    for w in WIRES:
        key, _, label, a, b, pts, _ = w
        c = cut_len(w)
        lines.append(f"| {label} | {a} → {b} | {path_len(pts):.0f} | {c if c else 'factory'} |")
    return "\n".join(lines)


def main():
    if "--ascii" in sys.argv:
        print(ascii_top())
        return
    if "--lengths" in sys.argv:
        print(lengths_table())
        return
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "docs", "img")
    os.makedirs(out, exist_ok=True)
    top_view(os.path.join(out, "base-top.svg"))
    section(os.path.join(out, "base-section.svg"))
    print("wrote docs/img/base-top.svg and docs/img/base-section.svg")


if __name__ == "__main__":
    main()
