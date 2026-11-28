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

## 10. Decisions and open questions for the owner

1. Approve the principle: tilting board, stepper + TMC2209, T8 lead screw, ESP32, 9 V over USB-C PD.
2. Reuse the wooden plate? It must be flat, at least about Ø 720 mm and light. Please send its diameter and weight.
3. Keep the S3 stiffeners (about +3 €) or test without them first?
4. Is the 150 € budget a hard limit? Stage 1 with new board and mat is about 169 €.
5. Stage 2 scope: only microphone and buttons, or display and tilt sensor too?
6. Weigh the beads if possible (empty the drum or estimate from the filling opening). The torque margin shrinks if the beads weigh more than 250 g.

## 11. Source notes

- Drum weight: owner's measurement, 902 g. The first draft had assumed about 1.7 kg, from manufacturer data for a 70 cm Terrè drum ([kiam-harmony.net](https://www.kiam-harmony.net/ocean-drum-sichtfolie-fell-regulierbare-toene.html)).
- TMC2209: Trinamic / Analog Devices data sheet. Noise comparison: [one test with a NEMA 17](https://thesnootyfox.uk/corner/silence-your-nema-17-stepper-motors-pro-tuning-tips-for-smoother-quieter-machines/), [Nomad stepper test](https://community.carbide3d.com/t/adventures-with-silent-stepper-drivers-and-4th-axis-and-other-nomad-electronics-fun/22417).
- BigTreeTech TMC2209 V1.3 UART note: [BTT wiki](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-2209/).
- Board mass 1.85 kg is an estimate for 8 mm poplar plywood (density about 450 kg/m³).
- Prices: see section 7 for what was checked.
