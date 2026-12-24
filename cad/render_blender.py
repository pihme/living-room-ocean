#!/usr/bin/env python3
"""Render PNG views of the glTF assemblies with Blender (Cycles, CPU, headless).

Works with the `bpy` pip module (`pip install bpy`) or inside Blender:
    blender --background --python cad/render_blender.py -- --out docs/img/3d
"""
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = os.path.join(HERE, "..", "docs", "img", "3d")
SAMPLES = 48
for i, a in enumerate(argv):
    if a == "--out":
        OUT = argv[i + 1]
    if a == "--samples":
        SAMPLES = int(argv[i + 1])
os.makedirs(OUT, exist_ok=True)

# Views. Positions and targets are in CAD millimetres (X long axis, Y pivot axis, Z up).
# hide = name prefixes of parts to hide (cut-away views).
VIEWS = [
    dict(name="3d-A-01-iso-level", glb="ocean_rig_A_level.glb", cam=(1150, -1050, 760), target=(60, 0, 150), lens=42, hide=[],
         labels=[("Ocean drum (simplified)", (-200, 300, 300), (-190, -150)),
                 ("Board 740 x 740 x 8", (-360, -250, 237), (-110, 20)),
                 ("Base plate 820 x 360", (-300, -150, 0), (-150, 150)),
                 ("Upright (2x)", (0, -150, 60), (-210, 90)),
                 ("T8 lead screw", (440, 0, 250), (120, -110)),
                 ("Electronics box (placeholder)", (260, -160, 40), (-40, 130))]),
    dict(name="3d-A-02-iso-tilt10", glb="ocean_rig_A_tiltp10.glb", cam=(1150, -1050, 760), target=(60, 0, 170), lens=42, hide=[],
         labels=[("Board tilted +10 deg (drive side up)", (-300, -330, 290), (-120, -70)),
                 ("Carriage follows the nut", (440, 0, 275), (100, -100)),
                 ("Hard stop with felt", (290, 0, 100), (-80, 130))]),
    dict(name="3d-A-03-frame-no-board", glb="ocean_rig_A_level.glb", cam=(1100, -1250, 900), target=(120, 0, 160), lens=34,
         hide=["board", "anti_slip_mat", "ocean_drum", "peg_"],
         labels=[("S2 batten 720 (center)", (250, 0, 217), (-60, -190)),
                 ("S1a / S1b batten 96", (0, -90, 217), (-190, 130)),
                 ("S3 stiffener 560", (-200, -250, 217), (-250, 120)),
                 ("Pivot rod 8 x 330 + KP08 blocks", (0, -100, 190), (-30, 190)),
                 ("Slot clevis", (400, -20, 185), (60, -120))]),
    dict(name="3d-A-04-drive-clevis-closeup", glb="ocean_rig_A_tiltp10.glb", cam=(690, -430, 290), target=(425, 0, 205), lens=48,
         hide=["board", "anti_slip_mat", "ocean_drum", "peg_"],
         labels=[("S2 batten end", (330, -24, 270), (-90, -110)),
                 ("Slot clevis plate (35 x 7 slot)", (400, -23.5, 240), (-200, -60)),
                 ("M6 cross pin", (400, -30, 255), (-30, -120)),
                 ("Carriage block", (440, -14.5, 270), (140, -120)),
                 ("Brass flange nut", (440, 0, 271), (130, -170)),
                 ("T8 lead screw", (440, 0, 190), (150, 80))]),
    dict(name="3d-A-05-pivot-closeup", glb="ocean_rig_A_level.glb", cam=(650, -520, 175), target=(0, 0, 190), lens=40,
         hide=["board", "anti_slip_mat", "ocean_drum", "peg_", "batten_s3", "hard_stop", "felt_pad", "endstop", "slot_clevis",
               "clevis_cap", "carriage", "m6_", "brass", "t8_", "flexible", "nema", "motor_mount", "rubber_damper",
               "power_box", "electronics_box"],
         labels=[("Pivot rod 8 mm x 330 mm", (0, 105, 190), (-60, -170)),
                 ("Shaft collar (2x)", (0, -133, 190), (-200, 120)),
                 ("KP08 pillow block (2x)", (0, -72, 178), (-60, 170)),
                 ("Upright (2x), 300 apart", (0, 150, 120), (60, 150)),
                 ("S1a / S1b batten", (0, 60, 205), (90, -120)),
                 ("S2 batten", (-200, 0, 217), (-60, -100))]),
]

