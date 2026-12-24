#!/usr/bin/env python3
"""Parametric 3D assembly of the Living Room Ocean rig (see docs/overview.md and the variant documents).

Coordinate system (mm): X = long axis of the board battens (A, B) or of the slat (C), drive side is +X,
Y = along the pivot axis, Z = up, origin on the base plate top at the pivot axis.

Positive tilt = drive side (+X) goes UP. All angles are working assumptions, not decisions.

Variants:
    A  board on a centre pivot + T8 lead screw                (docs/variant-a-board-screw.md)
    B  board on a centre pivot + closed string loop           (docs/variant-b-board-string.md)
    C  single slat on an end pivot ("bellows") + lead screw   (docs/variant-c-slat-bellows.md)
    D  single slat on an end pivot ("bellows") + string winch, 2:1 (docs/variant-d-slat-string.md)

Usage (inside a Python environment with `cadquery`, `trimesh`, `numpy`):
    python cad/ocean_rig.py --all                    # regenerate the committed exports (see cad/README.md)
    python cad/ocean_rig.py --variant C --tilt -4    # one pose, GLB only
    python cad/ocean_rig.py --variant C --tilt 0 --full   # STEP + STL + GLB of one pose
    python cad/ocean_rig.py --variant A --check      # clash check over the tilt range
"""
import argparse
import math
import os
import sys

import cadquery as cq
from cadquery import Vector

# --------------------------------------------------------------------------
# Parameters (all lengths in mm). Values come from docs/variant-a-board-screw.md (A, B) docs/variant-c-slat-bellows.md (C) and docs/variant-d-slat-string.md (D).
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
    "A": "centre pivot + lead screw",
    "B": "centre pivot + string (two legs on one spool, sensorless homing)",
    "C": "single slat on an end pivot (bellows) + lead screw at the free end",
    "D": "single slat on an end pivot (bellows) + string winch, 2:1 movable pulley, portal idler",
}


def build(tilt_deg=0.0, variant="A", **over):
    """Return the list of parts of one design variant at a given board tilt (degrees)."""
    if variant in ("C", "D"):
        return build_slat(tilt_deg, drive="screw" if variant == "C" else "string", **over)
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


def motor_on_plate(add, x, z, y_face=5.0, plate_x=None):
    """NEMA 17 with its shaft along -Y, fixed to a vertical plywood plate on a foot block.
    plate_x = (x0, x1) narrows and shifts plate and foot block (default: 90 mm wide, centred on the motor)."""
    px0, px1 = plate_x if plate_x else (x - 45, x + 45)
    m, mh = 42.0, 40.0
    body = fuse(box(x - m / 2, x + m / 2, y_face, y_face + mh, z - m / 2, z + m / 2),
                cyl("y", x, z, 11, y_face - 2, y_face),
                cyl("y", x, z, 2.5, y_face - 24, y_face))
    add("nema17_motor", "NEMA 17 stepper motor 42 x 42 x 40", body, "motor", "fixed")
    plate = box(px0, px1, y_face - 12, y_face, 15, z + 45).cut(cyl("y", x, z, 11.2, y_face - 20, y_face + 5))
    add("motor_mount_plate", "Motor mount plate (vertical, plywood 12 mm)", plate, "plywood", "fixed")
    add("motor_foot", "Motor foot block", box(px0, px1, y_face - 12, y_face + 40, 0, 15), "wood", "fixed")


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
# Variant C: single slat on an end pivot ("bellows"), lead screw at the free end
# --------------------------------------------------------------------------
# All angles are WORKING ASSUMPTIONS, not decisions: the real tilt range is a TODO that is settled with a
# hand test (docs/overview.md). The pivot is mounted high enough that the free end can go below level.
PC = dict(
    ZA=180.0,                       # pivot axis height above the base (raised so the slat can go below level)
    x_start=-40.0, x_end=780.0,     # slat extent along X (pivot at x = 0, free end towards +X)
    ws=120.0, st=18.0,              # slat width (Y) and thickness
    x0=380.0,                       # drum centre along the slat
    pad_t=8.0, pad_x=28.0,          # drum seat pads (rubber/felt) at both rim contact zones
    LP=760.0, LS=800.0,             # clevis pin and screw axis X
    clevis_x=(730.0, 790.0), clevis_cap_x=(730.0, 775.0),
    slot_len=20.0, slot_w=7.0, slot_dz=-5.0,
    tilt_lo=-5.0, tilt_hi=5.0,      # hard-stop angles (deg), working assumption
    cross_y=120.0,                  # half length of the pivot cross batten
    # variant D (string, 2:1): portal idler height and X, movable pulley X on the slat, dead-end eye X under the arm, line plane Y
    str_H=420.0, str_xi=790.0, str_xe=766.0, str_xa=760.0, str_y=-13.5,
)

