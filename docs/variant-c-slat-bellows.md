# Variant C: one slat on an end pivot ("bellows")

> **Status: proposal for the owner's decision.** Nothing is ordered or built. The owner wants to follow the bellows concept further (29 Nov 2026); he had meant it with a string, which is [variant D](variant-d-slat-string.md). C, the same slat with a lead screw, stays documented. Neither is a recorded decision (see [`AGENTS.md`](../AGENTS.md), "Do not invent").
>
> **TODO before the final design: the tilt angles.** Every angle in this document (hard stops ±5°, software limits ±4°) is a **working assumption**. The real range is settled with a hand test with the real drum on a slat, see section 8 and [`overview.md`](overview.md), section 6.
>
> **This page replaces the first bellows draft** (full board on two butt hinges, portal, top pulley, string, gas strut). That draft is superseded, see section 2.

Other documents: [overview and comparison](overview.md), [variant A](variant-a-board-screw.md), [variant B](variant-b-board-string.md), [variant D](variant-d-slat-string.md) (the same slat with a string), [shared electronics and motion patterns](common.md).

## 1. Summary

The drum rests on **one wooden slat** that lies under it along a diameter. One end of the slat sits on a plain **axle** (an Ø 8 mm rod in two pillow blocks, the same pivot group as in variant A). The axle is mounted **high** (180 mm above the base), so the other end of the slat can swing **below level** as well as above. A lead screw drive, the same as in variant A, moves the free end up and down. Everything else of variant A (board, S1/S2/S3 battens, stiffeners, mat) is gone.

| | |
|---|---|
| Look | A long, low frame: base 980 × 360 mm, drum top 310 mm above the table when level. The slat is visible under the drum, the drive stands beside its free end (Figures C1 to C3). |
| Axle | Ø 8 × 330 mm steel rod, 2 KP08 blocks, 2 collars, 2 uprights, **180 mm above the base**, at the end of the slat (X = 0) |
| Slat | **820 × 120 × 18 mm** plywood strip, the drum centre sits 380 mm from the axle |
| Drum seat | 2 rubber or felt pads (28 × 100 × 8 mm) at the two rim contact zones, 4 wooden pegs |
| Drive | NEMA 17 + TMC2209 + T8 lead screw, lever arm 760 mm (pin on the free end), slot clevis (slot 20 mm) |
| Tilt range (working assumption) | hard stops ±5° (±66 mm at the pin), software limits ±4° |
| Tilting mass | 2.18 kg (variant A: 3.51 kg) |
| Design torque | 14.4 Nm about the axle (A: 2.5 Nm), 19 N at the pin |
| Motor reserve | **1.8×** at 0.6 A, **2.9×** at 1.0 A (A: 5.3×, B: 2.9× at 0.6 A) |
| Helper spring | not needed; the numbers are in section 4 |
| Parts | 35 modelled mechanical pieces (A: 37, B: 39), 23 BOM lines (A: 21, B: 24) |
| Stage 1 cost | **151.81 €** (estimates), **146.31 €** with sensorless homing; no board and no mat to buy |
| Soldering | none (sensorless homing may need a solder bridge on some driver modules, see [common.md](common.md)) |

Honest summary: C has **no hinges, no portal, no string, no spring and no board**. It needs fewer different parts than A, but only two modelled pieces fewer (35 against 37), because the lead screw drive stays. Its weak points are the thin motor reserve (the long slat is a long lever) and the lateral stability of the drum on a narrow support (section 3.3).

## 2. What changed against the first bellows draft

| | First draft (superseded) | This design |
|---|---|---|
| Support | full 740 × 740 board on an edge hinge | one 820 × 120 slat |
| Pivot | 2 butt hinges on two posts at the board edge | plain axle: the A pivot group |
| Drive | string from the far edge over a top pulley on a portal, gravity as the way back | lead screw at the free end, pushes and pulls |
| Range | −4.5° to +10.5°, one-sided because the hinge sat at the base level | symmetric, below level possible because the axle is raised |
| Tilting mass | 3.52 kg | 2.18 kg |
| Torque about the pivot | 12 to 13.6 Nm (design value more) | 8.0 Nm worst case, 14.4 Nm design value |
| Lifting aid | gas strut needed (margin only 1.3× without) | none |
| Extra parts | hinges, portal, top pulley, strut, line, spring | none beyond A |

