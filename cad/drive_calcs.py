#!/usr/bin/env python3
"""Drive sizing for the four layouts discussed in docs/concept.md (plain Python, no dependencies).

A  centre pivot + lead screw        (concept v2)
B  centre pivot + string (two legs on one spool, capstan wrap)
C  edge hinge + single string (winch lifts, gravity lowers, counter-spring optional)
D  edge hinge + lead screw (calculated only, not modelled)

All numbers are estimates for a first design; they are meant to rank the options, not to certify them.
"""
import math

g = 9.81
M_BOARD, M_SMALL, M_DRUM, M_BEADS = 1.85, 0.20, 0.902, 0.25     # kg  (beads: design value)
M_FRAME_A, M_FRAME_C = 0.56, 0.57                                  # kg  battens under the board
ETA_SCREW = 0.3
LEAD = 0.008
# NEMA 17 0.4 Nm @ 1.7 A, scaled linearly to the chosen RMS current (rule of thumb, ignores speed roll-off)
T_HOLD_06 = 0.4 * 0.6 / 1.7
T_HOLD_10 = 0.4 * 1.0 / 1.7
CAGGING = 0.022
OMEGA_STORM = 0.058 / 0.400            # rad/s: 58 mm/s at the 400 mm pin of layout A


def centre_pivot():
    m = M_BOARD + M_FRAME_A + M_SMALL + M_DRUM
    worst = 0.74 + 3.5 * g * 0.007 + 3.5 * g * 0.048 * math.sin(math.radians(12)) + 0.03 + 0.03
    return m, worst, 1.8 * worst


def edge_hinge(phi_deg, hinge_x=-345.0, cog_h=0.060, bead_x=None):
    """Gravity torque about the hinge (Nm) at board angle phi (drive side up).
    bead_x: bead position in board coordinates (m), default: beads at the hinge side rim."""
    m = M_BOARD + M_FRAME_C + M_SMALL + M_DRUM
    phi = math.radians(phi_deg)
    d = (0.0 - hinge_x / 1000.0)          # board centre to hinge, m
    bx = -0.30 if bead_x is None else bead_x
    mom = m * g * (d * math.cos(phi) - cog_h * math.sin(phi))
    mom += M_BEADS * g * ((bx - hinge_x / 1000.0) * math.cos(phi) - cog_h * math.sin(phi))
    return mom


