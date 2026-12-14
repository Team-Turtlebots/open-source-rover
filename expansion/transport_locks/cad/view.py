"""Show a part, with the parts around it, in OCP CAD Viewer.

Needs the OCP CAD Viewer extension (bernhard-42.ocp-cad-viewer) in VS Code and
the matching ocp_vscode package in the repo's .venv. Open the viewer first: the
OCP CAD Viewer icon in the activity bar, then "Open viewer". Then, from the
repo root:

    .venv/bin/python expansion/transport_locks/cad/view.py corner_lock   # lock halves, thumbscrews, aluminium
    .venv/bin/python expansion/transport_locks/cad/view.py wheel_well    # well with the tire in it
    .venv/bin/python expansion/transport_locks/cad/view.py expansion/transport_locks/3d_models/corner_lock_fit_check.step

(Calling the venv's Python by a path with `..` in it makes Python 3.14 print
sys.prefix warnings.)

The scenes are built from the CAD sources, so a changed parameter shows up
without running build_all.py first.
"""
import sys

import cadquery as cq
from ocp_vscode import get_port, show

ORANGE, ALU, DARK, TIRE = "#ff7300", "#bfbfc7", "#333333", "#222222"


def corner_lock_scene():
    import corner_lock as c
    a = c.half()
    b = a.rotate((0, 0, 0), (0, 0, 1), 180)
    return [
        ("lock half A", a, ORANGE, 1.0),
        ("lock half B", b, ORANGE, 1.0),
        ("thumbscrews A", c.thumbscrews(1), DARK, 1.0),
        ("thumbscrews B", c.thumbscrews(-1), DARK, 1.0),
        ("corner channel 1121", c.corner_channel(), ALU, 0.6),
        ("fixed mount 1120", c.fixed_mount(), ALU, 0.6),
        ("servo block screw heads", c.screw_heads(), ALU, 0.6),
        ("hub and goRail leg", c.hub_and_leg(), ALU, 0.6),
    ]


def wheel_well_scene():
    import wheel_well as w
    return [
        ("wheel well", w.well(), ORANGE, 1.0),
        ("tire", w.tire(), TIRE, 0.3),
    ]


SCENES = {"corner_lock": corner_lock_scene, "wheel_well": wheel_well_scene}


def main(arg):
    if arg in SCENES:
        scene = SCENES[arg]()
    elif arg.lower().endswith((".step", ".stp")):
        scene = [(arg.rsplit("/", 1)[-1], cq.importers.importStep(arg), ORANGE, 1.0)]
    else:
        raise SystemExit(f"usage: view.py {{{'|'.join(SCENES)}|file.step}}")
    if get_port() is None:
        raise SystemExit("No OCP CAD Viewer is open. Open it in VS Code first: "
                         "the OCP CAD Viewer icon in the activity bar, then 'Open viewer'.")
    names, objs, colors, alphas = zip(*scene)
    show(*objs, names=list(names), colors=list(colors), alphas=list(alphas))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "corner_lock")
