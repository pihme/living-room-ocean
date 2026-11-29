# Variant D: one slat on an end pivot with a 2:1 string winch ("bellows")

> **Status: proposal for the owner's decision.** Nothing is ordered or built. This is the bellows concept as the owner described it: one slat, a simple axle at one end, a string drive. It is not a recorded decision (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). [Variant C](variant-c-slat-bellows.md) (same slat, lead screw) stays documented.
>
> **TODO before the final design: the tilt angles.** Every angle in this document (hard stops ±5°, software limits ±4°) is a **working assumption**. The real range is settled with a hand test with the real drum on a slat, see section 8 and [`overview.md`](overview.md), section 6. **The axle height of this lowered layout (32.2 mm) is derived from the lower angle**, so it changes with the angle (section 3.5).

Other documents: [overview and comparison](overview.md), [variant A](variant-a-board-screw.md), [variant B](variant-b-board-string.md), [variant C](variant-c-slat-bellows.md), [shared electronics and motion patterns](common.md).

## 1. Summary

D has the **same slat, pads and upper stop as variant C**, but it is built **low**: the axle is only 32 mm above the base plate and **the base plate is the lower stop** (a thin felt pad on it), so there is no empty space under the drum. Gravity always pulls the free end of the slat down, because the drum sits on the free-end side of the axle. A single string lifts the free end; the motor winds the string to lift and pays it out to lower, including below level down to the lower stop. A string can only pull, so it has to pull **from above**: this needs a **portal** (a post with an arm) over the free end. The string is reeved **2:1**: its end is fixed under the portal arm, it runs down around a **movable pulley on the slat**, up over a **fixed idler** on the arm and down to the spool. That halves the force on the line and doubles the line travel, which gives the motor a comfortable reserve at 0.6 A without a spring. The motor and the spool stay on the base, and the electronics box and the power box stand beside the winch, next to the portal post.

| | |
|---|---|
| Look | A low slat with a post beside the free end. The line runs from a dead-end eye under the portal arm down around a small pulley on the slat, up over a pulley on the arm and down to a small winch on the base (Figures D1 to D8). Base 980 × 360 mm, **drum top 162 mm, top of the portal 308 mm** above the table (first D layout: 310 and 456 mm). |
| Axle, slat, seat pads, stops | as in C, but lowered: Ø 8 × 330 mm rod in 2 KP08 blocks at **32.2 mm** (C: 180 mm), slat 820 × 120 × 18 mm, 2 pads, 4 pegs, upper post with arm. **No lower stop block:** the free end lands on a 3 mm felt pad on the base plate |
| Drive | NEMA 17 + TMC2209 + **GT2 16T pulley as winch spool** (line end clamped, about 8 turns), 0.3 mm braided PE line, **one fixed idler** (GT2) on the portal arm, **one movable GT2 pulley** in a plywood U bracket on the slat, one dead-end eye under the arm. The movable pulley sits 766 mm from the axle. |
| Extra parts against C (the "string tax") | **portal post and arm**, fixed idler with bracket and axle bolt, movable pulley with bracket and axle bolt, dead-end eye, spool, line, motor foot block, felt pad on the base. Gone: screw, nut, coupler, carriage, clevis plates and cap, cross pin, dampers, **and the lower stop block with its felt and the lower endstop module**. |
| Spring | **not needed**: the 2:1 does the job (numbers in section 4) |
| Tilt range (working assumption) | hard stops ±5° (±67 mm at the movable pulley), software limits ±4° |
| Tilting mass | 2.16 kg (C: 2.18 kg) |
| Design torque | 14.1 Nm about the axle, **9.7 N** on the line (the 1:1 layout needed 18.8 N) |
| Motor reserve | **2.6×** at 0.6 A, **4.3×** at 1.0 A (A: 5.3×, B: 2.9×, C: 1.8× at 0.6 A; the 1:1 layout had 1.3×) |
| Parts | **35** modelled mechanical pieces (A 37, B 39, C 35; the first tall D had 37), 24 BOM lines (A 21, B 24, C 23; the first tall D had 25) |
| Stage 1 cost | **146.41 €** (estimates), **143.91 €** with sensorless homing |
| Soldering | none (sensorless homing may need a solder bridge on some driver modules, see [common.md](common.md)) |

