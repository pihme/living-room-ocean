# Variant A: board on a centre pivot with a lead screw

> **Status: proposal for the owner's decision.** No part has been ordered, nothing has been built, and no stack, controller or motor is decided yet (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). This is the worked-out first proposal (version 2 of the concept: 902 g drum, board allowed under the drum). It is documented as a reference and a fallback. The owner wants to follow the bellows concept further ([variant C](variant-c-slat-bellows.md) with a screw, [variant D](variant-d-slat-string.md) with a string).
>
> **TODO before the final design: the tilt angles.** The ±12° hard stops and every pattern amplitude below are **working assumptions** from the first proposal. The owner finds large angles too extreme. The real range is settled with a hand test with the real drum, see [`overview.md`](overview.md), section 6.

Other documents: [overview and comparison](overview.md), [variant B](variant-b-board-string.md), [variant C](variant-c-slat-bellows.md), [variant D](variant-d-slat-string.md), [shared electronics and motion patterns](common.md).

## 1. Summary

A 70 cm ocean drum lies on a flat plywood board. The board rocks about one horizontal axis, like a see-saw, by a few degrees. The steel beads roll over the skin and sound like waves. One small stepper motor with a silent driver turns a lead screw that raises and lowers one edge of the board. An ESP32 runs the motion patterns. Power comes from a USB-C charger or a PD power bank.

| | |
|---|---|
| Mechanics | Tilting board 740 × 740 × 8 mm on a pivot rod, drive outside the board edge (Figures A1 and A2) |
| Drive | NEMA 17 stepper + TMC2209 (StealthChop) + T8 lead screw, lead 8 mm |
| Controller, power | ESP32 DevKit C, USB-C PD-to-DC adapter fixed at 9 V and a 5 V buck module, see [common.md](common.md) |
| Soldering | none in stage 1 |
| Tilt range | hard stops ±12°, software limits ±11° (working assumption, TODO) |
| Tilting mass, design torque | 3.51 kg, 2.5 Nm about the pivot |
| Motor reserve | 5.3× at 0.6 A |
| Parts | 37 modelled mechanical pieces, 21 BOM lines |
| Stage 1 cost | **about 144 €** if the owner reuses the wooden plate and skips the anti-slip mat; **about 169 €** if board and mat are bought |
| Stage 2 cost | about **+6 €** for microphone and buttons (149.51 € in total with the own plate, just under the 150 € limit) |
| 3D model | [`cad/`](../cad/README.md), Figures A4 to A8 |

The torque calculation (section 3) shows that **a much smaller drive would be enough** for 902 g. Still, a plain 40 mm NEMA 17 stays the best choice: it costs about 9 €, runs cool and quiet at a low current, and a smaller motor would not make the build any cheaper or quieter.

## 2. Mechanical design

### 2.1 Why a board and a see-saw

| Concept (earlier list) | Idea | Verdict |
|---|---|---|
| **A. Board on a pivot, spindle drive (this document)** | Drum rests on a board. One edge is pushed up and down. | Simple, stable, safe, all standard parts. First proposal. |
| Crank on a motor shaft | A rotating arm rocks the board. | Even simpler, but the amplitude is fixed. No calm-to-storm range. |
| Worm-gear stepper on the pivot axis | Motor with 40:1 worm gear turns the rod directly. | Compact (about 33–40 € for motor and gearbox), but the gear noise is unknown. Worth a test if the screw turns out to be fussy. |
| Two axes (gimbal) | Two drives for circular motion. | Richest sound, but about +50 € and much more mechanics. Possible later, not in stage 1. |
| Hanging pendulum | Drum hangs in a frame. | Needs a tall rigid stand and is a fall risk. Not recommended. |

The variants B (string drive) and C (slat on an end pivot) are separate documents; their comparison is in [`overview.md`](overview.md).

### 2.2 The drawings

![Figure A1: side view](img/01-side-view.svg)

*Figure A1: side view along the pivot axis. Solid = level, dashed blue = +12°. All dimensions in mm.*

