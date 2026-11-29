# Living Room Ocean: hardware overview and comparison of the three variants

> **Status: proposal for the owner's decision.** No part has been ordered, nothing has been built, and no stack, controller or motor is decided yet (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). The documents describe worked-out proposals with drawings, a bill of materials and open decisions. All prices are estimates unless a document says "checked".
>
> **TODO before the final design: the tilt angles** are not final. All angles in the model, the drawings and the numbers are working assumptions, see section 6.

## 1. What this is

A 70 cm ocean drum is tilted slowly by one small, quiet stepper motor so that the steel beads roll like waves. An ESP32 runs the motion patterns; power comes from a USB-C charger or a PD power bank. The hardware has three mechanical variants. This page compares them; each variant has its own document.

| Document | Content |
|---|---|
| **This page** | requirements, comparison, open decisions, the tilt-angle TODO |
| [`variant-a-board-screw.md`](variant-a-board-screw.md) | **A**: board on a centre pivot, lead screw drive (the first proposal) |
| [`variant-b-board-string.md`](variant-b-board-string.md) | **B**: the same board and frame, string loop drive |
| [`variant-c-slat-bellows.md`](variant-c-slat-bellows.md) | **C**: one slat on an end pivot, lead screw drive ("bellows") |
| [`common.md`](common.md) | parts shared by all: electronics, power, motion patterns, driver noise, sensorless homing, electronics BOM |
| [`../cad/README.md`](../cad/README.md) | 3D model, exports, renders |

## 2. Requirements and facts

