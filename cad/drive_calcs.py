#!/usr/bin/env python3
"""Drive sizing for the three layouts in docs/ (plain Python, no dependencies).

A  board on a centre pivot + lead screw          (docs/variant-a-board-screw.md)
B  board on a centre pivot + string loop         (docs/variant-b-board-string.md)
C  single slat on an end pivot + lead screw      (docs/variant-c-slat-bellows.md)
Superseded: the first "bellows" idea (full board on an edge hinge, string winch), kept for the record.

All numbers are estimates for a first design; they rank the options, they do not certify them.
All angles are working assumptions (see the angle TODO in docs/overview.md).
"""
import math

g = 9.81
M_BOARD, M_SMALL, M_DRUM, M_BEADS = 1.85, 0.20, 0.902, 0.25     # kg  (drum weight includes the beads)
M_FRAME_A = 0.56                                                  # kg  battens under the board (A, B)
ETA_SCREW = 0.3
LEAD = 0.008
SAFETY = 1.8                                                      # same factor as in docs/variant-a-board-screw.md
# NEMA 17 0.4 Nm @ 1.7 A, scaled linearly to the chosen RMS current (rule of thumb, ignores speed roll-off)
T_HOLD_06 = 0.4 * 0.6 / 1.7
T_HOLD_10 = 0.4 * 1.0 / 1.7
COGGING = 0.022
OMEGA_STORM = 0.058 / 0.400            # rad/s: 58 mm/s at the 400 mm pin of layout A
V_MAX = 0.060                          # m/s: speed limit at the pin (docs/common.md, motion patterns)
RHO_PLY = 450.0                        # kg/m3, estimate for poplar plywood


def centre_pivot():
    m = M_BOARD + M_FRAME_A + M_SMALL + M_DRUM
    worst = 0.74 + 3.5 * g * 0.007 + 3.5 * g * 0.048 * math.sin(math.radians(12)) + 0.03 + 0.03
    return m, worst, SAFETY * worst


def slat_model(ws=0.12, st=0.018, x_start=-0.04, x_end=0.78, x0=0.38):
    """Gravity torque about the end pivot of layout C at level. Returns dict with masses and torques."""
    m_slat = RHO_PLY * (x_end - x_start) * ws * st
    m_cross = RHO_PLY * 0.048 * 0.024 * 0.24
    m_clevis = 0.06
    m_small = 0.10                                   # pads, pegs
    parts = [("drum incl. beads", M_DRUM, x0), ("slat", m_slat, (x_start + x_end) / 2),
             ("clevis parts", m_clevis, 0.76), ("pads and pegs", m_small, x0), ("cross batten, pivot blocks", m_cross + 0.2, 0.0)]
    t_static = sum(m * x for _, m, x in parts) * g
    t_beads = M_BEADS * (x0 + 0.335 - x0) * g        # all beads moved from the centre to the free-end rim
    t_fric, t_acc = 0.03, 0.08
    worst = t_static + t_beads + t_fric + t_acc
    return dict(parts=parts, m_total=sum(m for _, m, _ in parts), static=t_static, beads=t_beads, worst=worst,
                design=SAFETY * worst)


