# 3D model of the Living Room Ocean rig

A parametric 3D model of the hardware proposals in [`docs/overview.md`](../docs/overview.md), written in Python with the open-source CAD kernel [CadQuery](https://github.com/CadQuery/cadquery). It is part of the proposal and is **not a decision**: no part is ordered, and all tilt angles are working assumptions (TODO: hand test, see [`docs/overview.md`](../docs/overview.md), section 6).

## What is in here

| File | Purpose |
|---|---|
| `ocean_rig.py` | The model. Parameters are in `P` (A, B) and `PC` (C, D). Builds the assembly, runs the clash check and writes STEP, STL and GLB. |
| `render_blender.py` | Renders the PNG views in `docs/img/3d/` with Blender (Cycles, headless) from the GLB files, with labels. |
| `drive_calcs.py` | Torque, speed, resolution and force numbers for the four variants. Plain Python. |
| `export/` | The small committed export set, see below. |
| `requirements.txt` | Python packages used. |

## Variants

| Variant | Layout | Tilt range (working assumption) | Document |
|---|---|---|---|
| `A` | board on a centre pivot + T8 lead screw | ±12° | [variant A](../docs/variant-a-board-screw.md) |
| `B` | the same frame, closed string loop on a GT2 spool | ±12° | [variant B](../docs/variant-b-board-string.md) |
| `C` | one slat 820 × 120 × 18 on an end pivot 180 mm above the base, lead screw at the free end, two drum seat pads, lower stop block, upper stop post and arm | ±5° | [variant C](../docs/variant-c-slat-bellows.md) |
| `D` | the same slat and pads as C, built low (axle 32.2 mm above the base, the base plate is the lower stop with a felt pad, upper stop post and arm), driven by one string reeved 2:1: GT2 spool on a motor plate, fixed idler pulley under a portal arm (top 308 mm above the base, drum top 162 mm), movable pulley in a bracket on the slat, dead-end eye under the arm, electronics and power boxes beside the winch | ±5° | [variant D](../docs/variant-d-slat-string.md) |

The first bellows draft (full board on hinges, string, portal, strut) is **superseded** by C and D and no longer modelled; its numbers are kept in `drive_calcs.py` for the record.

Coordinates in millimetres: X is the long axis (drive side +X), Y along the pivot axis, Z up, origin on the base plate at the pivot axis. A positive tilt lifts the drive side (+X) (in C and D the free end).

## Regenerate

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r cad/requirements.txt

python cad/ocean_rig.py --all                    # the committed export set (18 files), see below
python cad/ocean_rig.py --variant C --tilt -4    # one pose, GLB only
python cad/ocean_rig.py --variant C --tilt 0 --full   # STEP, STL and GLB of one pose
python cad/ocean_rig.py --variant C --check      # clash check over the tilt range
python cad/drive_calcs.py                        # drive numbers
```

Options: `--all`, `--variant A|B|C|D`, `--tilt DEGREES`, `--full`, `--out DIR`, `--check`, `--no-glb`.

## The committed export set (18 files, 11.9 MB)

The model source is the **source of truth**; the files in `export/` are generated and committed only so that people without Python can look at the model.

| Files | What |
|---|---|
| `ocean_rig_A_level`, `ocean_rig_B_level`, `ocean_rig_C_level`, `ocean_rig_D_level` as `.step`, `.stl`, `.glb` | 4 variants × 3 formats = **12 files**: STEP (FreeCAD and other CAD tools, with part names and colours), one combined STL (viewable on GitHub), one GLB (colours, Blender) |
| `ocean_rig_A_tiltp10.glb`, `ocean_rig_B_tiltp10.glb`, `ocean_rig_C_tiltp4.glb`, `ocean_rig_C_tiltm4.glb`, `ocean_rig_D_tiltp4.glb`, `ocean_rig_D_tiltm5.glb` | **6 files**: tilted GLB poses that the renders use (D's −5° pose is the free end resting on the base) |

**4 STEP + 4 STL + 10 GLB = 18 files.** The earlier export had 157 files (16.5 MB): one STL per part (about 47 per variant), `parts.json`, and a STEP, STL and GLB for the level and the tilted pose of each variant. The per-part STLs were dropped because most parts are plain boxes and cylinders, the STEP file already holds every part with its name and colour (open it in FreeCAD and export a single part from there), and the combined STL and GLB carry the whole assembly. The tilted STEP and STL files were dropped because the GLB poses are enough for the renders.

Parts carry the names of the BOM (for example `pivot_rod`, `kp08_block_1`, `slot_clevis_plate_1`, `t8_lead_screw`, `gt2_spool`, `slat`).

The clash check intersects all part pairs at several tilt angles and reports overlaps above 0.5 mm³. The only intended overlap that is ignored is the string on a pulley, a spool or in an eye (B, D). A slat or board resting on the felt of a hard stop at the end of its range is reported, not ignored. C and D are checked from −5° to +5°, A and B from −12° to +12°.

## Open the files

- **FreeCAD:** File → Open, choose a `.step` file. The tree shows the part names and colours.
- **Blender:** File → Import → glTF 2.0 (`.glb`) for colours, or Import → STL for the combined mesh. The scene unit is metres.
- **GitHub or any STL viewer:** open an `.stl` file. GitHub shows STL files in the browser, but not GLB.

## Render the pictures

Install `bpy` in a separate environment, then:

```bash
pip install bpy==5.3.0 pillow numpy
python cad/render_blender.py                          # all views to docs/img/3d/
python cad/render_blender.py --samples 128 3d-C-04-drive-closeup
```

Without the `bpy` module, run it inside Blender: `blender --background --python cad/render_blender.py -- --out docs/img/3d`. The labels are placed from the CAD coordinates in the `VIEWS` list of the script. The script reduces each PNG to a 256-colour palette (about 0.4 MB instead of 1 MB per picture); the 24 pictures take about 10.6 MB. Ten of them are D and the comparison set: the four `3d-cmp-*` pictures use the same camera for all four variants and are embedded in [`docs/overview.md`](../docs/overview.md); the six `3d-D-*` pictures (including the 2:1 close-up `3d-D-05-pulley-2to1`) belong to the variant D document.

## Git LFS: not used, and why

**Decision (a proposal, not an owner decision): no Git LFS for now.** Reasons:

- The generated files are small: 18 files, 11.9 MB, the biggest one 1.6 MB. GitHub recommends objects of about 1 MB and blocks files above 100 MB, so nothing here is near a limit. The repository is small (recommended: under 1 GB).
- LFS has a cost on every clone: LFS bandwidth and storage are metered per account (GitHub Free: 10 GiB each per month, at the time of writing), and each pushed new version of a tracked file counts as storage again. Every clone, CI job and agent checkout that downloads LFS objects counts as bandwidth. For a repository whose agents clone often, that is a cost without a benefit at this size.
- Plain Git compresses and de-duplicates well enough, and the files change in few commits. PRs are squash-merged, so intermediate versions of the generated files do not reach the history of `main`.
- GitHub's own advice for programmatically generated files is to keep them out of Git. The source is the generator, so the committed export set is deliberately small and optional.

**When to revisit.** Introduce LFS (`.gitattributes` with `*.step`, `*.stl`, `*.glb`, `*.png` under `docs/img/3d/`) when one of these is true: a single generated file grows above about 5 to 10 MB (for example a finer mesh or a real scanned drum), or the committed generated binaries together exceed about 50 MB, or they change in many commits. Enabling LFS later needs **no history rewrite**: `.gitattributes` affects new commits only, and the old small blobs just stay. (`git lfs migrate` would rewrite history and is not allowed by [`AGENTS.md`](../AGENTS.md).) The cheaper first step is to stop committing the STL and keep STEP and GLB, or to commit no export at all and attach it to a release.

The PNG renders (about 10.6 MB) are the biggest binaries in the repository; together with the exports (11.9 MB) the generated binaries are about 22.4 MB, still well under the 50 MB threshold, and the biggest single file is 1.6 MB. They are reduced to 256 colours; if more are added, render them smaller (1200 px) before thinking about LFS.

## Limits of the model

- Simplified shapes: the drum is a rim and two skins, the motor a box with a shaft, the electronics are placeholder boxes. Fasteners, wires, the wiring and the pulley teeth are not modelled.
- The string in B and D is drawn 1.2 mm thick so that it is visible (real: about 0.3 mm). Stretch, slip and sag are not simulated.
- All angles are working assumptions; stop blocks are placed from the angle parameters.
- The numbers in `drive_calcs.py` are first estimates to rank options, not a design certificate.

## Tools and licenses

The tools run on the developer's machine and nothing from them is shipped. Licenses as declared in the package metadata: CadQuery 2.8.0 (Apache-2.0), trimesh 5.2.2 (MIT), Pillow (MIT-CMU), NumPy (BSD-3-Clause and others), bpy 5.3.0 (GPL-3.0). See [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).
