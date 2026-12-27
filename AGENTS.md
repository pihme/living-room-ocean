# AGENTS.md

This file is for the coding agent working in this repo. Read it at the start of a session.

## What this repo is

**Living Room Ocean** is a quiet, USB-powered motor control that slowly tilts an ocean drum so it sounds like waves in the living room. Stage 1 runs on its own once switched on; stage 2 adds controls (button, timer, phone app) and an optional microphone. The repo is in the concept stage: no hardware has been ordered and there is no firmware yet (only the CAD scripts in `cad/`). Spec and decisions: `SPEC.md`. User docs: `README.md`.

License: **LGPL-3.0-or-later** for software, firmware and code (including `cad/*.py`), **CERN-OHL-W-2.0** for hardware designs, CAD models/exports, drawings and documentation (`cad/export/`, `docs/`). Overview in `LICENSE`, full texts in `LICENSES/`. Do not change the licenses without the owner's decision.

## How to work here

Stack: not decided yet (hardware concept first). Layout: the presets files, plus the hardware proposals in `docs/` (`concept.md` is only an index; start at `docs/overview.md`, then `variant-a-board-screw.md`, `variant-b-board-string.md`, `variant-c-slat-bellows.md`, `variant-d-slat-string.md` and the shared `common.md`; drawings in `docs/img/`, awaiting the owner's decision, not a decision; the tilt angles are a TODO until a hand test) and `cad/` (parametric CadQuery 3D model with a small committed export set and renders, see `cad/README.md`; regenerate with `python cad/ocean_rig.py --all` and the renders in `docs/img/3d/` when the dimensions in the variant documents change; no per-part STL files, no Git LFS for now). Invariants once hardware exists: the motors must stay quiet enough not to drown out the drum, and the build avoids soldering (plug connectors, screw terminals, pre-soldered modules).

- Reference environment: `nix/reference-env` (devShell) is binding for build and test. Run them as `nix develop ./nix/reference-env -c <cmd>`, locally and in CI; local and CI must match. Nix (capitalized) is the Nix package manager, not the German word "nix" ("nothing"): in repos with this reference environment, install and use Nix on the machine for local builds and tests. Downloading the environment's derivations into `/nix/store` via `nix develop` is expected and wanted for these local builds and tests. `-c` takes a single executable, so use `bash -c '...'` for shell syntax. Add language tools there. Extra tools (browsers, native libraries, pinned binaries) each get their own flake under `nix/<purpose>`, and that flake's devShell takes the reference environment with `inputsFrom` when a command needs both. Each `flake.lock` is committed and updated by Dependabot. A lock is a release input when CI builds a released artifact inside that environment and the artifact depends on it (for example the Go toolchain of a released binary): Dependabot then updates it as `fix(deps):`, which cuts a patch release, and the lock is a release path in `.github/release.json`. Other locks are updated as `chore(deps):`. No lock is a release input yet.
- Tests: `make test` must pass before anything lands on `main` once a `Makefile` exists (there is none yet). Tests stay offline: no real accounts, tokens or live services.

## Shared rules

Team roles, labels, handover, merging and release mode: `docs/agents/team.md`. Same in every repo; change it in presets first.

### Dependabot PRs

- Commit prefixes (set in `.github/dependabot.yml`): runtime dependencies, shipped Docker base images and the Nix locks that are release inputs `fix(deps):` (patch release), dev dependencies `chore(deps-dev):`, GitHub Actions `ci(deps):`, images that are not shipped (examples, tests) and other Nix locks `chore(deps):`.
- Never merge a Dependabot PR on green CI alone. Dependabot PRs arrive with `ready-for-maintainer` (set by `.github/dependabot.yml`); Maintainer reviews the content and sets `ready-for-qa`; QA merges (squash, keep the Dependabot title). Decisions go to the owner with `ready-for-human`.
- No Dependabot PRs are handed on during a release. Release PRs from 1.0.0 on are merged only by the owner. Details: `docs/agents/team.md`.

### Commits and changes

- [Conventional Commits](https://www.conventionalcommits.org/) for every commit and squash-merge title, optional scope, `!` for breaking changes.
- Small, focused changes; keep `AGENTS.md` and docs current in the same change.
- Findings you do not fix right away become issues (matching issue form), not hidden commits.
- **Never force-push** or rewrite pushed history; do not delete tags.
- **Never write the skip-CI token** (`skip` and `ci` in square brackets, or a variant) in a commit message, not even quoted: CI and the release are skipped.

### Verify before claiming

- Run the command and cite its actual output; do not infer a result from reading code. For a bug fix, check that the test fails without the fix. State explicitly what could not be verified instead of implying it passed.
- After any push, run `git rev-list --count origin/<branch>..HEAD` and report the branch as pushed only when it prints `0`.
- Before `git reset --hard` or `git rebase`, record `git rev-parse HEAD`, so committed work is not lost.

### Versions and releases

- SemVer; `feat:` bumps minor, `fix:`/`perf:` patch, breaking changes major. Other types do not release.
- A specific version (such as 1.0) only when the owner decided it, the way the release tool supports it.
- **Never tag, bump versions or create releases by hand.** The release tool does it after CI passes on `main`.

### Third-party notices

- `THIRD_PARTY_NOTICES.md` lists everything the project contains, bundles or runs from others, taken from the real dependency metadata. Never guess a license. Update it with every dependency change and ship it with every artifact.

### Secrets

- **Never commit, print, log or paste secrets** (tokens, keys, credentials, `.env`, session files, real service responses) anywhere: code, fixtures, issues, PRs, commits. Use synthetic fixtures.
- Report security problems privately (`SECURITY.md`), never in a public issue.

### Contributions

- Outside pull requests are not accepted (see `CONTRIBUTING.md`); issues are.
- `CONTRIBUTING.md` is only for outside people; internal rules stay here.

### Website

- No site yet. If one is added later, it is generated onto `gh-pages` from outside this repo; never edit `gh-pages` by hand or merge it into `main`, and the repo description is the site tagline.

## Do not invent

- No decisions are recorded yet. Do not pick a stack, controller or motor on your own; that is the owner's call.

## Agent skills

- Issue tracker: GitHub issues in `pihme/living-room-ocean` via `gh`, see `docs/agents/issue-tracker.md`.
- Triage labels: `docs/agents/triage-labels.md` (owners and colors in `team.md`).
- Domain docs: decisions in `SPEC.md`, optional `GLOSSARY.md`, see `docs/agents/domain.md`.