- Drum: double-sided, Ø 700 mm, 65 mm high, **902 g** including beads (owner's measurement). Estimated bead mass 150 to 250 g (design value 250 g, to be measured).
- Sound: waves that roll through slow tilting; many variations (calm, swell, surf, storm, random).
- Stage 1: switch on and it runs on its own. Stage 2: button, timer, phone (Wi-Fi) and an optional microphone for acoustic feedback.
- Motors must be very quiet. No soldering. Standard parts. USB power, power bank capable. No 3D printer; a makerspace may help with wood.
- Budget: up to 150 €.
- The drum may rest on a board or a slat (the owner tried a wooden plate and the sound was fine).

## 3. The three variants in short

**A: board on a centre pivot + lead screw.** The drum rests on a 740 × 740 mm board that rocks about a pivot rod under its centre. A lead screw outside the board edge pushes and pulls one edge. Low torque (2.5 Nm), large motor reserve, many pieces (board, three kinds of battens, stiffeners, mat). The first proposal, the reference and the fallback. Drawings: [A1 to A3](variant-a-board-screw.md).

**B: the same, with a string.** Same frame, board and pivot as A. A closed loop of braided line replaces the screw group. About 7.50 € cheaper in stage 1, probably quieter, but untested, with two more modelled pieces than A and sensorless homing to learn.

**C: one slat on an end pivot ("bellows").** The drum rests on a single 820 × 120 mm slat. One end sits on a simple axle (180 mm above the base, so the free end can go below level), the other end is moved by A's lead screw drive. No board, hinges, portal, string or spring. The drum's centre of gravity has to stay within the slat width. The lever is long, so the torque is higher (14.4 Nm design) and the motor reserve is the thinnest of the three. This is the variant the owner wants to follow further. Drawings: [C1 to C7](variant-c-slat-bellows.md).

![Variant C, level](img/3d/3d-C-01-iso-level.png)

*Variant C in the 3D model (slat level).*

## 4. Comparison

Basis: drum 902 g, design value for the beads 250 g, safety factor 1.8, NEMA 17 40 mm (0.4 Nm at 1.7 A), T8 screw lead 8 mm. Everything is an estimate; nothing is tested. The tilt range is a working assumption (section 6).

| | **A** board + screw | **B** board + string loop | **C** slat + screw ("bellows") |
|---|---|---|---|
| Support under the drum | board 740 × 740 × 8 mm | the same board | one slat 820 × 120 × 18 mm on 2 pads |
| Pivot | rod under the board centre, 190 mm high | the same | rod at the slat end, 180 mm high |
| Drive | lead screw, lever 0.40 m, clevis slot 35 mm | closed string loop, 290 mm | lead screw, lever 0.76 m, clevis slot 20 mm |
| Tilt range (working assumption, TODO) | ±12° hard, ±11° software | ±12° hard | ±5° hard, ±4° software |
| Tilting mass | 3.51 kg | 3.51 kg | 2.18 kg |
| Design torque about the pivot | 2.5 Nm | 2.5 Nm | 14.4 Nm |
| Motor torque needed | 0.026 Nm | 0.049 Nm | 0.080 Nm |
| **Motor reserve at 0.6 A** (0.141 Nm) | **5.3×** | **2.9×** | **1.8×** |
| **Motor reserve at 1.0 A** (0.235 Nm) | about 9× | about 4.8× | about 2.9× |
| Helper spring needed | no | no (tension spring in the loop) | no (not recommended: [C, section 4](variant-c-slat-bellows.md)) |
| Modelled mechanical pieces¹ | 37 | 39 | **35** |
| BOM lines (stage 1) | 21 | 24 | 23 |
| Stage 1 cost, own plate, no mat² | 143.91 € | 136.41 € | – (no board needed) |
| **Stage 1 cost, everything bought**² | **169.05 €** | **161.55 €** | **151.81 €** (146.31 € with sensorless homing) |
| Stage 1 + stage 2, everything bought | 174.65 € | 167.15 € | 157.41 € |
| Footprint, height (drum top) | base 820 × 360 mm, 304 mm | the same | base 980 × 360 mm, 310 mm |
| Noise (expected, not measured) | brass nut and screw can squeal; very low speed | lowest expected; a loose line can hum | like A; slat and pads can buzz |
| Precision | very fine, no stretch | fine, stretch about 0.1° | very fine, no stretch |
| Soldering | none | none; UART for sensorless homing may need a solder bridge | none (the same note if sensorless homing is chosen) |
| Complexity for a beginner | screw and coupler alignment, slot clevis, pivot alignment, board and battens | pivot alignment, line routing, knots, spring, UART for StallGuard | the A pivot and the A drive, but only one slat and a stop pair; no portal |
| Main risks | alignment, squeal, board sag | line slip, creep, knots, StallGuard tuning | **drum tips sideways on a narrow support**, thin motor reserve, slat as sounding board |
| Speed limit effect | storm pattern reachable | reachable | amplitude 2.9° at a 4 s period at the 60 mm/s limit (5.8° at 8 s) |
| Status | documented, fallback | documented, untested | **owner's direction** (not a recorded decision) |

¹ Modelled mechanical pieces without drum rim and skins (2), electronics boxes (2) and rubber feet (4): the totals in the model are 45 (A), 47 (B) and 43 (C). Fasteners, wires and electronics modules are not counted. C has only **two pieces fewer than A**, because the screw drive stays; it gains by dropping board, mat, three kinds of battens and the stiffeners.

² Prices are estimates. "Everything bought" means board and mat for A and B (13.14 € and 12.00 €), and the slat, longer base plate and seat pads for C. The cost of C is **1.81 € above the 150 € budget** without sensorless homing. Stage 2 adds 5.60 € (microphone and buttons). Details are in the variant documents and in [`common.md`](common.md).

## 5. How to read the numbers

- **Motor reserve** is the motor's holding torque (scaled with the current) divided by the torque the design needs, safety factor 1.8 included. It is a low-speed value; torque falls with speed. Rule of thumb: stay above 2×. A has plenty, B is acceptable, **C needs about 1.0 A** to reach what B has at 0.6 A. More current means more heat and a bit more driver noise (to be tested).
- **C's torque is high because of the lever.** The drum sits 380 mm from the end pivot, the motor pushes at 760 mm. A's pivot sits under the centre of gravity, so only imbalances count. This is why C has the thinnest reserve although it is the lightest.
- **Part counts** are modelled pieces, see footnote 1; the BOM lines are the shopping-list lines for the electronics and the mechanics.
- Sources: [`cad/drive_calcs.py`](../cad/drive_calcs.py) for all numbers; [`cad/ocean_rig.py`](../cad/ocean_rig.py) for the geometry.

## 6. TODO: determine the tilt angles before the final design

**The tilt angles are not final.** The owner finds the angles proposed so far too extreme. Until they are measured, every angle in the repository is a **working assumption**:

| Place | Working assumption |
|---|---|
| A and B (model, drawings, patterns) | hard stops ±12°, software limit ±11°, patterns up to ±8° (surf up to +12°) |
| C (model, drawings, calculations) | hard stops ±5°, software limits ±4°, pin travel ±66 mm |

**TODO (hand test with the drum on a slat), before the final design:**

1. Put the real drum on a slat (about 120 mm wide) on a firm support. Lift one end by known heights and compute the angle `asin(h / L)`.
2. Write down the smallest angle at which the beads start to roll, the angle range that sounds good (up and down), and the time one swell takes.
3. Check that the drum stays on the slat when the beads pile up sideways, and whether the lower skin lies flush with the rim.
4. Set the hard stops, the software limits, the slat width and the lever arm from the result. Re-run `cad/drive_calcs.py` and the model; re-cut the stop blocks.

What depends on the angles: stop heights, pin travel, screw length, pivot height of C, the amplitudes of the motion patterns, the stall torque at the stops. The model takes them as parameters (`--tilt`, `PC["tilt_lo"]`, `PC["tilt_hi"]`).

## 7. Status

- **No variant is decided.** In the session of 29 Nov 2026 the owner said he wants to follow the bellows concept (C) further, and that the first bellows draft was too complicated for him. This is a direction, not a recorded decision.
- A and B stay documented as they were, as the reference and the fallback.
- Variant C is a new proposal that replaces the first bellows draft (full board on hinges, portal, string, gas strut), which is **superseded**; its numbers (12 to 13.6 Nm, margin 1.3× without a lifting aid) are kept in `cad/drive_calcs.py` for the record.
- Weak points of C to check first: the thin motor reserve (use about 1.0 A), the lateral stability of the drum on the narrow slat, and the budget (151.81 €).

## 8. Decisions and open questions for the owner

1. **Tilt angles** (section 6): the hand test.
2. **Variant**: follow C (direction given), keep A as the fallback, and keep or drop B?
3. **Slat width** for C: 120 mm (default) or wider (150 mm: about +0.7 Nm).
4. **Motor current** for C: about 1.0 A instead of 0.6 A, or a helper spring (not recommended).
5. **Budget**: is 150 € a hard limit? C stage 1 is 151.81 € (146.31 € with sensorless homing); A with board and mat is 169.05 €.
6. **Homing**: two endstop switches, or sensorless homing with StallGuard (needs the driver's UART; check that the chosen TMC2209 module needs no soldering).
7. **Stage 2 scope**: only microphone and buttons, or display and tilt sensor too?
8. **Beads**: weigh them if possible. The torque margin shrinks if they weigh more than 250 g.
9. **Drum**: is the lower skin flush with the rim? (C's seat pads are 8 mm.)
10. **Reuse the wooden plate** (A and B only): it must be flat, at least about Ø 720 mm and light. Please send its diameter and weight.

## 9. History

- Draft 1: a rim-only support, a heavier drum assumed (about 1.7 kg).
- Version 2 (the documents A and B): 902 g measured, board allowed under the drum, the lead screw drive, ±12°.
- Alternatives added later: B (string), the first bellows draft (edge hinge with string and strut, now superseded) and a screw variant of it (calculated only).
- This split: one document per variant, a shared document and this overview; variant C redesigned as a single slat on an end pivot.

## 10. Source notes

- Drum weight: owner's measurement, 902 g.
- Prices and shop notes: [`common.md`](common.md) (electronics), [`variant-a-board-screw.md`](variant-a-board-screw.md) (mechanics).
- 3D model and exports: [`cad/README.md`](../cad/README.md).
