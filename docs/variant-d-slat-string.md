# Variant D: one slat on an end pivot with a string winch ("bellows")

> **Status: proposal for the owner's decision.** Nothing is ordered or built. This is the bellows concept as the owner described it: one slat, a simple axle at one end, a string drive. It is not a recorded decision (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). [Variant C](variant-c-slat-bellows.md) (same slat, lead screw) stays documented.
>
> **TODO before the final design: the tilt angles.** Every angle in this document (hard stops ±5°, software limits ±4°) is a **working assumption**. The real range is settled with a hand test with the real drum on a slat, see section 8 and [`overview.md`](overview.md), section 6.

Other documents: [overview and comparison](overview.md), [variant A](variant-a-board-screw.md), [variant B](variant-b-board-string.md), [variant C](variant-c-slat-bellows.md), [shared electronics and motion patterns](common.md).

## 1. Summary

D has the **same slat, axle, pads and stops as variant C**. Only the drive differs. Gravity always pulls the free end of the slat down, because the drum sits on the free-end side of the axle. A single string lifts the free end; the motor winds the string to lift and pays it out to lower, including below level down to the lower stop. A string can only pull, so it has to pull **from above**: this needs a **portal** (a post with an arm) over the free end that carries one idler pulley. The motor and the spool stay on the base.

| | |
|---|---|
| Look | Variant C with the screw drive replaced by a tall post beside the free end. The line runs from a screw eye on the slat up over a pulley on the arm and down to a small winch on the base (Figures D1 to D4). Base 980 × 360 mm, drum top 310 mm, **top of the portal 456 mm** above the table. |
| Axle, slat, seat pads, stops | exactly as in C: Ø 8 × 330 mm rod in 2 KP08 blocks at **180 mm**, slat 820 × 120 × 18 mm, 2 pads, 4 pegs, lower block, upper post with arm |
| Drive | NEMA 17 + TMC2209 + **GT2 16T pulley as winch spool** (line end clamped, about 4 turns), 0.3 mm braided PE line, **one idler pulley** (GT2) on the portal arm, one screw eye on the slat. The line anchor is 768 mm from the axle. |
| Extra parts against C (the "string tax") | **portal post and arm**, idler pulley, idler bracket and axle bolt, spool, line, screw eye. Gone: screw, nut, coupler, carriage, clevis plates and cap, cross pin. |
| Spring | **not needed** (numbers in section 4) |
| Tilt range (working assumption) | hard stops ±5° (±67 mm at the line anchor), software limits ±4° |
| Tilting mass | 2.14 kg (C: 2.18 kg) |
| Design torque | 13.9 Nm about the axle, **18.5 N** on the line |
| Motor reserve | **1.3×** at 0.6 A, **2.2×** at 1.0 A (A: 5.3×, B: 2.9×, C: 1.8× at 0.6 A) |
| Parts | 34 modelled mechanical pieces (A 37, B 39, C 35), 25 BOM lines (A 21, B 24, C 23) |
| Stage 1 cost | **146.91 €** (estimates), **141.41 €** with sensorless homing |
| Soldering | none (sensorless homing may need a solder bridge on some driver modules, see [common.md](common.md)) |

Honest summary: D needs a **tall portal** that C does not, because a string can only pull. It saves the screw group (10 pieces) but adds nine others (portal post and arm, idler, idler axle, bracket, spool, line, eye, motor foot block), so it ends one piece below C (34 against 35). It is the cheapest of the four variants with a slat, a bit quieter in theory (no screw and nut), and it has **no mechanical speed limit** from a screw. Its motor reserve is thin: use about 1.0 A (or a 2:1 pulley, section 4).

## 2. How D differs from C and from the first bellows draft

| | First bellows draft (superseded) | C (slat + screw) | **D (slat + string)** |
|---|---|---|---|
| Support | full 740 × 740 board on an edge hinge | slat 820 × 120 | slat 820 × 120 |
| Pivot | 2 butt hinges on two posts, at base level | plain axle at 180 mm | plain axle at 180 mm |
| Drive | string over a top pulley on a portal, gravity down, **gas strut needed** | lead screw at the free end | string over a top pulley on a portal, gravity down, **no strut** |
| Range | −4.5° to +10.5° (hinge at base level) | symmetric | symmetric |
| Tilting mass | 3.52 kg | 2.18 kg | 2.14 kg |
| Torque about the pivot | 12 to 13.6 Nm | 8.0 Nm worst, 14.4 Nm design | 7.7 Nm worst, 13.9 Nm design |
| Motor reserve at 0.6 A | 1.3× without a strut | 1.8× | 1.3× |

