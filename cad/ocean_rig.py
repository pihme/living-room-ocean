#!/usr/bin/env python3
"""Parametric 3D assembly of the Living Room Ocean rig (concept v2, see docs/concept.md).

Coordinate system (mm): X = long axis of the S2 batten (drive side is +X),
Y = along the pivot axis, Z = up, origin on the base plate top at the pivot axis.

The board group tilts about the pivot axis (Y direction, 190 mm above the base).
Positive tilt = drive side (+X) goes UP, as in docs/img/01-side-view.svg.

Variants (docs/concept.md, section 10):
    A  centre pivot + T8 lead screw (the proposal)            tilt range +-12 deg
    B  centre pivot + closed string loop on a GT2 spool       tilt range +-12 deg
    C  edge hinge ("bellows") + single string winch           tilt range -4.5 .. +10.5 deg

Usage (inside a Python environment with `cadquery`, `trimesh`, `numpy`):
    python cad/ocean_rig.py                          # variant A, level, writes cad/export/A/
    python cad/ocean_rig.py --variant B --tilt 10    # string loop, tilted +10 deg
    python cad/ocean_rig.py --variant C --tilt 8
    python cad/ocean_rig.py --variant A --check      # clash check over the tilt range
"""
import argparse
import json
import math
import os
import sys

import cadquery as cq
from cadquery import Vector

# --------------------------------------------------------------------------
# Parameters (all lengths in mm). Values come from docs/concept.md.
# --------------------------------------------------------------------------
P = dict(
    tilt_deg=0.0,            # board tilt, + = drive side up
    ZA=190.0,                # pivot axis height above base top
    LP=400.0,                # lever arm: axis to cross pin
    LS=440.0,                # lead screw axis X
    base=(-320, 500, -180, 180, -12, 0),
    upright_y=150.0, upright_w=48.0, upright_t=24.0, upright_h=200.0,
    rod_d=8.0, rod_len=330.0,
    collar_d=16.0, collar_w=10.0, collar_y=133.0,
    kp08_y=72.0,
    batten_w=48.0, batten_t=24.0,
    s2=(-300, 420), s1=(24, 120), s3_y=250.0, s3_half_len=280.0,
    board=740.0, board_t=8.0,
    mat_d=700.0, mat_t=2.0,
    drum_d=700.0, drum_h=65.0,
    stop_x=290.0, stop_h=143.0, felt_t=3.0,
    clevis_x=(370, 430), clevis_cap_x=(370, 415), clevis_plate_y=(15.5, 23.5),
    slot_len=35.0, slot_w=7.0, slot_dz=-5.0,
    carriage_y=14.5, nut_flange_d=22.0, nut_flange_t=4.0, nut_body_d=10.0,
    screw_d=8.0, screw_len=250.0, screw_z0=66.0,
    coupler_d=19.0, coupler_z=(53.0, 78.0),
    motor=42.0, motor_h=40.0, motor_z0=5.0,
    mount_plate=(380, 500, -45, 45, 45, 53),
)

# colors (r, g, b)
COL = dict(
    wood=(0.84, 0.66, 0.38), plywood=(0.93, 0.80, 0.55), base=(0.76, 0.58, 0.33),
    steel=(0.72, 0.75, 0.79), dark=(0.13, 0.15, 0.18), brass=(0.85, 0.65, 0.18),
    carriage=(0.96, 0.52, 0.28), clevis=(0.97, 0.90, 0.72), rubber=(0.10, 0.10, 0.10),
    felt=(0.25, 0.25, 0.28), drum=(0.55, 0.36, 0.18), skin=(0.94, 0.89, 0.76),
    blue=(0.12, 0.31, 0.82), green=(0.20, 0.62, 0.35), orange=(0.93, 0.55, 0.15),
    pin=(0.30, 0.30, 0.32), coupler=(0.45, 0.50, 0.56), motor=(0.20, 0.22, 0.26),
    collar=(0.55, 0.60, 0.66), line=(0.80, 0.95, 0.10),
)


# --------------------------------------------------------------------------
# Small geometry helpers
# --------------------------------------------------------------------------
def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, Vector(x0, y0, z0))


def cyl(axis, c1, c2, r, a0, a1):
    """Cylinder of radius r along `axis` ('x','y','z') from a0 to a1, centred at (c1, c2)
    in the two other axes (x:(y,z), y:(x,z), z:(x,y))."""
    if axis == "x":
        pnt, d = Vector(a0, c1, c2), Vector(1, 0, 0)
    elif axis == "y":
        pnt, d = Vector(c1, a0, c2), Vector(0, 1, 0)
    else:
        pnt, d = Vector(c1, c2, a0), Vector(0, 0, 1)
    return cq.Solid.makeCylinder(r, a1 - a0, pnt, d)