![Figure A2: top view](img/02-top-view.svg)

*Figure A2: top view, the board drawn transparent so that frame, pivot and drive are visible.*

![Figure A3: exploded view](img/04-exploded-view.svg)

*Figure A3: exploded view, same orientation as Figure A1.*

### 2.3 Key dimensions

| Item | Value |
|---|---|
| Board | 740 × 740 × 8 mm poplar plywood (about 1.85 kg) or the owner's own wooden plate, if it is flat and at least Ø 720 mm |
| Pivot axis | Ø 8 mm steel rod in two KP08 pillow blocks, **190 mm above the base** |
| Frame under the board | S2 batten 720 mm (along X), two S1 pieces 96 mm (along Y) for the pillow blocks, two S3 stiffeners 560 mm (along Y = ±250) |
| Uprights | 48 × 24 × 200 mm, at Y = ±150, rod runs through 8 mm holes |
| Lever arm (axis to cross pin) | **400 mm** |
| Drive position | lead screw axis at X = 440, **outside** the board edge |
| Slot in the clevis | 35 × 7 mm, takes the arc of the board (about ±11 mm sideways at ±12°) |
| Tilt range | normal use ±3…10°, software limit ±11°, hard stops ±12° (blocks 143 mm high at X = ±290) |
| Pin travel | about 166 mm between the two limit positions, T8 screw 250 mm long |
| Total height | 304 mm (drum top), the screw reaches 325 mm |
| Base plate | 820 × 360 × 12 mm |

### 2.4 Design decisions explained

- **Drive outside the board.** A lead screw sticks out above its nut. Directly under the board it would run into the board when the edge comes down. Next to the board it can never collide. This is why the base is 820 mm long and the lever arm is 400 mm.
- **Slot clevis and cross pin.** The board moves on a circle, the nut on a straight line. A 6 mm pin in a 35 mm slot absorbs the difference. The carriage block is held by the two clevis plates, so the nut cannot turn with the screw.
- **No top bearing on the screw.** The screw is held by the motor coupler only. A 250 mm T8 rod is fine without a top bearing at these low speeds. Mount the motor on rubber dampers and keep the screw straight.
- **Axis only 39 mm below the board.** A low axis keeps the board close to balance (section 3). A counterweight is not needed.
- **Board instead of free rim.** The mat and the board dampen the lower skin a little. The owner heard no problem with a wooden plate. Test felt against rubber before buying the mat.
- **Pegs and mat.** Four wooden pegs keep the drum centred. At 12° the drum needs a friction coefficient above 0.21 to stay put; a rubber mat should be well above that (to be tested with the real drum).

### 2.5 3D model

A parametric 3D model of this proposal is in [`cad/`](../cad/README.md) (Python with the open-source CAD kernel CadQuery). Every BOM part that has a shape is modelled with its real dimensions, coloured and named after the BOM. The board tilt is a parameter (`--tilt 10`). The committed exports are one combined STEP, STL and GLB per variant, plus a few tilted GLB poses (see `cad/README.md`); `cad/render_blender.py` produces the pictures below. Fasteners, wires and the exact drum shape are not modelled.

![Figure A4: 3D model, level](img/3d/3d-A-01-iso-level.png)

*Figure A4: 3D model, board level. The drum is simplified to a rim and two skins.*

![Figure A5: 3D model, tilted](img/3d/3d-A-02-iso-tilt10.png)

*Figure A5: the same model tilted by +10° (drive side up).*

![Figure A6: frame without the board](img/3d/3d-A-03-frame-no-board.png)

*Figure A6: frame without board, mat and drum: S2, S1a/S1b, S3a/S3b, pivot rod with pillow blocks, slot clevis.*

![Figure A7: drive and clevis close-up](img/3d/3d-A-04-drive-clevis-closeup.png)

*Figure A7: drive close-up: slot clevis, M6 cross pin, carriage block, brass flange nut and T8 screw (board hidden, +10°).*