The first draft needed a portal and a lifting aid because a string can only pull. A screw can push and pull, so the free end can sit anywhere along the slat, and the raised axle gives the below-level travel the owner asked for.

## 3. How it works

![Figure C1: side view](img/07-c-side-view.svg)

*Figure C1: side view along the axle. Solid = level, dashed = ±5° (working assumption). Dimensions in mm.*

![Figure C2: top view](img/08-c-top-view.svg)

*Figure C2: top view. The drum is dashed so that the slat, axle and drive stay visible.*

![Figure C3: 3D model, level](img/3d/3d-C-01-iso-level.png)

*Figure C3: 3D model, slat level. The drum is simplified to a rim and two skins.*

![Figure C4: 3D model, below level](img/3d/3d-C-02-iso-tilt-down.png)

*Figure C4: free end 4° below level. The lower hard stop with its felt pad is visible under the free end.*

### 3.1 The axle and why it sits high

The axle is variant A's pivot group: Ø 8 × 330 mm rod, two KP08 blocks (bolted under a **cross batten** 48 × 24 × 240 mm), two shaft collars **inside** the uprights, two uprights 190 mm high at Y = ±150. The slat is screwed and glued on top of the cross batten. The axle runs along Y, the slat tilts about it.

![Figure C5: pivot close-up](img/3d/3d-C-05-pivot-closeup.png)

*Figure C5: axle close-up: cross batten, two KP08 blocks, rod, two collars, two uprights.*

**Why 180 mm.** At the free end (lever 760 mm) the slat moves by 760 × sin 5° = **66 mm** up or down. With the axle on the base, the free end could not go below level. The axle height has to be at least about 151 mm for the screw layout of variant A (motor and coupler under the lowest pin position). The model uses 180 mm for some reserve. A lower axle does not make the build simpler, a higher one makes the stop posts taller.

**Simplest axle, alternatives.** Two plain holes in the uprights with the rod turning in them would save the two pillow blocks (about 7 €). That is not modelled and would need oiled holes or bushings; the pillow blocks stay in the proposal because they are standard parts and run quietly.

### 3.2 The slat

| Item | Value (working assumption) |
|---|---|
| Size | 820 × 120 × 18 mm plywood (about 0.8 kg), from X = −40 to X = 780; the pivot sits 40 mm in from the slat end |
| Stiffness | a point load of 4.4 N at each rim contact zone near the two supports bends the slat by far less than 1 mm (beam estimate with E = 6 GPa, not measured). No stiffener is needed. |
| Connection to the axle | screws and glue to the cross batten, no hinge |
| Connection to the drive | slot clevis (two plates and a cap) under the free end, 20 mm slot, M6 cross pin |

![Figure C6: slat and seat pads](img/3d/3d-C-03-slat-and-pads.png)

*Figure C6: frame with the slat only (drum hidden, +4°): slat, the two drum seat pads, upper stop post and arm.*

### 3.3 Drum placement, centre of gravity, anti-slip

**Placement.** The drum centre sits **380 mm** from the axle, so the drum rim ends at 30 mm and 730 mm along the slat. The slat is centred under the drum diameter; keep it within about ±10 mm.

**The centre of gravity must stay inside the slat width.** The drum with its beads weighs 902 g. If all 250 g of beads rest at a distance *r* sideways (along Y) from the drum centre, the centre of gravity moves by `250 g × r / 902 g` = 0.277 × r. The drum tips about the slat axis when it leaves the support. The real support is the width of the seat pads (100 mm), not the full slat:

| 250 g of beads clumped at | Centre of gravity offset | Pad width needed (no margin) |
|---|---:|---:|
| 100 mm sideways | 28 mm | 55 mm |
| 200 mm sideways | 55 mm | 111 mm |
| 300 mm sideways | 83 mm | 166 mm |
| 330 mm sideways (at the rim) | 91 mm | 183 mm |

| Slat width | Pad width | A 250 g clump is tolerated up to |
|---:|---:|---:|
| **120 mm (default)** | 100 mm | 180 mm sideways |
| 150 mm | 130 mm | 235 mm |
| 200 mm | 180 mm | 325 mm |

Source: [`cad/drive_calcs.py`](../cad/drive_calcs.py). The beads do not travel sideways on purpose, because the slat tilts only about one axis, so they roll along the slat. A clump at the rim *sideways* happens only by chance or when the drum is carried or turned. The estimate says: with 120 mm the drum stays on the slat while the beads are in the middle zone; it **can tip** if all beads sit near the side rim. A wider slat helps but not completely, because even 200 mm does not cover a clump at the rim.

**Consequences for the beads (bead shift).**

- **Along the slope (X).** The beads roll toward the lower end. That moves the centre of gravity along the slat. If all 250 g sit at the far rim, the torque about the axle grows by **+0.82 Nm**; this is included in the 8.0 Nm worst case.
- **Sideways (Y).** The slat is narrower than the drum, so beads that wander sideways are not carried by the slat but by the drum; they shift the centre of gravity as in the table. Because the drum lies on a narrow strip, it also reacts to a bead pile on one side with a slow roll about the slat axis, until the pegs or friction hold it, or until it tips. **This is the main open risk of the design.**
- **Sound.** The drum skin is free between the pads. The slat touches the rim zones, not the skin. How the drum sounds on only two small pads is unknown.

**Mitigation, to be decided after the hand test:**

1. Start with 120 mm. A 150 mm slat adds about 0.2 kg at 370 mm, **+0.7 Nm** static torque (about +10 %), and costs about 1 € more.
2. If the drum rolls sideways: a low lip or two end strips (a "T" under the rim zones), still no board.
3. Use wider pads or grippy felt at the contact zones.

**Anti-slip.**

- Two **seat pads** 28 × 100 × 8 mm (rubber or felt, 8 mm thick) at the two rim contact zones. The 8 mm also lifts the lower skin off the slat. **Please check on the real drum** whether the lower skin lies flush with the rim or hangs lower. If it hangs lower than 8 mm, the pads must be thicker.
- Four wooden **pegs** 10 mm outside the rim at Y = ±42 stop the drum along X.
- Friction needed along the slope at 5°: μ ≥ 0.09. Rubber on wood has 0.5 or more. This is not a problem along the slope; sideways, only friction and the pegs act.

### 3.4 Drive, stops, endstops

![Figure C7: drive close-up](img/3d/3d-C-04-drive-closeup.png)

*Figure C7: the drive at the free end: slot clevis, M6 cross pin, carriage block with brass nut, T8 lead screw, upper stop.*

- **The drive is variant A's** (NEMA 17 on rubber dampers, flexible coupler, T8 screw 250 mm, carriage with brass nut, slot clevis). It stands **outboard of the free end** at X = 800. A drive beside the slat at mid-lever would poke through the drum's lower skin. The pin sits at lever 760 mm.
- **Slot clevis.** The pin moves on a circle of radius 760 mm; at ±5° the sideways shift is only 760 × (1 − cos 5°) = **2.9 mm**. The 20 mm slot (A: 35 mm) has a large reserve.
- **Why a screw here, and the string version.** A string can only pull. To lift the free end it needs a portal with a top pulley over the free end. The screw needs none, so it was the first choice for C. The string version of the same slat is documented as [variant D](variant-d-slat-string.md): it needs a tall portal (456 mm) and has a thinner motor reserve, but saves the screw group.
- **Hard stops.** A lower block (felt pad) and an upper post with an arm (felt pad) stop the slat at the assumed ±5°. The stop heights follow from the angle parameter (`PC["tilt_lo"]`, `PC["tilt_hi"]` in [`cad/ocean_rig.py`](../cad/ocean_rig.py)); when the angle changes, the stops must be cut again. Software limits sit 1° inside (about 13 mm at the pin), enough, unlike the 0.1° margin found in variant A.
- **Endstops.** Two endstop modules, one near each stop, as in A; or sensorless homing with the TMC2209 (see [common.md](common.md)). At a stall at 0.6 A the screw pushes with about 33 N at the pin, i.e. about 25 Nm about the axle; at 1.0 A about 42 Nm. The felt pads and wooden stops take that, but the stop posts must be screwed and glued well.

