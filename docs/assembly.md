# Final assembly: perfboard and base (Ø 36.5 × 19.5 mm)

> Validation level: **written**. Nobody on the agent side can build or fit this. Every dimension below comes from
> the operator's measurement of the base (inner Ø 36.5 mm, inner height 19.5 mm, 2026-11-24), from datasheet or
> typical part sizes, or from estimates marked "≈". **Do the paper mock-up in §5.1 before cutting or gluing
> anything.** The electrical design is unchanged: same pins, same resistors, same rules as `wiring.md`.

Read first: `wiring.md` (resistors, button, **Battery connection** steps 1–5), `hardware-assumptions.md` H1, H2, H8,
H11, H14. Pins: `pinout.md`.

**Operator's rules for the base (2026-11-29):** nothing in the wall (no hole, no ledge, nothing to cut or drill
there). The LED comes out through a hole in what sits on top, so its height does not matter. The USB-C comes out
underneath, using the margin under the floor, and the button is pressed from underneath too, next to the USB-C.

## 1. Choice of placement: XIAO upright, USB-C through the floor

Sizes used (check yours with calipers, §5.1):

| Part | Size | Source |
|---|---|---|
| Base, inside | Ø 36.5 mm, 19.5 mm high (from the inner floor to the rim) | operator, measured |
| XIAO MG24 | 21 × 17.8 mm PCB [S1]; ≈ 1.2 mm PCB; ≈ 3.2 mm USB-C receptacle on the component side | Seeed wiki; receptacle: typical mid-size USB-C |
| Cell Liter Energy 902025 | 9 × 20 × 25 mm (thickness × width × length), leads from a 20 mm end | part number; measure (the PCM end can add 1–2 mm) |
| 5 mm RGB LED | ≈ 8.6 mm tall with its flange, body Ø 5.0, flange Ø ≈ 5.8 mm | typical 5 mm LED |
| ¼ W resistor | body ≈ 6.3 × 2.5 mm | typical |
| Button | **3.5 × 6 mm, 2 pins**, through-hole (§3.4) | typical "3 × 6 mm tactile switch, 2 pin" |
| USB-C cable plug | overmould ≤ 12.35 × 6.5 mm (USB-C specification maximum; most cables are smaller) | |

Three ways to place the XIAO were compared (2026-11-24); the choice is unchanged:

| | Upright, USB-C down through the floor (**chosen**) | Tilted | Flat, USB-C through a side slot |
|---|---|---|---|
| Height | 21.0 mm: sunk 1.5 mm into the floor opening, its top is **flush with the rim** (§2) | needs ≈ 33–45° to get under 19.5 mm | ≈ 3.5 mm thick |
| Room left for the cell (20 × 25 mm flat) | yes, 3 mm from the XIAO, ≈ 1 mm to the wall at its two far corners | no | no side by side (17.8 + 20 = 37.8 mm > 36.5 mm): 3-layer stack only |
| USB-C | from underneath, through the floor | at an angle through the floor | **side slot in the wall: now excluded** |
| Antenna | top end, at the rim, nothing metal over it | | sandwiched between the cell and the perfboard |

**Female headers: no.** A socketed XIAO needs male pins on the XIAO (plastic spacer ≈ 2.5 mm) in a female header
(standard strip insulator **≈ 8.5 mm** tall, low-profile **≈ 5 mm**; typical catalogue values), plus a carrier board
(1.6 mm): ≈ 12.5 mm (standard) or ≈ 9 mm (low-profile) more height. The XIAO is wired directly on its castellated
pads.

**Why the XIAO is sunk 1.5 mm.** Standing on the inner floor, the XIAO would stand 1.5 mm above the rim. Sunk
1.5 mm into the floor opening (the "margin underneath"), its top is flush with the rim and what sits on top rests on
it, which also holds the XIAO down when the cable is pushed in. That needs the floor to be at least 1.5 mm thick, or
the base to stand on a rim or feet that keep its underside off the table. Otherwise the XIAO stands on the floor,
1.5 mm above the rim; the wire lengths below change by less than 2 mm (question 2 in §7).

## 2. The whole lamp in the base: top view, side section, every wire

Coordinates in mm, origin at the centre of the base on the inner floor, **south = the XIAO side, north = the
plug side**, z = height above the inner floor. Drawings generated to scale from one set of coordinates by
`scripts/draw_base.py` (run it again after any change; `--ascii` and `--lengths` print the text versions below).

![Lamp base, top view](img/base-top.svg)

![Lamp base, side section](img/base-section.svg)

### 2.1 Top view (ASCII, to scale: 1 character = 0.5 mm wide, 1 line = 1 mm)