![Figure A8: pivot close-up](img/3d/3d-A-05-pivot-closeup.png)

*Figure A8: pivot close-up. The pivot axle is the Ø 8 × 330 mm rod between the two uprights, held by two KP08 blocks and two shaft collars.*

**What the 3D model revealed.** A clash test (volume intersection, tilt −12° to +12°) finds no unintended overlap in any variant. It also showed the following points. None of them is fixed in the drawings yet; they are proposals for the build.

| Finding | Consequence | Proposal |
|---|---|---|
| The board touches the felt of the hard stops at about **+11.3°** and **−11.1°**, not at 12°. | The software limit of ±11° leaves only 0.1–0.3° (about 1 mm at the stop) of margin. | Make the stop blocks about 3–4 mm lower (about 139 mm plus felt), or set the software limit to ±10.5°. |
| The pivot rod is only 330 mm long. | The two collars fit only **inside** the uprights (Y = ±133); there is no room to put them outside. Figure A2 shows this now. | Keep the 330 mm rod. If a shorter rod is bought, the collars cannot be placed. |
| S1 batten is 48 mm wide, the KP08 mounting holes are 44 mm apart. | The holes sit only 2 mm from the batten edge and the wood may split. | Use S1 pieces of 60 mm width, or pre-drill and glue. |
| At the extreme angles the cross pin is only about 7.5 mm from the end of the 35 mm slot. | Little reserve if the clevis is mounted off-centre. | Check the pin sits mid-slot at level (build step 4); lengthen the slot to 40 mm if in doubt. |
| The screw runs from 66 to 316 mm in the model and from 75 to 325 mm in Figure A1. | Only the position of the coupler differs; no clash. | Align both once the real coupler height is known. |

## 3. Forces and motor sizing for 902 g

All values are estimates for a 12° tilt (working assumption) at 400 mm lever arm. Masses: board 1.85 kg, frame 0.56 kg, small parts 0.2 kg, drum 0.902 kg, total tilting mass about **3.5 kg**.

| Torque component about the pivot axis | Calculation | Value |
|---|---|---|
| Beads rolled to one rim (design value 250 g at 0.30 m) | 0.25 kg × 9.81 × 0.30 m | **0.74 Nm** |
| Imbalance (centre of gravity 7 mm off the axis) | 3.5 kg × 9.81 × 0.007 m | 0.24 Nm |
| Top-heavy effect (centre of gravity ≈ 48 mm above the axis, 12°) | 3.5 kg × 9.81 × 0.048 m × sin 12° | 0.34 Nm |
| Acceleration (I ≈ 0.13 kg·m², α ≤ 0.23 rad/s²) | I × α | 0.03 Nm |
| Bearing friction | estimate | 0.03 Nm |
| **Sum, all worst cases at once** | | **about 1.4 Nm** |
| **Design value (safety factor 1.8)** | | **2.5 Nm** |

Force at the pin: 2.5 Nm / 0.40 m = **6.3 N** (about 640 g).

Motor torque for the T8 screw (lead 8 mm, efficiency about 0.3):

`T_motor = F × lead / (2π × η) = 6.3 N × 0.008 m / (2π × 0.3) ≈ 0.027 Nm`

| Check | Value |
|---|---|
| Needed motor torque | 0.027 Nm |
| NEMA 17, 0.4 Nm holding torque at 1.7 A | 0.4 Nm |
| Same motor at 0.6 A (about 0.6/1.7 of that) | about 0.14 Nm holding; torque falls with speed |
| Margin | about 5× at low speed; expected to stay above 2× at the speed limit (rule of thumb, to be tested) |
| Holding without power | Lead 8 mm is *not* self-locking, but the load pulls back on the motor with only about 0.002 Nm. The motor's cogging torque (about 0.022 Nm) holds the board. |
| Speed | lead 8 mm: 60 mm/s = 7.5 rev/s = 450 rpm = about 12 000 steps/s at 1/8 microstepping. Fine for an ESP32 and 9 V. |