def fuse(*shapes):
    r = shapes[0]
    for s in shapes[1:]:
        r = r.fuse(s)
    return r.clean()


class Part:
    def __init__(self, pid, label, shape, color, group):
        self.pid, self.label, self.shape, self.color, self.group = pid, label, shape, color, group


# --------------------------------------------------------------------------
# Model
# --------------------------------------------------------------------------
def pin_height(p, tilt):
    """World Z of the cross pin so that it sits on the slot centre line for a given tilt."""
    t = math.radians(tilt)
    return p["ZA"] + (p["LP"] * math.sin(t) + p["slot_dz"]) / math.cos(t)


VARIANTS = {
    "A": "centre pivot + lead screw (concept v2)",
    "B": "centre pivot + string (two legs on one spool, sensorless homing)",
    "C": "edge hinge + single string (winch lifts, gravity lowers, counter-spring)",
}


def build(tilt_deg=0.0, variant="A", **over):
    """Return the list of parts of one design variant at a given board tilt (degrees)."""
    if variant == "C":
        return build_edge_string(tilt_deg, **over)
    return build_centre(tilt_deg, drive="screw" if variant == "A" else "string", **over)


def build_centre(tilt_deg=0.0, drive="screw", **over):
    p = dict(P)
    p.update(over)
    ZA, LP, LS = p["ZA"], p["LP"], p["LS"]
    string = drive == "string"
    parts = []

    def add(pid, label, shape, color, group):
        parts.append(Part(pid, label, shape, COL[color] if isinstance(color, str) else color, group))

    # ---- fixed group ----------------------------------------------------
    bx0, bx1, by0, by1, bz0, bz1 = p["base"]
    add("base_plate", "Base plate 820 x 360 x 12 (plywood)", box(bx0, bx1, by0, by1, bz0, bz1), "base", "fixed")
    for i, (fx, fy) in enumerate([(-300, -160), (-300, 160), (480, -160), (480, 160)], 1):
        add(f"rubber_foot_{i}", "Rubber foot", cyl("z", fx, fy, 15, -16, -12), "rubber", "fixed")

    uw, ut, uh = p["upright_w"], p["upright_t"], p["upright_h"]
    for i, sy in enumerate((p["upright_y"], -p["upright_y"]), 1):
        u = box(-uw / 2, uw / 2, sy - ut / 2, sy + ut / 2, 0, uh)
        u = u.cut(cyl("y", 0, ZA, p["rod_d"] / 2 + 0.1, sy - ut, sy + ut))
        add(f"upright_{i}", "Upright 48 x 24 x 200 (batten)", u, "wood", "fixed")

    rl = p["rod_len"]
    add("pivot_rod", "Pivot rod, 8 mm steel, 330 mm", cyl("y", 0, ZA, p["rod_d"] / 2, -rl / 2, rl / 2), "steel", "fixed")
    cw = p["collar_w"]
    for i, sy in enumerate((p["collar_y"], -p["collar_y"]), 1):
        c = cyl("y", 0, ZA, p["collar_d"] / 2, sy - cw / 2, sy + cw / 2).cut(
            cyl("y", 0, ZA, p["rod_d"] / 2, sy - cw, sy + cw))
        c = c.cut(cyl("y", 0, ZA, p["rod_d"] / 2 - 0.0, sy - cw, sy + cw))
        add(f"shaft_collar_{i}", "Shaft collar 8 mm", c, "collar", "fixed")

    if not string:
        sx = p["stop_x"]
        for i, x in enumerate((sx, -sx), 1):
            add(f"hard_stop_{i}", "Hard stop block 143 mm", box(x - 12, x + 12, -24, 24, 0, p["stop_h"]), "wood", "fixed")
            add(f"felt_pad_{i}", "Felt pad", box(x - 12, x + 12, -24, 24, p["stop_h"], p["stop_h"] + p["felt_t"]), "felt", "fixed")
            ex0, ex1 = (x - 26, x - 12) if x > 0 else (x + 12, x + 26)
            add(f"endstop_module_{i}", "Endstop module", box(ex0, ex1, -9, 9, 118, 134), "dark", "fixed")
    else:
        # string variant: padded hard stops under the S3 stiffeners (sensorless homing pushes against them).
        # S3 underside at x = 270 touches a 150 mm stop at about 11.7 deg tilt.
        for i, (x, y) in enumerate([(270, 250), (-270, 250), (270, -250), (-270, -250)], 1):
            add(f"hard_stop_{i}", "Hard stop block 147 mm", box(x - 12, x + 12, y - 24, y + 24, 0, 147), "wood", "fixed")
            add(f"felt_pad_{i}", "Felt pad", box(x - 12, x + 12, y - 24, y + 24, 147, 150), "felt", "fixed")

    # drive module
    if not string:
        mp = p["mount_plate"]
        plate = box(*mp).cut(cyl("z", LS, 0, 11.2, 40, 60))
        add("motor_mount_plate", "Motor mount plate", plate, "plywood", "fixed")
        for i, x0 in enumerate((LS - 48, LS + 30), 1):
            add(f"rubber_damper_{i}", "Rubber damper", box(x0, x0 + 18, -35, 35, 0, 45), "rubber", "fixed")
        m, mh, mz = p["motor"], p["motor_h"], p["motor_z0"]
        mz1 = mz + mh
        motor = fuse(box(LS - m / 2, LS + m / 2, -m / 2, m / 2, mz, mz1),
                     cyl("z", LS, 0, 11, mz1, mz1 + 2),
                     cyl("z", LS, 0, 2.5, mz1, 65.0))
        add("nema17_motor", "NEMA 17 stepper motor 42 x 42 x 40", motor, "motor", "fixed")
        c0, c1 = p["coupler_z"]
        coupler = cyl("z", LS, 0, p["coupler_d"] / 2, c0, c1)
        coupler = coupler.cut(cyl("z", LS, 0, 2.6, c0 - 1, c0 + 12.5)).cut(cyl("z", LS, 0, 4.1, c0 + 12.5, c1 + 1))
        add("flexible_coupler", "Flexible coupler 5 to 8 mm", coupler, "coupler", "fixed")
        z0 = p["screw_z0"]
        add("t8_lead_screw", "T8 lead screw, 250 mm, lead 8", cyl("z", LS, 0, p["screw_d"] / 2, z0, z0 + p["screw_len"]), "steel", "fixed")

    else:
        add_string_drive(add, p, tilt_deg)

    add("electronics_box", "Electronics box (placeholder: ESP32, TMC2209, breadboard)",
        box(150, 370, -160, -50, 0, 40), "blue", "fixed")
    add("power_box", "Power box (placeholder: PD adapter, buck, DC jack)",
        box(150, 370, 60, 160, 0, 40), "orange", "fixed")

    # ---- tilting group (board, frame, drum) -----------------------------
    bw, bt = p["batten_w"], p["batten_t"]
    zf0, zf1 = ZA + 15, ZA + 15 + bt          # batten underside / top = 205 / 229
    s2x0, s2x1 = p["s2"]
    tilt = []
    tilt.append(("batten_s2", "S2 batten 48 x 24 x 720", box(s2x0, s2x1, -bw / 2, bw / 2, zf0, zf1), "wood"))
    a0, a1 = p["s1"]
    tilt.append(("batten_s1a", "S1a batten 48 x 24 x 96", box(-bw / 2, bw / 2, a0, a1, zf0, zf1), "wood"))
    tilt.append(("batten_s1b", "S1b batten 48 x 24 x 96", box(-bw / 2, bw / 2, -a1, -a0, zf0, zf1), "wood"))
    h = p["s3_half_len"]
    tilt.append(("batten_s3a", "S3a stiffener 48 x 24 x 560", box(-h, h, p["s3_y"] - bw / 2, p["s3_y"] + bw / 2, zf0, zf1), "wood"))
    tilt.append(("batten_s3b", "S3b stiffener 48 x 24 x 560", box(-h, h, -p["s3_y"] - bw / 2, -p["s3_y"] + bw / 2, zf0, zf1), "wood"))
    # KP08 pillow blocks under S1 (bore along Y, mounting face against the batten underside)
    for i, sy in enumerate((p["kp08_y"], -p["kp08_y"]), 1):
        blk = fuse(box(-27.5, 27.5, sy - 6.5, sy + 6.5, zf0 - 6, zf0),
                   cyl("y", 0, ZA, 14, sy - 6.5, sy + 6.5),
                   box(-14, 14, sy - 6.5, sy + 6.5, ZA, zf0))
        blk = blk.cut(cyl("y", 0, ZA, p["rod_d"] / 2 + 0.1, sy - 10, sy + 10))
        tilt.append((f"kp08_block_{i}", "KP08 pillow block, 8 mm bore", blk, "steel"))
    # board, mat, pegs, drum
    zb0 = zf1
    zb1 = zb0 + p["board_t"]
    hb = p["board"] / 2
    tilt.append(("board", "Board 740 x 740 x 8 (plywood)", box(-hb, hb, -hb, hb, zb0, zb1), "plywood"))
    zm1 = zb1 + p["mat_t"]
    tilt.append(("anti_slip_mat", "Anti-slip rubber mat, 2 mm", cyl("z", 0, 0, p["mat_d"] / 2, zb1, zm1), "rubber"))
    for i, (x0, y0, x1, y1) in enumerate([(352, -15, 370, 15), (-370, -15, -352, 15),
                                           (-15, 352, 15, 370), (-15, -370, 15, -352)], 1):
        tilt.append((f"peg_{i}", "Wooden peg", box(x0, x1, y0, y1, zb1, zb1 + 28), "wood"))
    zd1 = zm1 + p["drum_h"]
    r = p["drum_d"] / 2
    rim = cyl("z", 0, 0, r, zm1, zd1).cut(cyl("z", 0, 0, r - 8, zm1 - 1, zd1 + 1))
    tilt.append(("ocean_drum_rim", "Ocean drum rim (simplified, 700 x 65)", rim, "drum"))
    skins = fuse(cyl("z", 0, 0, r - 8, zm1, zm1 + 1), cyl("z", 0, 0, r - 8, zd1 - 1, zd1))
    tilt.append(("ocean_drum_skins", "Ocean drum skins (top and bottom)", skins, "skin"))

    carr = []
    if not string:
        # clevis (hangs under the S2 end): two plates + cap, 35 x 7 slot
        cx0, cx1 = p["clevis_x"]
        py0, py1 = p["clevis_plate_y"]
        sl, sw = p["slot_len"], p["slot_w"]
        slot_z = ZA + p["slot_dz"]
        slot = fuse(box(LP - sl / 2 + sw / 2, LP + sl / 2 - sw / 2, -40, 40, slot_z - sw / 2, slot_z + sw / 2),
                    cyl("y", LP - sl / 2 + sw / 2, slot_z, sw / 2, -40, 40),
                    cyl("y", LP + sl / 2 - sw / 2, slot_z, sw / 2, -40, 40))
        zc0 = ZA - 30
        zc1 = zf0 - 8
        for i, (a, b) in enumerate([(py0, py1), (-py1, -py0)], 1):
            plate = box(cx0, cx1, a, b, zc0, zc1).cut(slot)
            tilt.append((f"slot_clevis_plate_{i}", "Slot clevis plate (35 x 7 slot)", plate, "clevis"))
        cap0, cap1 = p["clevis_cap_x"]
        tilt.append(("clevis_cap", "Slot clevis cap", box(cap0, cap1, -py1, py1, zc1, zf0), "plywood"))

        # ---- carriage group (moves up and down with the screw nut) ---------
        cy = p["carriage_y"]
        arm = box(LP - 6, LS - 2, -cy, cy, -7, 7)
        blk = box(LS - 16, LS + 16, -cy, cy, -14, 14)
        cb = fuse(arm, blk).cut(cyl("y", LP, 0, 3.1, -30, 30)).cut(cyl("z", LS, 0, 5.1, -20, 20))
        carr.append(("carriage_block", "Carriage block with cross-pin arm", cb, "carriage"))
        pin = fuse(cyl("y", LP, 0, 3.0, -28, 28), cyl("y", LP, 0, 5.5, -32, -28))
        carr.append(("m6_cross_pin", "M6 cross pin (bolt)", pin, "pin"))
        nut = fuse(cyl("z", LS, 0, p["nut_body_d"] / 2, -14, 14),
                   cyl("z", LS, 0, p["nut_flange_d"] / 2, 14, 14 + p["nut_flange_t"]))
        nut = nut.cut(cyl("z", LS, 0, p["screw_d"] / 2 + 0.1, -20, 20))
        carr.append(("brass_flange_nut", "Brass flange nut T8", nut, "brass"))

    # ---- apply the tilt -------------------------------------------------
    ax0, ax1 = Vector(0, 0, ZA), Vector(0, 1, ZA)
    for pid, label, shape, color in tilt:
        s = shape.rotate(ax0, ax1, -tilt_deg) if abs(tilt_deg) > 1e-9 else shape
        add(pid, label, s, color, "tilt")
    zp = pin_height(p, tilt_deg)
    for pid, label, shape, color in carr:
        add(pid, label, shape.translate(Vector(0, 0, zp)), color, "carriage")
    return parts