# Variant D, lowered layout: the base plate is the lower stop, so the axle can sit low. The slat free end (X = 780) lands on a felt
# pad on the base at the lower hard stop. ZA follows from that landing: the underside corner of the slat is at z = felt_t at tilt_lo.
#   ZA = felt_t - (x_end * sin(tilt_lo) + 39 * cos(tilt_lo))       (39 mm = KP08 block 15 + cross batten 24 under the slat)
_ZA_D = round(3.0 + 780.0 * math.sin(math.radians(5.0)) - 39.0 * math.cos(math.radians(5.0)) + 0.05, 1)   # felt 3 mm, free end X = 780, tilt_lo = -5
PD = dict(
    ZA=_ZA_D,                       # about 32.2 mm (C: 180 mm)
    str_H=_ZA_D + 240.0,            # portal idler: the whole string layout moves down with the slat (same geometry as at ZA = 180, H = 420)
    str_xs=811.0,                   # winch spool X: motor body starts at X = 790, clear of the slat end (X <= 782 over the tilt range)
    plate_x=(790.0, 846.0),         # motor plate and foot block
    land_x=(748.0, 788.0), land_y=55.0,                 # felt landing pad on the base (X range, half width Y)
    box_x=(790.0, 898.0), box_y=(55.0, 175.0), box_h=70.0,   # electronics box (-Y side) and power box (+Y side) beside the winch
)


def slat_z(p, x, tilt_deg, rel):
    """World Z of the point at slat coordinate x and height `rel` above the slat underside (level), tilt about (0, ZA)."""
    a = math.radians(tilt_deg)
    return p["ZA"] + x * math.sin(a) + (39.0 + rel) * math.cos(a)


def half_ring_y(x, z, r_out, r_in, y0, y1, upper):
    """Half of a ring around an axis along Y: the upper half (line over a pulley) or the lower half (line under it)."""
    r = ring_y(x, z, r_out, r_in, y0, y1)
    cutter = box(x - r_out - 1, x + r_out + 1, y0 - 1, y1 + 1, z - r_out - 1, z) if upper else \
        box(x - r_out - 1, x + r_out + 1, y0 - 1, y1 + 1, z, z + r_out + 1)
    return r.cut(cutter)


