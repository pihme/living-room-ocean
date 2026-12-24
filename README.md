# Living Room Ocean

Living Room Ocean is a quiet, USB-powered motor control that slowly tilts an ocean drum so it sounds like waves in the living room.

Status: concept stage. No hardware has been ordered and there is no firmware yet.

## Requirements

Not decided yet. Power comes over USB (a power bank works); a mains adapter is fine too.

The hardware proposals are in [docs/overview.md](docs/overview.md): a comparison of four mechanical variants (A board + lead screw, B board + string loop, C one slat on an end pivot with a lead screw, D the same slat with a string winch), with one document per variant, drawings and a bill of materials. They are proposals for the owner's decision, not recorded decisions, and the tilt angles are still a TODO. A parametric 3D model of all four variants is in [cad/](cad/README.md).

## Hardware safety

All designs in this repo are unbuilt, untested concepts; no physical prototype has been tested yet.

- Moving parts create pinch points: at the pivot, at the tilting board or slat, at the lead screw or string/pulley drive, and at the end stops.
- On power loss, the string-driven variants (notably variant D) are not self-locking, and the lever can drop onto the lower stop or the base plate.
- Anyone building a prototype does so at their own risk and should verify mechanical clearances, motor current limits, and electrical safety before powering it up.

## Getting started

```bash
git clone https://github.com/pihme/living-room-ocean.git
cd living-room-ocean
# nothing to build yet
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security issues: [SECURITY.md](SECURITY.md).

## How this project is built

Living Room Ocean is developed agent-first. AI coding agents write all code,
tests, and documentation, and review each other's changes, under human
direction: specs, design decisions, and acceptance based on observed
behaviour and test results. No human reads the code line by line. This
is a deliberate choice. Quality rests on automated tests, CI, and
independent agent review.

Evaluate the code against your own requirements before you depend on it.
Found a problem? Open an issue.

## License

Software, firmware and code (including the CAD scripts in `cad/`) are licensed under the [GNU Lesser General Public License v3.0 or later](LICENSES/LGPL-3.0-or-later.txt) (`LGPL-3.0-or-later`). Hardware designs, CAD models and exports, drawings and documentation are licensed under the [CERN Open Hardware Licence Version 2 - Weakly Reciprocal](LICENSES/CERN-OHL-W-2.0.txt) (`CERN-OHL-W-2.0`). See [LICENSE](LICENSE) for the overview.

Third-party software and its licenses: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