HIDE_BOARD = ["board", "anti_slip_mat", "ocean_drum", "peg_"]
VIEWS += [
    dict(name="3d-B-01-iso-level", glb="ocean_rig_B_level.glb", cam=(1150, -1050, 760), target=(0, 0, 150), lens=42, hide=[],
         labels=[("Board (same as variant A)", (-360, -250, 237), (-110, 20)),
                 ("Ocean drum", (-200, 300, 300), (-190, -150)),
                 ("Upright (2x)", (0, -150, 60), (-210, 90)),
                 ("Base plate", (-300, -150, 0), (-150, 150)),
                 ("Stop with felt under S3 (4x)", (270, -250, 100), (0, 160))]),
    dict(name="3d-B-02-loop-overview", glb="ocean_rig_B_tiltp10.glb", cam=(900, -1250, 760), target=(0, 0, 130), lens=40,
         hide=HIDE_BOARD,
         labels=[("S2 batten, tilted +10 deg", (-150, 0, 187), (-150, -110)),
                 ("PE line: one closed loop, both legs pull the batten", (0, -13.5, 54), (-120, 190)),
                 ("NEMA 17 + GT2 spool", (284, 25, 60), (150, 110)),
                 ("Idler pulley + tension spring", (-290, -13, 60), (-150, 150)),
                 ("Pivot rod + KP08", (0, 40, 190), (-60, -190))]),
    dict(name="3d-B-03-drive-closeup", glb="ocean_rig_B_level.glb", cam=(640, -420, 250), target=(284, -10, 130), lens=46,
         hide=HIDE_BOARD,
         labels=[("GT2-16 spool (3 wraps)", (284, -18, 60), (-200, 90)),
                 ("NEMA 17 on plate", (284, 10, 60), (140, 110)),
                 ("PE line", (287, -13.5, 130), (-150, -60)),
                 ("Screw eye on S2", (290, -13.5, 200), (110, -90)),
                 ("S2 batten end", (330, -13, 215), (160, 10))]),
    dict(name="3d-B-04-idler-closeup", glb="ocean_rig_B_level.glb", cam=(-640, -420, 250), target=(-284, -10, 130), lens=46,
         hide=HIDE_BOARD,
         labels=[("GT2 idler on bracket", (-284, -18, 60), (60, 120)),
                 ("Tension spring", (-290, -13.5, 160), (-190, -60)),
                 ("PE line", (-288, -13.5, 110), (-210, 40)),
                 ("Screw eye on S2", (-290, -13.5, 200), (-90, -110))]),
    dict(name="3d-C-01-iso-level", glb="ocean_rig_C_level.glb", cam=(1280, -1380, 330), target=(400, 0, 200), lens=40, hide=[],
         labels=[("Ocean drum rests on the slat", (380, -350, 255), (-330, -120)),
                 ("Slat 820 x 120 x 18", (150, -60, 228), (-170, 110)),
                 ("Pivot at the slat end", (0, -150, 150), (-190, 40)),
                 ("Lead screw drive at the free end", (800, 0, 200), (60, -190)),
                 ("Base plate 980 x 360", (700, -150, 0), (140, 110))]),
    dict(name="3d-C-02-iso-tilt-down", glb="ocean_rig_C_tiltm4.glb", cam=(1280, -1380, 330), target=(400, 0, 200), lens=40, hide=[],
         labels=[("Free end 4 deg BELOW level", (700, -60, 160), (120, -150)),
                 ("Pivot is mounted high (180 mm)", (0, -150, 150), (-190, 40)),
                 ("Lower hard stop with felt", (652, 0, 150), (-130, 190))]),
    dict(name="3d-C-03-slat-and-pads", glb="ocean_rig_C_tiltp4.glb", cam=(1300, -1250, 1100), target=(400, 0, 200), lens=40,
         hide=["ocean_drum", "peg_"],
         labels=[("Slat: one strip under the drum", (300, 40, 254), (-120, -180)),
                 ("Drum seat pad (2x)", (730, 0, 262), (90, -150)),
                 ("Upper stop post and arm", (770, 90, 300), (110, -60)),
                 ("Pivot cross batten + 2 KP08 blocks", (0, -100, 215), (-190, 120))]),
    dict(name="3d-C-04-drive-closeup", glb="ocean_rig_C_level.glb", cam=(1120, -480, 330), target=(780, 0, 190), lens=46,
         hide=["ocean_drum", "peg_"],
         labels=[("Slot clevis plate (20 x 7 slot)", (760, -23.5, 160), (-230, 130)),
                 ("M6 cross pin", (760, -30, 175), (-250, -30)),
                 ("Carriage block + brass nut", (800, -14, 175), (110, -130)),
                 ("T8 lead screw", (800, 0, 250), (110, -60)),
                 ("Upper stop with felt", (768, 90, 320), (-60, -150))]),
    dict(name="3d-C-05-pivot-closeup", glb="ocean_rig_C_level.glb", cam=(450, -520, 190), target=(0, 0, 200), lens=40,
         hide=["ocean_drum", "peg_", "hard_stop", "felt_pad", "endstop", "slot_clevis", "clevis_cap", "carriage", "m6_", "brass", "t8_",
               "flexible", "nema", "motor_mount", "rubber_damper", "power_box", "electronics_box", "upper_stop", "drum_seat"],
         labels=[("Pivot rod 8 x 330", (0, 105, 180), (-60, -170)),
                 ("Shaft collar (2x)", (0, -133, 180), (-200, 120)),
                 ("KP08 pillow block (2x)", (0, -72, 170), (-60, 170)),
                 ("Upright (2x), 300 apart", (0, 150, 100), (60, 150)),
                 ("Pivot cross batten", (0, -100, 205), (90, -140)),
                 ("Slat", (200, 0, 238), (-60, -100))]),
]