Honest summary: D needs a **portal** that C does not, because a string can only pull; lowered, it is now 308 mm tall (first layout: 456 mm), 146 mm above the drum top. It saves the screw group (10 pieces) and the lower stop block with its felt and endstop module (3 pieces), but adds twelve others (portal post and arm, fixed idler with axle bolt and bracket, movable pulley with axle bolt and bracket, dead-end eye, spool, line, motor foot block) and one felt pad on the base, so it ends **level with C** (35) and two below A (37). With the 2:1 reeving the motor reserve is **2.6× at 0.6 A**, better than C (1.8×) and close to B (2.9×). The price of the 2:1 is a **spool that turns twice as fast** (the storm rate needs 375 rpm, which a small stepper may not do on 9 V, see section 4) and a **stall force at the upper stop that doubles** (50 N at the slat at 0.6 A). The 2:1 costs 2.50 € more than a 1:1 layout would. D is still cheaper than C and has no mechanical speed limit from a screw.

## 2. How D differs from C and from the first bellows draft

| | First bellows draft (superseded) | C (slat + screw) | **D (slat + string)** |
|---|---|---|---|
| Support | full 740 × 740 board on an edge hinge | slat 820 × 120 | slat 820 × 120 |
| Pivot | 2 butt hinges on two posts, at base level | plain axle at 180 mm | plain axle at **32.2 mm** (the base plate is the lower stop) |
| Drive | string over a top pulley on a portal, gravity down, **gas strut needed** | lead screw at the free end | **2:1** string over a portal, gravity down, **no strut** |
| Range | −4.5° to +10.5° (hinge at base level) | symmetric | symmetric |
| Tilting mass | 3.52 kg | 2.18 kg | 2.16 kg |
| Torque about the pivot | 12 to 13.6 Nm | 8.0 Nm worst, 14.4 Nm design | 7.8 Nm worst, 14.1 Nm design |
| Motor reserve at 0.6 A | 1.3× without a strut | 1.8× | **2.6×** |

The first draft needed a strut because its torque was much higher (12 to 13.6 Nm at a lever of 0.715 m and a heavier tilting mass of 3.52 kg including a full board) and the hinge sat at base level, which made a one-sided tilt. D keeps the idea (string from above, gravity as the way down) but with the slat and the end axle of C, built low so that the base plate is the lower stop, and the 2:1 reeving instead of a strut.

## 3. How it works

![Figure D1: side view](img/09-d-side-view.svg)

*Figure D1: side view along the axle. Solid = level, dashed = ±5° (working assumption). The base plate is the lower stop. Dimensions in mm.*

![Figure D2: top view](img/10-d-top-view.svg)

*Figure D2: top view. The drum is dashed so that the slat, axle, portal, winch and the two boxes stay visible.*

![Figure D3: 3D model, level](img/3d/3d-D-01-iso-level.png)

*Figure D3: 3D model, slat level. The drum is simplified to a rim and two skins. The electronics box (blue) and the power box (orange) stand beside the winch.*

![Figure D4: 3D model, landed on the base](img/3d/3d-D-02-iso-landed.png)

*Figure D4: free end 5° below level, landed on the felt pad on the base (the lower stop). The motor has paid out line, the line is slack.*

![Figure D8: low side view](img/3d/3d-D-06-side-low.png)

*Figure D8: side view at the lower stop. The slat rests on the base, the drum top is about 159 mm above the table at this end of the range, the boxes stand beside the winch.*

### 3.1 Axle, slat, drum seat

Like variant C, except for the axle height: [axle](variant-c-slat-bellows.md) (Ø 8 × 330 mm rod, 2 KP08 blocks, 2 collars, 2 uprights, axle only 32.2 mm high here: the free end goes below level until it rests on the base, section 3.5), the 820 × 120 × 18 mm slat, the drum 380 mm from the axle, two 28 × 100 × 8 mm seat pads, four pegs. The **centre of gravity of drum and beads must stay within the pad width (100 mm)**; the lateral stability table, the bead-shift consequences and the anti-slip notes are in [variant C, section 3.3](variant-c-slat-bellows.md) and apply unchanged. The weight is not carried by the drive, so the string does not change them. The uprights are only 42.2 mm long (48 × 24 batten), instead of 190 mm.

### 3.2 The string take-off (2:1)

![Figure D5: line path](img/3d/3d-D-03-line-path.png)

*Figure D5: the line path at +4° (drum hidden): dead-end eye under the arm, down around the movable pulley on the slat, up over the idler on the arm, down to the spool.*

![Figure D7: the 2:1 reeving](img/3d/3d-D-05-pulley-2to1.png)

*Figure D7: close-up of the 2:1 reeving at level (drum hidden). Two legs leave the movable pulley: the left one goes up to the dead-end eye under the arm, the right one goes up to the idler and then down to the winch.*