```
     |         |         |         |         |         |         |         |         |
 +20 
     
                                  ooooooooooooooooooooooo
                             ooooooo                   ooooooo
                          ooooo  JJJJJJJJJJJJJJJJJJJJJJJJJ  ooooo
 +15                   oooo******JJJJJJJJJJJJJJJJJJJJJJJJJ~~~~~~oooo
                    oo*****      JJJJJJJJJJJJJJJJJJJJJJJJJ      ~~~~~oo
                  oo**           JJJJJJJJJJJJJJJJJJJJJJJJJ           ~~oo
                ooo**CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC~~ooo
               ooo**C                                                 C~~ooo
 +10          oo ** C                                                 C  ~~oo
            ooo **  C                                                 C   ~~ooo
           ooo  *   C                                                 C    ~~ooo
          ooo   *   C                                                 C     ~~ooo
          oo    *****                                                 C      ~ oo
  +5     ooo        C                                                 C       ~ooo
         oo         C                                                 C       ~ oo
        ooo    ###  C                                                 C  ###  ~ ooo
        oo          C                                                 C       ~  oo
        oo          C                                                 C    ~~~   oo
  +0    oo          C                        +                        CTTT~TTT   oo
        oo          C                                                 CTTT~TTT   oo
        oo          C                                                 CTTT~TTT   oo
        ooo         C                                                 CTTT@TTT  ooo
         oo         C                s                                CTTT~TTT  oo
  -5     ooo        C                s                                CTTT~TTT ooo
          oo        C                s                                CTTT~TTT oo
          ooo       C                s                                C   ~   ooo
           ooo      CCCCCCCCCCCCCCCCCsCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC ~~~  ooo
            ooo                      s                               ~~~~   ooo
 -10          oo            99999999999999999~~~~~~~~~~~~~~~~~~~~~~~~~9    oo
               ooo         99XXXXXXXXXXXXXXXX~XXXXXXXXXXXXXXXX11         ooo
                oooo       =XXXXXXXXUUUUUUUUUUUUUUUUUUUXXXXXXXX=       oooo
                  oooo     =XXXXXXXXUUUUUUUUUUUUUUUUUUUXXXXXXXX=     oooo
                    oooo    XXXXXXXXUUUUUUUUUUUUUUUUUUUXXXXXXXX    oooo
 -15                   oooo XXXXXXXXUUUUUUUUUUUUUUUUUUUXXXXXXXX oooo
                          ooXXXXXXXXUUUUUUUUUUUUUUUUUUUXXXXXXXXoo
                             ooo=ooo                   ooo=ooo
                                ===========================
     
 -20 
     |         |         |         |         |         |         |         |         |
     x: -20                -10                0                 +10                +20 mm
```

| Mark | What | Where (x, y in mm) | z (mm) |
|---|---|---|---|
| `o` | base wall, inner Ø 36.5: **nothing is fixed to it or cut in it** | r = 18.25 | 0–19.5 |
| `X` / `U` | XIAO upright, component side towards the south wall; `U` = its USB-C receptacle | x −8.9…+8.9; PCB y −12.3…−11.1, pad face y −11.1 | **−1.5…19.5** (sunk 1.5 mm, top flush with the rim) |
| `=` | floor opening, one piece: USB-C window **13 × 7.5 mm** + slot **18.4 × 1.6 mm** for the XIAO's bottom edge | window x −6.5…+6.5, y −17.65…−10.15; slot x −9.2…+9.2, y −12.5…−10.9 | through the floor |
| `C` | cell, flat on the floor, leads/PCM end to the **west** | x −12.5…+12.5, y −8.1…+11.9 | 0–9.0 |
| `J` | mated 1.25 mm plug pair, lying on its side: **cell's plug west half, pigtail plug east half** | x −6…+6, y +13.0…+16.3 | 0–4.5 |
| `T` | button 3.5 × 6 mm, **upside down on the floor**, plunger in the floor hole `@` | x +12.9…+16.4, y −6.0…0.0; hole Ø 3.5 at (14.65, −3.0) | 0–≈ 6 with its legs |
| `#` | two posts Ø 2.5 mm carrying the perfboard, glued to the floor and under the board | (−14.4, +3.2) and (+14.4, +3.2) | 0–11.5 |
| `+` | LED on the axis of the base; hole Ø 5.5 in what sits on top, on the same axis | 0, 0 | 13.1–≈ 21.7 |
| `~` | **pigtail** (both wires together): BAT pads → XIAO–cell gap → east → over the button → outside the east post → over the cell's north-east corner → pigtail plug | | 2–10.5 |
| `*` | cell's own leads: west end → north-west → cell's plug | | 4–10.5 |
| `s` / `9` | button wires: `s` from board hole E4 down into the gap, then east to the button; `9` from the button back along the gap to the XIAO's D9 pad | | 3–11 |
| `1` | D1 recovery lead, capped, coiled by the USB-C window | | ≈ 1–4 |