# --------------------------------------------------------------------------
# String drive pieces (variants B and C)
# --------------------------------------------------------------------------
LINE_R = 0.6            # drawn line radius in mm (the real PE line is 0.3 mm in diameter: exaggerated 4x)
GT2_OD = 11.0           # GT2 16T pulley, outer diameter of the toothed part
R_EFF = GT2_OD / 2 + 0.15


def seg(p1, p2, r=LINE_R):
    a, b = Vector(*p1), Vector(*p2)
    d = b - a
    return cq.Solid.makeCylinder(r, d.Length, a, d.normalized())


def ring_y(x, z, r_out, r_in, y0, y1):
    return cyl("y", x, z, r_out, y0, y1).cut(cyl("y", x, z, r_in, y0 - 1, y1 + 1))


def rot_pt(pt, tilt_deg, ax_x, ax_z):
    """Rotate a point (x, y, z) about the axis through (ax_x, *, ax_z) along Y, + tilt = +X side up."""
    a = math.radians(tilt_deg)
    x, y, z = pt
    dx, dz = x - ax_x, z - ax_z
    return (ax_x + dx * math.cos(a) - dz * math.sin(a), y, ax_z + dx * math.sin(a) + dz * math.cos(a))


def gt2_pulley(x, y_mid, z, width=8.0, bore=5.0):
    """GT2 16T pulley used as spool / idler: toothed hub plus two flanges, axis along Y."""
    y0, y1 = y_mid - width / 2, y_mid + width / 2
    s = fuse(cyl("y", x, z, GT2_OD / 2, y0, y1),
             cyl("y", x, z, 8.0, y0 - 1, y0), cyl("y", x, z, 8.0, y1, y1 + 1))
    return s.cut(cyl("y", x, z, bore / 2, y0 - 2, y1 + 2))