- **Reeving.** Spool → up to the **fixed idler** on the arm (X = 790 mm, 272 mm above the base, 240 mm above the axle) → down to the **movable pulley** on the slat → under it → up to the **dead-end eye** under the arm (X = 760 mm). The movable pulley carries the slat with **two legs of line**, so the line tension is half the pull on the slat. In exchange the line must move twice as far as the slat: 267 mm of line for ±67 mm of slat travel. Lowering the whole layout does not change this geometry: portal, idler, pulley and eye are moved down together with the axle by 148 mm, so all leg angles and forces are the same as in the first, tall layout.
- **Movable pulley.** A GT2 16T pulley on an M5 bolt in a small plywood U bracket (24 × 21 mm, about 20 mm high) screwed to the slat top at X = 766 mm, in the plane Y = −13.5 mm. The bracket stays on the slat (it ends 2 mm before the slat end at X = 780 mm). The pulley axle is 14 mm above the slat top, 71 mm above the axle line at level. Pulley, bolt and bracket weigh about 35 g with the line.
- **Winch.** NEMA 17 on a vertical plywood plate with a foot block (as in variant B), shaft horizontal along Y. The plate and foot block cover X = 790 to 846 mm, so the motor body starts at X = 790, clear of the slat end (X ≤ 782 mm over the tilt range). The spool centre is at X = 811 mm, 21 mm behind the idler, so the line from the idler down to the spool leans about 2.6° from vertical. The spool is a **GT2 16T pulley on the D-shaft** (effective line diameter 11.3 mm). The line end is clamped at the spool, for example a knot trapped under the grub screw, and wound about **8 turns** in **one layer** (267 mm of line travel is 7.5 turns, about 4 mm of width for a 0.3 to 0.5 mm line on the 8 mm wide spool). *The clamp is not tested; this is the first detail to try on the bench.* Fallback: wrap three turns like B's capstan and add a small tail weight.
- **Portal.** One post 48 × 24 mm at X = 850 to 874 and an arm 48 × 24 × 128 mm that reaches back to X = 746 mm to carry the dead-end eye. The **fixed idler** (a GT2 pulley on an M5 bolt) hangs in a plywood U bracket under the arm at X = 790 mm, **272 mm above the base**; the top of the arm is **308 mm** above the base (first layout: 456 mm). The portal is exactly as tall above the slat as before; it is lower only because the whole slat came down.
- **Why 240 mm above the axle.** At +5° the movable pulley rises to 170 mm above the base (axle 32.2 plus 138 mm). The idler must be well above it so that the legs stay close to vertical. The angles from vertical are: left leg −0.9° at −5°, −0.1° at level, +4.7° at +5°; right leg +2.3°, +4.3° and +12.1°. The line geometry costs 5 % in force (factor 1.053, worst at +5°) against the ideal 2:1. A lower portal would make the right leg lean more and cost force and line speed; I did not lower it further in this revision (open point, section 8). The top of the arm is 146 mm above the drum top.
- **Clearances in the model.** The line stays at least 5 mm from the bracket, 6 mm from the portal arm, 8 mm from the slat and 24 mm from the drum rim over −5° to +5°. The leg from the idler down to the spool runs from X = 796 mm (idler tangent) to X = 805 mm (spool tangent), about 13 mm outside the corner of the slat (it reaches X = 782 mm at −5°). At the spool the line runs 2.6 mm from the front boss of the motor, as intended (it winds on the shaft side); 5.9 mm from the motor plate. The line plane Y = −13.5 mm is clear of the pegs (Y = ±42), of the pads and of the upper stop arm (Y = 20 to 100).
- **No pulley slip or lost line:** all pulleys have flanges. The line is always under tension, see below.

![Figure D6: winch close-up](img/3d/3d-D-04-winch-closeup.png)

*Figure D6: motor on its vertical plate and foot block (X = 790 to 846), GT2 spool in front of the plate with about 8 turns of line, the line going up to the idler (the two boxes are hidden here).*

### 3.3 How the slat is held (no slack; what happens on power loss)