The board wires `0`, `2`, `3`, `N` are not drawn in ASCII (they run under the board's south edge then down the
XIAO's pad face, see the SVG). The perfboard (30.5 × 10.2 mm, x ±15.24, y ±5.08, z 11.5–13.1) sits above the cell,
centred on the axis.

### 2.2 Openings: floor and top only

| Opening | Size | Position | Notes |
|---|---|---|---|
| USB-C window | 13 × 7.5 mm | centred on the receptacle, x ±6.5, y −17.65…−10.15 | passes a cable plug overmould up to 12.35 × 6.5 mm (USB-C maximum). Its two southern corners reach the foot of the wall by ≈ 0.6 mm: cut the floor only, round those corners if the wall's foot is in the way |
| XIAO edge slot | 18.4 × 1.6 mm, joined to the window | x ±9.2, y −12.5…−10.9 | lets the XIAO's bottom 1.5 mm into the floor. If a component on the XIAO's component side sits within 1.5 mm of its bottom edge outside x ±6.5, widen the slot there (mock-up, step 2) |
| Button hole | Ø 3.5 mm | centre (14.65, −3.0): east of the USB-C window, ≈ 11 mm from its east edge | the closest place on the floor where a switch fits, §3.4 |
| LED hole | Ø 5.5 mm | in what sits on top, on the base's axis | LED body Ø 5.0 passes, its flange (Ø ≈ 5.8) stays under. Its tip is ≈ 2.2 mm above the rim, so it shows through a top up to ≈ 2 mm thick; thicker, it stays inside the hole (operator: no constraint) |

No ledge, no hole, no glue line needs to be in the wall. Hot glue only touches the floor, the parts and the wires.

### 2.3 Heights (side section)

| Part | z (mm) |
|---|---|
| XIAO | −1.5 … 19.5 (top flush with the rim; antenna end up) |
| XIAO pads (pad face, y −11.1), from the USB-C end | D0 / 5V 1.4, D1 / GND 3.9, D2 / 3V3 6.5, D3 / D10 9.0, D4 / D9 11.5 |
| cell | 0 … 9.0 |
| plug pair, on its side | 0 … 4.5 |
| button (upside down) and its legs | 0 … ≈ 6 |
| posts | 0 … 11.5 |
| perfboard (copper side down, Kapton) | 11.5 … 13.1, **≥ 1.9 mm free above the cell** for swelling |
| resistors | 13.1 … 15.6 |
| LED | 13.1 … ≈ 21.7 (through the top) |

### 2.4 Every wire, with its length

Cut length = the length of insulated + stripped wire from the joint (or the back of the plug's housing) to the
other end, **the 2 mm stripped end included**. It is the path measured on the coordinates above plus a margin: 6 mm
for the pigtail (strain-relief bend at the pads, one re-solder), 20 mm for the four board wires (so the board can be
lifted out and turned over), 10–15 mm for the button wires.

| Wire | From → to | Path (mm) | Cut length (mm) | Colour |
|---|---|---|---|---|
| **pigtail** (2 wires) | XIAO BAT+ / BAT− pads → back of the pigtail plug | 56 | **65** (min 58, max 75) | as supplied |
| cell's leads | cell, west end → back of the cell's plug | 23 | factory, **never cut** | |
| `0` | board A4 → XIAO D0 | 35 | 60 | red |
| `2` | board J4 → XIAO D2 | 10 | 35 | green |
| `3` | board L4 → XIAO D3 | 10 | 35 | blue |
| `N` | board F4 → XIAO GND | 15 | 40 | black |
| `S` | board E4 → button pin 1 | 32 | 50 | white or grey |
| `9` | button pin 2 → XIAO D9 | 42 | 55 | yellow |
| D1 lead | XIAO D1 → free end, capped | – | 40 | any, not black |

**How long to leave on the pigtail plug before soldering it on BAT+/BAT−: 65 mm**, measured from the back of the
plug's housing to the end of each wire, stripped end included. The path is 56 mm; 58 mm is the strict minimum (path +
the 2 mm stripped end) and leaves no slack; **75 mm is the maximum**: longer, the extra loop has nowhere to go but
onto the cell. Both wires the same length.

That number assumes the BAT pads are near the middle of the XIAO's pad face, ≈ 6 mm above its bottom edge (Seeed:
BAT− is the pad nearer the USB-C, BAT+ the one farther). Your board decides: in the mock-up (§5.1 step 3) lay a
thread along the `~` path from your BAT pads to the pigtail plug's position and cut the pigtail to **thread + 9 mm**
(never more than thread + 19 mm). Add 1 mm for every mm your pads sit higher than 6 mm above the XIAO's bottom edge.

The cell's leads: the plug pair sits where they reach. Their path is ≈ 23 mm; small cells usually come with
40–60 mm. Fold the extra in a flat S in the north-west corner (x −14…−7, y +12…+16), beside the plug pair, never on
the cell. If they are shorter than 23 mm, the pair moves west along the north gap and the pigtail gets longer by the
same amount (keep it ≤ 75 mm). Never cut or re-solder the cell's own leads.

### 2.5 Clearances

| Between | Gap |
|---|---|
| XIAO pad face ↔ cell (south edge) | 3.0 mm (pigtail, `s`, `9` and the D1 lead pass here at floor level) |
| cell top ↔ lowest point under the perfboard (joints trimmed ≤ 0.5 mm + Kapton) | ≥ 1.9 mm |
| cell far corners (±12.5, +11.9) ↔ wall | ≈ 1 mm: wires cross these corners **above** the cell (z ≈ 10.5), not beside it |
| cell east end ↔ button | 0.4 mm |
| button south-east corner ↔ wall | ≈ 0.8 mm |
| posts ↔ cell ends | ≥ 0.6 mm |
| east post ↔ wall | ≈ 2.3 mm (the pigtail passes here) |
| perfboard corners ↔ wall | ≥ 1.9 mm |
| XIAO top ↔ rim | 0 (flush) |

## 3. Perfboard layout, hole by hole

**Board**: single-sided FR4 prototype board, 2.54 mm pitch, round pads, 1.6 mm thick. Keep **12 columns × 4 rows**
of holes (A–L × 1–4): **30.5 × 10.2 mm**. To cut it: count 14 × 6 holes, score both faces with a knife along the
outer row and column of holes on each side (through the hole centres), several passes against a steel ruler, snap
over a table edge, file the edges flat. Then round the four corners with a file (≈ 1 mm), wear a mask: FR4 dust
is an irritant. Do not cut with scissors (it splits).

