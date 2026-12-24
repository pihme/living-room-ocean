# Shared parts: electronics, power, motion patterns, homing

> **Status: proposal for the owner's decision.** Nothing is ordered or built. These parts are common to all four variants ([A](variant-a-board-screw.md), [B](variant-b-board-string.md), [C](variant-c-slat-bellows.md), [D](variant-d-slat-string.md)); the overview is in [`overview.md`](overview.md).

## 1. Motor and driver noise (why a TMC2209)

| Drive | Noise | Fit |
|---|---|---|
| NEMA 17 + TMC2209 StealthChop | very quiet; about 44 dB at 30 cm in one online test (A4988: about 62 dB) | **chosen** |
| Gear DC motor or mini linear actuator | brush and gear whine, abrupt starts | poor for soft waves |
| RC servo | gear rattle, often a constant high-pitched hum under load | not suitable |
| Worm-gear stepper | quiet motor, gear noise unknown | option C above |

Values are indicative (single tests found online, not independently verified). The structure-borne noise through wood and bearings is usually louder than the motor. Hence the rubber dampers and the flexible coupler.

## 2. Electronics and power

![Figure E1: wiring diagram](img/03-wiring.svg)

*Figure E1: wiring diagram with labelled pins. Pin order on real boards differs. Always follow the printed names.*

### 2.1 Pin table (ESP32 side)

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

For sensorless homing instead of endstops (variant B, optionally the others; section 5) the two endstop pins are replaced by the driver's DIAG output (for example GPIO34, input only) and a UART pair to the TMC2209 (for example GPIO16 = RX directly to PDN_UART, GPIO17 = TX through a 1 kΩ resistor). This is an example; check the data sheet and the module's manual.

### 2.2 Wiring notes

- **Solderless chain:** PD charger, PD-to-DC adapter (fixed 9 V), DC jack with screw terminals, breadboard rails. The TMC2209 and the ESP32 plug into the breadboard. The motor wires go through two small screw terminals, so no soldering is needed.
- **Capacitor:** put a 100 µF electrolytic capacitor between driver VM and GND, close to the driver, with the stripe on the minus side. Never plug or unplug the motor while power is on.
- **ESP32 power:** the buck module turns 9 V into 5 V and feeds the ESP32 over its USB port. **Do not connect the PC USB cable while the buck module is plugged in.** Disconnect one of them.
- **Driver current, no UART:** the pin labelling of the BigTreeTech V1.3 UART pins is confusing and not needed. Set the current with the small potentiometer (Vref) and a multimeter. With 0.11 Ω sense resistors, `I_RMS ≈ 0.71 × Vref`, so **0.6 A is about Vref 0.85 V**. Check your module's manual first. MS1 and MS2 stay open (1/8 microstep, interpolated to 256). StealthChop is the default in this mode.
- **Endstops:** the S and − pins switch; + only feeds the LED. Test the polarity once and invert it in code if needed.
- **Motor coils:** one coil is two wires. If the motor only buzzes, swap the wires of one coil.

### 2.3 Power source

- A PD charger or power bank must offer a **9 V profile**. Almost all PD devices do. 12 V is not offered by every charger and bank, so 9 V is the safe choice. 9 V is plenty for the speeds in the variant documents. 12 V or 15 V would only allow faster storms.
- Power consumption is small: about 3–5 W with the motor running or holding.
- **Power-bank auto-off:** many banks switch off at very low current. Keep the driver enabled at standstill (holding current), and test the bank for an hour. With a mains charger there is no such problem.
- Cheaper PD trigger *boards* with DIP switches exist (typically 7–8 € a pack), but they have bare pads and need soldering. They are not part of this concept.

## 3. Motion patterns

![Figure E2: motion patterns](img/06-motion-patterns.svg)

*Figure E2: board angle over 60 s for five patterns, drawn for variant A (±12°, lever 400 mm). Peak pin speed per pattern: calm sea 14, swell 44, surf 57, storm 58, random sea state 37 mm/s.*

| Mode | Angle | Rhythm | Sound |
|---|---|---|---|
| Calm sea | ±3.5° | period 11 s | constant soft rustle |
| Swell | ±8° | period 8 s | fuller waves |
| Surf | slow build-up to +8…12°, short hold, quick pull-back, pause | 12–14 s | one big wave after the other |
| Storm | ±4…5°, amplitude and rhythm drift | period 3.5–4.5 s | restless and dense |
| Random sea state | random targets, random durations | seconds to minutes | most natural for continuous play |

**These amplitudes are working assumptions from the first proposal and belong to variant A (lever 400 mm). The tilt angles are a TODO** (hand test, [`overview.md`](overview.md), section 6). For variants C and D the usable amplitude is smaller (hard stops ±5° assumed, lever 0.76 m). In C the screw speed limit also applies, see [variant C, section 4](variant-c-slat-bellows.md). D has no screw, but with its 2:1 line the spool would need about 375 rpm (about 10 000 microsteps/s at 1/8) for the storm rate, which a small NEMA 17 on 9 V probably cannot deliver; the 60 mm/s working limit (203 rpm) is kept until tested ([variant D, section 4](variant-d-slat-string.md)). The patterns have to be scaled down there.

