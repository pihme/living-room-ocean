# Living Room Ocean: hardware overview and comparison of the four variants

> **Status: proposal for the owner's decision.** No part has been ordered, nothing has been built, and no stack, controller or motor is decided yet (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). The documents describe worked-out proposals with drawings, a bill of materials and open decisions. All prices are estimates unless a document says "checked".
>
> **TODO before the final design: the tilt angles** are not final. All angles in the model, the drawings and the numbers are working assumptions, see section 6.

## 1. What this is

A 70 cm ocean drum is tilted slowly by one small, quiet stepper motor so that the steel beads roll like waves. An ESP32 runs the motion patterns; power comes from a USB-C charger or a PD power bank. The hardware has four mechanical variants. This page compares them; each variant has its own document.

| Document | Content |
|---|---|
| **This page** | requirements, comparison, open decisions, the tilt-angle TODO |
| [`variant-a-board-screw.md`](variant-a-board-screw.md) | **A**: board on a centre pivot, lead screw drive (the first proposal) |
| [`variant-b-board-string.md`](variant-b-board-string.md) | **B**: the same board and frame, string loop drive |
| [`variant-c-slat-bellows.md`](variant-c-slat-bellows.md) | **C**: one slat on an end pivot, lead screw drive ("bellows") |
| [`variant-d-slat-string.md`](variant-d-slat-string.md) | **D**: the same slat, built low (the base plate is the lower stop), 2:1 string winch over a portal ("bellows" with a string) |
| [`common.md`](common.md) | parts shared by all: electronics, power, motion patterns, driver noise, sensorless homing, electronics BOM |
| [`../cad/README.md`](../cad/README.md) | 3D model, exports, renders |

## 2. Requirements and facts