- **The line is always taut.** Gravity torque about the axle is at least **6.0 Nm** even if all beads sit at the pivot-side rim (static 6.9 Nm, minus 0.9 Nm). That gives a free-fall acceleration of the slat of about 19 rad/s², far more than any motion pattern asks for (about 0.1 rad/s²), so the slat follows the line down and never runs ahead of it. The static pull of 9.0 N on the movable pulley is 4.5 N of tension in the line.
- **The line goes slack only when the slat rests on the base.** If the motor pays out more line than the slat needs, the slat lands on the felt pad on the base (the lower stop) and the line goes slack; the firmware must not pay out further. That is the same as a homing position (section 3.4).
- **Power off: the slat falls onto the felt pad on the base.** The motor's cogging torque holds 3.9 N on the line, which at 2:1 is **7.8 N at the slat**, against a static pull of 9.0 N (7.9 N if all the beads sit at the pivot-side rim). That is almost a tie: the cogging may hold the slat with some bead positions and lets it **fall to the lower stop** with others, so do not rely on it (the screw in C holds). Rough estimate for a fall from +5° (the free end drops about 136 mm; cogging is treated as a constant counter-force, constant acceleration):

  | | 2:1 (modelled) | 1:1 (for comparison) |
  |---|---:|---:|
  | Free end of the slat, speed when it reaches the felt | **about 0.52 m/s** | about 1.41 m/s |
  | Line speed (twice the free-end speed at 2:1; the line runs on the spool and the rotor) | about 1.03 m/s | about 1.38 m/s |
  | Time of the fall | about 0.5 s | about 0.2 s |
  | Stopping in 1.5 mm of felt (very rough) | about 9 g | about 67 g |

  So the **0.5 m/s is the free end of the slat, not the line**; the line is about twice as fast. The 2:1 helps, because the rotor and the spool brake the fall, but it is a **fall onto a 3 mm felt pad on a hard base plate**, not a controlled lowering: expect a thump. The drum is not in danger (it sits on pads and pegs), but a harder landing than on the old tall stop is likely, because the base now takes the hit directly. The spool also turns twice as fast and may overrun and loosen the wound line. **Still: park the slat on the lower stop before switching off.** A controlled shutdown, a brake, or a thicker or softer pad is a firmware- or build-stage question and has to be tested.
- **Upper end.** The upper stop is unchanged in kind (post with arm and felt, set from the angle), only lower: the post is about 160 mm tall now instead of about 308 mm. If the motor winds too far, the slat touches the upper stop and the motor stalls. Because of the 2:1 the **stall force at the slat is doubled**: at 0.6 A the line pulls with 25 N, which is **50 N at the slat (38 Nm about the axle)**; at 1.0 A 42 N on the line, 84 N at the slat (64 Nm). C's screw stalls at about 25 Nm. The stop, its felt, the stop post and the portal joint have to be built for this (portal joint: 2.0 Nm at the design load, about 5 Nm at a stall at 0.6 A); the line (about 10 kg breaking load) stays below its limit with 25 to 42 N. **Homing against the upper stop should run at 0.6 A or less**, with a slow approach.

### 3.4 Stops, endstops, homing

- **Lower stop = the base plate.** The first D layout had a lower stop block under the free end like C. Here the slat comes down until it lands on a **3 mm felt pad glued to the base plate** (40 × 110 mm, X = 748 to 788). There is no block and no lower endstop module. The axle height is derived from this landing, see section 3.5.
- **Upper stop.** Post with arm and felt over the slat tail, as in C, computed from `PC["tilt_hi"]`; it simply follows the slat down. Software limits stay 1° inside the hard stops (about 13 mm at the movable pulley).
- **Homing.** With a string only the **upper** stop can be found by a stall (the line pulls); at the lower end the line goes slack. Homing therefore runs against the upper stop (endstop module, or StallGuard, see [common.md](common.md)) and counts down from there. The lower endstop module of C only told that the slat rested on the lower stop, so D does without it (3.00 € less). If the owner wants the information anyway, a switch on the base under the free end can be added.

### 3.5 Height: what changed against the first, tall D

Figure D1 above shows the lowered layout; the clear space under the drum is now only the swing space of the slat. Figure D8 shows the slat resting on the base.

| Height above the base plate | First D layout | **Lowered D** |
|---|---:|---:|
| Axle | 180 mm | **32.2 mm** |
| Slat underside, level | 219 mm | **71.2 mm** |
| Slat top, level | 237 mm | 89.2 mm |
| Lower skin of the drum (top of the pads), level | 245 mm | 97.2 mm |
| Drum top, level | 310 mm | **162.2 mm** |
| Drum top at +5° (highest position of the drum) | about 371 mm | about 223 mm |
| Idler axis | 420 mm | 272.2 mm |
| **Top of the portal arm (highest part)** | 456 mm | **308.2 mm** |

**What fixes the axle height.** The slat underside is 39 mm above the axle line (KP08 block 15 mm plus the 24 mm cross batten). At the lower stop (−5°, working assumption) the free-end underside corner at X = 780 mm lies 780 × sin 5° = 68 mm below the axle line, plus the 39 mm offset times cos 5° above it. That corner has to land on the 3 mm felt on the base, so axle height = 3 + 780 × sin 5° − 39 × cos 5° = **32.2 mm** (the model rounds up by 0.05 mm so that the slat just clears the felt). The level slat underside is therefore 71.2 mm above the base: **the swing of the free end over its 780 mm lever sets the minimum height, not the drum**. The space left under the drum is that swing space, and it cannot shrink without a smaller angle or a shorter slat.