def add_slat_string(add, p, tilt_deg, zs1):
    """Variant D, 2:1 reeving. Motor and GT2 winch spool on the base. The line runs from the spool up over a fixed idler on the
    portal arm, down to a movable pulley on the slat free end, under it and back up to a dead-end eye under the portal arm.
    The movable pulley halves the force on the line and doubles the line travel. Gravity keeps the line taut."""
    ZA, H, xi, xp, xa, yl = p["ZA"], p["str_H"], p["str_xi"], p["str_xe"], p["str_xa"], p["str_y"]
    zs = 60.0
    xs = p.get("str_xs", xi + 2 * R_EFF)         # spool centre (default: its left tangent is the vertical line leg under the idler)
    motor_on_plate(add, xs, zs, plate_x=p.get("plate_x"))
    add("gt2_spool", "GT2 16T pulley used as winch spool (line end clamped, about 8 turns)", gt2_pulley(xs, yl, zs), "steel", "fixed")
    add("gt2_idler", "GT2 16T idler pulley on the portal arm", gt2_pulley(xi, yl, H), "steel", "fixed")
    add("idler_axle", "M5 axle bolt (fixed idler)", cyl("y", xi, H, 2.5, yl - 12, yl + 12), "pin", "fixed")
    ch = fuse(box(xi - 12, xi + 12, yl - 10.5, yl - 6.5, H - 14, H + 12), box(xi - 12, xi + 12, yl + 6.5, yl + 10.5, H - 14, H + 12),
              box(xi - 12, xi + 12, yl - 10.5, yl + 10.5, H + 9, H + 12))
    add("idler_bracket", "Idler bracket (plywood U, screwed under the arm)", ch.cut(cyl("y", xi, H, 2.6, yl - 20, yl + 20)), "plywood", "fixed")
    px0, px1 = 850.0, 874.0
    add("portal_post", "Portal post 48 x 24 (batten)", box(px0, px1, yl - 24, yl + 24, 0, H + 12), "wood", "fixed")
    add("portal_arm", f"Portal arm 48 x 24 x {int(px1 - (xa - 14))} (batten)", box(xa - 14, px1, yl - 24, yl + 24, H + 12, H + 36), "wood", "fixed")
    # dead-end eye under the arm
    za_eye = H + 12 - 6.0
    add("anchor_eye", "Screw eye under the portal arm (dead end of the line)",
        fuse(ring_y(xa, za_eye, 4.0, 2.5, yl - 1.0, yl + 1.0), cyl("z", xa, yl, 1.5, za_eye + 3.5, H + 12)), "steel", "fixed")
    # movable pulley on the slat free end (rotates with the slat)
    zp = zs1 + 14.0
    ax0, ax1 = Vector(0, 0, ZA), Vector(0, 1, ZA)

    def tilt_shape(sh):
        return sh.rotate(ax0, ax1, -tilt_deg) if abs(tilt_deg) > 1e-9 else sh

    add("slat_pulley", "GT2 16T pulley as movable pulley on the slat", tilt_shape(gt2_pulley(xp, yl, zp)), "steel", "tilt")
    add("slat_pulley_axle", "M5 axle bolt (movable pulley)", tilt_shape(cyl("y", xp, zp, 2.5, yl - 12, yl + 12)), "pin", "tilt")
    pb = fuse(box(xp - 12, xp + 12, yl - 10.5, yl + 10.5, zs1, zs1 + 3), box(xp - 12, xp + 12, yl - 10.5, yl - 6.5, zs1, zp + 6),
              box(xp - 12, xp + 12, yl + 6.5, yl + 10.5, zs1, zp + 6))
    add("slat_pulley_bracket", "Pulley bracket (plywood U, screwed to the slat top)", tilt_shape(pb.cut(cyl("y", xp, zp, 2.6, yl - 20, yl + 20))),
        "plywood", "tilt")
    c = rot_pt((xp, yl, zp), tilt_deg, 0.0, ZA)
    th = math.radians(tilt_deg)
    # tangent points of the line on the movable pulley: left (dead-end side) and right (idler side), pulley frame rotated with the slat
    tl = (c[0] - R_EFF * math.cos(th), yl, c[2] - R_EFF * math.sin(th))
    tr = (c[0] + R_EFF * math.cos(th), yl, c[2] + R_EFF * math.sin(th))
    lines = [seg((xa, yl, za_eye - 2.5), tl)]                                 # dead-end eye down to the movable pulley (left leg)
    lines.append(tilt_shape(half_ring_y(xp, zp, R_EFF + 0.3, R_EFF - 0.3, yl - 0.4, yl + 0.4, upper=False)))   # under the movable pulley
    lines.append(seg(tr, (xi - R_EFF, yl, H)))                                # movable pulley up to the idler (right leg)
    lines.append(half_ring_y(xi, H, R_EFF + 0.3, R_EFF - 0.3, yl - 0.4, yl + 0.4, upper=True))  # over the idler
    lines.append(seg((xi + R_EFF, yl, H), (xs - R_EFF, yl, zs)))              # idler down to the spool
    for k in range(8):                                                        # about 8 winding turns, one layer
        dy = -3.15 + 0.9 * k
        lines.append(ring_y(xs, zs, R_EFF + 0.3, R_EFF - 0.3, yl + dy - 0.4, yl + dy + 0.4))
    add("pe_line", "Braided PE line 0.3 mm (drawn 1.2 mm thick)", cq.Compound.makeCompound(lines), "line", "tilt")