- Drum: double-sided, Ø 700 mm, 65 mm high, **902 g** including beads (owner's measurement). Estimated bead mass 150 to 250 g (design value 250 g, to be measured).
- Sound: waves that roll through slow tilting; many variations (calm, swell, surf, storm, random).
- Stage 1: switch on and it runs on its own. Stage 2: button, timer, phone (Wi-Fi) and an optional microphone for acoustic feedback.
- Motors must be very quiet. No soldering. Standard parts. USB power, power bank capable. No 3D printer; a makerspace may help with wood.
- Budget: up to 150 €.
- The drum may rest on a board or a slat (the owner tried a wooden plate and the sound was fine).

## 3. The four variants in short

All four renders below use **the same camera**, level pose, so that they can be compared directly. The drum is simplified to a rim and two skins. More views are in the variant documents.

**A: board on a centre pivot + lead screw.** The drum rests on a 740 × 740 mm board that rocks about a pivot rod under its centre. A lead screw outside the board edge pushes and pulls one edge. Low torque (2.5 Nm), large motor reserve, many pieces (board, three kinds of battens, stiffeners, mat). The first proposal, the reference and the fallback. Drawings: [A1 to A3](variant-a-board-screw.md).

![Variant A: board + lead screw](img/3d/3d-cmp-A-board-screw.png)

*Variant A in the 3D model, board level.*

**B: the same, with a string.** Same frame, board and pivot as A. A closed loop of braided line replaces the screw group. About 7.50 € cheaper in stage 1 than A, probably quieter, but untested, with two more modelled pieces than A and sensorless homing to learn. Drawings and renders: [variant B](variant-b-board-string.md).

![Variant B: board + string loop](img/3d/3d-cmp-B-board-string.png)

*Variant B in the 3D model, board level. The two thin lines are the string loop.*

**C: one slat on an end pivot ("bellows") + lead screw.** The drum rests on a single 820 × 120 mm slat. One end sits on a simple axle (180 mm above the base, so the free end can go below level), the other end is moved by A's lead screw drive. No board, hinges, portal, string or spring. The drum's centre of gravity has to stay within the slat width. The lever is long, so the torque is higher (14.4 Nm design). Drawings: [C1 to C7](variant-c-slat-bellows.md).

![Variant C: slat + lead screw](img/3d/3d-cmp-C-slat-screw.png)

*Variant C in the 3D model, slat level. The lead screw drive stands at the free end (right).*

**D: the same slat with a 2:1 string ("bellows" with a string).** The slat, axle type, pads and upper stop are C's, but D is built **low**: the axle is only 32 mm above the base and the base plate is the lower stop (a thin felt pad), so the drum top is 162 mm above the table. A single string lifts the free end from above (a string can only pull), gravity brings it down, the motor winds and pays out. The string needs a **portal**: a post with an arm and a fixed idler pulley over the free end (top 308 mm above the base, 146 mm above the drum). The electronics box and the power box stand beside the winch. The line is reeved **2:1**: fixed under the arm, down around a small pulley on the slat, up over the idler, down to the winch on the base. That halves the force on the line and gives a **reserve of 2.6× at 0.6 A**, with no spring and no screw. The price: the spool turns twice as fast (the full storm pattern needs 375 rpm and is an open point) and a stall at the upper stop pulls 50 N at the slat. Drawings: [D1 to D8](variant-d-slat-string.md).

![Variant D: slat + string, 2:1](img/3d/3d-cmp-D-slat-string.png)

*Variant D in the 3D model, slat level, lowered layout. The portal with the idler pulley stands behind the free end (right); the line runs down to a pulley on the slat and back up over the idler to the winch; the blue box is the electronics, the orange one (partly hidden behind the portal) the power. Close-up of the 2:1 reeving: [variant D, Figure D7](variant-d-slat-string.md).*

## 4. Comparison

Basis: drum 902 g, design value for the beads 250 g, safety factor 1.8, NEMA 17 40 mm (0.4 Nm at 1.7 A). Everything is an estimate; nothing is tested. The tilt range is a working assumption (section 6).

| | **A** board + screw | **B** board + string loop | **C** slat + screw | **D** slat + string |
|---|---|---|---|---|
| Support under the drum | board 740 × 740 × 8 mm | the same board | one slat 820 × 120 × 18 mm on 2 pads | the same slat |
| Pivot | rod under the board centre, 190 mm high | the same | rod at the slat end, 180 mm high | rod at the slat end, **32 mm high**; the slat lands on the base plate |
| Drive | lead screw, lever 0.40 m, clevis slot 35 mm | closed string loop, 290 mm | lead screw, lever 0.76 m, clevis slot 20 mm | one string from above, **2:1** with a pulley on the slat, lever 0.77 m |
| Needs a tall post | no | no | no | **yes, a portal (308 mm top)** |
| Tilt range (working assumption, TODO) | ±12° hard, ±11° software | ±12° hard | ±5° hard, ±4° software | ±5° hard, ±4° software |
| Tilting mass | 3.51 kg | 3.51 kg | 2.18 kg | 2.16 kg |
| Design torque about the pivot | 2.5 Nm | 2.5 Nm | 14.4 Nm | 14.1 Nm |
| Force at the drive | 6.2 N (pin) | 8.6 N (line) | 19.0 N (pin) | 9.7 N (line, 2:1) |
| Motor torque needed | 0.026 Nm | 0.049 Nm | 0.080 Nm | 0.055 Nm |
| **Motor reserve at 0.6 A** (0.141 Nm) | **5.3×** | **2.9×** | **1.8×** | **2.6×** |
| **Motor reserve at 1.0 A** (0.235 Nm) | about 9× | about 4.8× | about 2.9× | about 4.3× |
| Helper spring needed | no | no (tension spring in the loop) | no (not recommended) | no (the 2:1 replaces it; a spring is not recommended) |
| Modelled mechanical pieces¹ | 37 | 39 | 35 | **35** |
| BOM lines (stage 1) | 21 | 24 | 23 | 24 |
| Stage 1 cost, own plate, no mat² | 143.91 € | 136.41 € | – (no board needed) | – (no board needed) |
| **Stage 1 cost, everything bought**² | **169.05 €** | **161.55 €** | **151.81 €** (146.31 € with sensorless homing) | **146.41 €** (143.91 € with sensorless homing) |
| Stage 1 + stage 2, everything bought | 174.65 € | 167.15 € | 157.41 € | 152.01 € |
| Footprint, height (drum top / highest part) | base 820 × 360 mm, 304 / 316 mm | the same, 304 / 304 mm | base 980 × 360 mm, 310 / 323 mm | base 980 × 360 mm, **162** / 308 mm |
| Noise (expected, not measured) | brass nut and screw can squeal; very low speed | lowest expected; a loose line can hum | like A; slat and pads can buzz | like B (motor only, line on pulleys, three pulleys); slat and pads can buzz |
| Precision | very fine, no stretch | fine, stretch about 0.1° | very fine, no stretch | fine, stretch about 0.1° to 0.2° (longer line) |
| Holding with power off | cogging holds | settles on a hard stop | cogging holds | **may fall onto the felt on the base: free end about 0.5 m/s, line about 1.0 m/s (rough estimate); cogging almost holds** |
| Soldering | none | none; UART for sensorless homing may need a solder bridge | none (the same note if sensorless homing is chosen) | none (the same note) |
| Complexity for a beginner | screw and coupler alignment, slot clevis, pivot alignment, board and battens | pivot alignment, line routing, knots, spring, UART for StallGuard | the A pivot and the A drive, but only one slat and a stop pair | the A pivot, a winch, a portal with a pulley, a movable pulley, line reeving and winding |
| Main risks | alignment, squeal, board sag | line slip, creep, knots, StallGuard tuning | **drum tips sideways on a narrow support**, thin motor reserve | the same tipping risk, line end on the spool, portal (308 mm), **spool speed for storms**, 50 N stall at the upper stop, falls onto a 3 mm felt on the base when power is lost |
| Speed limit effect | storm pattern reachable | reachable | amplitude 2.9° at a 4 s period at the 60 mm/s limit (5.8° at 8 s) | not limited by a screw, but the spool turns twice as fast: 203 rpm at 60 mm/s, **375 rpm at the storm rate (open point)** |
| Status | documented, fallback | documented, untested | documented | **the bellows concept as the owner described it, with the 2:1 he liked** (not a recorded decision) |

¹ Modelled mechanical pieces without drum rim and skins (2), electronics boxes (2) and rubber feet (4): the totals in the model are 45 (A), 47 (B), 43 (C) and 43 (D). Fasteners, wires and electronics modules are not counted. C has only **two pieces fewer than A**, because the screw drive stays. D has twelve pieces of its own (portal post and arm, fixed idler with axle bolt and bracket, movable pulley with axle bolt and bracket, dead-end eye, spool, line, motor foot block) in place of the ten of the screw group (screw, nut, coupler, carriage, clevis plates and cap, cross pin, two dampers). It also drops the three pieces of C's lower stop (stop block, felt pad, lower endstop module) because the base plate is its lower stop, and adds one felt pad on the base. So D ends **level with C** (35) and two below A (the first, tall D had 37).

² Prices are estimates. "Everything bought" means board and mat for A and B (13.14 € and 12.00 €), and the slat, longer base plate and seat pads for C and D. C is **1.81 € above the 150 € budget** without sensorless homing; D is 3.59 € under it (stage 1 only; with stage 2 it is 2.01 € over unless homing is sensorless). The 2:1 costs 2.50 € more than a 1:1 layout would; lowering D saved 3.00 € (one endstop module; the first tall D was 149.41 €). Stage 2 adds 5.60 € (microphone and buttons). Details in the variant documents and in [`common.md`](common.md).

## 5. How to read the numbers

- **Motor reserve** is the motor's holding torque (scaled with the current) divided by the torque the design needs, safety factor 1.8 included. It is a low-speed value; torque falls with speed. Rule of thumb: stay above 2×. A has plenty, B is acceptable, **C needs about 1.0 A** to reach what B has at 0.6 A, and **D with the 2:1** is above 2× at 0.6 A already. More current means more heat and a bit more driver noise (to be tested).
- **The slat variants' torque is high because of the lever.** The drum sits 380 mm from the end pivot, the drive acts at about 770 mm. A's pivot sits under the centre of gravity, so only imbalances count. This is why C and D have the thinnest reserves of the four although they are the lightest. D's 2:1 reeving halves the line force (9.7 N against 19 N for C's screw) and its spool (radius 5.65 mm) turns that into 0.055 Nm of motor torque against 0.080 Nm for C's screw, so D has the better reserve of the two slat variants.
- **What the string needs.** The line pulls only upward, so D needs a portal, but no spring: gravity always keeps the line taut (at least 6.0 Nm of gravity torque, even with all beads at the pivot-side rim).
- **What the 2:1 costs.** The line moves twice as fast as the slat, so the spool turns at 203 rpm at the 60 mm/s limit and would need 375 rpm for the storm rate; the stall force at the upper stop doubles (50 N at the slat at 0.6 A, 38 Nm about the axle). Both are open points to test.
- **Part counts** are modelled pieces, see footnote 1; the BOM lines are the shopping-list lines for the electronics and the mechanics.
- Sources: [`cad/drive_calcs.py`](../cad/drive_calcs.py) for all numbers; [`cad/ocean_rig.py`](../cad/ocean_rig.py) for the geometry.