def motor_on_plate(add, x, z, y_face=5.0):
    """NEMA 17 with its shaft along -Y, fixed to a vertical plywood plate on a foot block."""
    m, mh = 42.0, 40.0
    body = fuse(box(x - m / 2, x + m / 2, y_face, y_face + mh, z - m / 2, z + m / 2),
                cyl("y", x, z, 11, y_face - 2, y_face),
                cyl("y", x, z, 2.5, y_face - 24, y_face))
    add("nema17_motor", "NEMA 17 stepper motor 42 x 42 x 40", body, "motor", "fixed")
    plate = box(x - 45, x + 45, y_face - 12, y_face, 15, z + 45).cut(cyl("y", x, z, 11.2, y_face - 20, y_face + 5))
    add("motor_mount_plate", "Motor mount plate (vertical, plywood 12 mm)", plate, "plywood", "fixed")
    add("motor_foot", "Motor foot block", box(x - 45, x + 45, y_face - 12, y_face + 40, 0, 15), "wood", "fixed")


def add_string_drive(add, p, tilt_deg):
    """Variant B: two line legs from the S2 ends to one spool on the motor and an idler on the other side."""
    ZA = p["ZA"]
    ys, zs = -13.5, 60.0
    xs = 290.0 - R_EFF                          # spool centre so that the line leg is vertical at x = 290
    motor_on_plate(add, xs, zs)
    add("gt2_spool", "GT2 16T pulley used as spool (3 wraps)", gt2_pulley(xs, ys, zs), "steel", "fixed")
    add("gt2_idler", "GT2 16T idler pulley", gt2_pulley(-xs, ys, zs), "steel", "fixed")
    add("idler_axle", "M5 axle bolt", cyl("y", -xs, zs, 2.5, -22, 12), "pin", "fixed")
    add("idler_bracket", "Idler bracket (plywood)",
        box(-xs - 25, -xs + 25, -7, 5, 15, zs + 45).cut(cyl("y", -xs, zs, 2.6, -20, 20)), "plywood", "fixed")
    add("idler_foot", "Idler foot block", box(-xs - 25, -xs + 25, -7, 25, 0, 15), "wood", "fixed")
    # eyes under the S2 ends (rotate with the board)
    ex = 290.0
    ez = ZA + 15 - 4.5
    eyes = []
    for i, sx in enumerate((ex, -ex), 1):
        eye = fuse(ring_y(sx, ez, 4.0, 2.5, ys - 1.0, ys + 1.0), cyl("z", sx, ys, 1.5, ez + 3.5, ZA + 15))
        eye = eye.rotate(Vector(0, 0, ZA), Vector(0, 1, ZA), -tilt_deg) if abs(tilt_deg) > 1e-9 else eye
        add(f"screw_eye_{i}", "Screw eye (line anchor)", eye, "steel", "tilt")
        eyes.append(rot_pt((sx, ys, ez), tilt_deg, 0.0, ZA))
    eR, eL = eyes
    lines = []
    lines.append(seg(eR, (xs + R_EFF, ys, zs)))                              # right leg down to the spool
    for dy in (-3.0, 0.0, 3.0):                                              # 3 capstan wraps
        lines.append(ring_y(xs, zs, R_EFF + 0.3, R_EFF - 0.3, ys + dy - 0.4, ys + dy + 0.4))
    lines.append(seg((xs, ys, zs - R_EFF), (-xs, ys, zs - R_EFF)))           # run under the board
    lines.append(ring_y(-xs, zs, R_EFF + 0.3, R_EFF - 0.3, ys - 0.4, ys + 0.4))
    u = Vector(*eL) - Vector(-xs - R_EFF, ys, zs)
    u = u.normalized()
    t0 = Vector(-xs - R_EFF, ys, zs)
    a, b = Vector(*eL) - u * 55, Vector(*eL) - u * 25
    lines.append(seg(tuple(t0), tuple(a)))
    lines.append(seg(tuple(b), eL))
    add("pe_line", "Braided PE line 0.3 mm (drawn 1.2 mm thick)", cq.Compound.makeCompound(lines), "line", "tilt")
    spring = cq.Solid.makeCylinder(2.5, 30, a, u)
    add("tension_spring", "Tension spring in the left line leg", spring, "orange", "tilt")


