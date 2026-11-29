# Living Room Ocean: hardware concept v2

> **Status: proposal for the owner's decision.** No part has been ordered, nothing has been built, and no stack, controller or motor is decided yet (see [`AGENTS.md`](../AGENTS.md), "Do not invent"). This document is the worked-out proposal with drawings, a bill of materials and open decisions.
>
> **Version 2** replaces the first draft. Two new facts changed the design: the drum weighs **902 g** (measured by the owner), and it may **rest on a board** (the owner tried a wooden plate and the sound is fine). The earlier rule "carry only the rim, keep the lower head free" is dropped.

## 1. Summary

A 70 cm ocean drum lies on a flat plywood board. The board rocks about one horizontal axis, like a see-saw, by a few degrees. The steel beads roll over the skin and sound like waves. One small stepper motor with a silent driver turns a lead screw that raises and lowers one edge of the board. An ESP32 runs the motion patterns. Power comes from a USB-C charger or a PD power bank.

| | |
|---|---|
| Mechanics | Tilting board 740 × 740 × 8 mm on a pivot rod, drive outside the board edge (Figures 1 and 2) |
| Drive | NEMA 17 stepper + TMC2209 (StealthChop) + T8 lead screw, lead 8 mm |
| Controller | ESP32 DevKit C (Wi-Fi ready for stage 2) |
| Power | USB-C PD-to-DC adapter fixed at 9 V, then a 5 V buck module for the ESP32 |
| Soldering | none in stage 1 (breadboard, screw terminals, pre-soldered modules); the optional microphone in stage 2 needs 6 solder joints unless bought pre-soldered |
| Stage 1 cost | **about 144 €** if the owner reuses the wooden plate and skips the anti-slip mat; **about 169 €** if board and mat are bought |
| Stage 2 cost | about **+6 €** for microphone and buttons (149.51 € in total, just under the 150 € limit) |
| Alternatives | A string drive instead of the screw, sensorless homing instead of endstops, and an edge hinge instead of a centre pivot are compared in section 10. Short version: a string loop on the same frame is cheaper and probably quieter, but it is untested; the screw stays the safe fallback. |
| 3D model | Parametric CadQuery model of all three layouts in [`cad/`](../cad/README.md), with renders in section 3.5 and section 10 |

The torque calculation (section 4) shows that **a much smaller drive would be enough** for 902 g. Still, a plain 40 mm NEMA 17 stays the best choice: it costs about 9 €, runs cool and quiet at a low current, and a smaller motor would not make the build any cheaper or quieter.

## 2. Requirements and facts

- Drum: double-sided, Ø 700 mm, 65 mm high, **902 g** including beads. Estimated bead mass 150–250 g (design value 250 g, to be measured).
- Sound: waves that roll through slow tilting; many variations (calm, swell, surf, storm, random).
- Stage 1: switch on and it runs on its own. Stage 2: button, timer, phone (Wi-Fi) and an optional microphone for acoustic feedback.
- Motors must be very quiet. No soldering. Standard parts. USB power, power bank capable. No 3D printer; a makerspace may help with wood.
- Budget: up to 150 €.

## 3. Mechanical design

### 3.1 Why a board and a see-saw

| Option | Idea | Verdict |
|---|---|---|
| **A. Board on a pivot, spindle drive (this proposal)** | Drum rests on a board. One edge is pushed up and down. | Simple, stable, safe, all standard parts. **Recommended.** |
| B. Crank on a motor shaft | A rotating arm rocks the board. | Even simpler, but the amplitude is fixed. No calm-to-storm range. |
| C. Worm-gear stepper on the pivot axis | Motor with 40:1 worm gear turns the rod directly. | Compact (about 33–40 € for motor and gearbox), but the gear noise is unknown. Worth a test if A turns out to be fussy. |
| D. Two axes (gimbal) | Two drives for circular motion. | Richest sound, but about +50 € and much more mechanics. Possible later, not in stage 1. |
| E. Hanging pendulum | Drum hangs in a frame. | Needs a tall rigid stand and is a fall risk. Not recommended. |

### 3.2 The drawings

![Figure 1: side view](img/01-side-view.svg)

*Figure 1: side view along the pivot axis. Solid = level, dashed blue = +12°. All dimensions in mm.*

![Figure 2: top view](img/02-top-view.svg)

*Figure 2: top view, the board drawn transparent so that frame, pivot and drive are visible.*

![Figure 4: exploded view](img/04-exploded-view.svg)

*Figure 4: exploded view, same orientation as Figure 1.*

### 3.3 Key dimensions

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

### 3.4 Design decisions explained