**Angle dependence (computed from the same formula, estimates).** A lower angle would lower the axle further: about 18.5 mm at 4°, about 5 mm at 3°. At about 3° and below the KP08 blocks and the rod would reach the base, so then the pad would need to be thicker or the pivot raised. A larger angle raises the axle by about 14 mm per degree. This is one more reason for the hand test (section 8).

**Electronics box and power box.** Both stand on the base plate beside the winch, toward the portal post: the electronics box (placeholder 108 × 120 × 70 mm: ESP32, TMC2209, breadboard) on the −Y side at X = 790 to 898, Y = −175 to −55, the power box (placeholder 108 × 120 × 70 mm: PD adapter, buck converter, DC jack) on the +Y side at Y = 55 to 175. They are outside the slat sweep (the slat ends at X = 782 and is 120 mm wide) and outside the drum footprint, so nothing is under the slat or under the drum, and the base plate stays 980 × 360 mm. The box sizes are placeholders until the electronics are chosen. They hide the winch from a side view, which is why Figure D6 hides them.

## 4. Forces, motor sizing, speed, helper spring

Masses: drum 0.90 kg (with beads), slat 0.80 kg, movable pulley with bracket, bolt and line 0.035 kg, pads and pegs 0.10 kg, cross batten and pivot blocks 0.32 kg (on the axis). Total tilting mass **2.16 kg** (C: 2.18 kg, the clevis parts are gone). All values are estimates for a level slat.

| Torque about the axle | Calculation | Value |
|---|---|---:|
| Drum with beads | 0.90 kg × 9.81 × 0.380 m | 3.36 Nm |
| Slat | 0.80 kg × 9.81 × 0.370 m | 2.89 Nm |
| Movable pulley, bracket, bolt, line | 0.035 kg × 9.81 × 0.766 m | 0.26 Nm |
| Pads and pegs | 0.10 kg × 9.81 × 0.380 m | 0.37 Nm |
| Static sum | | 6.89 Nm |
| Beads rolled to the far rim | +0.82 Nm | |
| **Worst case, all at once** | | **7.82 Nm** |
| **Design value (safety factor 1.8)** | | **14.08 Nm** |

**Force on the line (2:1).** Each Newton of line tension gives 1.46 to 1.54 Nm about the axle with the real leg angles (ideal 2 × 0.766 m = 1.53 Nm; the worst case is at +5°). The design torque of 14.08 Nm therefore needs **9.7 N** of line tension. Spool torque with an effective diameter of 11.3 mm (radius 5.65 mm): 9.7 N × 0.00565 m = **0.055 Nm**.

| | **D, 2:1 (default, modelled)** | D, 1:1 (first layout, no longer modelled) | D, 1:1 with a helper spring, 50 % | D, 1:1 with a helper spring, 70 % |
|---|---:|---:|---:|---:|
| Force on the line | **9.7 N** | 18.8 N | 14.2 N | 12.4 N |
| Spool torque | **0.055 Nm** | 0.106 Nm | 0.080 Nm | 0.070 Nm |
| **Reserve at 0.6 A** (0.141 Nm) | **2.6×** | 1.3× | 1.8× | 2.0× |
| **Reserve at 1.0 A** (0.235 Nm) | **4.3×** | 2.2× | 2.9× | 3.4× |
| Reserve at 0.6 A, worst case without the factor 1.8 | 4.6× | 2.4× | 3.2× | 3.6× |
| Line travel, turns on the spool | 267 mm, 7.5 | 134 mm, 3.8 | 134 mm, 3.8 | 134 mm, 3.8 |
| Spool speed at 60 mm/s at the slat | 203 rpm, 5400 steps/s | 101 rpm, 2700 steps/s | 101 rpm | 101 rpm |
| Spool speed for the storm rate (111 mm/s at the slat) | **375 rpm, 10 000 steps/s** | 188 rpm, 5000 steps/s | 188 rpm | 188 rpm |
| Extra parts | movable pulley, bracket, bolt and dead-end eye (+2.50 €) | none | an extension spring from the arm to the slat | the same |

(Steps/s at 1/8 microstepping. The 1:1 column is the first layout of D, kept as a comparison; the model has the 2:1.)

