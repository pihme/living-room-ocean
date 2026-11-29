# Variant B: board on a centre pivot with a string loop

> **Status: proposal for the owner's decision.** Modelled in `cad/`, calculated, not built, not tested. Documented as an alternative drive. The owner wants to follow the bellows concept further ([variant C](variant-c-slat-bellows.md) with a screw, [variant D](variant-d-slat-string.md) with a string).
>
> **TODO before the final design: the tilt angles.** The ±12° hard stops and every pattern amplitude below are **working assumptions** from the first proposal. The owner finds large angles too extreme. The real range is settled with a hand test with the real drum, see [`overview.md`](overview.md), section 6.

Other documents: [overview and comparison](overview.md), [variant A](variant-a-board-screw.md), [variant C](variant-c-slat-bellows.md), [variant D](variant-d-slat-string.md), [shared electronics and motion patterns](common.md).

## 1. Summary

Variant B uses the **same board, frame and centre pivot as [variant A](variant-a-board-screw.md)**. Only the drive differs: a closed loop of braided PE line over a spool on the motor shaft and an idler pulley moves the board edges, and the lead screw group is gone.

| | |
|---|---|
| Mechanics | board 740 × 740 × 8 mm on the A pivot, same frame |
| Drive | NEMA 17 + TMC2209 + GT2 16T spool on the motor shaft, closed loop of 0.3 mm braided PE line, idler pulley, tension spring |
| Homing | sensorless (StallGuard) instead of endstops, see [common.md](common.md); needs the driver's UART |
| Tilt range | hard stops ±12°, four stops, same as A (working assumption, TODO) |
| Tilting mass, design torque | 3.51 kg, 2.5 Nm |
| Motor reserve | 2.9× at 0.6 A (A: 5.3×) |
| Parts | 39 modelled mechanical pieces (A: 37), 24 BOM lines (A: 21) |
| Stage 1 cost | **136.41 €** (own plate, no mat; estimates), **161.55 €** with new board and mat |
| Risks | line slip, creep, knots, hum if loose, StallGuard tuning |

## 2. Why the proposal used a screw, and what a string changes