## 4. Forces and motor sizing

Masses: drum 0.90 kg (with beads), slat 0.80 kg, clevis parts 0.06 kg, pads and pegs 0.10 kg, cross batten and pivot blocks 0.32 kg (on the axis). Total tilting mass **2.18 kg**. All values are estimates for a level slat; the angles are a working assumption.

| Torque about the axle | Calculation | Value |
|---|---|---:|
| Drum with beads | 0.90 kg × 9.81 × 0.380 m | 3.36 Nm |
| Slat | 0.80 kg × 9.81 × 0.370 m | 2.89 Nm |
| Clevis parts | 0.06 kg × 9.81 × 0.760 m | 0.45 Nm |
| Pads and pegs | 0.10 kg × 9.81 × 0.380 m | 0.37 Nm |
| Static sum | | 7.08 Nm |
| Beads rolled to the far rim | +0.82 Nm | |
| **Worst case, all at once** | | **8.01 Nm** |
| **Design value (safety factor 1.8)** | | **14.41 Nm** |

Force at the pin: 14.41 Nm / 0.76 m = **19.0 N**. Motor torque for the T8 screw (lead 8 mm, efficiency about 0.3): `19.0 N × 0.008 m / (2π × 0.3)` = **0.080 Nm**.

| Check | Variant A | Variant B | **Variant C** |
|---|---:|---:|---:|
| Design torque about the pivot | 2.5 Nm | 2.5 Nm | **14.4 Nm** |
| Motor torque needed | 0.026 Nm | 0.049 Nm | **0.080 Nm** |
| Reserve at 0.6 A (0.141 Nm holding) | 5.3× | 2.9× | **1.8×** |
| Reserve at 1.0 A (0.235 Nm holding) | about 9× | about 4.8× | **2.9×** |
| Reserve at 0.6 A, worst case without the factor 1.8 | | | 3.2× |

Motor holding torque is scaled with the current (0.4 Nm at 1.7 A). It falls with speed, so these are the values at low speed. **Conclusion: with a plain NEMA 17 at 0.6 A the reserve is only 1.8×. Run it at about 1.0 A (reserve 2.9×, the value variant B has at 0.6 A)** and test. More current means more heat and some more driver noise.

**Lever arm.** The longer the lever, the smaller the pin force but the faster the screw must turn.

| Lever | Pin force | Motor torque | Reserve at 0.6 A | Reserve at 1.0 A |
|---:|---:|---:|---:|---:|
| 0.40 m | 36.0 N | 0.153 Nm | 0.9× | 1.5× |
| 0.55 m | 26.2 N | 0.111 Nm | 1.3× | 2.1× |
| **0.76 m (model)** | 19.0 N | 0.080 Nm | 1.8× | 2.9× |

**Helper spring.** Not needed, and not recommended: a spring that carries 50 % of the static torque would pull with 4.7 N at the free end and lift the reserve to 2.3× at 0.6 A (70 %: 6.5 N, 2.7×). It would have to be very soft and long (a travel of 132 mm at nearly constant force), which means a gas strut, i.e. one more part with a risk of noise. Raising the motor current to about 1.0 A gives the same reserve without the part.