def report():
    out = []
    m, worst, design = centre_pivot()
    out.append(f"A/B centre pivot: tilting mass {m:.2f} kg, worst-case torque sum {worst:.2f} Nm, design {design:.2f} Nm")
    F = design / 0.40
    T = F * LEAD / (2 * math.pi * ETA_SCREW)
    out.append(f"A screw: pin force {F:.1f} N, motor torque {T:.3f} Nm, hold@0.6A {T_HOLD_06:.3f} Nm -> margin {T_HOLD_06 / T:.1f}x")
    for d in (0.0113,):
        r = d / 2
        Fb = design / 0.29
        Tb = Fb * r
        wmot = OMEGA_STORM * 0.29 / r
        out.append(f"B string spool d_eff={d * 1000:.1f} mm: line force {Fb:.1f} N, spool torque {Tb:.3f} Nm, margin@0.6A {T_HOLD_06 / Tb:.1f}x, "
                   f"line speed {OMEGA_STORM * 290:.1f} mm/s, {wmot * 60 / 2 / math.pi:.0f} rpm, "
                   f"resolution {math.pi * d / 1600 * 1000:.4f} mm/microstep = {math.degrees(math.pi * d / 1600 / 0.29):.4f} deg at the board")
    out.append(f"B unpowered: worst disturbing torque {worst:.2f} Nm -> {worst / 0.29:.1f} N at the line; "
               f"cogging gives only {COGGING / 0.00565:.1f} N at d_eff 11.3 -> the board settles on a hard stop when power is off")

    # ---------------- C: single slat on an end pivot, lead screw at the free end
    c = slat_model()
    out.append("")
    out.append("C slat on an end pivot (working assumptions: slat 820 x 120 x 18, drum centre 380 mm from the pivot)")
    for name, mm, x in c["parts"]:
        out.append(f"   {name:28s} {mm:5.2f} kg at {x * 1000:4.0f} mm -> {mm * x * g:5.2f} Nm")
    out.append(f"   tilting mass {c['m_total']:.2f} kg (A: {m:.2f} kg), static torque {c['static']:.2f} Nm, beads at the free-end rim +{c['beads']:.2f} Nm, "
               f"worst case {c['worst']:.2f} Nm, design (x{SAFETY}) {c['design']:.2f} Nm")
    for lever in (0.40, 0.55, 0.76):
        F = c["design"] / lever
        Tm = F * LEAD / (2 * math.pi * ETA_SCREW)
        w = V_MAX / lever
        amp = math.degrees(w * 4.0 / (2 * math.pi))
        out.append(f"   screw at lever {lever:.2f} m: pin force {F:4.1f} N, motor torque {Tm:.3f} Nm, margin@0.6A {T_HOLD_06 / Tm:.1f}x, @1.0A {T_HOLD_10 / Tm:.1f}x, "
                   f"worst case without safety factor margin@0.6A {T_HOLD_06 / (Tm / SAFETY):.1f}x; "
                   f"at the {V_MAX * 1000:.0f} mm/s limit: {V_MAX / (LEAD) * 60:.0f} rpm, max {w:.3f} rad/s = amplitude {amp:.1f} deg at a 4 s period; "
                   f"storm rate {OMEGA_STORM:.3f} rad/s would need {OMEGA_STORM * lever * 1000:.0f} mm/s = {OMEGA_STORM * lever / LEAD * 60:.0f} rpm")
    lever = 0.76
    F = c["design"] / lever
    for share in (0.5, 0.7):
        Fa = share * c["static"] / lever
        Fm = (c["design"] - share * c["static"]) / lever
        Tm = Fm * LEAD / (2 * math.pi * ETA_SCREW)
        out.append(f"   optional helper spring carrying {share * 100:.0f}% of the static torque: {Fa:.1f} N at the free end; motor then sees {Fm:.1f} N, "
                   f"{Tm:.3f} Nm, margin@0.6A {T_HOLD_06 / Tm:.1f}x (not modelled, not recommended)")
    out.append(f"   unpowered: back-drive torque at the screw {F * LEAD / (2 * math.pi) * ETA_SCREW:.4f} Nm vs cogging {COGGING} Nm -> holds, like A")
    out.append(f"   travel at the pin for +-5 deg: +-{lever * 1000 * math.sin(math.radians(5)):.0f} mm "
               f"(= {2 * lever * 1000 * math.sin(math.radians(5)):.0f} mm, T8 screw 250 mm is enough); resolution {LEAD / 1600 * 1000:.4f} mm/microstep "
               f"= {math.degrees(LEAD / 1600 / lever):.5f} deg")

    # stability: lateral centre of gravity of drum + beads against the slat width
    out.append("   lateral stability (drum rests on two pads at the ends of the slat; it tips when the centre of gravity leaves the pad width):")
    for ry in (0.10, 0.20, 0.30, 0.33):
        off = M_BEADS * ry / M_DRUM
        out.append(f"      all 250 g of beads at {ry * 1000:.0f} mm sideways from the drum centre -> centre of gravity {off * 1000:.0f} mm off the slat axis "
                   f"-> pad width at least {2 * off * 1000:.0f} mm (without margin)")
    out.append("      the real support is the pad width, slat width minus 20 mm (pads stop 10 mm from each edge); a 250 g clump is tolerated up to:")
    for w in (120, 150, 200):
        half = (w - 20) / 2000.0
        out.append(f"      slat {w} mm (pads {w - 20} mm): {half * M_DRUM / M_BEADS * 1000:.0f} mm sideways from the drum centre (rim at 350 mm)")
    out.append(f"   friction needed along the slope at 5 deg: mu >= {math.tan(math.radians(5)):.2f} (rubber pads: 0.5 or more)")

    # ---------------- superseded first bellows idea
    out.append("")
    out.append("Superseded C (full board on an edge hinge, hinge x=-345, far-edge lever 0.715 m): numbers kept for the record")
    mtot = M_BOARD + 0.57 + M_SMALL + M_DRUM
    tg = mtot * g * 0.345 + M_BEADS * g * 0.05
    out.append(f"   tilting mass {mtot:.2f} kg, gravity torque about the hinge about {tg:.1f} Nm (12 to 13.6 Nm with bead positions), "
               f"{tg / 0.715:.0f} N at the far edge; string spool d_eff 11.3 mm needs {tg / 0.715 * 0.00565:.3f} Nm "
               f"(margin@0.6A {T_HOLD_06 / (tg / 0.715 * 0.00565):.1f}x) without a lifting aid")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