# --------------------------------------------------------------------------
# Variant C: edge hinge + single string
# --------------------------------------------------------------------------
C_RANGE = (-4.5, 10.5)       # hard-stop angles (deg); software limits are 1 deg inside


def build_edge_string(tilt_deg=0.0, **over):
    xh, zh = -345.0, 150.0
    zb = zh + 3.0                          # underside of the frame battens
    zt = zb + 24.0                         # top of the battens
    ys = -13.5
    parts = []

    def add(pid, label, shape, color, group):
        parts.append(Part(pid, label, shape, COL[color] if isinstance(color, str) else color, group))

    def uz(x, phi, rel=3.0):               # world z of a point on the frame at board x, rel mm above the axis
        a = math.radians(phi)
        return zh + (x - xh) * math.sin(a) + rel * math.cos(a)

    # ---- fixed ----
    add("base_plate", "Base plate 900 x 360 x 12 (plywood)", box(-400, 500, -180, 180, -12, 0), "base", "fixed")
    for i, (fx, fy) in enumerate([(-380, -160), (-380, 160), (480, -160), (480, 160)], 1):
        add(f"rubber_foot_{i}", "Rubber foot", cyl("z", fx, fy, 15, -16, -12), "rubber", "fixed")
    for i, sy in enumerate((150, -150), 1):
        add(f"hinge_post_{i}", "Hinge post 48 x 48 x 145", box(xh - 24, xh + 24, sy - 24, sy + 24, 0, 145), "wood", "fixed")
        hinge_fixed = fuse(box(xh - 24, xh - 3, sy - 24, sy + 24, 145, 147), cyl("y", xh, zh, 3.0, sy - 24, sy + 24))
        add(f"hinge_{i}_base_leaf", "Butt hinge, leaf on the post (with barrel)", hinge_fixed, "steel", "fixed")
    # lower stop pads under the far-edge batten (y = +-250)
    phi_lo, phi_hi = C_RANGE
    zpad = uz(370, phi_lo)
    for i, sy in enumerate((250, -250), 1):
        add(f"hard_stop_low_{i}", "Lower hard stop block", box(358, 382, sy - 12, sy + 12, 0, zpad - 3), "wood", "fixed")
        add(f"felt_pad_low_{i}", "Felt pad", box(358, 382, sy - 12, sy + 12, zpad - 3, zpad), "felt", "fixed")
    # portal: two posts with an axle for the top pulley and two upper-stop arms
    for i, sy in enumerate((100, -100), 1):
        add(f"portal_post_{i}", "Portal post 24 x 24 x 360", box(428, 452, sy - 12, sy + 12, 0, 360).cut(cyl("y", 440, 345, 2.6, sy - 20, sy + 20)), "wood", "fixed")
        ztop = zh + (394 - xh) * math.sin(math.radians(phi_hi)) + 27 * math.cos(math.radians(phi_hi))
        add(f"upper_stop_arm_{i}", "Upper stop arm", box(368, 428, sy - 12, sy + 12, ztop + 3, ztop + 18), "wood", "fixed")
        add(f"felt_pad_up_{i}", "Felt pad", box(368, 392, sy - 12, sy + 12, ztop, ztop + 3), "felt", "fixed")
    add("top_axle", "M5 axle bolt with the top pulley", cyl("y", 440, 345, 2.5, -118, 118), "pin", "fixed")
    add("gt2_top_pulley", "GT2 16T idler pulley (top)", gt2_pulley(440, ys, 345), "steel", "fixed")
    # winch at the base
    motor_on_plate(add, 440.0, 60.0)
    add("gt2_spool", "GT2 16T pulley used as spool", gt2_pulley(440.0, ys, 60.0), "steel", "fixed")
    add("electronics_box", "Electronics box (placeholder: ESP32, TMC2209, breadboard)", box(-250, -30, -160, -50, 0, 40), "blue", "fixed")
    add("power_box", "Power box (placeholder: PD adapter, buck, DC jack)", box(-250, -30, 60, 160, 0, 40), "orange", "fixed")
    add("counter_spring_anchor", "Counter-assist base block", box(358, 382, 48, 72, 0, 10), "wood", "fixed")

    # ---- tilting group ----
    tilt = []
    tilt.append(("batten_hinge_edge", "Hinge-edge batten 48 x 24 x 700", box(xh - 20, xh + 28, -350, 350, zb, zt), "wood"))
    tilt.append(("batten_far_edge", "Far-edge batten 48 x 24 x 700", box(346, 394, -350, 350, zb, zt), "wood"))
    tilt.append(("batten_spine", "Spine batten 48 x 24 (centre, along X)", box(xh + 28, 346, -24, 24, zb, zt), "wood"))
    for i, sy in enumerate((150, -150), 1):
        tilt.append((f"hinge_{i}_board_leaf", "Butt hinge, leaf on the batten",
                     box(xh + 3, xh + 24, sy - 24, sy + 24, zh, zh + 3), "steel"))
    zb1 = zt + 8
    tilt.append(("board", "Board 740 x 740 x 8 (plywood)", box(-370, 370, -370, 370, zt, zb1), "plywood"))
    zm1 = zb1 + 2
    tilt.append(("anti_slip_mat", "Anti-slip rubber mat, 2 mm", cyl("z", 0, 0, 350, zb1, zm1), "rubber"))
    for i, (x0, y0, x1, y1) in enumerate([(352, -15, 370, 15), (-370, -15, -352, 15),
                                           (-15, 352, 15, 370), (-15, -370, 15, -352)], 1):
        tilt.append((f"peg_{i}", "Wooden peg", box(x0, x1, y0, y1, zb1, zb1 + 28), "wood"))
    zd1 = zm1 + 65
    rim = cyl("z", 0, 0, 350, zm1, zd1).cut(cyl("z", 0, 0, 342, zm1 - 1, zd1 + 1))
    tilt.append(("ocean_drum_rim", "Ocean drum rim (simplified, 700 x 65)", rim, "drum"))
    tilt.append(("ocean_drum_skins", "Ocean drum skins (top and bottom)",
                 fuse(cyl("z", 0, 0, 342, zm1, zm1 + 1), cyl("z", 0, 0, 342, zd1 - 1, zd1)), "skin"))
    eye_x, eye_z = 388.0, zt + 4.5
    tilt.append(("screw_eye", "Screw eye (line anchor)",
                 fuse(ring_y(eye_x, eye_z, 4.0, 2.5, ys - 1.0, ys + 1.0), cyl("z", eye_x, ys, 1.5, zt, eye_z - 3.5)), "steel"))
    # counter-spring: from the far-edge batten underside down to the base hook
    sp_top = rot_pt((370, 60, zb), tilt_deg, xh, zh)
    sp_bot = (370, 60, 10)
    ax0, ax1 = Vector(xh, 0, zh), Vector(xh, 1, zh)
    for pid, label, shape, color in tilt:
        s = shape.rotate(ax0, ax1, -tilt_deg) if abs(tilt_deg) > 1e-9 else shape
        add(pid, label, s, color, "tilt")
    add("counter_spring", "Counter-assist under the far edge: gas strut or soft compression spring, about 13 N (placeholder, to be sized)", seg(sp_bot, sp_top, 3.0), "orange", "tilt")
    # line: eye -> top pulley (left tangent), over it, down to the spool, 3 wraps
    eye_w = rot_pt((eye_x, ys, eye_z), tilt_deg, xh, zh)
    lines = [seg(eye_w, (440 - R_EFF, ys, 345)),
             seg((440 + R_EFF, ys, 345), (440 + R_EFF, ys, 60))]
    lines.append(ring_y(440, 345, R_EFF + 0.3, R_EFF - 0.3, ys - 0.4, ys + 0.4))
    for dy in (-3.0, 0.0, 3.0):
        lines.append(ring_y(440, 60, R_EFF + 0.3, R_EFF - 0.3, ys + dy - 0.4, ys + dy + 0.4))
    add("pe_line", "Braided PE line 0.3 mm (drawn 1.2 mm thick)", cq.Compound.makeCompound(lines), "line", "tilt")
    return parts


