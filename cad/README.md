# 3D model of the Living Room Ocean rig

A parametric 3D model of the hardware proposal in [`docs/concept.md`](../docs/concept.md), written in Python with the open-source CAD kernel [CadQuery](https://github.com/CadQuery/cadquery). It is part of the proposal and is **not a decision**: no part is ordered and the dimensions follow the concept document.

## What is in here

| File | Purpose |
|---|---|
| `ocean_rig.py` | The model. Parameters are in the `P` dictionary at the top. Builds the assembly, runs the clash check and writes STEP, STL and GLB. |
| `render_blender.py` | Renders the PNG views in `docs/img/3d/` with Blender (Cycles, headless) from the GLB files, with labels. |
| `drive_calcs.py` | Torque, speed, resolution and force numbers for the drives (screw, string loop, edge hinge) used in section 10 of the concept. Plain Python. |
| `export/<variant>/` | Generated files, see below. |
| `requirements.txt` | Python packages used. |

## Variants

| Variant | Layout | Tilt range |
|---|---|---|
| `A` | centre pivot + T8 lead screw (the proposal) | ±12° |
| `B` | centre pivot + closed string loop on a GT2 spool, same frame as A | ±12° |
| `C` | edge hinge ("bellows") + single string winch, counter-assist as a placeholder | −4.5° to +10.5° |

Variant D (edge hinge + screw) is only calculated, not modelled.

Coordinates in millimetres: X is the long axis of the S2 batten (drive side +X), Y along the pivot axis, Z up, origin on the base plate at the pivot axis. A positive tilt lifts the drive side (+X) in A and B, and the far edge in C.

## Regenerate

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r cad/requirements.txt

python cad/ocean_rig.py                          # A, level
python cad/ocean_rig.py --tilt 10                # A, tilted by +10 degrees
python cad/ocean_rig.py --variant B --tilt 10
python cad/ocean_rig.py --variant C --tilt 8
python cad/ocean_rig.py --variant B --check      # clash check over the tilt range
python cad/drive_calcs.py                        # drive numbers
```

Options: `--variant A|B|C`, `--tilt DEGREES`, `--out DIR`, `--check`, `--no-glb`. Output per variant in `cad/export/<variant>/`:

- `ocean_rig_<variant>_<tag>.step`: assembly with part names and colours (`<tag>` is `level` or `tiltp10`).
- `ocean_rig_<variant>_<tag>.stl`: all parts combined.
- `ocean_rig_<variant>_<tag>.glb`: glTF binary with colours and part names.
- `stl/`: one STL per part (level assembly only), `parts.json`: part list with id, label and group.

Parts carry the names of the BOM in the concept document (for example `pivot_rod`, `kp08_block_1`, `slot_clevis_plate_1`, `t8_lead_screw`, `gt2_spool`).

The clash check intersects all part pairs at several tilt angles and reports overlaps above 0.5 mm³. Intended contacts are ignored (line on a pulley or in an eye, spring ends). Overlaps that remain are the board touching the felt of a hard stop at the end of the range.

## Open the files

- **FreeCAD:** File → Open, choose a `.step` file. The tree shows the part names and colours.
- **Blender:** File → Import → glTF 2.0 (`.glb`) for colours, or Import → STL (per part) for single parts. The scene unit is metres.
- **GitHub or any STL viewer:** open an `.stl` file. GitHub shows STL files in the browser, but not GLB.

## Render the pictures

Install `bpy` in a separate environment, then:

```bash
pip install bpy==5.3.0 pillow numpy
python cad/render_blender.py                          # all views to docs/img/3d/
python cad/render_blender.py --samples 128 3d-B-03-drive-closeup
```

Without the `bpy` module, run it inside Blender: `blender --background --python cad/render_blender.py -- --out docs/img/3d`. The labels are placed from the CAD coordinates in the `VIEWS` list of the script.

## Limits of the model

- Simplified shapes: the drum is a rim and two skins, the motor a box with a shaft, the electronics are placeholder boxes. Fasteners, wires, the wiring and the pulley teeth are not modelled.
- The string is drawn 1.2 mm thick so that it is visible (real: about 0.3 mm). The counter-assist in variant C is a placeholder for a gas strut or a soft spring.
- The line, springs and stops are shown at their nominal positions. Stretch, slip and sag are not simulated.
- The numbers in `drive_calcs.py` are first estimates to rank options, not a design certificate.

## Tools and licenses

The tools run on the developer's machine and nothing from them is shipped. Licenses as declared in the package metadata: CadQuery 2.8.0 (Apache-2.0), trimesh 5.2.2 (MIT), Pillow (MIT-CMU), NumPy (BSD-3-Clause and others), bpy 5.3.0 (GPL-3.0). See [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).
