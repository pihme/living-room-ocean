#!/usr/bin/env python3
"""Drive sizing for the three layouts in docs/ (plain Python, no dependencies).

A  board on a centre pivot + lead screw          (docs/variant-a-board-screw.md)
B  board on a centre pivot + string loop         (docs/variant-b-board-string.md)
C  single slat on an end pivot + lead screw      (docs/variant-c-slat-bellows.md)
D  single slat on an end pivot + string winch, 2:1 movable pulley (docs/variant-d-slat-string.md)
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


def slat_model(ws=0.12, st=0.018, x_start=-0.04, x_end=0.78, x0=0.38, m_drive=0.06, x_drive=0.76, drive_name="clevis parts"):
    """Gravity torque about the end pivot of layout C at level. Returns dict with masses and torques."""
    m_slat = RHO_PLY * (x_end - x_start) * ws * st
    m_cross = RHO_PLY * 0.048 * 0.024 * 0.24
    m_clevis = m_drive
    m_small = 0.10                                   # pads, pegs
    parts = [("drum incl. beads", M_DRUM, x0), ("slat", m_slat, (x_start + x_end) / 2),
             (drive_name, m_clevis, x_drive), ("pads and pegs", m_small, x0), ("cross batten, pivot blocks", m_cross + 0.2, 0.0)]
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

    # ---------------- D: single slat on an end pivot, string winch, 2:1 movable pulley on the slat, fixed idler on a portal
    out.append("")
    # lowered layout: the base plate is the lower stop (free end X = 780 lands on a 3 mm felt pad at -5 deg) and the whole string layout moves down
    ZA_D = round(3.0 + 780.0 * math.sin(math.radians(5.0)) - 39.0 * math.cos(math.radians(5.0)) + 0.05, 1)
    H_D = ZA_D + 240.0
    out.append(f"D slat on an end pivot (axle {ZA_D:.1f} mm above the base, the base is the lower stop), 2:1 string: spool on the base -> fixed idler on the portal arm "
               f"(H = {H_D:.1f} mm) -> movable pulley on the slat (x = 766 mm) -> dead-end eye under the arm (x = 760 mm)")
    z_under = ZA_D + 39.0
    out.append(f"   heights at level: axle {ZA_D:.1f} mm, slat underside {z_under:.1f} mm, slat top {z_under + 18:.1f} mm, drum top {z_under + 18 + 8 + 65:.1f} mm, "
               f"portal top {H_D + 36:.1f} mm (before: 180 / 219 / 237 / 310 / 456); at +5 deg the drum top rises to "
               f"{ZA_D + 700 * math.sin(math.radians(5)) + 130 * math.cos(math.radians(5)):.0f} mm")
    LA = 0.766                                       # lever of the movable pulley axle
    dd = slat_model(m_drive=0.035, x_drive=LA, drive_name="movable pulley, bracket, bolt, line")
    for name, mm, x in dd["parts"]:
        out.append(f"   {name:28s} {mm:5.2f} kg at {x * 1000:4.0f} mm -> {mm * x * g:5.2f} Nm")
    out.append(f"   tilting mass {dd['m_total']:.2f} kg, static torque {dd['static']:.2f} Nm, beads at the free-end rim +{dd['beads']:.2f} Nm, "
               f"worst case {dd['worst']:.2f} Nm, design (x{SAFETY}) {dd['design']:.2f} Nm")
    # real 2:1 geometry. Pulley axle 71 mm above the axle line at level (slat top 57 + 14), effective radius 5.65 mm.
    ZA, H, XI, XA = ZA_D, H_D, 790.0, 760.0
    ZAE = H + 3.5
    XP, ZP, RE = 766.0, 71.0, 5.65
    best = None
    for tdeg in (-5, 0, 5):
        t = math.radians(tdeg)
        cx = XP * math.cos(t) - ZP * math.sin(t)
        cz = ZA + XP * math.sin(t) + ZP * math.cos(t)
        tlx, tlz = cx - RE * math.cos(t), cz - RE * math.sin(t)       # left tangent (dead-end side)
        trx, trz = cx + RE * math.cos(t), cz + RE * math.sin(t)       # right tangent (idler side)
        uL = (XA - tlx, ZAE - tlz)
        uR = (XI - RE - trx, H - trz)
        nL, nR = math.hypot(*uL), math.hypot(*uR)
        uL = (uL[0] / nL, uL[1] / nL)
        uR = (uR[0] / nR, uR[1] / nR)
        Fx, Fz = uL[0] + uR[0], uL[1] + uR[1]                         # pull on the pulley per N of line tension
        torque = cx * Fz - (cz - ZA) * Fx                              # N m... mm*N -> /1000 below
        per_N = torque / 1000.0                                         # Nm per N of line tension
        aL = math.degrees(math.atan2(XA - tlx, ZAE - tlz))
        aR = math.degrees(math.atan2(XI - RE - trx, H - trz))
        out.append(f"   2:1 at {tdeg:+d} deg: pulley axle x={cx:.0f} z={cz:.0f}; left leg {nL:.0f} mm at {aL:+.1f} deg, right leg {nR:.0f} mm at {aR:+.1f} deg from vertical; "
                   f"{per_N:.3f} Nm about the axle per N of line tension (ideal 2 x {LA:.3f} = {2 * LA:.3f})")
        best = per_N if best is None else min(best, per_N)
    r = 0.00565
    T_des = dd["design"] / best
    out.append(f"   2:1 design line tension {T_des:.1f} N (worst tilt), ideal 2:1 {dd['design'] / (2 * LA):.1f} N, geometry factor {T_des * 2 * LA / dd['design']:.3f}")
    # I about the pivot (estimate): drum, slat, pads, pulley assembly
    I = M_DRUM * 0.38 ** 2 + 0.8 * (0.82 ** 2 / 12 + 0.37 ** 2) + 0.10 * 0.38 ** 2 + 0.035 * LA ** 2
    out.append(f"   inertia about the pivot about {I:.2f} kg m2 (estimate)")
    travel = 2 * LA * math.sin(math.radians(5))
    # 1:1 comparison (the first layout of D, an eye on the slat; no longer modelled) and helper-spring options
    ZA, H, XT = ZA_D, H_D, 784.35
    worst_angle = 0.0
    for tdeg in (-5, 0, 5):
        t = math.radians(tdeg)
        ex = 768 * math.cos(t) - 64 * math.sin(t)
        ez = ZA + 768 * math.sin(t) + 64 * math.cos(t)
        worst_angle = max(worst_angle, abs(math.degrees(math.atan2(XT - ex, H - ez))))
    k_ang = 1 / math.cos(math.radians(worst_angle))
    rows = [("2:1 movable pulley (DEFAULT, modelled)", 2, 0.0, T_des),
            ("1:1 direct, eye on the slat (first D layout, for comparison)", 1, 0.0, None),
            ("1:1 with a helper spring carrying 50% of the static torque (not recommended)", 1, 0.5, None),
            ("1:1 with a helper spring carrying 70% of the static torque (not recommended)", 1, 0.7, None)]
    for label, ratio, share, Tl in rows:
        if Tl is None:
            Tl = (dd["design"] - share * dd["static"]) / 0.768 * k_ang
        Ts = Tl * r
        turns = travel * ratio / (math.pi * 2 * r)
        v_line = V_MAX * ratio
        rpm = v_line / r * 60 / (2 * math.pi)
        storm = OMEGA_STORM * LA * ratio
        out.append(f"   {label}: force on the line {Tl:.1f} N, spool torque {Ts:.3f} Nm, margin@0.6A {T_HOLD_06 / Ts:.1f}x, @1.0A {T_HOLD_10 / Ts:.1f}x, "
                   f"worst case without safety factor margin@0.6A {T_HOLD_06 / (Ts / SAFETY):.1f}x; line travel {travel * ratio * 1000:.0f} mm = {turns:.1f} turns; "
                   f"at {V_MAX * 1000:.0f} mm/s at the slat: {rpm:.0f} rpm, {rpm / 60 * 1600:.0f} microsteps/s at 1/8; storm rate needs {storm * 1000:.0f} mm/s of line = "
                   f"{storm / r * 60 / (2 * math.pi):.0f} rpm, {storm / r / (2 * math.pi) * 1600:.0f} microsteps/s")
    amp = math.degrees(V_MAX / LA * 4 / (2 * math.pi))
    out.append(f"   at the {V_MAX * 1000:.0f} mm/s working limit at the slat (203 rpm at 2:1): amplitude {amp:.1f} deg at a 4 s period (like C); "
               f"the storm rate needs {OMEGA_STORM * LA * 2 / r * 60 / (2 * math.pi):.0f} rpm at 2:1 ({OMEGA_STORM * LA / r * 60 / (2 * math.pi):.0f} at 1:1)")
    Fs = dd["static"] / LA                           # static pull at the slat axle
    out.append(f"   static pull of the slat {Fs:.1f} N, i.e. line tension {Fs / 2:.1f} N at 2:1; resolution {math.pi * 2 * r / 1600 * 1000:.4f} mm of line per microstep = "
               f"{math.degrees(math.pi * 2 * r / 1600 / (2 * LA)):.4f} deg at the slat (2:1)")
    f_cog = COGGING / r
    I_ROTOR = 5.4e-6                                 # kg m2, NEMA 17 40 mm rotor (estimate)
    t_min = dd["static"] - M_BEADS * g * 0.35
    for ratio in (1, 2):
        i_refl = I_ROTOR * (ratio * LA / r) ** 2
        net = (Fs - ratio * f_cog) * LA
        w = math.sqrt(max(0.0, 2 * net * math.radians(10) / (I + i_refl)))
        v_end = w * 0.780                                  # free end of the slat (X = 780)
        v_line = ratio * w * LA                            # line speed (the movable pulley moves w * LA)
        t_fall = 2 * 2 * 0.780 * math.sin(math.radians(5)) / v_end if v_end > 0 else float("inf")
        out.append(f"   unpowered at {ratio}:1: cogging holds {ratio * f_cog:.1f} N at the slat against {Fs:.1f} N static ({t_min / LA:.1f} N with the beads at the pivot-side rim); "
                   f"rotor inertia reflected to the pivot {i_refl:.2f} kg m2; if it falls from +5 deg the free end lands on the felt on the base at about {v_end:.2f} m/s, "
                   f"the line runs at about {v_line:.2f} m/s, the fall takes about {t_fall:.1f} s (rough estimate: cogging treated as a constant counter-force, constant acceleration); "
                   f"stopping in 1.5 mm of felt would be about {v_end ** 2 / (2 * 0.0015) / g:.0f} g (very rough)")
    Fstall = T_HOLD_06 / r
    out.append(f"   stall against the upper stop at 0.6 A: {Fstall:.0f} N on the line = {2 * Fstall:.0f} N at the slat = {2 * Fstall * LA:.0f} Nm about the pivot "
               f"(2:1; C screw: 25 Nm); at 1.0 A {T_HOLD_10 / r:.0f} N on the line = {2 * T_HOLD_10 / r * LA:.0f} Nm")
    out.append(f"   portal arm load (design, 2:1): dead end {T_des:.0f} N and idler {2 * T_des:.0f} N downwards, 90 and 60 mm from the post face: "
               f"{T_des * 0.09 + 2 * T_des * 0.06:.1f} Nm at the post joint; at a stall (0.6 A) {Fstall * 0.09 + 2 * Fstall * 0.06:.1f} Nm; top of the arm {H_D + 36:.0f} mm above the base")
    out.append(f"   line stays taut: gravity torque {t_min:.1f} Nm even with all beads at the pivot-side rim, {t_min / I:.0f} rad/s2 free-fall acceleration of the slat")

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
