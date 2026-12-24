# Third-party software

Living Room Ocean itself is licensed under [LGPL-3.0-or-later](LICENSES/LGPL-3.0-or-later.txt) (software and code) and [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt) (hardware, CAD and documentation); see [LICENSE](LICENSE). This file lists the third-party software it contains or runs, with the notices their licenses ask for.

There are no third-party runtime dependencies yet.

## Development tools (not shipped)

The 3D model in `cad/` is generated with the tools below on the developer's machine. None of them is contained in this repository or in a release. Licenses are as declared in the package metadata of the versions used (see `cad/requirements.txt`).

| Tool | Version | License |
|---|---|---|
| CadQuery | 2.8.0 | Apache-2.0 |
| trimesh | 5.2.2 | MIT |
| NumPy | 2.5.5 | BSD-3-Clause and others (see its metadata) |
| Pillow | 13.0.0 | MIT-CMU |
| bpy (Blender as a Python module, renders only) | 5.3.0 | GPL-3.0 |