def report():
    out = []
    m, worst, design = centre_pivot()
    out.append(f"A/B centre pivot: tilting mass {m:.2f} kg, worst-case torque sum {worst:.2f} Nm, design {design:.2f} Nm")
    # --- A: screw at lever 0.40 m
    F = design / 0.40
    T = F * LEAD / (2 * math.pi * ETA_SCREW)
    out.append(f"A screw: pin force {F:.1f} N, motor torque {T:.3f} Nm, hold@0.6A {T_HOLD_06:.3f} Nm -> margin {T_HOLD_06 / T:.1f}x")
    # --- B: string, anchors at +-0.29 m, GT2-16T pulley as spool (effective line diameter 11.3 mm incl. line)
    for d in (0.0113, 0.008):
        r = d / 2
        Fb = design / 0.29
        Tb = Fb * r
        wmot = OMEGA_STORM * 0.29 / r                      # rad/s
        out.append(f"B string spool d={d * 1000:.0f} mm: line force {Fb:.1f} N, spool torque {Tb:.3f} Nm "
                   f"(worst-case {worst / 0.29 * r:.3f}), margin@0.6A {T_HOLD_06 / Tb:.1f}x, "
                   f"line speed {OMEGA_STORM * 290:.1f} mm/s, {wmot * 60 / 2 / math.pi:.0f} rpm, "
                   f"{wmot / 2 / math.pi * 1600:.0f} microsteps/s @1/8, resolution {math.pi * d / 1600 * 1000:.4f} mm/microstep "
                   f"= {math.degrees(math.pi * d / 1600 / 0.29):.4f} deg at the board")
    # --- C/D: edge hinge
    out.append("C/D edge hinge (hinge x=-345, far-edge anchor lever 0.715 m, centre of gravity 60 mm above the hinge axis)")
    lev = 0.715
    for phi in (-4, 0, 4, 8, 10):
        for bead in (-0.30, 0.0, 0.30):
            mom = edge_hinge(phi, bead_x=bead)
            out.append(f"   phi={phi:+3d} deg beads at {bead:+.2f} m: gravity torque {mom:5.2f} Nm -> lift force at far edge {mom / lev:5.1f} N")
    mom_max = max(edge_hinge(p, bead_x=b) for p in (-4, 0, 8) for b in (-0.3, 0.0, 0.3))
    out.append(f"   max gravity torque {mom_max:.1f} Nm -> {mom_max / lev:.1f} N at the far edge")
    for d in (0.0113, 0.008):
        r = d / 2
        out.append(f"   C string spool d={d * 1000:.0f} mm, no spring: spool torque {mom_max / lev * r:.3f} Nm, margin@0.6A {T_HOLD_06 / (mom_max / lev * r):.2f}x, @1.0A {T_HOLD_10 / (mom_max / lev * r):.2f}x")
    # counter-assist under the far edge, pushing UP: F = F0 - k*dz (a compression element relaxes as the edge rises)
    # the string must keep pulling (>= 2 N), so the assist may not exceed gravity minus 2 N anywhere.
    r = 0.00565
    for name, F0, k in (("gas strut, nearly constant", 13.0, 0.01), ("long soft spring", 13.0, 0.03)):
        lo, hi = 1e9, -1e9
        for phi in (-4, -2, 0, 2, 4, 6, 8, 10):
            dz = lev * 1000 * math.sin(math.radians(phi))
            Fs = F0 - k * dz
            for bead in (-0.30, 0.0, 0.30):
                Fl = edge_hinge(phi, bead_x=bead) / lev - Fs
                lo, hi = min(lo, Fl), max(hi, Fl)
        out.append(f"   with counter-assist {name} (F0={F0} N at level, k={k} N/mm): string force between {lo:.1f} and {hi:.1f} N "
                   f"-> spool torque {hi * r:.3f} Nm (GT2-16T, d_eff 11.3), margin@0.6A {T_HOLD_06 / (hi * r):.1f}x")
    counter_mass = max(edge_hinge(p, bead_x=b) for p in (-4, 0, 8) for b in (-0.3, 0.0, 0.3)) / 0.715 / g
    out.append(f"   counterweight alternative: about {counter_mass * 0.7:.1f}-{counter_mass:.1f} kg hanging from a second line at the far edge "
               f"(it must hang from a second line or sit on a tail arm behind the hinge; this is a see-saw again, with extra mass)")
    # speed: same angular rate as the storm in A
    v = OMEGA_STORM * lev
    for d in (0.0113,):
        out.append(f"   line speed at far edge {v * 1000:.0f} mm/s -> {v / (math.pi * d) * 60:.0f} rpm, {v / (math.pi * d) * 1600:.0f} microsteps/s @1/8")
    # travel
    out.append(f"   travel of the far edge for -4..+10 deg: {lev * 1000 * (math.sin(math.radians(10)) + math.sin(math.radians(4))):.0f} mm "
               f"(= {lev * (math.sin(math.radians(10)) + math.sin(math.radians(4))) / (math.pi * 0.0113):.1f} spool turns at d_eff 11.3)")
    # D: screw at the far edge, lever 0.785 (screw 440 outboard, hinge -345)
    leverD = 0.785
    FD = mom_max / leverD
    TD = FD * LEAD / (2 * math.pi * ETA_SCREW)
    out.append(f"D screw at lever {leverD} m: push force {FD:.1f} N (no spring), motor torque {TD:.3f} Nm, margin@0.6A {T_HOLD_06 / TD:.1f}x; "
               f"back-drive torque {FD * LEAD / (2 * math.pi) * 0.3:.4f} Nm vs cogging {CAGGING} Nm")
    # unpowered holding of B (top-heavy board is not self-centring)
    topheavy = 3.5 * g * 0.048 * math.sin(math.radians(12))
    out.append(f"B unpowered: worst disturbing torque {worst:.2f} Nm -> {worst / 0.29:.1f} N at the line; "
               f"motor cogging gives only {CAGGING / 0.00565:.1f} N at d_eff 11.3 -> the board settles on the hard stop when power is off")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