def build_slat(tilt_deg=0.0, drive="screw", **over):
    p = dict(P)
    p.update(PC)
    if drive == "string":
        p.update(PD)
    p.update(over)
    ZA, LP, LS = p["ZA"], p["LP"], p["LS"]
    ws, st, x0 = p["ws"], p["st"], p["x0"]
    parts = []

    def add(pid, label, shape, color, group):
        parts.append(Part(pid, label, shape, COL[color] if isinstance(color, str) else color, group))

    # ---- fixed group ----
    add("base_plate", "Base plate 980 x 360 x 12 (plywood)", box(-80, 900, -180, 180, -12, 0), "base", "fixed")
    for i, (fx, fy) in enumerate([(-60, -160), (-60, 160), (880, -160), (880, 160)], 1):
        add(f"rubber_foot_{i}", "Rubber foot", cyl("z", fx, fy, 15, -16, -12), "rubber", "fixed")
    uw, ut = p["upright_w"], p["upright_t"]
    for i, sy in enumerate((p["upright_y"], -p["upright_y"]), 1):
        u = box(-uw / 2, uw / 2, sy - ut / 2, sy + ut / 2, 0, ZA + 10).cut(
            cyl("y", 0, ZA, p["rod_d"] / 2 + 0.1, sy - ut, sy + ut))
        add(f"upright_{i}", f"Upright 48 x 24 x {int(round(ZA + 10))} (batten)", u, "wood", "fixed")
    rl = p["rod_len"]
    add("pivot_rod", "Pivot rod, 8 mm steel, 330 mm", cyl("y", 0, ZA, p["rod_d"] / 2, -rl / 2, rl / 2), "steel", "fixed")
    cw = p["collar_w"]
    for i, sy in enumerate((p["collar_y"], -p["collar_y"]), 1):
        c = cyl("y", 0, ZA, p["collar_d"] / 2, sy - cw / 2, sy + cw / 2).cut(cyl("y", 0, ZA, p["rod_d"] / 2, sy - cw, sy + cw))
        add(f"shaft_collar_{i}", "Shaft collar 8 mm", c, "collar", "fixed")

    # stops: lower block under the slat, upper post with an arm over the slat tail. In D the base plate is the lower stop.
    th_lo, th_hi = p["tilt_lo"], p["tilt_hi"]
    if drive == "string":
        lx0, lx1 = p["land_x"]
        add("felt_pad_base", "Felt landing pad on the base (lower stop)", box(lx0, lx1, -p["land_y"], p["land_y"], 0, p["felt_t"]), "felt", "fixed")
    else:
        xl0, xl1 = 640.0, 664.0
        zlo = slat_z(p, xl1, th_lo, 0.0)
        add("hard_stop_low", "Lower hard stop block (wood)", box(xl0, xl1, -24, 24, 0, zlo - p["felt_t"]), "wood", "fixed")
        add("felt_pad_low", "Felt pad", box(xl0, xl1, -24, 24, zlo - p["felt_t"], zlo), "felt", "fixed")
    xa0, xa1 = 756.0, p["x_end"]
    zhi = slat_z(p, xa1, th_hi, st)
    add("upper_stop_post", "Upper stop post 24 x 24 (batten)", box(752, 776, 76, 100, 0, zhi + p["felt_t"]), "wood", "fixed")
    add("upper_stop_arm", "Upper stop arm 24 x 80 x 15", box(xa0, xa1, 20, 100, zhi + p["felt_t"], zhi + p["felt_t"] + 15), "wood", "fixed")
    add("felt_pad_up", "Felt pad", box(xa0, xa1, 20, 76, zhi, zhi + p["felt_t"]), "felt", "fixed")
    if drive != "string":
        add("endstop_module_1", "Endstop module (lower)", box(664, 678, -9, 9, zlo - 30, zlo - 14), "dark", "fixed")
    add("endstop_module_2", "Endstop module (upper)", box(758, 776, 62, 76, zhi - 44, zhi - 28), "dark", "fixed")

    if drive == "screw":
        # drive module: same parts as variant A, at the free end
        mp = (LS - 60, LS + 60, -45, 45, 45, 53)
        add("motor_mount_plate", "Motor mount plate", box(*mp).cut(cyl("z", LS, 0, 11.2, 40, 60)), "plywood", "fixed")
        for i, xx in enumerate((LS - 48, LS + 30), 1):
            add(f"rubber_damper_{i}", "Rubber damper", box(xx, xx + 18, -35, 35, 0, 45), "rubber", "fixed")
        m, mh, mz = p["motor"], p["motor_h"], p["motor_z0"]
        mz1 = mz + mh
        motor = fuse(box(LS - m / 2, LS + m / 2, -m / 2, m / 2, mz, mz1), cyl("z", LS, 0, 11, mz1, mz1 + 2), cyl("z", LS, 0, 2.5, mz1, 65.0))
        add("nema17_motor", "NEMA 17 stepper motor 42 x 42 x 40", motor, "motor", "fixed")
        c0, c1 = p["coupler_z"]
        coupler = cyl("z", LS, 0, p["coupler_d"] / 2, c0, c1)
        coupler = coupler.cut(cyl("z", LS, 0, 2.6, c0 - 1, c0 + 12.5)).cut(cyl("z", LS, 0, 4.1, c0 + 12.5, c1 + 1))
        add("flexible_coupler", "Flexible coupler 5 to 8 mm", coupler, "coupler", "fixed")
        z0 = p["screw_z0"]
        add("t8_lead_screw", "T8 lead screw, 250 mm, lead 8", cyl("z", LS, 0, p["screw_d"] / 2, z0, z0 + p["screw_len"]), "steel", "fixed")
    if drive == "string":
        bx0, bx1 = p["box_x"]
        by0, by1 = p["box_y"]
        add("electronics_box", "Electronics box (placeholder: ESP32, TMC2209, breadboard)", box(bx0, bx1, -by1, -by0, 0, p["box_h"]), "blue", "fixed")
        add("power_box", "Power box (placeholder: PD adapter, buck, DC jack)", box(bx0, bx1, by0, by1, 0, p["box_h"]), "orange", "fixed")
    else:
        add("electronics_box", "Electronics box (placeholder: ESP32, TMC2209, breadboard)", box(150, 370, -160, -50, 0, 40), "blue", "fixed")
        add("power_box", "Power box (placeholder: PD adapter, buck, DC jack)", box(150, 370, 60, 160, 0, 40), "orange", "fixed")

    # ---- tilting group: slat, pivot cross batten, pivot blocks, drum seat, drum, clevis ----
    zf0 = ZA + 15                                  # underside of the cross batten
    zs0 = ZA + 39                                  # underside of the slat (cross batten 24 thick)
    zs1 = zs0 + st
    tilt = []
    cy0 = p["cross_y"]
    tilt.append(("pivot_cross_batten", "Pivot cross batten 48 x 24 x 240", box(-24, 24, -cy0, cy0, zf0, zs0), "wood"))
    tilt.append(("slat", f"Slat {int(p['x_end'] - p['x_start'])} x {int(ws)} x {int(st)} (plywood or planed board)",
                 box(p["x_start"], p["x_end"], -ws / 2, ws / 2, zs0, zs1), "plywood"))
    for i, sy in enumerate((p["kp08_y"], -p["kp08_y"]), 1):
        blk = fuse(box(-27.5, 27.5, sy - 6.5, sy + 6.5, zf0 - 6, zf0), cyl("y", 0, ZA, 14, sy - 6.5, sy + 6.5),
                   box(-14, 14, sy - 6.5, sy + 6.5, ZA, zf0))
        blk = blk.cut(cyl("y", 0, ZA, p["rod_d"] / 2 + 0.1, sy - 10, sy + 10))
        tilt.append((f"kp08_block_{i}", "KP08 pillow block, 8 mm bore", blk, "steel"))
    R = p["drum_d"] / 2
    zr0 = zs1 + p["pad_t"]
    for i, sgn in enumerate((-1, 1), 1):
        xc = x0 + sgn * (R - 10)
        tilt.append((f"drum_seat_pad_{i}", "Drum seat pad (rubber or felt, 8 mm)",
                     box(xc - p["pad_x"] / 2, xc + p["pad_x"] / 2, -(ws / 2 - 10), ws / 2 - 10, zs1, zr0), "rubber"))
    for i, (sx, sy) in enumerate([(-1, -1), (-1, 1), (1, -1), (1, 1)], 1):
        xe = x0 + sx * (R + 4)
        xs0, xs1 = (xe - 10, xe) if sx < 0 else (xe, xe + 10)
        yy = sy * 42
        tilt.append((f"peg_{i}", "Wooden peg", box(xs0, xs1, yy - 6, yy + 6, zs1, zr0 + 14), "wood"))
    zd1 = zr0 + p["drum_h"]
    rim = cyl("z", x0, 0, R, zr0, zd1).cut(cyl("z", x0, 0, R - 8, zr0 - 1, zd1 + 1))
    tilt.append(("ocean_drum_rim", "Ocean drum rim (simplified, 700 x 65)", rim, "drum"))
    skins = fuse(cyl("z", x0, 0, R - 8, zr0, zr0 + 1), cyl("z", x0, 0, R - 8, zd1 - 1, zd1))
    tilt.append(("ocean_drum_skins", "Ocean drum skins (top and bottom)", skins, "skin"))

    carr = []
    if drive == "screw":
        cx0, cx1 = p["clevis_x"]
        py0, py1 = p["clevis_plate_y"]
        sl, sw = p["slot_len"], p["slot_w"]
        slot_z = ZA + p["slot_dz"]
        slot = fuse(box(LP - sl / 2 + sw / 2, LP + sl / 2 - sw / 2, -40, 40, slot_z - sw / 2, slot_z + sw / 2),
                    cyl("y", LP - sl / 2 + sw / 2, slot_z, sw / 2, -40, 40), cyl("y", LP + sl / 2 - sw / 2, slot_z, sw / 2, -40, 40))
        zc0, zc1 = ZA - 30, zs0 - 8
        for i, (a, b) in enumerate([(py0, py1), (-py1, -py0)], 1):
            tilt.append((f"slot_clevis_plate_{i}", "Slot clevis plate (20 x 7 slot)", box(cx0, cx1, a, b, zc0, zc1).cut(slot), "clevis"))
        cap0, cap1 = p["clevis_cap_x"]
        tilt.append(("clevis_cap", "Slot clevis cap", box(cap0, cap1, -py1, py1, zc1, zs0), "plywood"))

        carr = []
        cy = p["carriage_y"]
        arm = box(LP - 6, LS - 2, -cy, cy, -7, 7)
        blk = box(LS - 16, LS + 16, -cy, cy, -14, 14)
        cb = fuse(arm, blk).cut(cyl("y", LP, 0, 3.1, -30, 30)).cut(cyl("z", LS, 0, 5.1, -20, 20))
        carr.append(("carriage_block", "Carriage block with cross-pin arm", cb, "carriage"))
        carr.append(("m6_cross_pin", "M6 cross pin (bolt)", fuse(cyl("y", LP, 0, 3.0, -28, 28), cyl("y", LP, 0, 5.5, -32, -28)), "pin"))
        nut = fuse(cyl("z", LS, 0, p["nut_body_d"] / 2, -14, 14), cyl("z", LS, 0, p["nut_flange_d"] / 2, 14, 14 + p["nut_flange_t"]))
        carr.append(("brass_flange_nut", "Brass flange nut T8", nut.cut(cyl("z", LS, 0, p["screw_d"] / 2 + 0.1, -20, 20)), "brass"))

    ax0, ax1 = Vector(0, 0, ZA), Vector(0, 1, ZA)
    for pid, label, shape, color in tilt:
        s = shape.rotate(ax0, ax1, -tilt_deg) if abs(tilt_deg) > 1e-9 else shape
        add(pid, label, s, color, "tilt")
    zp = pin_height(dict(p, LP=LP), tilt_deg)
    for pid, label, shape, color in carr:
        add(pid, label, shape.translate(Vector(0, 0, zp)), color, "carriage")
    if drive == "string":
        add_slat_string(add, p, tilt_deg, zs1)
    return parts