Orientation used everywhere: **row 1 north (plug side), row 4 south (XIAO side), column A west, L east**, parts
side up. Mark "A1" on the parts side with a pen before starting.

### 3.1 Parts side (seen from above)

![Perfboard, parts side](img/perfboard-parts-side.svg)

Drawings to scale, generated from the tables of this section by `scripts/draw_perfboard.py` (run it again after any
change to the layout). The ASCII grids below say the same thing.

```
      A    B    C    D    E    F    G    H    I    J    K    L
 1    ·    ·    ·    ·    ·    ·    g━━━━━[ 220 Ω ]━━━━━g    ·
 2    r━━━━━[ 100 Ω ]━━━━━r    R    G    ·    ·    ·    ·    ·
 3    ·    ·    ·    ·    ·    C    B    b━━━━━[ 100 Ω ]━━━━━b
 4    0    ·    ·    ·    S    N    ·    ·    ·    2    ·    3
```

| Hole | What goes in it |
|---|---|
| F2 | LED **R** leg |
| G2 | LED **G** leg |
| F3 | LED **common cathode** (longest leg) |
| G3 | LED **B** leg |
| A2, E2 | red resistor **100 Ω** (lying flat, body over B2–D2) |
| G1, K1 | green resistor **220 Ω** (body over H1–J1) |
| H3, L3 | blue resistor **100 Ω** (body over I3–K3) |
| A4 | wire `0` → XIAO **D0** (red wire) |
| J4 | wire `2` → XIAO **D2** (green wire) |
| L4 | wire `3` → XIAO **D3** (blue wire) |
| F4 | wire `N` → XIAO **GND** pad (black wire) |
| E4 | wire `S` → button pin 1 (white or grey wire) |

The LED: a 5 mm RGB LED has its 4 legs in a line at ≈ 1.27 mm, in the order **R – C – G – B** (C = cathode, the
longest leg). Check yours first with the multimeter's diode test (black probe on the long leg, red probe on each
other leg: that colour glows faintly; `hardware-assumptions.md` H3). Then bend the legs into a 2 × 2 square: hold
the LED with the legs in a line from west to east (R west), bend **R and G slightly north** (into row 2) and **C
and B slightly south** (into row 3), legs straight down otherwise. The LED then sits on its flange, centred between
F2, G2, F3 and G3, which is the centre of the board and of the base.

The resistors lie flat, 4 holes apart (10.16 mm), body touching the board. Same values as the breadboard: **never
below 100 Ω on red** (`wiring.md`).

### 3.2 Copper side

![Perfboard, copper side seen from below](img/perfboard-copper-side.svg)

Every link (`━`, `┃`) is between **neighbouring** holes. Make it by bending the lead of one part flat onto the next
pad and soldering both, or with a piece of tinned wire (a resistor lead offcut) for the longer runs. No solder blob
across two pads that are not linked here.

```
COPPER SIDE seen THROUGH the board from above (X-ray, same orientation as the parts view)
      A    B    C    D    E    F    G    H    I    J    K    L
 1    ·    ·    ·    ·    ·    ·    ●    ·    ·    ●━━━━●    ·
                                    ┃              ┃
 2    ●    ·    ·    ·    ●━━━━●    ●    ·    ·    ●    ·    ·
      ┃                                            ┃
 3    ●    ·    ·    ·    ·    ●    ●━━━━●    ·    ●    ·    ●
      ┃                        ┃                   ┃         ┃
 4    ●    ·    ·    ·    ●━━━━●    ·    ·    ·    ●    ·    ●

COPPER SIDE seen from BELOW (board turned over left-to-right: columns read L ... A)
      L    K    J    I    H    G    F    E    D    C    B    A
 1    ·    ●━━━━●    ·    ·    ●    ·    ·    ·    ·    ·    ·
                ┃              ┃
 2    ·    ·    ●    ·    ·    ●    ●━━━━●    ·    ·    ·    ●
                ┃                                            ┃
 3    ●    ·    ●    ·    ●━━━━●    ●    ·    ·    ·    ·    ●
      ┃         ┃                   ┃                        ┃
 4    ●    ·    ●    ·    ·    ·    ●━━━━●    ·    ·    ·    ●
```

| Net | Holes joined on the copper side |
|---|---|
| red (D0) | F2–E2 (LED R → resistor), A2–A3–A4 (resistor → wire `0`) |
| green (D2) | G2–G1 (LED G → resistor), K1–J1–J2–J3–J4 (resistor → wire `2`; J1 and J3 are free pads under resistor bodies) |
| blue (D3) | G3–H3 (LED B → resistor), L3–L4 (resistor → wire `3`) |
| ground | F3–F4 (LED cathode → wire `N`), E4–F4 (button wire `S`) |

Every other pad stays bare. The four LED legs are neighbours of each other by construction (F2, G2, F3, G3): they
must **not** be joined. Trim every lead and link to **≤ 0.5 mm** above its joint (the copper side faces the cell),
then cover the whole copper side with one layer of **Kapton tape**.

### 3.3 Wires on the board

Insert each wire from the **copper side** (stripped 2 mm, tinned), insulation against the pad, solder on the copper
side, trim the copper that pokes out on the parts side. Lengths from §2.4:

| Wire | Hole → end | Cut length | Colour |
|---|---|---|---|
| `0` | A4 → XIAO D0 | 60 mm | red |
| `2` | J4 → XIAO D2 | 35 mm | green |
| `3` | L4 → XIAO D3 | 35 mm | blue |
| `N` | F4 → XIAO GND | 40 mm | black |
| `S` | E4 → button pin 1 | 50 mm | white or grey |
| `9` | button pin 2 → XIAO D9 | 55 mm | yellow |

That is **5 wires to the XIAO** (D0, D2, D3, D9, GND) and one ground for the LED and the button (the board's F4),
**never BAT−**.

### 3.4 The button: on the floor, pressed from underneath

The button stands **upside down on the floor**, plunger down into a Ø 3.5 mm hole, at (14.65, −3.0): in the gap
between the cell's east end and the wall, ≈ 11 mm east of the USB-C window. Both are reached from underneath.

Why there and why a smaller switch:

* Right beside the USB-C window there is no floor left: the XIAO fills the south chord of the circle from wall to
  wall (17.8 mm wide where the circle is ≈ 19 mm), and between the XIAO and the cell there are only 3 mm.
* The cell (20 × 25 mm) takes the middle. The free floor that remains is the east and west gaps (≤ 5.25 mm wide
  between the cell's end and the wall) and the north gap (≤ 5.85 mm deep, with the plug pair). **A 6 × 6 mm switch
  fits in none of them**; a **3.5 × 6 mm 2-pin** switch fits in the east gap, the one nearest the USB-C. The west gap
  is kept for the cell's PCM and leads.
* A 2-pin switch has no "diagonal" question: its two pins are the two sides of the switch.

Wiring is the one in `wiring.md` (D9 to GND through the switch, no resistor, no capacitor): pin 1 → wire `S` to the
board's ground (E4), pin 2 → wire `9` to the XIAO's D9. With the switch upside down its two legs point up: cut them
to ≈ 3 mm, solder the wires on them in the air, heat-shrink both (step 9).

**Switch height**: the plunger tip must end **inside the hole, 0–0.5 mm short of the floor's outer face**, or, if
the base stands on a rim or feet that keep the floor off the table, it may stick out by up to (that margin − 1 mm).
It must never reach the table, or the lamp's own weight presses it. Rule: plunger length (from the body's face to
its tip) ≈ floor thickness − 0.3 mm. These switches are sold by total height (body ≈ 2.5–3.5 mm + plunger), e.g.
3.5 × 6 × 4.3 / 5 / 6 / 7 mm: for a 2 mm floor, a 4.3–5 mm one; measure body and plunger with calipers before
gluing. Press it with a fingertip if it is flush, with a fingernail or a pen tip if it is recessed.

The hole: Ø 3.5 mm clears the small plunger and lets a fingertip reach it. Glue the switch body to the floor with a
fillet of hot glue around its four sides (it takes the press force); **no glue in the hole or on the plunger**.

### 3.5 What holds the perfboard: two posts on the floor

Two plastic posts, **Ø 2–3 mm × 11.5 mm**, glued under the board's two ends and to the floor, at (±14.4, +3.2):
beside the cell's ends, under holes A1–A2 and L1–L2. Use any non-conductive rod: a plastic cotton-bud stick
(≈ 2.5 mm, hollow), a 2–3 mm ABS/PS/acrylic rod, or two printed pins. Not metal (they stand next to the cell's
leads and the pigtail). Glued at both ends with hot glue they make a rigid frame: the board does not rest on the
cell (≥ 1.9 mm above it), on the XIAO or on the wall.

Rejected: foam on the cell (it would press on the cell as it swells), the board glued to the XIAO (it would hang on
the XIAO's pads), wall ledges (operator: nothing in the wall).

## 4. Bill of materials (final build)

| Qty | Part | Exact spec |
|---|---|---|
| 1 | Seeed Studio XIAO MG24 | the one already flashed (H12: standard, not Sense) |
| 1 | LiPo Liter Energy 902025 | 1 cell, 3.7 V, 400 mAh, **with PCM** (H1), charge ≥ 200 mA (H2) |
| 1 | 2-pin pigtail, **1.25 mm pitch** | the mating half of the cell's plug, with wires already crimped: sold as "JST 1.25 2-pin male + female with wires" (Molex PicoBlade-compatible). Pitch measured 1.25 mm (2026-11-24). If the cell's plug has a latch on top it is **JST-GH** instead, which does not mate with PicoBlade: buy GH then. Before soldering, plug it into the cell's plug: it must click home and not wobble. Wires ≥ 75 mm, 28 AWG, **cut to 65 mm** (§2.4) |
| 1 | RGB LED, 5 mm, 4 legs, **common cathode** | the Elegoo LED used on the bench |
| 2 | resistor 100 Ω, ¼ W, through-hole | red and blue (5 % or better) |
| 1 | resistor 220 Ω, ¼ W, through-hole | green |
| 1 | tactile switch **3.5 × 6 mm, 2 pins**, through-hole | total height to suit the floor, §3.4 (e.g. 3.5 × 6 × 4.3 or × 5 mm for a 2 mm floor). The 6 × 6 mm 4-pin switch of the bench does not fit on the floor |
| 1 | prototype board | **single-sided FR4**, 2.54 mm pitch, round pads, 1.6 mm; at least 14 × 6 holes. Not stripboard, not paper (FR2) |
| 1 m | silicone wire **28 AWG** (≈ 0.9 mm outside) | red, green, blue, black, white, yellow if possible; 30 AWG also works |
| 2 | posts, non-conductive rod **Ø 2–3 mm**, cut to **11.5 mm** | §3.5 (cotton-bud stick, ABS/PS/acrylic rod, printed pin) |
| 10 cm | heat-shrink **Ø 1.5 mm** (2:1) | **only** on joints in the air: the two button-leg joints (step 9), the cap on the D1 lead (step 13), any wire-to-wire splice. Never over a pad ("Where heat-shrink goes", §5) |
| 10 cm | heat-shrink **Ø 3 mm** (2:1) | optional, to sleeve the 4 board wires together near the XIAO (on the wires, not on a joint) |
| 1 roll | **Kapton** (polyimide) tape, 10 mm | copper side of the board, pigtail joints on the BAT pads, insulation |
| – | hot glue (low-temperature if possible) | XIAO and button to the floor, posts, wire strain relief. **Never on the cell, never in the button hole** |
| – | thin double-sided tape (≤ 0.2 mm, removable) | under the cell, optional |
| 0 | female headers, wall ledges | **none** (§1, §3.5) |

## 5. Assembly procedure

Tools: fine-tip soldering iron (≈ 330 °C for 63/37 solder), flux, multimeter (continuity, Ω, diode, DC V), flush
cutters, calipers, drill bits 3.5 mm and small files (floor openings), thread, hot glue gun. USB unplugged and cell
unplugged unless a step says otherwise.

**Where heat-shrink goes.** Only where a wire joins another wire or a component lead **in the air**; slide it on
the wire before soldering. In this build that is:

* the two button legs (wire `S` and wire `9`, step 9);
* the cap closing the free end of the D1 lead (step 13);
* any wire-to-wire splice, if you have to lengthen a wire.

**Never** over a pad: not on the XIAO's D0, D2, D3, D9, GND, D1, BAT+ or BAT− pads, not on the perfboard's pads
(a sleeve cannot close over a pad and hides the joint). Pads are protected by Kapton tape instead: the whole copper
side of the perfboard (after Check 1) and the two BAT joints (step 22).

### 5.1 Measure and mock up (nothing soldered, nothing cut)

1. Measure with calipers and write down: the cell (thickness, width, length **including** the PCM end; where its
   leads leave it and how long they are), the XIAO (length from the USB-C face to the far edge; **height of the BAT
   pads above its USB-C edge**; any component within 1.5 mm of that edge), the base's **floor thickness and the
   margin under the floor** (how high the floor's outer face sits above the table), and whether the cell's plug has a
   latch.
2. Draw §2's top view at 1:1 on paper (a Ø 36.5 mm circle; print `docs/img/base-top.svg` at 100 % and check the
   5 mm grid with the calipers) and lay the real cell, the XIAO, a 30.5 × 10.2 mm card, the switch and the plug pair
   on it. If the cell is bigger than 20 × 25 mm, or a corner touches the wall, stop and report the numbers: the
   layout must change before anything is cut.
3. Lay a thread along the pigtail's path (`~`): from the XIAO's BAT pads, down into the gap, east, over the switch,
   outside the east post, over the cell's north-east corner, to the back of the pigtail plug. Pigtail cut length =
   thread + 9 mm (65 mm if your BAT pads match §2.4), never more than thread + 19 mm.

### 5.2 Perfboard (no XIAO yet)

4. Cut the board (§3). Mark A1.
5. Identify the LED legs (diode test, §3.1). Bend them into the square, insert the LED in F2/G2/F3/G3, flange
   flat on the board. Solder **one** leg, check that the LED is upright and seated, then the other three.
6. Insert the three resistors flat (A2–E2 100 Ω, G1–K1 220 Ω, H3–L3 100 Ω). Read the colour bands, or measure each
   one before inserting: 100 Ω = brown-black-brown, 220 Ω = red-red-brown (4-band code; 5-band: brown-black-black-black, red-red-black-black).
7. Make the links of §3.2 on the copper side.
8. Solder the five board wires (§3.3) into A4, J4, L4, F4, E4, at the lengths of §3.3.
9. Button (3.5 × 6 mm, 2 pins): cut its legs to ≈ 3 mm. Slide Ø 1.5 mm heat-shrink on wire `S` and on wire `9`
   (55 mm, yellow), solder `S` to one leg and `9` to the other, shrink both sleeves over the joints.
10. Trim everything to ≤ 0.5 mm on the copper side. Do not apply the Kapton yet (the tests use the pads).

**Check 1: board alone** (multimeter, nothing powered):

| Test | Probes | Expected |
|---|---|---|
| a. red resistor | wire `0` end ↔ LED R leg (top of F2, parts side) | **100 Ω** (95–105) |
| b. green resistor | wire `2` end ↔ LED G leg (G2) | **220 Ω** (209–231) |
| c. blue resistor | wire `3` end ↔ LED B leg (G3) | **100 Ω** (95–105) |
| d. ground | wire `N` ↔ LED cathode (F3), and wire `N` ↔ the button's pin 1 | beep (continuity) |
| e. LEDs | diode mode, red probe on wire `0` / `2` / `3`, black on wire `N` | red / green / blue glows faintly, reading ≈ 1.7–2.3 V / 2.4–2.9 V / 2.6–3.0 V. Blue can read "OL" on a meter whose test voltage is under 3 V: then check it at the first power-up instead |
| f. reverse | the same with the probes swapped | OL (no reading) |
| g. no bridge between colours | `0` ↔ `2`, `0` ↔ `3`, `2` ↔ `3`, both polarities | OL |
| h. button | continuity, wire `N` ↔ wire `9` end | **open at rest, beep while pressed**. A beep at rest: a bridge on the switch's legs or a faulty switch |

Then clean the flux (isopropyl alcohol) and cover the copper side with Kapton.

### 5.3 Wires to the XIAO (USB unplugged, no cell, no pigtail yet)

11. Tin the five XIAO pads: **D0, D2, D3** (D0–D6 edge, pads 1, 3, 4 from the USB-C end), **GND** and **D9** (the
    other edge, pads 2 and 5 from the USB-C end). Check the silkscreen of your board: these are the same pads as on
    the breadboard.
12. Solder the wires to the pads from the **pad face** (the face without the USB-C receptacle, which will face the
    cell), short stripped ends (1.5 mm), no solder running onto the neighbouring pad. `0` → D0, `2` → D2, `3` → D3,
    `N` → GND, `9` → D9. Leave the 1.5 mm at the USB-C end of the board free of glue and wire (it goes into the floor
    slot).
13. Recommended for recovery: solder a 40 mm wire to **D1**, close its free end with a piece of heat-shrink folded
    over (no bare copper), and leave it coiled near the USB-C window. It lets you hold D1 to GND at boot later (the
    escape that keeps the lamp awake, `flashing.md`) without unsoldering anything. It does nothing otherwise (the
    firmware reads D1 once at boot, then disables it).
14. A dot of hot glue on each wire 3–5 mm from its pad (strain relief), not over the joint itself.

**Check 2: XIAO wired** (multimeter, nothing powered):

| Test | Probes | Expected |
|---|---|---|
| a. ground | XIAO GND pad ↔ LED cathode (F3) | beep |
| b. channels | D0 pad ↔ LED R leg; D2 pad ↔ LED G leg; D3 pad ↔ LED B leg | 100 Ω; 220 Ω; 100 Ω |
| c. button | D9 pad ↔ GND pad | open (or > 100 kΩ) at rest, beep pressed |
| d. no short 3V3–GND | 3V3 pad ↔ GND pad, Ω range | **not 0 Ω** (the reading may rise slowly as the capacitors charge; anything above ≈ 1 kΩ is fine) |
| e. no short 5V–GND | 5V pad ↔ GND pad | same |
| f. no short BAT+–BAT− | BAT+ ↔ BAT− pads | same, **not 0 Ω** |
| g. neighbours | D0↔D1, D1↔D2, D2↔D3, D3↔D4, 5V↔GND, GND↔3V3, D10↔D9, D9↔D8 | no beep |
| h. nothing on 5V, 3V3, BAT+, BAT− | look | no wire on them yet |

### 5.4 First power-up on USB, without the cell

15. Lay everything on a non-conductive surface, nothing touching. Plug the XIAO into the PC by USB-C. The cell is
    **not** connected; the BAT pads have nothing on them.
16. Multimeter DC V: 3V3 pad ↔ GND **3.2–3.4 V**. If it is lower, or the board gets warm, unplug and recheck
    Check 2.
17. Open the RTT console (`flashing.md` §4.1, or §6.5 on Windows). `lamp status`, then `lamp rgb 255 0 0`,
    `lamp rgb 0 255 0`, `lamp rgb 0 0 255`, `lamp rgb 255 255 255`, `lamp off`: each colour lights alone, white
    is white-ish (balance as on the bench), off is fully dark.
18. Short press on the button: the lamp toggles, the console prints `Button: toggle`.
19. Without a cell, the XIAO's charge LED may blink or flicker: ignore it, nothing must be connected to BAT+/BAT−.
20. Unplug USB.

### 5.5 Battery pigtail

21. Cut both pigtail wires to the length found in step 3 (**65 mm** from the back of the plug's housing if your
    BAT pads match §2.4; never more than 75 mm), stripped end included. Then follow `wiring.md`, **"Battery
    connection", steps 1–5, exactly** (polarity found with the real cell, pigtail soldered on BAT+/BAT− with USB and
    cell unplugged, continuity check, first plug-in with a positive reading on the pads). Pigtail: the **1.25 mm**
    one (§4), checked to mate with the cell's plug before soldering. No heat-shrink on the BAT pads (step 22 uses
    Kapton). Let the wires leave the pads towards the USB-C end, then bend them down into the gap.