**Conclusion.** The torque need is about 15 times smaller than the first draft assumed (that draft designed for up to 4 kg). A pancake NEMA 17 (about 0.2 Nm) or even a NEMA 14 would work, but it would cost the same and not be quieter. The noise comes from current, speed and vibration paths, not from motor size. So: standard 40 mm NEMA 17, **current about 0.6 A RMS**, raise it only if steps are lost.

Motor and driver noise (why a TMC2209) is in [`common.md`](common.md).

## 4. Bill of materials

Prices in EUR including VAT, without shipping. "checked" means the price was read on the linked shop page on 28 Nov 2026. "estimate" is a rough guess. Everything else comes from earlier research and was not re-checked. Nothing is ordered. The electronics part of the list (74.56 €) and stage 2 are in [`common.md`](common.md).

### 4.1 Stage 1: mechanics

| Part | Qty | Unit price | Sum | Shop | Note |
|---|---:|---:|---:|---|---|
| Base plate, poplar plywood 12 mm, cut to 820 × 360 mm | 1 | 10.00 € | 10.00 € | Bauhaus | estimate; cut to size in the store |
| Spruce battens 200 × 4.8 × 2.4 cm (S1, S2, S3, uprights, stops, blocks) | 3 | 2.10 € | 6.30 € | Bauhaus | price from earlier research; 2 are enough on paper, 1 spare |
| KP08 pillow blocks, Ø8 bore (2 pcs) | 1 | 7.00 € | 7.00 € | Amazon.de | estimate; the listing found earlier was out of stock, search for "KP08" |
| [Ø8 mm ground steel rod, 330 mm](https://www.amazon.de/dp/B0DCG4Y64C) | 1 | 6.55 € | 6.55 € | Amazon.de | checked; pivot axle, hardened ground shaft |
| Shaft collars (set screw), Ø8, 2 pcs | 1 | 3.50 € | 3.50 € | Amazon.de | estimate |
| [T8 lead screw kit, 250 mm, **lead 8 mm** (T8×8), brass nut, flexible coupler 5→8 mm](https://www.amazon.de/-/en/Metaximious-Bearing-Flexible-Coupling-Component/dp/B0G9Q29J2K) | 1 | 20.00 € | 20.00 € | Amazon.de | estimate; listing includes nut, coupler and two KFL08 bearing blocks. Pick lead 8 mm and 250 mm in the variant list (16.19 € is the shown price for the 2 mm lead / 100 mm variant) |
| Hardware: wood screws, M3/M4 bolts + nuts, M6 bolt for the cross pin, washers | 1 | 8.00 € | 8.00 € | Bauhaus | estimate |
| Rubber dampers M4 (4×) and rubber feet (4×) | 1 | 5.00 € | 5.00 € | Amazon.de / Bauhaus | estimate |
| Felt pads (hard stops, drum seat) | 1 | 3.00 € | 3.00 € | Bauhaus | estimate |

**Mechanics subtotal: 69.35 €**

### 4.2 Totals

| | Sum |
|---|---:|
| **Stage 1 (own plate, no mat)** | **143.91 €** |
| + new board 740 × 740 × 8 mm (Bauhaus, about 24 €/m², not re-checked) | + 13.14 € |
| + anti-slip rubber mat, at least 70 × 100 cm ([example listing](https://www.amazon.de/dp/B07KX48X48), 3 mm, from 10.19 €; price for the larger size is an estimate) | + 12.00 € |
| Stage 1 with board and mat | 169.05 € |
| Optional tool: multimeter for the driver current | about 12 € |

### 4.3 Where the cost went, and how to cut it

The first draft estimated about 122 € for stage 1. The new total is higher because of the solderless parts (PD adapter and jack instead of a bare trigger board), the longer base and the extra wood for the outboard drive, the stiffeners and the hardware. The budget is therefore **tight**. Savings, if needed:

- A single PD adapter instead of the 4-pack (about −6 €, unchecked).
- Skip the S3 stiffeners at first and check the board for sag (about −3 €).
- Use own wood scraps, screws, USB cable, jumpers and breadboard.
- Skip the mat; try felt or a shelf liner first.

## 5. Build steps

![Figure A9: build steps](img/05-build-steps.svg)

*Figure A9: the six build steps.*

1. **Frame under the board.** Turn the board upside down. Screw and glue S2, S1a, S1b and S3a/S3b on. Bolt both KP08 blocks under S1.
2. **Base, uprights, rod.** Screw the uprights to the base at Y = ±150, push the rod through uprights and blocks, fix the collars. The board must swing freely by hand and settle near level.
3. **Drive module.** Motor mount plate on two rubber-damped blocks at X = 440. Motor under the plate. Coupler, then the T8 screw. Turn the nut by hand over the whole range.
4. **Link.** Screw the slot clevis under the S2 end, fit the carriage on the nut and put the M6 pin through. Level the board and check the pin sits mid-slot.
5. **Electronics.** Wire as in Figure E1 ([`common.md`](common.md)) with the power off. Check: +9 V only to VM, one common GND, capacitor polarity.
6. **Test without the drum.** Driver current about 0.6 A. Home on the endstops, move ±3° very slowly, listen to motor, screw and bearings. Fix rattles. Then add mat and drum and raise the amplitude step by step.

Mount hard stops and endstops so that the endstop clicks about 1° before the block is touched.

## 6. Feasibility and risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Noise through wood and bearings | the motor is quiet, the structure is not | rubber dampers, flexible coupler, felt at the stops, oil the bearings; test without the drum first |
| Screw wobble at speed | audible hum | straight spindle, speed limit 60 mm/s, no side forces (slot) |
| Lead 8 mm is not self-locking | board may creep when power is off | motor cogging torque is 10× the back-drive torque; keep the board level before switching off |
| Power bank switches off | very low load at standstill | 9 V PD, driver stays enabled, test one hour; mains charger as fallback |
| PD source offers no 9 V | no motor power | check the charger label; rare |
| Lost steps (no encoder) | board drifts | homing at every start, endstops at both ends, current not too low |
| Board sag or flex | beads collect in a dip | S3 stiffeners, 8 mm plywood, check with the drum on |
| Drum slides | falls off the board | pegs, anti-slip mat, ±12° limit, supervise the first tests |
| Pinch points | fingers between board and base | keep hands away while it moves; later add a cover |
| Skin damped by the board | sound changes | owner's wooden-plate test was fine; compare felt and rubber |
| Mic hears the mechanics (stage 2) | wrong feedback | mount it on a fixed post, not on the board |

Overall: **technically unproblematic, acoustically open.** If the first test is not quiet enough, work on the mounts and the bearings before buying a different motor.

## 7. Decisions and open questions for the owner

1. Tilt range (**TODO**, hand test, see the overview).
2. Reuse the wooden plate? It must be flat, at least about Ø 720 mm and light. Please send its diameter and weight.
3. Keep the S3 stiffeners (about +3 €) or test without them first?
4. Is the 150 € budget a hard limit? Stage 1 with new board and mat is about 169 €.
5. Weigh the beads if possible. The torque margin shrinks if the beads weigh more than 250 g.
6. The three small corrections from the 3D model (section 2.5): lower the stop blocks by 3 to 4 mm, wider S1 battens, check the slot position.

Decisions that concern all variants (stage 2 scope, homing) are in [`overview.md`](overview.md), section 8.

## 8. Source notes

- Drum weight: owner's measurement, 902 g. The first draft had assumed about 1.7 kg, from manufacturer data for a 70 cm Terrè drum ([kiam-harmony.net](https://www.kiam-harmony.net/ocean-drum-sichtfolie-fell-regulierbare-toene.html)).
- Board mass 1.85 kg is an estimate for 8 mm poplar plywood (density about 450 kg/m³).
- Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py). 3D model: [`cad/ocean_rig.py`](../cad/ocean_rig.py) (CadQuery).
- Other sources: [`common.md`](common.md).