# Variant D (slat + string) and the four comparison views used in docs/overview.md (same camera for all variants).
CMP = dict(cam=(1100, -1450, 390), target=(260, 0, 190), lens=38, hide=[])
VIEWS += [
    dict(name="3d-cmp-A-board-screw", glb="ocean_rig_A_level.glb", **CMP,
         labels=[("A: board + lead screw", (0, 0, 237), (-300, -250))]),
    dict(name="3d-cmp-B-board-string", glb="ocean_rig_B_level.glb", **CMP,
         labels=[("B: board + string loop", (0, 0, 237), (-300, -250))]),
    dict(name="3d-cmp-C-slat-screw", glb="ocean_rig_C_level.glb", **CMP,
         labels=[("C: slat + lead screw", (380, 0, 237), (-300, -250))]),
    dict(name="3d-cmp-D-slat-string", glb="ocean_rig_D_level.glb", **CMP,
         labels=[("D: slat + string (2:1), lowered", (380, 0, 150), (-300, -250))]),
    # D views: the lowered layout (axle 32 mm, portal top 308 mm). DZ is the drop against the old 180 mm axle layout.
    dict(name="3d-D-01-iso-level", glb="ocean_rig_D_level.glb", cam=(1380, -1500, 260), target=(450, 0, 100), lens=40, hide=[],
         labels=[("Ocean drum rests on the slat", (380, -350, 125), (-330, -140)),
                 ("Slat 820 x 120 x 18", (150, -60, 80), (-170, 150)),
                 ("Pivot at the slat end, axle 32 mm high", (0, -150, 32), (-190, 90)),
                 ("Portal arm with idler pulley", (790, -13.5, 272), (-30, -110)),
                 ("Movable pulley on the slat (2:1)", (766, -13.5, 103), (-250, -90)),
                 ("Motor + GT2 winch spool", (811, -13.5, 60), (120, 150)),
                 ("Electronics box", (840, -115, 70), (-60, 190)),
                 ("Power box", (840, 115, 70), (110, -120)),
                 ("Base plate 980 x 360", (500, -150, 0), (-100, 130))]),
    dict(name="3d-D-02-iso-landed", glb="ocean_rig_D_tiltm5.glb", cam=(180, -1450, 190), target=(560, 0, 70), lens=40, hide=[],
         labels=[("Free end lands on a felt pad on the base (lower stop, -5 deg)", (770, -50, 6), (-380, 190)),
                 ("Line goes slack: the motor has paid out", (790, -13.5, 150), (60, -110)),
                 ("Drum seat pad and pegs hold the drum", (700, -20, 48), (-300, -120))]),
    dict(name="3d-D-03-line-path", glb="ocean_rig_D_tiltp4.glb", cam=(1250, -700, 412), target=(790, 0, 152), lens=44,
         hide=["ocean_drum", "peg_"],
         labels=[("Idler pulley on the portal arm", (790, -13.5, 272), (-200, -90)),
                 ("Dead-end eye under the arm", (760, -13.5, 276), (-250, -20)),
                 ("Movable pulley (2:1) on the slat", (760, -13.5, 156), (-250, 110)),
                 ("Upper stop post and arm", (770, 90, 152), (110, -60)),
                 ("Line down to the spool", (800, -13.5, 110), (110, 20)),
                 ("Portal post 48 x 24", (862, -13.5, 150), (90, -40))]),
    dict(name="3d-D-04-winch-closeup", glb="ocean_rig_D_level.glb", cam=(1250, -650, 250), target=(825, 0, 90), lens=42,
         hide=["ocean_drum", "peg_", "power_box", "electronics_box"],
         labels=[("GT2 spool, line wound about 8 turns", (811, -13.5, 60), (-250, 110)),
                 ("NEMA 17 behind the vertical plate", (811, 25, 60), (130, 100)),
                 ("Line up to the idler", (800, -13.5, 180), (120, -60)),
                 ("Motor plate and foot block start at X = 790", (800, -7, 8), (-250, 170))]),
    dict(name="3d-D-05-pulley-2to1", glb="ocean_rig_D_level.glb", cam=(960, -420, 452), target=(775, 0, 172), lens=40,
         hide=["ocean_drum", "peg_", "power_box", "electronics_box"],
         labels=[("Dead-end eye under the arm", (760, -13.5, 276), (-260, -10)),
                 ("Fixed idler on the portal arm", (790, -13.5, 272), (70, -50)),
                 ("Left leg: dead end to the movable pulley", (760, -13.5, 212), (-300, 20)),
                 ("Right leg: movable pulley to the idler", (775, -13.5, 182), (70, 40)),
                 ("Movable GT2 pulley in a plywood U bracket", (766, -13.5, 103), (-330, 60)),
                 ("Slat free end", (772, 0, 80), (-90, 110)),
                 ("Line down to the winch", (800, -13.5, 122), (130, 80))]),
    dict(name="3d-D-06-side-low", glb="ocean_rig_D_tiltm5.glb", cam=(420, -1750, 140), target=(420, 0, 140), lens=38, hide=[],
         labels=[("Slat rests on the felt pad on the base (lower stop)", (775, -60, 4), (-250, 120)),
                 ("Drum top 159 mm (162 mm at level)", (150, -350, 130), (-30, -110)),
                 ("Portal top 308 mm", (862, -37, 308), (-30, -40)),
                 ("Pivot axle 32 mm above the base", (0, -150, 32), (-60, 130)),
                 ("Electronics box and power box beside the winch", (840, -115, 70), (-120, 90))]),
]