# --------------------------------------------------------------------------
# Exports
# --------------------------------------------------------------------------
def export_step(parts, path, name="ocean_rig"):
    asm = cq.Assembly(name=name)
    for pt in parts:
        asm.add(pt.shape, name=pt.pid, color=cq.Color(*pt.color, 1.0))
    asm.save(path, "STEP")


def export_stl(parts, path):
    """One combined STL of the whole assembly (no per-part files: most parts are plain boxes)."""
    comp = cq.Compound.makeCompound([pt.shape for pt in parts])
    cq.exporters.export(cq.Workplane("XY").add(comp), path, tolerance=0.1, angularTolerance=0.1)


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
    the slat or board resting on a hard stop at the end of its range is reported, not ignored."""
    pair = {a, b}
    if "pe_line" in pair and any(n.startswith(("gt2_", "screw_eye")) or n in ("slat_pulley", "anchor_eye") for n in pair - {"pe_line"}):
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


# Committed export set: (variant, tilt) -> level poses get STEP + STL + GLB, tilted poses GLB only.
EXPORT_SET = [("A", 0.0), ("A", 10.0), ("B", 0.0), ("B", 10.0), ("C", 0.0), ("C", 4.0), ("C", -4.0), ("D", 0.0), ("D", 4.0), ("D", -5.0)]
CHECK_ANGLES = {"A": (-12, -11.3, -10, -5, 0, 5, 10, 11.2, 12), "B": (-12, -11.3, -10, -5, 0, 5, 10, 11.2, 12),
                "C": (-5, -4, -2, 0, 2, 4, 5), "D": (-5, -4, -2, 0, 2, 4, 5)}


def pose_tag(tilt):
    return "level" if abs(tilt) < 1e-9 else f"tilt{tilt:+.0f}".replace("+", "p").replace("-", "m")


def export_pose(variant, tilt, out, full=None, glb=True):
    parts = build(tilt, variant)
    name = f"ocean_rig_{variant}_{pose_tag(tilt)}"
    full = (abs(tilt) < 1e-9) if full is None else full
    os.makedirs(out, exist_ok=True)
    if full:
        export_step(parts, os.path.join(out, name + ".step"), name)
        export_stl(parts, os.path.join(out, name + ".stl"))
    if glb:
        export_glb(parts, os.path.join(out, name + ".glb"))
    print(f"[{variant}] {len(parts)} parts, pose {pose_tag(tilt)} -> {name} ({'STEP+STL+GLB' if full else 'GLB'})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default="A", choices=sorted(VARIANTS), help="A board + screw, B board + string loop, C slat + screw, D slat + string")
    ap.add_argument("--tilt", type=float, default=0.0, help="tilt in degrees, + = drive side up")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "export"))
    ap.add_argument("--all", action="store_true", help="regenerate the committed export set")
    ap.add_argument("--full", action="store_true", help="also write STEP and STL for a tilted pose")
    ap.add_argument("--check", action="store_true", help="run the clash check for the variant and exit")
    ap.add_argument("--no-glb", action="store_true")
    a = ap.parse_args()
    if a.check:
        res = clash_check(CHECK_ANGLES[a.variant], variant=a.variant)
        sys.exit(1 if any(res.values()) else 0)
    if a.all:
        for v, tl in EXPORT_SET:
            export_pose(v, tl, a.out)
        return
    export_pose(a.variant, a.tilt, a.out, full=True if a.full else None, glb=not a.no_glb)


if __name__ == "__main__":
    main()