**Speed.** The screw speed limit of 60 mm/s at the pin gives at most 0.079 rad/s at 0.76 m. For a sine movement this is an amplitude of 2.9° at a 4 s period, but **5.8° at an 8 s period**. The storm pattern of variant A (±4° at 4 s) is therefore not reachable at the speed limit; calm and swell patterns are. If the limit can be raised in tests (the screw is the limit, not the motor), faster patterns follow.

**Holding with power off.** Back-drive torque at the screw is 0.0072 Nm, the motor's cogging torque 0.022 Nm. The slat holds, like in A. Park the slat on the lower stop before switching off all the same.

**Resolution.** 0.005 mm per microstep (1/8) at the pin, 0.0004° at the slat. Far finer than the beads can notice.

Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py).

## 5. Key dimensions (model)

| Item | Value |
|---|---|
| Base plate | 980 × 360 × 12 mm plywood (A: 820 × 360) |
| Axle | Ø 8 × 330 mm rod at X = 0, **180 mm above the base**, uprights 190 mm high at Y = ±150 |
| Slat | 820 × 120 × 18 mm, X = −40 … 780, underside 39 mm above the axle |
| Drum centre | X = 380; the drum top is 310 mm above the base when level |
| Seat pads | 28 × 100 × 8 mm at X = 40 and 720 |
| Drive | screw axis X = 800, lever arm (pin) 760 mm, pin travel ±66 mm at ±5° |
| Stops | lower block and upper post with arm near X = 650 to 780, at the assumed ±5° |
| Highest part | about 323 mm (upper stop post) |

## 6. Bill of materials: changes against variant A

Prices in EUR, all **estimates** (not checked in a shop). The base is stage 1 of variant A without board and mat, 143.91 € ([variant A, section 4](variant-a-board-screw.md)). Variant C needs neither board nor mat, so this is also the cost when everything is bought.

| Change | Sum |
|---|---:|
| Base: stage 1 of variant A (electronics 74.56 €, mechanics 69.35 €) | 143.91 € |
| One spruce batten less (no S1, S2, S3; cross batten and stops remain) | −2.10 € |
| Slat 820 × 120 × 18 mm plywood, cut in the store | +5.00 € |
| Longer base plate 980 × 360 (instead of 820 × 360) | +2.00 € |
| Seat pads (rubber or felt, 8 mm) | +3.00 € |
| **Stage 1 total** | **151.81 €** |
| Without endstop modules, with sensorless homing (−6.00 € and +0.50 € resistor) | 146.31 € |
| Stage 1 + stage 2 (+5.60 €) | 157.41 € (151.91 € with sensorless homing) |