def mm(v):
    return Vector((v[0] * 0.001, v[1] * 0.001, v[2] * 0.001))


def to_gltf_space(v):
    """CAD millimetres (Z up) to the Blender scene the glTF importer builds (metres, Z up)."""
    return mm(v)


def look_at(obj, target):
    t = Vector(target) if not isinstance(target, Vector) else target
    d = t - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def draw_labels(view, sc, cam_obj):
    """Draw leader-line labels onto the rendered PNG (Pillow)."""
    from bpy_extras.object_utils import world_to_camera_view
    from PIL import Image, ImageDraw, ImageFont

    path = sc.render.filepath
    img = Image.open(path).convert("RGB")
    W, H = img.size
    d = ImageDraw.Draw(img)
    font = None
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            font = ImageFont.truetype(f, 20)
            break
        except OSError:
            pass
    if font is None:
        font = ImageFont.load_default()
    placed = []
    for text, pt, (dx, dy) in view["labels"]:
        co = world_to_camera_view(sc, cam_obj, to_gltf_space(pt))
        ax, ay = co.x * W, (1 - co.y) * H
        l, t_, r, b = d.textbbox((0, 0), text, font=font)
        w, h = r - l + 14, b - t_ + 10
        bx = min(max(ax + dx - w / 2, 6), W - w - 6)
        by = min(max(ay + dy, 6), H - h - 6)
        for _ in range(40):  # nudge down while overlapping an earlier label
            if any(not (bx + w < px or px + pw < bx or by + h < py or py + ph < by) for px, py, pw, ph in placed):
                by += h + 6
            else:
                break
        by = min(by, H - h - 6)
        placed.append((bx, by, w, h))
        cx, cy = min(max(ax, bx), bx + w), min(max(ay, by), by + h)
        d.line([(cx, cy), (ax, ay)], fill=(0, 0, 0), width=2)
        d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=(255, 255, 255), outline=(0, 0, 0), width=2)
        d.rectangle([bx, by, bx + w, by + h], fill=(255, 255, 255), outline=(0, 0, 0), width=2)
        d.text((bx + 7 - l, by + 5 - t_), text, font=font, fill=(0, 0, 0))
    # 256-colour palette: about 0.4 MB instead of 1 MB per picture, fine for line-art-like renders
    img.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)