- **Drive outside the board.** A lead screw sticks out above its nut. Directly under the board it would run into the board when the edge comes down. Next to the board it can never collide. This is why the base is 820 mm long and the lever arm is 400 mm.
- **Slot clevis and cross pin.** The board moves on a circle, the nut on a straight line. A 6 mm pin in a 35 mm slot absorbs the difference. The carriage block is held by the two clevis plates, so the nut cannot turn with the screw.
- **No top bearing on the screw.** The screw is held by the motor coupler only. A 250 mm T8 rod is fine without a top bearing at these low speeds. Mount the motor on rubber dampers and keep the screw straight.
- **Axis only 39 mm below the board.** A low axis keeps the board close to balance (section 4). A counterweight is not needed.
- **Board instead of free rim.** The mat and the board dampen the lower skin a little. The owner heard no problem with a wooden plate. Test felt against rubber before buying the mat.
- **Pegs and mat.** Four wooden pegs keep the drum centred. At 12° the drum needs a friction coefficient above 0.21 to stay put; a rubber mat should be well above that (to be tested with the real drum).

### 3.5 3D model

A parametric 3D model of this proposal is in [`cad/`](../cad/README.md) (Python with the open-source CAD kernel CadQuery). Every BOM part that has a shape is modelled with its real dimensions, coloured and named after the BOM. The board tilt is a parameter (`--tilt 10`). The model exports STEP (FreeCAD and other CAD tools), STL (per part and combined) and glTF/GLB with colours (Blender), and `cad/render_blender.py` produces the pictures below. Fasteners, wires and the exact drum shape are not modelled.

![Figure 7: 3D model, level](img/3d/3d-A-01-iso-level.png)

*Figure 7: 3D model, board level. The drum is simplified to a rim and two skins.*

![Figure 8: 3D model, tilted](img/3d/3d-A-02-iso-tilt10.png)

*Figure 8: the same model tilted by +10° (drive side up).*

![Figure 9: frame without the board](img/3d/3d-A-03-frame-no-board.png)

*Figure 9: frame without board, mat and drum: S2, S1a/S1b, S3a/S3b, pivot rod with pillow blocks, slot clevis.*

![Figure 10: drive and clevis close-up](img/3d/3d-A-04-drive-clevis-closeup.png)

*Figure 10: drive close-up: slot clevis, M6 cross pin, carriage block, brass flange nut and T8 screw (board hidden, +10°).*

![Figure 11: pivot close-up](img/3d/3d-A-05-pivot-closeup.png)

*Figure 11: pivot close-up. The pivot axle is the Ø 8 × 330 mm rod between the two uprights, held by two KP08 blocks and two shaft collars.*

**What the 3D model revealed.** A clash test (volume intersection, tilt −12° to +12°) finds no unintended overlap in any layout. It also showed the following points. None of them is fixed in the drawings yet; they are proposals for the build.

| Finding | Consequence | Proposal |
|---|---|---|
| The board touches the felt of the hard stops at about **+11.3°** and **−11.1°**, not at 12°. | The software limit of ±11° leaves only 0.1–0.3° (about 1 mm at the stop) of margin. | Make the stop blocks about 3–4 mm lower (about 139 mm plus felt), or set the software limit to ±10.5°. |
| The pivot rod is only 330 mm long. | The two collars fit only **inside** the uprights (Y = ±133); there is no room to put them outside. Figure 2 shows this now. | Keep the 330 mm rod. If a shorter rod is bought, the collars cannot be placed. |
| S1 batten is 48 mm wide, the KP08 mounting holes are 44 mm apart. | The holes sit only 2 mm from the batten edge and the wood may split. | Use S1 pieces of 60 mm width, or pre-drill and glue. |
| At the extreme angles the cross pin is only about 7.5 mm from the end of the 35 mm slot. | Little reserve if the clevis is mounted off-centre. | Check the pin sits mid-slot at level (build step 4); lengthen the slot to 40 mm if in doubt. |
| The screw runs from 66 to 316 mm in the model and from 75 to 325 mm in Figure 1. | Only the position of the coupler differs; no clash. | Align both once the real coupler height is known. |

## 4. Forces and motor sizing for 902 g

All values are estimates for a 12° tilt at 400 mm lever arm. Masses: board 1.85 kg, frame 0.56 kg, small parts 0.2 kg, drum 0.902 kg, total tilting mass about **3.5 kg**.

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

### Motor and driver noise (why a TMC2209)

| Drive | Noise | Fit |
|---|---|---|
| NEMA 17 + TMC2209 StealthChop | very quiet; about 44 dB at 30 cm in one online test (A4988: about 62 dB) | **chosen** |
| Gear DC motor or mini linear actuator | brush and gear whine, abrupt starts | poor for soft waves |
| RC servo | gear rattle, often a constant high-pitched hum under load | not suitable |
| Worm-gear stepper | quiet motor, gear noise unknown | option C above |

Values are indicative (single tests found online, not independently verified). The structure-borne noise through wood and bearings is usually louder than the motor. Hence the rubber dampers and the flexible coupler.

## 5. Electronics and power

![Figure 3: wiring diagram](img/03-wiring.svg)

*Figure 3: wiring diagram with labelled pins. Pin order on real boards differs. Always follow the printed names.*

### 5.1 Pin table (ESP32 side)