The first draft needed a strut because its torque was much higher (12 to 13.6 Nm at a lever of 0.715 m and a heavier tilting mass of 3.52 kg including a full board) and the hinge sat at base level, which made a one-sided tilt. D keeps the idea (string from above, gravity as the way down) but with the slat and the raised axle of C.

## 3. How it works

![Figure D1: side view](img/09-d-side-view.svg)

*Figure D1: side view along the axle. Solid = level, dashed = ±5° (working assumption). Dimensions in mm.*

![Figure D2: top view](img/10-d-top-view.svg)

*Figure D2: top view. The drum is dashed so that the slat, axle, portal and winch stay visible.*

![Figure D3: 3D model, level](img/3d/3d-D-01-iso-level.png)

*Figure D3: 3D model, slat level. The drum is simplified to a rim and two skins.*

![Figure D4: 3D model, below level](img/3d/3d-D-02-iso-tilt-down.png)

*Figure D4: free end 4° below level. The motor has paid out line; the lower hard stop with its felt pad is visible under the free end.*

### 3.1 Axle, slat, drum seat

Identical to variant C: [axle](variant-c-slat-bellows.md) (Ø 8 × 330 mm rod, 2 KP08 blocks, 2 collars, 2 uprights, axle 180 mm high so that the free end can go below level), the 820 × 120 × 18 mm slat, the drum 380 mm from the axle, two 28 × 100 × 8 mm seat pads, four pegs. The **centre of gravity of drum and beads must stay within the pad width (100 mm)**; the lateral stability table, the bead-shift consequences and the anti-slip notes are in [variant C, section 3.3](variant-c-slat-bellows.md) and apply unchanged. The weight is not carried by the drive, so the string does not change them.

### 3.2 The string take-off

![Figure D5: line path](img/3d/3d-D-03-line-path.png)

*Figure D5: the line path at +4° (drum hidden): screw eye on the slat, line up to the idler pulley on the portal arm, down to the spool.*

- **Winch.** NEMA 17 on a vertical plywood plate with a foot block (as in variant B), shaft horizontal along Y. The spool is a **GT2 16T pulley on the D-shaft** (effective line diameter 11.3 mm). The line end is clamped at the spool, for example a knot trapped under the grub screw, and wound about **4 turns** over the whole range (134 mm of line travel, 3.8 turns). *The clamp is not tested; this is the one detail to try on the bench first.* Fallback: wrap three turns like B's capstan and add a small tail weight.
- **Portal.** One post 48 × 24 mm at X = 850 to 874, **420 mm to the idler axis**, with an arm 48 × 24 mm reaching back over the free end. The idler (a second GT2 pulley on an M5 bolt) hangs in a small U bracket under the arm.
- **Why 420 mm.** At +5° the line anchor rises to 311 mm. The idler must be well above it so that the line stays close to vertical: the angle from vertical is **3° at −5°, 5° at level and 13° at +5°** (cos 13° = 0.974, only +2.6 % on the line force). The post is therefore tall: its top is 456 mm above the base, about 150 mm above the drum. A lower portal makes the line angle bigger and the horizontal pull on the slat larger.
- **Line anchor.** A screw eye on top of the slat free end at X = 768 mm, in the plane Y = −13.5 mm (all three line points lie in one plane). It is clear of the pegs (Y = ±42), of the pads and of the upper stop arm (Y = 20 to 100).
- **Both line legs** stay clear of the slat end at every angle: the right leg (idler to spool) runs vertically at X = 796 mm, 14 mm outside the corner of the slat (it reaches X = 782 mm at −5°).
- **No pulley slip or lost line:** both pulleys have flanges. The line is always under tension, see below.

![Figure D6: winch close-up](img/3d/3d-D-04-winch-closeup.png)

*Figure D6: motor on its vertical plate, GT2 spool in front of the plate, the line going up to the idler.*

### 3.3 How the slat is held (no slack, no uncontrolled drop)