def render(view):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, "export", view["glb"]))
    for o in list(bpy.data.objects):
        if any(o.name.startswith(h) for h in view["hide"]):
            bpy.data.objects.remove(o, do_unlink=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1500, 950
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.60, 0.65, 0.72, 1)
    bg.inputs[1].default_value = 0.45
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0.1, 0, -0.016))
    fl = bpy.context.object
    m = bpy.data.materials.new("floor")
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.55, 0.57, 0.60, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    fl.data.materials.append(m)
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy = 1.6
    sun.angle = math.radians(8)
    so = bpy.data.objects.new("sun", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(50), math.radians(10), math.radians(35))
    area = bpy.data.lights.new("fill", "AREA")
    area.energy = 40
    area.size = 3
    ao = bpy.data.objects.new("fill", area)
    sc.collection.objects.link(ao)
    ao.location = (-1.5, -1.5, 1.8)
    look_at(ao, Vector((0.2, 0, 0.2)))
    cam = bpy.data.cameras.new("cam")
    cam.lens = view["lens"]
    cam.clip_start, cam.clip_end = 0.01, 20
    co = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(co)
    co.location = to_gltf_space(view["cam"])
    look_at(co, to_gltf_space(view["target"]))
    sc.camera = co
    sc.render.filepath = os.path.join(OUT, view["name"] + ".png")
    bpy.ops.render.render(write_still=True)
    bpy.context.view_layer.update()
    draw_labels(view, sc, co)
    print("rendered", sc.render.filepath)


only = [a for a in argv if a.startswith("3d-")]
for v in VIEWS:
    if not only or v["name"] in only:
        render(v)