Rules for the firmware (all patterns): smooth acceleration (cosine profile), a **speed limit of about 60 mm/s at the pin**, and homing at every start. Storms are fast through a *small* angle, not a big one, because the lever arm is long. Stage 1 plays a long autonomous programme: it starts with the random sea state, adds surf and swell phases and returns to calm. It needs no button.

Suggested libraries (not decided): `FastAccelStepper` or `AccelStepper`. The project has no code yet.

## 4. Bill of materials: electronics (stage 1) and stage 2

Prices in EUR including VAT, without shipping. "checked" means the price was read on the linked shop page on 28 Nov 2026. "estimate" is a rough guess. Everything else comes from earlier research and was not re-checked. Nothing is ordered.

### 4.1 Stage 1: electronics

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

### 4.2 Stage 2

| Part | Qty | Unit price | Sum | Shop | Note |
|---|---:|---:|---:|---|---|
| [INMP441 I2S MEMS microphone module](https://www.berrybase.de/inmp441-mems-omnidirektionales-mikrofonmodul-i2s-interface) | 1 | 3.10 € | 3.10 € | BerryBase | price from earlier research; usually ships with loose header pins: 6 solder joints, or buy a pre-soldered variant, or ask the makerspace |
| Tactile push buttons for the breadboard (pack) | 1 | 2.50 € | 2.50 € | Amazon.de / BerryBase | estimate |

| | Sum |
|---|---:|
| Stage 2 additions | 5.60 € |
| **Stage 1 + stage 2 (own plate, no mat)** | **149.51 €** |

Wi-Fi control from the phone needs no extra hardware: the ESP32 serves a small web page (mode, amplitude, timer). Optional extras that would push the total over 150 €: OLED display (about 6 €), rotary encoder (about 3 €), MPU-6050 tilt sensor (about 3 €).

## 5. Can the motor notice the end stop? Sensorless homing with StallGuard

**Yes, with a caveat.** The TMC2209 can detect that the motor is blocked (StallGuard4) and signals it on its DIAG pin. Instead of two endstop switches, the firmware drives the board slowly into a padded hard stop at the start, the driver reports the stall, and the firmware sets that position as zero. After that it only counts steps. Notes:

- It saves the two endstop modules (about 6 €), their cables and two GPIO pins. It adds one wire (DIAG to a GPIO) and the **UART connection** to the driver (one resistor, about 1 kΩ, plus two GPIO pins). Check the module's manual: some TMC2209 boards need a solder bridge or pin change to enable UART. For a build without soldering, choose a module where UART works as delivered or ask the makerspace. This is the main risk of the idea for this project.
- StallGuard needs **tuning** (threshold register, minimum speed) and works **above a minimum speed**. StallGuard is known to be less reliable at low speed and low current. Homing therefore runs at a moderate speed and, if necessary, a higher current than normal operation (to be tested).
- The stop must be **padded** (felt as in the model) and the homing speed low, so the bump is soft. At a stall the motor can pull with its full holding torque: about 0.14 Nm at 0.6 A is **25 N on the line** (spool Ø 11.3 mm) and 7 Nm at the stop, which wood and felt take easily. The line (0.3 mm braided PE, a breaking load of the order of 10 kg) stays well below its limit. The tension spring in the loop must be stiff or have a limited stroke, otherwise it absorbs the stall.
- A screw drive can use StallGuard in the same way. The point is the missing switch, not the string.
- In variant D the line can only pull, so a stall is possible only at the **upper** stop; at the lower stop (the felt pad on the base) the line goes slack and nothing is felt. Homing therefore runs against the upper stop. At 0.6 A the stall pulls about 25 N on the line; with the 2:1 reeving that is **50 N at the slat, about 38 Nm** at the stop (lever 0.77 m), twice what the 1:1 layout would give. Stops, felt and the portal joint must be built for that, and homing should run at 0.6 A or less. The lowered D has no lower stop block and no lower endstop module (the base plate is the lower stop), so it needs only the upper endstop module, or none with sensorless homing.
- With the lead screw (variants A and C) the drive pushes and pulls, so a stall is possible at both stops. At 0.6 A the screw pushes with about 33 N at the pin: about 13 Nm at the stop in variant A (lever 0.40 m), about 25 Nm in variant C (lever 0.76 m). Stops and felt must be built for that.
- Fallback: keep the two endstop modules (6 €, 2 GPIO) and use StallGuard only as a safety net. Whether the one-time bump at each start is acceptable acoustically is for the owner to judge.

## 6. Source notes

- TMC2209: Trinamic / Analog Devices data sheet. Noise comparison: [one test with a NEMA 17](https://thesnootyfox.uk/corner/silence-your-nema-17-stepper-motors-pro-tuning-tips-for-smoother-quieter-machines/), [Nomad stepper test](https://community.carbide3d.com/t/adventures-with-silent-stepper-drivers-and-4th-axis-and-other-nomad-electronics-fun/22417).
- BigTreeTech TMC2209 V1.3 UART note: [BTT wiki](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-2209/).
- Prices: section 4 says what was checked; everything else is an estimate.