22. Cover the two BAT joints with Kapton; a dot of hot glue on the pigtail 5 mm from the pads (on the wires, not on
    the cell).

**Check 3: battery**

| Test | How | Expected |
|---|---|---|
| a. polarity | cell plugged, USB unplugged: red probe BAT+, black BAT− | **positive**, the cell's voltage (≈ 3.7–4.2 V). Negative: unplug at once (`wiring.md` step 5) |
| b. runs on battery | RTT console, `lamp rgb 255 255 255` then `lamp off` | lights, then dark |
| c. charge | USB plugged with the cell in, on a non-flammable surface | charge LED on; after 10 min the cell is at most lukewarm |

Unplug the cell (pull on the plug's housing) before fitting into the base.

### 5.6 Fitting into the base

23. Prepare the base (nothing inside yet), **floor and top only, nothing in the wall**: cut the floor opening
    (USB-C window 13 × 7.5 mm + XIAO edge slot 18.4 × 1.6 mm, §2.2): drill a row of small holes inside the outline,
    join them, file to the line. Drill the Ø 3.5 mm button hole at (14.65, −3.0). Drill the **Ø 5.5 mm LED hole** in
    what sits on top, on its centre. Check that your cable's plug passes the window. If the base is printed, put the
    openings in the model instead.
24. Button: from inside, put its plunger into the floor hole, body flat on the floor, legs up, wires towards the
    XIAO. Check from underneath that the plunger tip is flush or slightly inside (§3.4), and that it clicks. Hot
    glue around the body's sides onto the floor, **none in the hole**.
25. XIAO: lower it, pad face towards the centre, until its bottom edge enters the slot and the USB-C mouth sits over
    the window. Lay a ruler across the rim: the XIAO's top edge touches it (flush). Plug a USB-C cable from
    underneath to check the alignment, then unplug it. Hot glue: a bead along the bottom edge on both faces where it
    meets the floor, beside the slot (not into the window, not on wired pads). Once closed, what sits on the rim
    also holds the XIAO's top edge when the cable is pushed in.
26. Lay the cell flat in its place, leads end to the west, 3 mm from the XIAO's pad face and ≥ 0.4 mm from the
    switch, optionally on thin double-sided tape.
27. Route the pigtail (`~`): down into the gap, east along the gap, over the switch, between the east post's place
    (+14.4, +3.2) and the wall, over the cell's north-east corner (above the cell, not beside it), to the north gap.
    Route the cell's leads north along the west side, over its north-west corner. Plug the cell into the pigtail and
    lay the mated pair on its side in the north gap (cell's plug west, pigtail plug east). Fold any extra of the
    cell's leads in a flat S in the north-west corner. Nothing lies on the cell.
28. Perfboard: glue the two posts under the board's ends (on the Kapton, under A1–A2 and L1–L2, flush with the
    ends). Lower the board onto the floor, row 4 towards the XIAO, LED on the axis: lay the top on the base and check
    that the LED is in its hole. A dot of hot glue on each post's foot, ≥ 0.5 mm from the cell's ends.
29. Dress the wires: the four board wires from the board's south edge down the XIAO's pad face; `s` and `9` in the
    gap at floor level to the switch. A dot of hot glue on the floor holds each bundle (not on the cell).
30. Lay the top on: the LED goes through its hole, the top rests on the rim and on the XIAO's top edge, nothing
    pushes the board.

**Check 4: in the base, before closing**

| Test | How | Expected |
|---|---|---|
| a. lamp | USB unplugged; short press on the button from underneath | toggles on/off |
| b. pairing | if it is paired already, nothing to do; otherwise `bench-test.md` §3.9 | as on the bench |
| c. charging | plug USB from underneath | charge LED on, lamp keeps working |
| d. radio | Zigbee2MQTT: the lamp's LQI from its parent, compared with the bench | similar (the antenna end is at the rim, nothing metal over it) |
| e. standing | put the lamp on the table | it does not toggle by itself: the plunger does not touch the table |

## 6. Before closing the base

* [ ] **No pressure on the cell**: it moves slightly when pushed with a finger; nothing rests on it; the board is
  ≥ 1.5 mm above it (look from the side, or slide a 1.5 mm drill shank between them).
* [ ] **No wire on the cell**, no wire pinched under the board, the posts, the switch or the XIAO.
* [ ] No hot glue on the cell, the antenna end of the XIAO, the switch's plunger or in its hole.
* [ ] Nothing glued, cut or drilled in the wall.
* [ ] Strain relief: glue dots on the wires near the XIAO pads, the board exits and the BAT pads; the plug pair is
  not pulling on the pads.
* [ ] Kapton on the board's copper side and on the BAT pads; no bare copper can touch the cell's pouch or PCM.
* [ ] The XIAO is held (try plugging and unplugging the USB-C cable twice with the top on: it must not move).
* [ ] USB-C and button both reachable from underneath; the lamp standing on the table does not press the button;
  the D1 lead is reachable when the base is open.
* [ ] The cell is a 1-cell LiPo, plugged the right way (Check 3a done).
* [ ] The lamp passed Check 4.

## 7. Open questions for the operator

1. Does the cell's plug have a latch on top? With a latch it is **JST-GH**; without, a 1.25 mm PicoBlade-compatible
   pigtail (§4).
2. How thick is the floor, and how high does the floor's outer face sit above the table (the margin underneath)?
   It decides whether the XIAO can be sunk 1.5 mm (top flush with the rim) or must stand on the floor (1.5 mm above
   the rim), the switch height, and whether its plunger may stick out a little (§3.4). What the base is made of only
   changes how to cut the floor openings.
3. The button is a **3.5 × 6 mm 2-pin** switch in the floor ≈ 11 mm east of the USB-C window: a 6 × 6 mm switch does
   not fit anywhere on the floor next to the cell (§3.4). Is that position and part OK?
4. The measurements of §5.1 step 1, especially the cell's real length with its PCM, where its leads leave it and how
   long they are, and how high the BAT pads sit on your XIAO.