**Recommendation (a proposal).** The **2:1 is the default drive of D**: it gives a reserve of 2.6× at 0.6 A (4.3× at 1.0 A), it keeps the motor at the quiet 0.6 A setting, and it needs only one more pulley, bracket and eye. **A helper spring is not recommended:** to match the 2:1 it would have to carry 50 to 70 % of the static torque (4.5 to 6.3 N at the free end), has to stay below the weight so that the line always pulls, and needs a very soft, long spring (travel 134 mm at nearly constant force) or a gas strut. Its gain (1.8× to 2.0× at 0.6 A) is smaller than the 2:1's.

**Speed: the price of the 2:1.** The line moves twice as fast as the slat. At the working limit of 60 mm/s at the slat the spool turns at 203 rpm (5400 microsteps/s), easy for the driver. That limit allows an amplitude of 2.9° at a 4 s period, **the same as in C**. The storm rate (0.145 rad/s at the old 400 mm reference, 111 mm/s at the slat) needs **375 rpm and about 10 000 steps/s** at 1/8. Stepper torque falls with speed, and at 9 V a small NEMA 17 at 0.6 A is probably at or beyond its pull-out limit at 375 rpm (a rule of thumb, not measured). So **the full storm pattern is an open point**: keep the 60 mm/s limit as the working value, test how far it can be raised (1.0 A and a 12 V supply help), and if needed use a bigger spool for the high-speed part. In the 1:1 layout the storm needed only 188 rpm, so this is the one thing the 1:1 did better.

**Resolution.** 0.022 mm of line per microstep, which is 0.0008° at the slat (2:1).

Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py).

## 5. Key dimensions (model)

| Item | Value |
|---|---|
| Base plate | 980 × 360 × 12 mm plywood |
| Axle, slat, seat pads | rod at X = 0, **32.2 mm** above the base (C: 180 mm); slat 820 × 120 × 18 mm, underside 71.2 mm above the base at level; pads at X = 40 and 720 |
| Lower stop | felt pad 40 × 110 × 3 mm on the base, X = 748 to 788, Y ±55 (the free end lands here at −5°) |
| Upper stop | post 24 × 24 mm at X = 752 to 776, Y = 76 to 100, 160 mm tall, arm 15 mm thick with felt (as C, lower) |
| Movable pulley | GT2 16T pulley on an M5 bolt in a plywood U bracket on the slat top at X = 766 mm (lever 766 mm), Y = −13.5 mm; axle 14 mm above the slat top |
| Dead-end eye | screw eye under the portal arm at X = 760 mm, about 6 mm below the arm |
| Portal | post 48 × 24 mm at X = 850 to 874, arm 48 × 24 mm from X = 746 to 874 (128 mm), fixed idler axis at X = 790, Z = 272.2 mm; top 308.2 mm |
| Winch | spool centre X = 811, Z = 60 mm; motor plate and foot block X = 790 to 846; the leg idler to spool leans about 2.6° |
| Electronics box, power box | 108 × 120 × 70 mm each, X = 790 to 898, Y = −175 to −55 and 55 to 175 (placeholders) |
| Line | spool to idler 213 mm; idler to movable pulley 104 mm (at +5°) to 237 mm (at −5°); movable pulley to dead-end eye 107 mm (+5°) to 240 mm (−5°) |
| Drum top (level) | **162.2 mm** above the base (about 223 mm at +5°) |
| Highest part | **308.2 mm** (portal arm) |

## 6. Bill of materials: changes against variant C

Prices in EUR, all **estimates** (not checked in a shop). The base is variant C stage 1, 151.81 € ([variant C, section 6](variant-c-slat-bellows.md)), which already has no board and no mat. The lower stop block of C is cut from the same wood and costs nothing extra; the felt pad comes from the felt in the list.

| Change | Sum |
|---|---:|
| Base: variant C stage 1 | 151.81 € |
| T8 lead screw kit with nut, coupler and 2 bearing blocks | −20.00 € |
| GT2 16T pulleys, 5 mm bore (spool, fixed idler and movable pulley; pack of 3 to 5) | +5.50 € |
| Braided PE line 0.3 mm, about 100 m | +7.00 € |
| Small eye screws and M5 bolts with nuts and washers (2 eyes, 2 pulley axles) | +3.00 € |
| One more spruce batten (portal post and arm) | +2.10 € |
| Lower endstop module (not needed: the base plate is the lower stop and the line is slack there) | −3.00 € |
| **Stage 1 total** | **146.41 €** |
| Without the upper endstop module, with sensorless homing (−3.00 € and +0.50 € resistor) | 143.91 € |
| Stage 1 + stage 2 (+5.60 €) | 152.01 € (149.51 € with sensorless homing) |