# --------------------------------------------------------------------------
# Exports
# --------------------------------------------------------------------------
def export_step(parts, path, name="ocean_rig"):
    asm = cq.Assembly(name=name)
    for pt in parts:
        asm.add(pt.shape, name=pt.pid, color=cq.Color(*pt.color, 1.0))
    asm.save(path, "STEP")


def export_stl(parts, folder, combined_path=None):
    if folder:
        os.makedirs(folder, exist_ok=True)
        for pt in parts:
            cq.exporters.export(cq.Workplane("XY").add(pt.shape), os.path.join(folder, f"{pt.pid}.stl"),
                                tolerance=0.1, angularTolerance=0.1)
    if combined_path:
        comp = cq.Compound.makeCompound([pt.shape for pt in parts])
        cq.exporters.export(cq.Workplane("XY").add(comp), combined_path, tolerance=0.1, angularTolerance=0.1)


def export_glb(parts, path):
    """glTF binary with one coloured PBR material per part. Z-up CAD to Y-up glTF, mm to m."""
    import numpy as np
    import trimesh
    from trimesh.visual.material import PBRMaterial
    from trimesh.visual import TextureVisuals

    scene = trimesh.Scene()
    rot = trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0])   # (x,y,z) -> (x, z, -y)
    for pt in parts:
        verts, tris = pt.shape.tessellate(0.1, 0.1)
        v = np.array([[q.x, q.y, q.z] for q in verts], dtype=float) * 0.001
        f = np.array(tris, dtype=int)
        mesh = trimesh.Trimesh(vertices=v, faces=f, process=True)
        metal = 0.9 if pt.group != "x" and pt.color in (COL["steel"], COL["brass"], COL["collar"], COL["coupler"]) else 0.0
        mat = PBRMaterial(name=pt.pid, baseColorFactor=[int(round(255 * (c ** 2.2))) for c in pt.color] + [255],   # glTF wants linear colour
                          metallicFactor=metal, roughnessFactor=0.45 if metal else 0.7)
        mesh.visual = TextureVisuals(material=mat)
        scene.add_geometry(mesh, node_name=pt.pid, geom_name=pt.pid)
    scene.apply_transform(rot)
    scene.export(path)