- **The line is always taut.** Gravity torque about the axle is at least **5.9 Nm** even if all beads sit at the pivot-side rim (static 6.8 Nm, minus 0.9 Nm). That gives a free-fall acceleration of the slat of about 19 rad/s², far more than any motion pattern asks for (about 0.1 rad/s²), so the slat follows the line down and never runs ahead of it. A static pull of 8.8 N holds the line on the pulleys.
- **The line goes slack only on the lower stop.** If the motor pays out more line than the slat needs, the slat rests on the lower stop and the line goes slack; the firmware must not pay out further. That is the same as a homing position (section 3.4).
- **Power off.** The motor's cogging torque holds only 3.9 N on the line against the static pull of 8.8 N, so **the slat sinks to the lower stop** (the screw in C holds). A rough estimate gives an arrival speed of about 1.6 m/s at the free end, onto the felt stop, and the spool unwinds freely. It does not endanger the drum (it sits on the pads and pegs), but it is a **thump and the line may tangle**. Park the slat on the lower stop before switching off; a controlled shutdown (or a brake) is a design question for the firmware stage and has to be tested.
- **Upper end.** If the motor winds too far, the slat touches the upper stop and the motor stalls: at 0.6 A the line pulls with 25 N (19 Nm about the axle), at 1.0 A with 42 N (32 Nm). The stop and its felt take this, the line (about 10 kg breaking load) stays well below its limit; screws and glue at the stop posts must be good.

### 3.4 Stops, endstops, homing

Stops and felt as in variant C: lower block and upper post with arm, set from the angle parameters (`PC["tilt_lo"]`, `PC["tilt_hi"]`); software limits 1° inside (about 13 mm at the line anchor). With a string only the **upper** stop can be found by a stall (the line pulls); at the lower end the line goes slack. Homing therefore runs against the upper stop (endstop module, or StallGuard, see [common.md](common.md)) and counts down from there. The lower endstop module only tells that the slat rests on the lower stop.

## 4. Forces, motor sizing, helper spring

Masses: drum 0.90 kg (with beads), slat 0.80 kg, eye and line 0.02 kg, pads and pegs 0.10 kg, cross batten and pivot blocks 0.32 kg (on the axis). Total tilting mass **2.14 kg** (C: 2.18 kg, the clevis parts are gone). All values are estimates for a level slat.

| Torque about the axle | Calculation | Value |
|---|---|---:|
| Drum with beads | 0.90 kg × 9.81 × 0.380 m | 3.36 Nm |
| Slat | 0.80 kg × 9.81 × 0.370 m | 2.89 Nm |
| Eye and line | 0.02 kg × 9.81 × 0.768 m | 0.15 Nm |
| Pads and pegs | 0.10 kg × 9.81 × 0.380 m | 0.37 Nm |
| Static sum | | 6.78 Nm |
| Beads rolled to the far rim | +0.82 Nm | |
| **Worst case, all at once** | | **7.71 Nm** |
| **Design value (safety factor 1.8)** | | **13.88 Nm** |

Force on the line: 13.88 Nm / 0.768 m × 1.026 (line angle) = **18.5 N**. Spool torque with an effective diameter of 11.3 mm (radius 5.65 mm): 18.5 N × 0.00565 m = **0.105 Nm**.

| | **D, 1:1 (modelled)** | D with a 2:1 movable pulley | D, 1:1 with a helper spring, 50 % | D, 1:1 with a helper spring, 70 % |
|---|---:|---:|---:|---:|
| Force on the line | 18.5 N | 9.3 N | 14.0 N | 12.2 N |
| Spool torque | 0.105 Nm | 0.052 Nm | 0.079 Nm | 0.069 Nm |
| **Reserve at 0.6 A** (0.141 Nm) | **1.3×** | 2.7× | 1.8× | 2.0× |
| **Reserve at 1.0 A** (0.235 Nm) | **2.2×** | 4.5× | 3.0× | 3.4× |
| Reserve at 0.6 A, worst case without the factor 1.8 | 2.4× | 4.9× | 3.2× | 3.7× |
| Line travel, turns on the spool | 134 mm, 3.8 | 268 mm, 7.5 | 134 mm, 3.8 | 134 mm, 3.8 |
| Motor speed at 60 mm/s at the slat | 101 rpm, 2700 steps/s | 203 rpm, 5400 steps/s | 101 rpm | 101 rpm |
| Extra parts | none | one pulley and one eye (about +2.50 €) | an extension spring from the arm to the slat | the same |

(Steps/s at 1/8 microstepping.)