| Function | ESP32 pin | Connects to | Stage |
|---|---|---|---|
| Driver enable (low = on) | GPIO25 | TMC2209 EN | 1 |
| Step | GPIO26 | TMC2209 STEP | 1 |
| Direction | GPIO27 | TMC2209 DIR | 1 |
| Endstop A | GPIO32 | endstop A, S | 1 |
| Endstop B | GPIO33 | endstop B, S | 1 |
| Button | GPIO14 | button to GND | 2 |
| Mic SCK / WS / SD | GPIO18 / 19 / 21 | INMP441 SCK / WS / SD | 2 |
| 3.3 V | 3V3 | driver VIO, endstop +, mic VDD | 1 / 2 |
| Ground | GND | every GND, one common ground | 1 |

The pin numbers are an example that avoids the ESP32 boot pins. Any free GPIO works.

For the string variants without endstops (section 10) the two endstop pins are replaced by the driver's DIAG output (for example GPIO34, input only) and a UART pair to the TMC2209 (for example GPIO16 = RX directly to PDN_UART, GPIO17 = TX through a 1 kΩ resistor). This is an example; check the data sheet and the module's manual.

### 5.2 Wiring notes

- **Solderless chain:** PD charger, PD-to-DC adapter (fixed 9 V), DC jack with screw terminals, breadboard rails. The TMC2209 and the ESP32 plug into the breadboard. The motor wires go through two small screw terminals, so no soldering is needed.
- **Capacitor:** put a 100 µF electrolytic capacitor between driver VM and GND, close to the driver, with the stripe on the minus side. Never plug or unplug the motor while power is on.
- **ESP32 power:** the buck module turns 9 V into 5 V and feeds the ESP32 over its USB port. **Do not connect the PC USB cable while the buck module is plugged in.** Disconnect one of them.
- **Driver current, no UART:** the pin labelling of the BigTreeTech V1.3 UART pins is confusing and not needed. Set the current with the small potentiometer (Vref) and a multimeter. With 0.11 Ω sense resistors, `I_RMS ≈ 0.71 × Vref`, so **0.6 A is about Vref 0.85 V**. Check your module's manual first. MS1 and MS2 stay open (1/8 microstep, interpolated to 256). StealthChop is the default in this mode.
- **Endstops:** the S and − pins switch; + only feeds the LED. Test the polarity once and invert it in code if needed.
- **Motor coils:** one coil is two wires. If the motor only buzzes, swap the wires of one coil.

### 5.3 Power source

- A PD charger or power bank must offer a **9 V profile**. Almost all PD devices do. 12 V is not offered by every charger and bank, so 9 V is the safe choice. 9 V is plenty for the speeds in section 4. 12 V or 15 V would only allow faster storms.
- Power consumption is small: about 3–5 W with the motor running or holding.
- **Power-bank auto-off:** many banks switch off at very low current. Keep the driver enabled at standstill (holding current), and test the bank for an hour. With a mains charger there is no such problem.
- Cheaper PD trigger *boards* with DIP switches exist (typically 7–8 € a pack), but they have bare pads and need soldering. They are not part of this concept.

## 6. Motion patterns

![Figure 6: motion patterns](img/06-motion-patterns.svg)

*Figure 6: board angle over 60 s for five patterns. Peak pin speed per pattern: calm sea 14, swell 44, surf 57, storm 58, random sea state 37 mm/s.*

| Mode | Angle | Rhythm | Sound |
|---|---|---|---|
| Calm sea | ±3.5° | period 11 s | constant soft rustle |
| Swell | ±8° | period 8 s | fuller waves |
| Surf | slow build-up to +8…12°, short hold, quick pull-back, pause | 12–14 s | one big wave after the other |
| Storm | ±4…5°, amplitude and rhythm drift | period 3.5–4.5 s | restless and dense |
| Random sea state | random targets, random durations | seconds to minutes | most natural for continuous play |

Rules for the firmware (all patterns): smooth acceleration (cosine profile), a **speed limit of about 60 mm/s at the pin**, and homing at every start. Storms are fast through a *small* angle, not a big one, because the lever arm is long. Stage 1 plays a long autonomous programme: it starts with the random sea state, adds surf and swell phases and returns to calm. It needs no button.

Suggested libraries (not decided): `FastAccelStepper` or `AccelStepper`. The project has no code yet.

## 7. Bill of materials

Prices in EUR including VAT, without shipping. "checked" means the price was read on the linked shop page on 28 Nov 2026. "estimate" is a rough guess. Everything else comes from earlier research and was not re-checked (the Bauhaus site could not be opened from the build machine). Nothing is ordered.

### 7.1 Stage 1: electronics