## 6. TODO: determine the tilt angles before the final design

**The tilt angles are not final.** The owner finds the angles proposed so far too extreme. Until they are measured, every angle in the repository is a **working assumption**:

| Place | Working assumption |
|---|---|
| A and B (model, drawings, patterns) | hard stops ±12°, software limit ±11°, patterns up to ±8° (surf up to +12°) |
| C and D (model, drawings, calculations) | hard stops ±5°, software limits ±4°, travel ±66 mm (C, pin) and ±67 mm (D, movable pulley) |

**TODO (hand test with the drum on a slat), before the final design:**

1. Put the real drum on a slat (about 120 mm wide) on a firm support. Lift one end by known heights and compute the angle `asin(h / L)`.
2. Write down the smallest angle at which the beads start to roll, the angle range that sounds good (up and down), and the time one swell takes.
3. Check that the drum stays on the slat when the beads pile up sideways, and whether the lower skin lies flush with the rim.
4. Set the hard stops, the software limits, the slat width and the lever arm from the result. Re-run `cad/drive_calcs.py` and the model; re-cut the stop blocks.

What depends on the angles: stop heights, travel, screw length (C), portal height, leg angles and spool turns (D), pivot height of C and D, the amplitudes of the motion patterns, the stall torque at the stops. The model takes them as parameters (`--tilt`, `PC["tilt_lo"]`, `PC["tilt_hi"]`).