The 2:1 costs **2.50 €** more than a 1:1 layout would: one more GT2 pulley (+1.50 €), one more eye and one more M5 bolt (+1.00 €); the plywood bracket comes from the plywood already in the list. Lowering the build saved **3.00 €** (one endstop module; the first tall D was 149.41 €). Stage 1 is **3.59 € under** the 150 € budget; stage 1 plus stage 2 is 2.01 € over unless homing is sensorless (then 0.49 € under). The motor mount (plate, foot block, felt or rubber under it) comes from the existing wood and hardware lines.

| Count | A | B | C | **D** |
|---|---:|---:|---:|---:|
| BOM lines (electronics and mechanics) | 21 | 24 | 23 | **24** |
| Modelled mechanical pieces without drum (2), electronics boxes (2), rubber feet (4) | 37 | 39 | 35 | **35** |

The parts for D: base plate, 2 uprights, pivot rod, 2 collars, 2 KP08 blocks, cross batten, slat, 2 seat pads, 4 pegs, felt pad on the base (the lower stop), upper stop post, arm and felt, 1 endstop module (upper), NEMA 17, motor plate, foot block, GT2 spool, fixed GT2 idler, idler axle bolt, idler bracket, movable GT2 pulley, pulley axle bolt, pulley bracket, portal post, portal arm, dead-end eye, PE line. The electronics box and the power box are modelled as placeholders and are not counted. (Electronics BOM: [common.md](common.md).)

## 7. Build steps

1. **Slat, cross batten, axle, uprights.** As in variant C, steps 1 and 2.
2. **Winch.** Vertical plate and foot block at X = 790 to 846 mm, motor behind the plate, GT2 spool on the shaft. Clamp the line end; the turns are wound later, with the line in place.
3. **Portal.** Post and arm (the arm reaches back to X = 746 mm), the U bracket with the fixed idler and its bolt under the arm at X = 790 mm, the dead-end eye under the arm at X = 760 mm.
4. **Movable pulley and line.** Screw the pulley bracket to the slat top at X = 766 mm, put the pulley and its bolt in. Tie the line into the dead-end eye, lead it down around the movable pulley, up over the fixed idler and down to the spool; clamp it and wind about 8 turns in one layer. Pre-tension by hand; the slat must hang on the line and land on the felt pad on the base when paid out. Check by hand that both legs run close to vertical and stay clear of the bracket and the slat at both stops.
5. **Stops and endstop.** Glue the 3 mm felt pad to the base where the free end lands, build the upper stop as in C, both set to the angles that came out of the hand test (section 8); the axle height follows the lower angle (section 3.5).
6. **Drum seat.** Pads, pegs, drum. Check the skin does not touch the slat.
7. **Electronics.** As in [common.md](common.md), power off. The electronics box and the power box go on the base beside the winch (section 3.5). Test without the drum first.

## 8. TODO: the tilt angles, and decisions for the owner

**TODO (before the final design): determine the real tilt angles with a hand test.** The model uses hard stops ±5° and software limits ±4°. All numbers that depend on the angle (slat travel ±67 mm, line travel 267 mm, **axle height and with it every height in this lowered layout**, portal height, leg angles, spool turns, stop heights, stall torque) have to be re-checked afterwards. Hand test, as in [variant C, section 8](variant-c-slat-bellows.md): drum on a slat of about 120 mm width, lift one end by known heights, angle `asin(h / L)` with L = 766 mm; record the smallest angle at which the beads roll, the range that sounds good, and whether the drum stays on the slat.

Open decisions for the owner (all proposals):

1. **Portal OK?** The lowered build is 308 mm tall at the portal, 146 mm above the drum top (162 mm). Is a post beside the drum acceptable? It could only go lower with a steeper line angle (more force).
1a. **Lower stop = the base plate: OK?** Dropping the lower stop block also drops the lower endstop module (−3.00 €); keep a switch if the firmware should know when the slat rests on the base.
1b. **The landing on the base:** a fall onto 3 mm of felt is a thump (section 3.3). Is a thicker or softer pad wanted, or a controlled shutdown?
1c. **Boxes beside the winch:** the sizes are placeholders; the position (beside the portal post, outside the slat sweep) is a proposal.
2. **Speed**: is a storm pattern limited to about 60 mm/s at the slat (amplitude 2.9° at a 4 s period) acceptable, or should it be tested for more (higher current, 12 V, bigger spool)? The owner likes the 2:1, so it is the default here (not a recorded decision); no spring.
3. Slat width: 120 mm (default) or wider (150 mm: about +0.7 Nm).
4. Homing: endstops or sensorless (UART, possible solder bridge). With a string only the upper stop can be found by a stall, and at 2:1 that stall is 50 N at the slat: sensorless homing needs the stop and joint to be built for it.
5. Power-off behaviour: park before switching off, or add a brake or a controlled shutdown.
6. Budget and which variant to build: [`overview.md`](overview.md), section 8.