**Recommendation (a proposal).** Build the 1:1 version and run the motor at **about 1.0 A** (reserve 2.2×). If that is too warm or noisy in the test, the **2:1 pulley** is the next step: it halves the force on the line and lifts the reserve to 2.7× at 0.6 A (4.5× at 1.0 A), for one pulley, one eye and a longer winding. **A helper spring is not recommended:** it must carry 50 to 70 % of the static torque (4.4 to 6.2 N at the free end), has to stay below the weight so that the line always pulls, and needs a very soft, long spring (travel 134 mm at nearly constant force) or a gas strut. Its gain (1.8× to 2.0× at 0.6 A) is smaller than the 2:1 pulley's.

**Speed.** The line and the spool run slowly: 60 mm/s at the slat is 101 rpm. The storm rate (0.145 rad/s at the old 400 mm reference, 111 mm/s at the line anchor) needs **188 rpm, about 5000 steps/s at 1/8**, easy for the driver. D therefore has **no screw whip limit**; the limit is the line, the pulleys and the noise (to be tested), unlike in C where 60 mm/s caps the amplitude at 2.9° for a 4 s period. The 60 mm/s limit is kept as the working value.

**Resolution.** 0.022 mm of line per microstep, 0.0017° at the slat.

Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py).

## 5. Key dimensions (model)

| Item | Value |
|---|---|
| Base plate | 980 × 360 × 12 mm plywood |
| Axle, slat, seat pads | as C: rod at X = 0, 180 mm above the base; slat 820 × 120 × 18 mm; pads at X = 40 and 720 |
| Line anchor | screw eye on the slat top at X = 768 mm (lever 768 mm), Y = −13.5 mm |
| Portal | post 48 × 24 mm at X = 850 to 874, arm 48 × 24 mm from X = 770 to 874, idler axis at X = 790, Z = 420 mm; top 456 mm |
| Winch | spool centre X = 801.3, Z = 60 mm; the vertical line leg at X = 796 mm |
| Line | idler to spool 360 mm; eye to idler 112 mm (at +5°) to 244 mm (at −5°) |
| Drum top (level) | 310 mm above the base |
| Highest part | 456 mm (portal arm) |

## 6. Bill of materials: changes against variant C

Prices in EUR, all **estimates** (not checked in a shop). The base is variant C stage 1, 151.81 € ([variant C, section 6](variant-c-slat-bellows.md)), which already has no board and no mat.

| Change | Sum |
|---|---:|
| Base: variant C stage 1 | 151.81 € |
| T8 lead screw kit with nut, coupler and 2 bearing blocks | −20.00 € |
| GT2 16T pulleys, 5 mm bore (spool and idler, pack of 2 to 5) | +4.00 € |
| Braided PE line 0.3 mm, about 100 m | +7.00 € |
| Small eye screws (pack) | +2.00 € |
| One more spruce batten (portal post and arm) | +2.10 € |
| **Stage 1 total** | **146.91 €** |
| Without endstop modules, with sensorless homing (−6.00 € and +0.50 € resistor) | 141.41 € |
| 2:1 pulley option (one pulley, one eye) | +2.50 € |
| Stage 1 + stage 2 (+5.60 €) | 152.51 € (147.01 € with sensorless homing) |

Stage 1 is **3.09 € under** the 150 € budget; stage 1 plus stage 2 is 2.51 € over unless homing is sensorless. The motor mount (plate, foot block, felt or rubber under it) comes from the existing wood and hardware lines.

| Count | A | B | C | **D** |
|---|---:|---:|---:|---:|
| BOM lines (electronics and mechanics) | 21 | 24 | 23 | **25** |
| Modelled mechanical pieces without drum (2), electronics boxes (2), rubber feet (4) | 37 | 39 | 35 | **34** |

The parts for D: base plate, 2 uprights, pivot rod, 2 collars, 2 KP08 blocks, cross batten, slat, 2 seat pads, 4 pegs, lower stop with felt, upper stop post, arm and felt, 2 endstop modules, NEMA 17, motor plate, foot block, GT2 spool, GT2 idler, idler axle bolt, idler bracket, portal post, portal arm, screw eye, PE line. (Electronics BOM: [common.md](common.md).)

## 7. Build steps

