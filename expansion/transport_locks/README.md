# Transport locks

3D-printed parts for carrying the rover in a car:

- **Corner lock** (`corner_lock_half`): a collar that ties each corner assembly
  to the fixed servo mount above it, so the corner's weight and the steering
  rest on the lock instead of the servo spline. Two identical halves per corner.
- **Wheel well** (`wheel_well`): one of six identical cradles screwed to a
  plywood baseboard, which stop the wheels rolling and steering.

Why the parts look the way they do, and the measurements behind them, are in
[DESIGN.md](DESIGN.md).

This README covers how to review and change the designs. The one rule: **the
files in `3d_models/` are generated from the Python sources in `cad/`. Never
edit or export them by hand.** Follow the steps below, and the STEP and STL
files will always match each other and the sources.

## Files

| Path | What it is |
| --- | --- |
| `cad/corner_lock.py`, `cad/wheel_well.py` | One CadQuery source per part. The key dimensions are named parameters at the top of each file, with a comment saying where each value comes from. |
| `cad/common.py` | goBILDA grid dimensions and shared helpers, including `export()`, which writes a part's STEP and STL. |
| `cad/build_all.py` | Rebuilds every part, runs the fit checks and writes `3d_models/`. |
| `cad/view.py` | Shows a part, with the aluminium parts around it, in the OCP CAD Viewer extension for VS Code. |
| `cad/requirements.txt` | Pinned Python packages (`cadquery`, `ocp_vscode`). |
| `3d_models/*.step` | STEP (AP214, millimetres), for OnShape. |
| `3d_models/*.stl` | STL, for the slicer. |
| `3d_models/*_fit_check.step` | Assemblies of a part with the aluminium around it, for looking at the fit. **Don't print these.** |

## How the files stay in sync

`build_all.py` builds each part once, as a single solid, and `export()` writes
the `.step` and the `.stl` from that same solid in one call. So the two files
can only drift apart if someone changes one of them by some other route.

The exports are also reproducible: the same sources always give byte-identical
files. (`common.py` fixes the timestamp OpenCascade writes into each STEP file,
and the order it writes an assembly's colours in, which would otherwise change
on every run.) So after a rebuild, `git status` tells you whether the committed
files match the sources: if `3d_models/` shows no changes, they match.

That gives four rules:

1. **Change the design only in `cad/*.py`.** Don't save a STEP back from
   OnShape, or an STL from the slicer or another tool, into `3d_models/`. If
   you try an idea in OnShape, copy the dimensions back into the parameters.
2. **Always rebuild with `build_all.py`**, never a single part's script. It
   rebuilds everything, so a change in `common.py` reaches every part.
3. **Commit `cad/` and `3d_models/` together**, in the same commit. A commit
   that changes one without the other is out of sync.
4. **Don't commit outputs from a failed build.** `build_all.py` writes the
   files even when a fit check fails, so read its last line before you commit.

## Setup

Everything runs in the repo's single venv, `.venv` at the repo root. If you
don't have it yet, set it up as described in the repo's `CLAUDE.md` (the root
`requirements.txt` first, then `cad/requirements.txt` as a separate command).
Run every command below **from the repo root**.

To view parts in VS Code, also install the OCP CAD Viewer extension:

```sh
code --install-extension bernhard-42.ocp-cad-viewer
```

Keep the `ocp_vscode` pin in `cad/requirements.txt` at the same version as the
extension. When the extension updates, bump the pin and reinstall.

## Reviewing a design

**Look at it.** Pick whichever suits you:

- **VS Code:** open the viewer (the OCP CAD Viewer icon in the activity bar,
  then *Open viewer*), then run one of:
  ```sh
  .venv/bin/python expansion/transport_locks/cad/view.py corner_lock   # lock halves, thumbscrews, aluminium
  .venv/bin/python expansion/transport_locks/cad/view.py wheel_well    # well with the tire in it
  .venv/bin/python expansion/transport_locks/cad/view.py expansion/transport_locks/3d_models/wheel_well.step
  ```
  `view.py corner_lock` and `view.py wheel_well` build the scene straight from
  the sources, so they show changes that haven't been rebuilt into
  `3d_models/` yet. Giving it a `.step` path shows exactly what's in
  `3d_models/`.
- **OnShape:** import a `.step` (*Insert > Import*, or drag the file into a
  Part Studio). Import the `*_fit_check.step` file to see the part with the
  aluminium around it.
- **Slicer:** open the `.stl` to check the print orientation, supports and
  print time.

**Check a change (a commit or a PR).** Before you approve a change to these
parts:

1. In the diff, look at the parameter changes in `cad/*.py` and check the
   comments still explain the values. Check that `3d_models/` changed in the
   same commit, for every part the change affects.
2. Rebuild, and check that it passes:
   ```sh
   .venv/bin/python expansion/transport_locks/cad/build_all.py
   ```
   Each fit check prints the volume shared between a printed part and the
   aluminium (or the tire). Every value must be `0.000`, and the last line
   must be `ALL FIT CHECKS PASSED`.
3. Check that the committed files match what the sources produce:
   ```sh
   git status --short expansion/transport_locks/3d_models
   ```
   No output means they're in sync. Any file listed is out of sync: the
   change's author forgot to rebuild or to commit that file. In that case,
   throw the rebuilt files away so your working copy matches the commit again:
   ```sh
   git checkout -- expansion/transport_locks/3d_models
   ```

## Changing a design

1. **Edit the parameters** at the top of `cad/corner_lock.py` or
   `cad/wheel_well.py`. They're grouped into measured values, goBILDA geometry
   and design choices. A new measurement on the rover goes in the measurements
   appendix of [DESIGN.md](DESIGN.md) as well as in the parameter. Change the
   functions below the parameters only when the shape itself has to change.
2. **Preview** with `view.py` (see above). It rebuilds from the source each
   time you run it, so you can try values without writing any files.
3. **Rebuild**:
   ```sh
   .venv/bin/python expansion/transport_locks/cad/build_all.py
   ```
   If a fit check fails, fix the parameters and rebuild. Don't commit until it
   prints `ALL FIT CHECKS PASSED`.
4. **Commit the source and the outputs together**:
   ```sh
   git add expansion/transport_locks/cad expansion/transport_locks/3d_models
   git commit
   ```
   Commit every file the rebuild changed, including the `*_fit_check.step`
   files. If your edit didn't change any geometry (a comment, say), the rebuild
   leaves `3d_models/` unchanged and there's nothing to add.
5. **Print and test** one part before printing the full set. DESIGN.md has the
   test plan.

### Adding, renaming or removing a part

- **New part:** add `cad/<part>.py` with a `build()` that runs its fit checks,
  calls `export()` and returns `True` if they pass. Then add the module to the
  tuple in `build_all.py`, add a scene to `SCENES` in `view.py`, and list the
  part in this README. Use `export()` and `export_assembly()` from `common.py`
  rather than CadQuery's exporters directly, or the new files won't be
  reproducible.
- **Renamed or removed part:** `build_all.py` never deletes anything, so the
  old files would stay in `3d_models/`. Delete them with `git rm`, in the same
  commit as the source change.