## 7. Status

- **No variant is decided.** In the session of 29 Nov 2026 the owner said he wants to follow the bellows concept further and that the first bellows draft was too complicated for him. He had always seen the bellows with a string, so the string version is documented as **variant D**; **C** (the same slat with a lead screw) stays documented as it was. The owner liked the 2:1 pulley for D, so D is documented with the 2:1 as its default drive.
- A and B stay documented as they were, as the reference and the fallback.
- The first bellows draft (full board on hinges, portal, string, gas strut) is **superseded**; its numbers (12 to 13.6 Nm, margin 1.3× without a lifting aid) are kept in `cad/drive_calcs.py` for the record.
- Weak points to check first: **C**: the thin motor reserve (use about 1.0 A), the lateral stability of the drum on the narrow slat, the budget (151.81 €). **D**: the same stability question, the portal, the line end on the spool, the spool speed for the storm pattern (375 rpm), the 50 N stall at the upper stop, and what happens when power is lost.

## 8. Decisions and open questions for the owner

1. **Tilt angles** (section 6): the hand test.
2. **Variant**: which of the four? Direction given: the bellows with a string (D, with the 2:1 pulley). C is the same slat with a screw (no portal, more robust). A is the fallback; keep or drop B?
3. **Portal** (D): is a post 308 mm tall beside the drum acceptable? It is 146 mm above the drum top (162 mm). Is the base plate as the lower stop OK (no lower endstop switch, a 3 mm felt pad; a fall onto it is a thump)?
4. **Slat width** for C and D: 120 mm (default) or wider (150 mm: about +0.7 Nm).
5. **Motor current**: C needs about 1.0 A instead of 0.6 A; D with the 2:1 pulley does not (2.6× at 0.6 A). A helper spring is not recommended.
6. **Budget**: is 150 € a hard limit? C stage 1 is 151.81 € (146.31 € with sensorless homing), D 146.41 € (143.91 €), A with board and mat is 169.05 €.
7. **Homing**: two endstop switches, or sensorless homing with StallGuard (needs the driver's UART; check that the chosen TMC2209 module needs no soldering).
8. **Power off** (D): the slat may fall onto the felt pad on the base (free end about 0.5 m/s, line about 1.0 m/s, rough estimate); park before switching off, or add a brake, a softer pad or a controlled shutdown.
9. **Stage 2 scope**: only microphone and buttons, or display and tilt sensor too?
10. **Beads**: weigh them if possible. The torque margin shrinks if they weigh more than 250 g.
11. **Drum**: is the lower skin flush with the rim? (The seat pads of C and D are 8 mm.)
12. **Reuse the wooden plate** (A and B only): it must be flat, at least about Ø 720 mm and light. Please send its diameter and weight.

## 9. History

- Draft 1: a rim-only support, a heavier drum assumed (about 1.7 kg).
- Version 2 (the documents A and B): 902 g measured, board allowed under the drum, the lead screw drive, ±12°.
- Alternatives added later: B (string), the first bellows draft (edge hinge with string and strut, now superseded) and a screw variant of it (calculated only).
- The split into one document per variant and this overview: variant C redesigned as a single slat on an end pivot (lead screw drive).
- Variant D added: the same slat with a string winch over a portal, first with a 1:1 line (reserve 1.3× at 0.6 A), then with a 2:1 movable pulley as the default (2.6×) after the owner liked that option. Later lowered: the axle at 32 mm and the base plate as the lower stop (drum top 162 mm, portal top 308 mm), the electronics and power boxes beside the winch.

## 10. Source notes

- Drum weight: owner's measurement, 902 g.
- Prices and shop notes: [`common.md`](common.md) (electronics), [`variant-a-board-screw.md`](variant-a-board-screw.md) (mechanics).
- 3D model and exports: [`cad/README.md`](../cad/README.md).