1. **Slat, cross batten, axle, uprights.** As in variant C, steps 1 and 2.
2. **Winch.** Vertical plate and foot block at X about 800, motor behind the plate, GT2 spool on the shaft. Clamp the line end and wind about 4 turns by hand over the whole range.
3. **Portal.** Post and arm, the U bracket with the idler and its bolt under the arm. The idler's left tangent lies about 16 mm outside the eye; check that the line runs close to vertical.
4. **Eye and line.** Screw eye on the slat top, line from the eye up over the idler and down to the spool. Pre-tension by hand; the slat must hang on the line and settle on the lower stop when paid out.
5. **Stops and endstops.** As in C, set to the angles that came out of the hand test (section 8).
6. **Drum seat.** Pads, pegs, drum. Check the skin does not touch the slat.
7. **Electronics.** As in [common.md](common.md), power off. Test without the drum first.

## 8. TODO: the tilt angles, and decisions for the owner

**TODO (before the final design): determine the real tilt angles with a hand test.** The model uses hard stops ±5° and software limits ±4°. All numbers that depend on the angle (line travel 134 mm, portal height, line angle, stop heights, axle height, stall torque) have to be re-checked afterwards. Hand test, as in [variant C, section 8](variant-c-slat-bellows.md): drum on a slat of about 120 mm width, lift one end by known heights, angle `asin(h / L)` with L = 768 mm; record the smallest angle at which the beads roll, the range that sounds good, and whether the drum stays on the slat.

Open decisions for the owner (all proposals):

1. **Portal OK?** The portal makes the build 456 mm tall (150 mm above the drum). Is a post beside the drum acceptable?
2. **Motor current** about 1.0 A (proposal), or the 2:1 pulley, or both. No spring.
3. Slat width: 120 mm (default) or wider (150 mm: about +0.7 Nm).
4. Homing: endstops or sensorless (UART, possible solder bridge). With a string only the upper stop can be found by a stall.
5. Power-off behaviour: park before switching off, or add a brake or a controlled shutdown.
6. Budget and which variant to build: [`overview.md`](overview.md), section 8.

## 9. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Thin motor reserve (1.3× at 0.6 A) | lost steps, no encoder | about 1.0 A, or the 2:1 pulley; homing at every start; test with the drum |
| Slat sinks when power is lost | thump, tangled line | park before switching off; felt stop; test; brake or controlled shutdown later |
| Line end slips on the spool, layers pile up | line length error | clamp the end, wind 4 turns in one layer, home at every start |
| Line wear and stretch (eye, idler, spool) | slow drift, break | smooth eye, flanged pulleys, stretch is about 0.1° (estimate), home at every start |
| Line comes off a pulley when slack | jam | flanges; the line is only slack on the lower stop; do not pay out there |
| Tall portal wobbles or rattles | noise, line swinging | 48 × 24 post glued and screwed to the base, arm braced, check by hand |
| Drum tips or rolls sideways | same as C | hand test, wider slat or a lip, see variant C |
| Slat acts as a sounding board | rattle, buzz at the pads | felt and rubber pads, test |
| Noise through wood and bearings | the motor is quiet, the structure is not | felt or rubber under the motor plate, flexible mounting, test without the drum |
| Pinch points | the slat swings under the drum | keep hands away while it moves |
| Power bank switches off | very low load at standstill | 9 V PD, driver enabled, mains charger as fallback |

## 10. What the 3D model shows

The model ([`cad/ocean_rig.py`](../cad/ocean_rig.py), `--variant D`) is clash-free over −5° … +5° (the line is part of the check). Findings from modelling D:

- With the idler directly above the eye, the **right line leg would run into the corner of the slat** at −5° (the slat end reaches X = 782 mm). The idler is therefore moved out to X = 790 mm and the spool with it, which costs the 3° to 13° of line angle.
- The portal post and the arm had to be modelled as two pieces on top of each other (one overlapped the other in the first version).
- The earlier findings of variant A and C apply unchanged to the axle (collars inside the uprights, cross batten 48 mm against KP08 holes 44 mm apart: use 60 mm or pre-drill and glue) and to the stops (heights computed from the angle).

## 11. Source notes

- Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py). Model: [`cad/ocean_rig.py`](../cad/ocean_rig.py). Drum weight 902 g: owner's measurement.
- String drive principles (spool, PE line, capstan, StallGuard): [variant B](variant-b-board-string.md) and [`common.md`](common.md).
- Prices: estimates, based on the base of [variant C](variant-c-slat-bellows.md) and [variant A](variant-a-board-screw.md); the string parts are the same estimates as in variant B.