| Part | Qty | Unit price | Sum | Shop | Note |
|---|---:|---:|---:|---|---|
| [ESP32 DevKitC (ESP32-WROOM-32E), pin headers pre-soldered](https://www.reichelt.de/de/de/shop/kategorie/espressif%20systems/programmer_entwicklungstools-5514) | 1 | 11.20 € | 11.20 € | Reichelt | AZ-Delivery DevKit C V4 is an equal alternative (~14 €) |
| [TMC2209 stepper driver, StepStick format (BigTreeTech V1.3)](https://www.3djake.de/bigtreetech/stepper-motor-driver) | 1 | 5.59 € | 5.59 € | 3DJake | pins pre-soldered |
| [NEMA 17 stepper 0.4 Nm, 40 mm, D-shaft, 4-wire cable (ACT 17HS4417P1-X4)](https://www.reichelt.de/de/de/shop/kategorie/schrittmotoren-9544) | 1 | 8.99 € | 8.99 € | Reichelt | BerryBase sells the same type for 12.90 € |
| [USB-C PD to DC adapter, fixed 9 V, 5.5 × 2.1 mm plug (pack of 4; pick variant "5521 9V")](https://www.amazon.de/dp/B0H8HYHYF8) | 1 | 13.99 € | 13.99 € | Amazon.de | checked; one piece is enough, a single adapter may be cheaper (not checked) |
| [DC jack 5.5 × 2.1 mm with screw terminals (3 plugs + 3 jacks)](https://www.amazon.de/JZK-Terminals-Adapter-Security-Cameras/dp/B0G48PL4WQ) | 1 | 4.99 € | 4.99 € | Amazon.de | checked; solderless connection of the PD adapter (rated 5–24 V, 3 A) |
| [Buck module 6–40 V to 5 V / 3 A, screw-terminal input, 2× USB-A out](https://www.reichelt.de/de/de/shop/produkt/entwicklerboards_-_spannungsregler_6_40_v_dc_auf_2x_usb_5v_3a_-242778) | 1 | 3.80 € | 3.80 € | Reichelt | LM2596 based |
| USB cable USB-A to micro-USB (ESP32 power and programming) | 1 | 3.00 € | 3.00 € | any | estimate; skip if you own one |
| Breadboard, 830 points | 1 | 5.00 € | 5.00 € | Amazon.de / BerryBase | estimate |
| Jumper wire set (M-M, M-F, F-F) | 1 | 6.00 € | 6.00 € | Amazon.de / BerryBase | estimate |
| Screw terminal blocks, 2.54 mm pitch, 2-pole, breadboard-friendly (KF128-2.54) | 4 | 1.00 € | 4.00 € | Amazon.de / Reichelt | estimate; for the motor wires |
| Electrolytic capacitor 100 µF / 25 V (or an assortment) | 1 | 2.00 € | 2.00 € | Reichelt | estimate; protects the driver against voltage spikes |
| Mechanical endstop module with cable (2 pcs), as sold for 3D printers | 1 | 6.00 € | 6.00 € | Amazon.de / BerryBase | estimate; the module found earlier was out of stock. Pick a type with a 3-pin cable (S, +, −) |

**Electronics subtotal: 74.56 €**

### 7.2 Stage 1: mechanics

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

### 7.3 Totals

| | Sum |
|---|---:|
| **Stage 1 (own plate, no mat)** | **143.91 €** |
| + new board 740 × 740 × 8 mm (Bauhaus, about 24 €/m², not re-checked) | + 13.14 € |
| + anti-slip rubber mat, at least 70 × 100 cm ([example listing](https://www.amazon.de/dp/B07KX48X48), 3 mm, from 10.19 €; price for the larger size is an estimate) | + 12.00 € |
| Stage 1 with board and mat | 169.05 € |
| Optional tool: multimeter for the driver current | about 12 € |

### 7.4 Stage 2

| Part | Qty | Unit price | Sum | Shop | Note |
|---|---:|---:|---:|---|---|
| [INMP441 I2S MEMS microphone module](https://www.berrybase.de/inmp441-mems-omnidirektionales-mikrofonmodul-i2s-interface) | 1 | 3.10 € | 3.10 € | BerryBase | price from earlier research; usually ships with loose header pins: 6 solder joints, or buy a pre-soldered variant, or ask the makerspace |
| Tactile push buttons for the breadboard (pack) | 1 | 2.50 € | 2.50 € | Amazon.de / BerryBase | estimate |

| | Sum |
|---|---:|
| Stage 2 additions | 5.60 € |
| **Stage 1 + stage 2 (own plate, no mat)** | **149.51 €** |

Wi-Fi control from the phone needs no extra hardware: the ESP32 serves a small web page (mode, amplitude, timer). Optional extras that would push the total over 150 €: OLED display (about 6 €), rotary encoder (about 3 €), MPU-6050 tilt sensor (about 3 €).

### 7.5 Where the cost went, and how to cut it

The first draft estimated about 122 € for stage 1. The new total is higher because of the solderless parts (PD adapter and jack instead of a bare trigger board), the longer base and the extra wood for the outboard drive, the stiffeners and the hardware. The budget is therefore **tight**. Savings, if needed:

- A single PD adapter instead of the 4-pack (about −6 €, unchecked).
- Skip the S3 stiffeners at first and check the board for sag (about −3 €).
- Use own wood scraps, screws, USB cable, jumpers and breadboard.
- Skip the mat; try felt or a shelf liner first.

## 8. Build steps

![Figure 5: build steps](img/05-build-steps.svg)

*Figure 5: the six build steps.*

1. **Frame under the board.** Turn the board upside down. Screw and glue S2, S1a, S1b and S3a/S3b on. Bolt both KP08 blocks under S1.
2. **Base, uprights, rod.** Screw the uprights to the base at Y = ±150, push the rod through uprights and blocks, fix the collars. The board must swing freely by hand and settle near level.
3. **Drive module.** Motor mount plate on two rubber-damped blocks at X = 440. Motor under the plate. Coupler, then the T8 screw. Turn the nut by hand over the whole range.
4. **Link.** Screw the slot clevis under the S2 end, fit the carriage on the nut and put the M6 pin through. Level the board and check the pin sits mid-slot.
5. **Electronics.** Wire as in Figure 3 with the power off. Check: +9 V only to VM, one common GND, capacitor polarity.
6. **Test without the drum.** Driver current about 0.6 A. Home on the endstops, move ±3° very slowly, listen to motor, screw and bearings. Fix rattles. Then add mat and drum and raise the amplitude step by step.

Mount hard stops and endstops so that the endstop clicks about 1° before the block is touched.

## 9. Feasibility and risks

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

## 10. Alternative drives and layouts

The owner asked three questions after the first proposal: why a screw and not a string, do the endstops have to exist, and does the pivot have to be in the centre. This section answers them with numbers from [`cad/drive_calcs.py`](../cad/drive_calcs.py) and with 3D variants of the model (`--variant A|B|C`). It is a comparison for the owner's decision, not a decision. All numbers are estimates, nothing is tested.

Four layouts are compared:

- **A** centre pivot + lead screw (the proposal in sections 3 to 9).
- **B** centre pivot + string loop (same frame as A, only the drive differs; modelled).
- **C** edge hinge ("bellows") + single string, the winch lifts the far edge and gravity lowers it (modelled).
- **D** edge hinge + lead screw at the far edge (calculated only, not modelled).

### 10.1 Why the proposal used a screw, and what a string changes

A screw was chosen because it needs no tension, cannot stretch, holds the board by itself when the power is off (the motor's cogging torque is about 10 times the back-drive torque), and it can push and pull. A string can only pull. To move the board **both ways** with a string, the board edge needs a closed loop (line over a spool, back over an idler pulley) or gravity as the second direction. The price of the string is that it needs tension, a way to keep it from slipping, and a plan for what happens when it stretches or the power goes off.

![Figure 12: string drive, level](img/3d/3d-B-01-iso-level.png)

*Figure 12: layout B, same board and frame as A. The screw, clevis and carriage are gone; a closed loop of braided PE line runs over a spool on the motor shaft and an idler on the other side.*

![Figure 13: string loop overview](img/3d/3d-B-02-loop-overview.png)

*Figure 13: layout B without board, tilted +10°. The line is drawn 1.2 mm thick so that it is visible; the real line is about 0.3 mm.*

How layout B works (see Figures 13 to 15):

- Braided PE line (about 0.3 mm, fishing line type) runs from a screw eye under the **S2 batten near the drive end** (X = +290) down to the spool, along the base to the idler at X = −290 and up to a second screw eye under the other S2 end. Both legs pull the board, one up and one down, so the loop moves it both ways.
- The spool is a standard **GT2 16-tooth pulley, 5 mm bore**, on the D-shaft of the NEMA 17 (set screws). The line is wrapped about 3 turns around it so that it grips (capstan effect, no knot on the spool). The idler is the same pulley on a bolt.
- A small **tension spring** (or a turnbuckle) in one leg keeps both legs taut, about 5 N each. PE line hardly stretches, so a stiff spring with a limited stroke is enough. The two leg pulls cancel about the pivot, so the preload does not tilt the board.
- No lever arm is needed on the drive side: the line pulls straight on the batten ends at X = ±290, 290 mm from the axis.
- Four stops (two pairs under S3) replace the two stop blocks of A. They limit the board to about ±11.3°, as in A.

![Figure 14: string drive close-up](img/3d/3d-B-03-drive-closeup.png)

*Figure 14: spool on the motor shaft, line up to the screw eye under S2.*

![Figure 15: idler close-up](img/3d/3d-B-04-idler-closeup.png)

*Figure 15: idler pulley on its bracket, with the tension spring in the leg.*

### 10.2 Can the motor notice the end stop? Sensorless homing with StallGuard

**Yes, with a caveat.** The TMC2209 can detect that the motor is blocked (StallGuard4) and signals it on its DIAG pin. Instead of two endstop switches, the firmware drives the board slowly into a padded hard stop at the start, the driver reports the stall, and the firmware sets that position as zero. After that it only counts steps. Notes:

- It saves the two endstop modules (about 6 €), their cables and two GPIO pins. It adds one wire (DIAG to a GPIO) and the **UART connection** to the driver (one resistor, about 1 kΩ, plus two GPIO pins). Check the module's manual: some TMC2209 boards need a solder bridge or pin change to enable UART. For a build without soldering, choose a module where UART works as delivered or ask the makerspace. This is the main risk of the idea for this project.
- StallGuard needs **tuning** (threshold register, minimum speed) and works **above a minimum speed**. StallGuard is known to be less reliable at low speed and low current. Homing therefore runs at a moderate speed and, if necessary, a higher current than normal operation (to be tested).
- The stop must be **padded** (felt as in the model) and the homing speed low, so the bump is soft. At a stall the motor can pull with its full holding torque: about 0.14 Nm at 0.6 A is **25 N on the line** (spool Ø 11.3 mm) and 7 Nm at the stop, which wood and felt take easily. The line (0.3 mm braided PE, a breaking load of the order of 10 kg) stays well below its limit. The tension spring in the loop must be stiff or have a limited stroke, otherwise it absorbs the stall.
- A screw drive can use StallGuard in the same way. The point is the missing switch, not the string.
- In layout C the stall is only possible against the **upper** stop (the line pulls). At the lower end the line goes slack, so homing needs the upper stop. Then the position is counted down.
- Fallback: keep the two endstop modules (6 €, 2 GPIO) and use StallGuard only as a safety net. Whether the one-time bump at each start is acceptable acoustically is for the owner to judge.

### 10.3 Does the pivot have to be in the centre? The edge hinge ("bellows")

**No, it can sit at one board edge**, and the board is then lifted at the opposite edge like the lid of a bellows. The model (layout C) shows the idea: two hinge posts at the hinge edge, each with a butt hinge, a single line from the far edge over a top pulley to a spool at the base, and gravity as the way back down.

![Figure 16: edge hinge, level](img/3d/3d-C-01-iso-level.png)

*Figure 16: layout C. The board hinges at the left edge (X = −345). The far edge is lifted by a single line over a pulley on a small portal.*

![Figure 17: edge hinge, lifted](img/3d/3d-C-02-iso-tilt8.png)

*Figure 17: layout C with the far edge lifted by +8°.*

![Figure 18: winch close-up](img/3d/3d-C-03-winch-closeup.png)

*Figure 18: winch, top pulley, upper stop and the placeholder for the counter-assist.*

![Figure 19: hinge close-up](img/3d/3d-C-04-hinge-closeup.png)

*Figure 19: hinge posts and hinges under the hinge-edge batten (board hidden).*

The geometry costs more than it saves:

- **Torque is about ten times higher.** With the pivot under the centre of gravity the worst-case torque sum is 1.4 Nm (section 4). With the pivot at the edge the board, frame and drum (3.5 kg) hang 345 mm from the hinge: **12 to 13.6 Nm** about the hinge. At the far edge (lever 715 mm) this is **17 to 19 N** of continuous lifting force, not 6 N.
- **Without help, the motor is at its limit:** 19 N on a Ø 11.3 mm spool is 0.108 Nm. The motor at 0.6 A holds about 0.141 Nm, a margin of only **1.3×**. At 1.0 A (0.235 Nm) the margin is 2.2×, with more heat, more current from the power bank and more noise from the driver. A smaller spool helps (Ø 8 mm: 1.85× at 0.6 A) but the standard GT2 pulley is the smallest standard part.
- **A counter-assist makes it work:** a gas strut (nearly constant force, about 13 N) or a soft spring under the far edge brings the line force down to **3.5–6.3 N** (gas strut) or 2.5–8.8 N (long soft spring), a spool torque of 0.04–0.05 Nm and a margin of 2.8–4× at 0.6 A. The assist must stay below the weight so that the line always keeps pulling (at least about 2 N). A normal coil spring cannot do this: with a travel of 175 mm and a force of 13 N, its rate would have to be about 0.03 N/mm or less, and such springs are very long. A counterweight of 1.4–1.9 kg also works but is a see-saw again, with more mass. The assist in the model is a placeholder.
- **A strictly one-sided tilt (0 to +x°) does not work for the sound.** Lifted, the beads roll toward the hinge. To bring them back the board has to go **below level** for a while, so the range must straddle level. The model uses **−4.5° to +10.5°** (hard stops; software limits 1° inside), about 174 mm of line travel at the far edge. That is a total swing of about 15° against 24° for A, so a big swell (±8°) fits only if the lower stop is lowered. Whether the beads roll back well enough is a physics guess and has to be tested with the real drum.
- **Speed:** to have the same angular rate as the storm (0.145 rad/s), the line at the far edge moves at 104 mm/s: 175 rpm at the spool, about 4700 microsteps/s at 1/8. This is easy for the driver.
- **Layout D (edge hinge + screw):** the screw cannot stand under the board edge, because its top would hit the board. It has to stand outside again, as in A. It then pushes with 17 N (motor torque 0.074 Nm, margin 1.9× at 0.6 A) at a lever of 785 mm. At the angular rate of the storm that is 114 mm/s, 14 rev/s or about **850 rpm** on the T8 screw. That is too fast for a long thin screw, so the speed limit would have to be lower. D is therefore not modelled.

### 10.4 Sizing of the string drives

Same load assumptions as section 4 (tilting mass 3.5 kg, design torque 2.5 Nm for B). Spool: GT2 16T pulley, effective line diameter 11.3 mm. Speed: the angular rate of a storm, 58 mm/s at the 400 mm pin, i.e. 0.145 rad/s.

| | A screw (reference) | B string loop | C string, edge hinge, with assist |
|---|---|---|---|
| Line or pin force | 6.2 N at 400 mm | 8.6 N at 290 mm | 3.5–8.8 N at 715 mm (17–19 N without assist) |
| Motor torque needed | 0.026 Nm | 0.049 Nm (worst case 0.027 Nm) | 0.036–0.05 Nm (0.108 Nm without assist) |
| Margin at 0.6 A (0.141 Nm) | 5.3× | 2.9× | 2.8–4× (1.3× without assist) |
| Speed of line or pin | 58 mm/s | 42 mm/s | 104 mm/s |
| Motor speed at that rate | about 435 rpm (about 11 600 steps/s at 1/8) | about 71 rpm (about 1900 steps/s) | about 175 rpm (about 4700 steps/s) |
| Resolution per microstep (1/8) | 0.005 mm at the pin, 0.0007° | 0.022 mm of line, 0.0044° at the board | 0.022 mm of line, 0.0018° at the board |
| Holding with power off | cogging (0.022 Nm) holds, back-drive is 0.002 Nm | cogging gives only about 3.9 N on the line, less than the worst disturbance of 4.8 N: the board slowly settles on a hard stop. **Park the board before switching off.** | the board drops slowly to the lower stop (gravity) |
| Noise (expected) | motor + brass nut on the screw + coupler | motor only; the line runs on pulleys. Risk: a loose line can hum or slap. | motor only; risk: hiss or click of the gas strut and squeaking hinges |

The resolution is far finer than anything the beads can tell. The line stretches by an estimated 0.5 mm or less at these forces (braided PE, about 140 mm of loaded line), about 0.1° at the board. This does not matter in operation, and homing at every start removes any slip. These numbers are estimates and have to be confirmed on the real build.

### 10.5 Bill of materials: changes against section 7

Prices in EUR, all **estimates** (not checked in a shop) unless stated. The base is stage 1 without board and mat, 143.91 € (section 7.3).

| Change | A | B | C | D |
|---|---:|---:|---:|---:|
| Base: stage 1 (own plate, no mat) | 143.91 € | 143.91 € | 143.91 € | 143.91 € |
| T8 lead screw kit with nut, coupler, 2 bearing blocks | – | −20.00 € | −20.00 € | – |
| Endstop modules (sensorless homing instead) | – | −6.00 € | −6.00 € | – |
| Pivot group: rod, 2 KP08 blocks, 2 collars | – | – | −17.05 € | −17.05 € |
| GT2 16T pulleys, 5 mm bore (spool and idler or top pulley, pack of 2 to 5) | – | +4.00 € | +4.00 € | – |
| Braided PE line 0.3 mm, about 100 m | – | +7.00 € | +7.00 € | – |
| Extension spring assortment or turnbuckle for the tension | – | +5.00 € | – | – |
| Small eye screws (pack) | – | +2.00 € | +2.00 € | – |
| Resistor 1 kΩ for the driver UART | – | +0.50 € | +0.50 € | – |
| Butt hinges, 2 pieces | – | – | +4.00 € | +4.00 € |
| Counter-assist (small gas strut, about 20 N) | – | – | +8.00 € | – |
| Top axle (M5 bolt) and one extra spruce batten for hinge and portal posts | – | – | +3.10 € | – |
| **Stage 1 total (own plate, no mat)** | **143.91 €** | **136.41 €** | **129.46 €** (121.46 € without assist) | **130.86 €** |

| Count (stage 1) | A | B | C | D |
|---|---:|---:|---:|---:|
| BOM lines (electronics and mechanics, sections 7.1 and 7.2) | 21 | 24 | 22 | 19 |
| Modelled individual pieces without the parts all layouts share (see below) | 30 | 32 | 29 | about 27 (estimate) |
| Modelled pieces in total (model) | 45 | 47 | 44 | not modelled |

The shared parts are base plate, four feet, board, mat, four pegs, drum rim and skins and the two electronics boxes, 15 pieces in every model. Screws, nuts, wires and the electronics modules are not counted. Layout B has **two more pieces** than A, not fewer: the screw group disappears (nut, screw, coupler, carriage, clevis plates and cap, pin, two dampers, two endstops), but the idler with its bracket, two eyes, spring, the line and two more stop pairs come in.

### 10.6 Comparison and recommendation

| | A centre pivot + screw | B centre pivot + string loop | C edge hinge + single string | D edge hinge + screw |
|---|---|---|---|---|
| Parts (pieces, BOM lines) | 30, 21 | 32, 24 | 29, 22 | about 27, 19 |
| Stage 1 cost | 143.91 € | 136.41 € | 129.46 € (with assist) | 130.86 € |
| Build complexity for a beginner | medium to high: screw and coupler alignment, slot clevis, pivot alignment | medium: pivot alignment, line routing, knots, spring, UART for StallGuard | medium to high: easy hinges, but portal, line winding, assist | medium: hinges easy, screw outside with clevis |
| Motor torque margin at 0.6 A | 5.3× | 2.9× | 1.3× without, 2.8–4× with assist | 1.9× |
| Noise (expected, not measured) | brass nut and screw can squeal; very low speed | lowest expected (no sliding part except the pivot) | low; strut and hinges can add noise | the same as A, at a higher screw speed |
| Precision | very fine, no stretch | fine; stretch about 0.1° | fine | fine |
| Tilt range | ±12° symmetric | ±12° symmetric | −4.5° to +10.5° | similar to C |
| Main risks | alignment, squeal, endstops | line slip, creep, knots loosen, line wear at the eyes, hum if loose, StallGuard tuning | beads do not come back with a one-sided tilt, assist sizing, line wear, small margin without assist | screw speed about 850 rpm, assist or high current |

**Recommendation (a proposal, not a decision).**

1. **Build layout B first** if the owner wants to follow the string idea. It reuses the whole frame, board and pivot of A, costs about 7.50 € less, has the best margin among the string variants (2.9× at 0.6 A) and drops the screw alignment. The drive of A can later replace it by exchanging a few parts, so little is lost. Keep the endstop modules as a fallback if StallGuard cannot be tuned.
2. **Keep A as the fallback** because it is the least uncertain: no tension, no slip, no stretch. Its weak points are the screw alignment and the possible squeal of the brass nut.
3. **Do not choose C or D for now.** The edge hinge saves some wood and about 14 € but **not parts**: the pivot group is replaced by hinges, a portal, a top pulley and an assist. It costs a factor of ten in torque and needs a lifting aid, and a one-sided tilt shortens the range and may not bring the beads back. It is worth a test only if the owner wants a flat, low design or one-sided motion on purpose.
4. **Test the string drive alone before building everything:** a NEMA 17 with the TMC2209, a GT2 pulley, an idler and a loop of line, moving a light load. Listen for noise and check slip, and try StallGuard on the bench. This costs about 20 € and shows early whether B is worth building.

Open points for the owner are in section 11. The numbers come from `cad/drive_calcs.py`; the geometry from the 3D variants in `cad/`.

## 11. Decisions and open questions for the owner

1. Approve the principle: tilting board, stepper + TMC2209, T8 lead screw, ESP32, 9 V over USB-C PD.
2. Reuse the wooden plate? It must be flat, at least about Ø 720 mm and light. Please send its diameter and weight.
3. Keep the S3 stiffeners (about +3 €) or test without them first?
4. Is the 150 € budget a hard limit? Stage 1 with new board and mat is about 169 €.
5. Stage 2 scope: only microphone and buttons, or display and tilt sensor too?
6. Weigh the beads if possible (empty the drum or estimate from the filling opening). The torque margin shrinks if the beads weigh more than 250 g.
7. Drive: keep the screw (A), or build the string loop (B, about 7.50 € cheaper, quieter in theory, untested)? Proposal: try B on the same frame, keep A as the fallback (section 10.6).
8. Homing: keep two endstop switches, or try sensorless homing with StallGuard (needs the driver's UART; check that the chosen TMC2209 module needs no soldering)?
9. Is a one-sided tilt (edge hinge, layouts C and D) a wish in itself, or only a means to save parts? Section 10.3 shows it saves little and needs a lifting aid.
10. The three small corrections from the 3D model (section 3.5): lower stop blocks by 3–4 mm, wider S1 battens, check the slot position.

## 12. Source notes

- Drum weight: owner's measurement, 902 g. The first draft had assumed about 1.7 kg, from manufacturer data for a 70 cm Terrè drum ([kiam-harmony.net](https://www.kiam-harmony.net/ocean-drum-sichtfolie-fell-regulierbare-toene.html)).
- TMC2209: Trinamic / Analog Devices data sheet. Noise comparison: [one test with a NEMA 17](https://thesnootyfox.uk/corner/silence-your-nema-17-stepper-motors-pro-tuning-tips-for-smoother-quieter-machines/), [Nomad stepper test](https://community.carbide3d.com/t/adventures-with-silent-stepper-drivers-and-4th-axis-and-other-nomad-electronics-fun/22417).
- BigTreeTech TMC2209 V1.3 UART note: [BTT wiki](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-2209/).
- Board mass 1.85 kg is an estimate for 8 mm poplar plywood (density about 450 kg/m³).
- Prices: see section 7 for what was checked. Prices in section 10.5 are estimates.
- Sizing of the alternative drives: `cad/drive_calcs.py`. 3D model: `cad/ocean_rig.py` (CadQuery).