A screw was chosen because it needs no tension, cannot stretch, holds the board by itself when the power is off (the motor's cogging torque is about 10 times the back-drive torque), and it can push and pull. A string can only pull. To move the board **both ways** with a string, the board edge needs a closed loop (line over a spool, back over an idler pulley) or gravity as the second direction. The price of the string is that it needs tension, a way to keep it from slipping, and a plan for what happens when it stretches or the power goes off.

![Figure B1: string drive, level](img/3d/3d-B-01-iso-level.png)

*Figure B1: variant B, same board and frame as A. The screw, clevis and carriage are gone; a closed loop of braided PE line runs over a spool on the motor shaft and an idler on the other side.*

![Figure B2: string loop overview](img/3d/3d-B-02-loop-overview.png)

*Figure B2: variant B without board, tilted +10°. The line is drawn 1.2 mm thick so that it is visible; the real line is about 0.3 mm.*

How variant B works (see Figures B2 to B4):

- Braided PE line (about 0.3 mm, fishing line type) runs from a screw eye under the **S2 batten near the drive end** (X = +290) down to the spool, along the base to the idler at X = −290 and up to a second screw eye under the other S2 end. Both legs pull the board, one up and one down, so the loop moves it both ways.
- The spool is a standard **GT2 16-tooth pulley, 5 mm bore**, on the D-shaft of the NEMA 17 (set screws). The line is wrapped about 3 turns around it so that it grips (capstan effect, no knot on the spool). The idler is the same pulley on a bolt.
- A small **tension spring** (or a turnbuckle) in one leg keeps both legs taut, about 5 N each. PE line hardly stretches, so a stiff spring with a limited stroke is enough. The two leg pulls cancel about the pivot, so the preload does not tilt the board.
- No lever arm is needed on the drive side: the line pulls straight on the batten ends at X = ±290, 290 mm from the axis.
- Four stops (two pairs under S3) replace the two stop blocks of A. They limit the board to about ±11.3°, as in A.

![Figure B3: string drive close-up](img/3d/3d-B-03-drive-closeup.png)

*Figure B3: spool on the motor shaft, line up to the screw eye under S2.*

![Figure B4: idler close-up](img/3d/3d-B-04-idler-closeup.png)

*Figure B4: idler pulley on its bracket, with the tension spring in the leg.*

## 3. Sizing of the string drive

Same load assumptions as [variant A, section 3](variant-a-board-screw.md) (tilting mass 3.5 kg, design torque 2.5 Nm). Spool: GT2 16T pulley, effective line diameter 11.3 mm. Speed: the angular rate of a storm, 58 mm/s at the 400 mm pin, i.e. 0.145 rad/s.

| | A screw (reference) | B string loop |
|---|---|---|
| Line or pin force | 6.2 N at 400 mm | 8.6 N at 290 mm |
| Motor torque needed | 0.026 Nm | 0.049 Nm (worst case 0.027 Nm) |
| Margin at 0.6 A (0.141 Nm) | 5.3× | 2.9× |
| Speed of line or pin | 58 mm/s | 42 mm/s |
| Motor speed at that rate | about 435 rpm (about 11 600 steps/s at 1/8) | about 71 rpm (about 1900 steps/s) |
| Resolution per microstep (1/8) | 0.005 mm at the pin, 0.0007° | 0.022 mm of line, 0.0044° at the board |
| Holding with power off | cogging (0.022 Nm) holds, back-drive is 0.002 Nm | cogging gives only about 3.9 N on the line, less than the worst disturbance of 4.8 N: the board slowly settles on a hard stop. **Park the board before switching off.** |
| Noise (expected) | motor + brass nut on the screw + coupler | motor only; the line runs on pulleys. Risk: a loose line can hum or slap. |

The resolution is far finer than anything the beads can tell. The line stretches by an estimated 0.5 mm or less at these forces (braided PE, about 140 mm of loaded line), about 0.1° at the board. This does not matter in operation, and homing at every start removes any slip. These numbers are estimates and have to be confirmed on the real build. Source: [`cad/drive_calcs.py`](../cad/drive_calcs.py).

## 4. Homing

Variant B drops the endstop modules and homes against the padded hard stops with StallGuard. How that works, its tuning and the UART risk are described in [`common.md`](common.md), section 5. At a stall at 0.6 A the motor pulls with about 0.14 Nm, which is **25 N on the line** (spool Ø 11.3 mm) and about 7 Nm at the stop; the tension spring in the loop must be stiff or have a limited stroke, otherwise it absorbs the stall. Fallback: keep the two endstop modules (6 €, 2 GPIO).

## 5. Bill of materials: changes against variant A

Prices in EUR, all **estimates** (not checked in a shop) unless stated. The base is stage 1 of variant A without board and mat, 143.91 € ([variant A, section 4](variant-a-board-screw.md)).

| Change | Sum |
|---|---:|
| Base: stage 1 (own plate, no mat) | 143.91 € |
| T8 lead screw kit with nut, coupler, 2 bearing blocks | −20.00 € |
| Endstop modules (sensorless homing instead) | −6.00 € |
| GT2 16T pulleys, 5 mm bore (spool and idler, pack of 2 to 5) | +4.00 € |
| Braided PE line 0.3 mm, about 100 m | +7.00 € |
| Extension spring assortment or turnbuckle for the tension | +5.00 € |
| Small eye screws (pack) | +2.00 € |
| Resistor 1 kΩ for the driver UART | +0.50 € |
| **Stage 1 total (own plate, no mat)** | **136.41 €** |
| With new board (13.14 €) and mat (12.00 €) | 161.55 € |

Variant B has **two more modelled pieces** than A (39 against 37), not fewer: the screw group disappears (nut, screw, coupler, carriage, clevis plates and cap, pin, two dampers, two endstops), but the idler with its bracket, two eyes, spring, the line and two more stop pairs come in. Screws, nuts, wires and the electronics modules are not counted.

## 6. Risks and status

| Risk | Mitigation |
|---|---|
| Line slip, creep, knots loosen | three turns on the spool, check at every start, homing at every start |
| Line wear at the eyes, hum if loose | smooth eyes, enough preload (about 5 N per leg) |
| StallGuard tuning, UART needs a solder bridge on some modules | choose a module where UART works as delivered, keep the endstop modules as a fallback |
| Board creeps with power off | park the board on a hard stop before switching off |

**Earlier proposal (not a decision).** If the string idea is followed, test the string drive alone before building everything: a NEMA 17 with the TMC2209, a GT2 pulley, an idler and a loop of line, moving a light load (about 20 €). Listen for noise and check slip, and try StallGuard on the bench. Variant A stays the fallback.

## 7. Source notes

- Numbers: [`cad/drive_calcs.py`](../cad/drive_calcs.py). Model: [`cad/ocean_rig.py`](../cad/ocean_rig.py) (`--variant B`).
- Other sources: [`common.md`](common.md).