# --------------------------------------------------------------------------
# Clash check
# --------------------------------------------------------------------------
# Pairs that touch on purpose (fasteners, contact faces) or where overlap is meant to be zero-volume.
def intended_contact(a, b):
    """Overlaps that are part of the design: line wrapped on pulleys or threaded through eyes,
    spring ends embedded in their anchors, board resting on a hard stop at the end of its range."""
    pair = {a, b}
    if "pe_line" in pair and any(n.startswith(("gt2_", "screw_eye")) for n in pair - {"pe_line"}):
        return True
    if "counter_spring" in pair and any(n.startswith(("batten_", "counter_spring_anchor")) for n in pair - {"counter_spring"}):
        return True
    return False


def clash_check(angles=(-12, -10, -5, 0, 5, 10, 12), min_vol=0.5, verbose=True, variant="A"):
    results = {}
    for ang in angles:
        parts = build(ang, variant)
        boxes = []
        for pt in parts:
            bb = pt.shape.BoundingBox()
            boxes.append((bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
        found = []
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                a, b = boxes[i], boxes[j]
                if a[1] < b[0] or b[1] < a[0] or a[3] < b[2] or b[3] < a[2] or a[5] < b[4] or b[5] < a[4]:
                    continue
                try:
                    v = parts[i].shape.intersect(parts[j].shape).Volume()
                except Exception as e:   # pragma: no cover
                    v = -1
                if v > min_vol and not intended_contact(parts[i].pid, parts[j].pid):
                    found.append((parts[i].pid, parts[j].pid, round(v, 1)))
        results[ang] = found
        if verbose:
            print(f"[{variant}] tilt {ang:+.1f} deg: {len(found)} clash(es)")
            for f in found:
                print("   ", f)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default="A", choices=sorted(VARIANTS), help="A screw, B string (centre pivot), C edge hinge + string")
    ap.add_argument("--tilt", type=float, default=0.0, help="board tilt in degrees, + = drive side up")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "export"))
    ap.add_argument("--check", action="store_true", help="run the clash check for the variant and exit")
    ap.add_argument("--no-glb", action="store_true")
    a = ap.parse_args()
    if a.check:
        angles = (-4.5, -3, 0, 4, 8, 10.5) if a.variant == "C" else (-12, -10, -5, 0, 5, 10, 12)
        res = clash_check(angles, variant=a.variant)
        sys.exit(1 if any(res.values()) else 0)
    parts = build(a.tilt, a.variant)
    out = os.path.join(a.out, a.variant)
    os.makedirs(out, exist_ok=True)
    tag = "level" if abs(a.tilt) < 1e-9 else f"tilt{a.tilt:+.1f}".replace("+", "p").replace("-", "m").replace(".0", "")
    name = f"ocean_rig_{a.variant}_{tag}"
    export_step(parts, os.path.join(out, name + ".step"), name)
    # one STL per part only for the level assembly; tilted variants get the combined STL only
    export_stl(parts, os.path.join(out, "stl") if tag == "level" else None, os.path.join(out, name + ".stl"))
    if not a.no_glb:
        export_glb(parts, os.path.join(out, name + ".glb"))
    if tag == "level":
        with open(os.path.join(out, "parts.json"), "w") as fh:
            json.dump([dict(id=p.pid, label=p.label, group=p.group) for p in parts], fh, indent=1)
    print(f"[{a.variant}] {len(parts)} parts exported to {out} ({tag})")


if __name__ == "__main__":
    main()