The result is **1.81 € over the 150 € budget** for stage 1. Ways down: sensorless homing (−5.50 €, needs the driver's UART), a single PD adapter instead of the 4-pack (about −6 €, unchecked), own wood and hardware.

| Count | Variant A | Variant B | **Variant C** |
|---|---:|---:|---:|
| BOM lines (electronics and mechanics) | 21 | 24 | **23** |
| Modelled mechanical pieces without drum (2), electronics boxes (2), rubber feet (4) | 37 | 39 | **35** |

The parts for C: base plate, 2 uprights, pivot rod, 2 collars, 2 KP08 blocks, cross batten, slat, 2 seat pads, 4 pegs, lower stop with felt, upper stop post, arm and felt, 2 endstop modules, motor mount plate, 2 dampers, motor, coupler, T8 screw, brass nut, carriage block, 2 clevis plates, cap, cross pin. (BOM total with the shared electronics: [common.md](common.md).)

## 7. Build steps

1. **Slat and cross batten.** Screw and glue the slat on the cross batten, bolt both KP08 blocks under the cross batten.
2. **Base, uprights, rod.** Screw the uprights to the base at Y = ±150, push the rod through uprights and blocks, fix the collars inside. The slat must swing freely by hand.
3. **Drive module.** Motor mount plate on two rubber-damped blocks at X = 800, motor under the plate, coupler, T8 screw. Turn the nut by hand over the whole range.
4. **Link.** Clevis plates under the free end, carriage on the nut, M6 pin through. Level the slat and check the pin sits mid-slot.
5. **Stops and endstops.** Lower block and upper post with felt, set to the angles that came out of the hand test (section 8).
6. **Drum seat.** Glue the pads, place the pegs, put the drum on. Check that the skin does not touch the slat.
7. **Electronics.** As in [common.md](common.md), power off. Test without the drum first.

## 8. TODO: the tilt angles, and decisions for the owner

**TODO (before the final design): determine the real tilt angles with a hand test.** The model uses hard stops ±5° and software limits ±4° as working assumptions. All numbers in this document that depend on the angle (pin travel ±66 mm, stop heights, axle height, stop stall torque, speed amplitudes) have to be re-checked afterwards.

Hand test: lay the drum on a strip of wood (about 120 mm wide) on a firm support, lift one end by hand or with blocks of known height, and note for the slat length 760 mm: the end height `h` gives the angle `asin(h / 760 mm)`. Find out and write down:

1. At what angle do the beads start to roll, and how fast does a swell sound good (smallest and largest useful angle, up and down)?
2. Does the drum stay on the slat when beads pile up sideways (section 3.3)? Is 120 mm wide enough?
3. Is the lower skin flush with the rim (pad thickness)?

Open decisions for the owner (all proposals):

1. Slat width: 120 mm (default) or wider (150 mm: +0.7 Nm).
2. Motor current of about 1.0 A instead of 0.6 A, or a helper spring (not recommended).
3. Budget: stage 1 is 151.81 € (146.31 € with sensorless homing). Hard limit?
4. Homing: two endstops or sensorless (UART, possible solder bridge on the driver module).
5. Drum fixation: friction and pegs, or a lip, after the hand test.

## 9. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Drum tips or rolls sideways | the support is only 100 mm wide, bead piles move the centre of gravity | hand test, wider slat or a lip, supervise the first tests |
| Thin motor reserve (1.8× at 0.6 A) | lost steps, no encoder | about 1.0 A, homing at every start, test with the drum |
| Slat acts as a sounding board | rattle, buzz at the pads | felt and rubber pads, screws and glue, test |
| Screw alignment, squeal of the brass nut | same as in A | straight spindle, speed limit, slot clevis |
| Noise through wood and bearings | the motor is quiet, the structure is not | rubber dampers, flexible coupler, felt at the stops, test without the drum |
| Lower skin touches the slat | sound changes | 8 mm pads, check flushness |
| Pinch points | the slat swings under the drum | keep hands away while it moves, cover later |
| Power bank switches off | very low load at standstill | 9 V PD, driver enabled, mains charger as fallback |
| Stall at the stops with high current | wood or felt damage | padded stops, homing at moderate speed |
| Angles too small or too large | sound | hand test, see above |

## 10. What the 3D model shows

The model ([`cad/ocean_rig.py`](../cad/ocean_rig.py), `--variant C`) is clash-free over −5° … +5°. The earlier findings of variant A that still apply:

| Earlier finding | In C |
|---|---|
| Stops touch earlier than planned | the stop heights are computed from the angle; the slat touches the felt exactly at ±5°; software limits 1° inside |
| Collars fit only inside the uprights (330 mm rod) | the same, collars at Y = ±133 |
| Batten 48 mm vs KP08 holes 44 mm apart | the cross batten is 48 mm in the model: use 60 mm or pre-drill and glue |
| Pin close to the slot end | not an issue: 2.9 mm shift in a 20 mm slot |

Found while modelling C and fixed in the model: the upper stop post clashed with its felt pad, an endstop module sat inside the stop arm, and the pegs started too close to the pads.

## 11. Source notes

- Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py). Model: [`cad/ocean_rig.py`](../cad/ocean_rig.py). Drum weight 902 g: owner's measurement.
- Prices: estimates, taken from the base of [variant A](variant-a-board-screw.md); the slat, base extension and pads are guesses.