## 9. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Reserve 2.6× at 0.6 A, speed falls with rpm (storm needs 375 rpm) | lost steps at high speed, no encoder | keep 60 mm/s as the working limit, test higher speeds with 1.0 A and 12 V; homing at every start; test with the drum |
| Slat falls onto the felt on the base when power is lost (about 0.5 m/s at the free end, line about 1.0 m/s, rough estimate) | thump on a 3 mm pad, loose or tangled line | park before switching off; thicker or softer pad; test; brake or controlled shutdown later |
| Stall at the upper stop is 50 N at the slat (0.6 A) | stop, felt and portal joint overloaded | build the stop post and the arm joint strong (screws and glue), home at 0.6 A or less, slow approach |
| Line end slips on the spool, layers pile up | line length error | clamp the end, wind about 8 turns in one layer (7.5 turns used), home at every start |
| Line wear and stretch (eye, two pulleys, spool; the line is twice as long) | slow drift, break | smooth eye, flanged pulleys, stretch is about 0.1° at 1:1 and probably twice that at 2:1 (estimate), home at every start |
| Line comes off a pulley when slack | jam | flanges; the line is only slack when the slat rests on the base; do not pay out there |
| Portal (308 mm) wobbles or rattles | noise, line swinging | 48 × 24 post glued and screwed to the base, arm braced, check by hand |
| Drum tips or rolls sideways | same as C | hand test, wider slat or a lip, see variant C |
| Slat acts as a sounding board | rattle, buzz at the pads | felt and rubber pads, test |
| Noise through wood and bearings | the motor is quiet, the structure is not | felt or rubber under the motor plate, flexible mounting, test without the drum |
| Pinch points | the slat swings under the drum | keep hands away while it moves |
| Power bank switches off | very low load at standstill | 9 V PD, driver enabled, mains charger as fallback |

## 10. What the 3D model shows

The model ([`cad/ocean_rig.py`](../cad/ocean_rig.py), `--variant D`) is clash-free over −5° … +5° (the line is part of the check; checked at −5°, −4°, −2°, 0°, +2°, +4° and +5°). Findings from modelling D:

- **2:1 layout.** The movable pulley sits at X = 766 mm, so that its bracket (X = 754 to 778) stays on the slat (it ends at X = 780). The fixed idler stays at X = 790 mm: with it above the pulley the downward leg to the spool would run into the slat end at −5° (the slat end reaches X = 782 mm), so the spool leg is kept outside it (X = 796 to 805 mm). The dead-end eye is at X = 760 mm, which needed the arm to reach back to X = 746 mm.
- **Lowering.** The whole string layout moved down by 148 mm together with the axle, so nothing in the line geometry changed. The winch had to move: the old plate under the free end (X = 756 to 846) would sit under the low slat, so the plate and foot block now start at X = 790 and the spool moved from X = 801 to 811. The old electronics and power zones (X = 150 to 370) would have been under the slat, so the boxes moved beside the winch. The level slat underside is 71.2 mm above the base, at −5° the free-end corner just touches the felt (0.05 mm clear in the model).
- The model is clash-free over −5° … +5° with the new parts; the line stays at least 6 mm from the arm, 8 mm from the slat and 24 mm from the drum (distances measured in the model), 5.9 mm from the motor plate and 2.6 mm from the front boss of the motor at the spool.
- The first 1:1 layout (a screw eye on the slat) is replaced by the 2:1; its numbers are kept in [`cad/drive_calcs.py`](../cad/drive_calcs.py) for comparison.
- The portal post and the arm had to be modelled as two pieces on top of each other (one overlapped the other in the first version).
- The earlier findings of variant A and C apply unchanged to the axle (collars inside the uprights, cross batten 48 mm against KP08 holes 44 mm apart: use 60 mm or pre-drill and glue) and to the stops (heights computed from the angle).

## 11. Source notes

- Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py). Model: [`cad/ocean_rig.py`](../cad/ocean_rig.py). Drum weight 902 g: owner's measurement.
- String drive principles (spool, PE line, capstan, StallGuard): [variant B](variant-b-board-string.md) and [`common.md`](common.md).
- Prices: estimates, based on the base of [variant C](variant-c-slat-bellows.md) and [variant A](variant-a-board-screw.md); the string parts are the same estimates as in variant B, plus the second pulley, eye and bolt for the 2:1.
