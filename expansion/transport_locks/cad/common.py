"""Shared helpers for the transport-lock CAD scripts.

Every part is exported as STEP (AP214, millimetres) for OnShape and as STL for
slicing. Outputs go to ../3d_models/.
"""
from pathlib import Path

import cadquery as cq

OUT = Path(__file__).resolve().parent.parent / "3d_models"

# goBILDA grid system, checked against goBILDA's STEP files for 1120-0001-0048,
# 1121-0004-0120 and 1111-0003-0001.
GRID = 8.0          # hole pitch
HOLE_D = 4.0        # grid hole diameter (clearance for M4)
SHEET_T = 2.5       # wall thickness of goBILDA channels and brackets
CHANNEL_W = 48.0    # outside width of 1120 / 1121 channels and 1111 brackets


def box(x0, x1, y0, y1, z0, z1):
    """Axis-aligned box from min/max coordinates."""
    return (cq.Workplane("XY")
            .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def cyl(d, length, origin, axis):
    """Cylinder of diameter d starting at origin and running `length` along axis 'x', 'y' or 'z' (prefix '-' to reverse)."""
    sign = -1 if axis.startswith("-") else 1
    ax = axis.lstrip("-")
    plane = {"x": "YZ", "y": "XZ", "z": "XY"}[ax]
    c = cq.Workplane(plane).circle(d / 2).extrude(length)
    # Workplane("XZ") extrudes along -Y, so normalise to +axis first.
    if ax == "y":
        c = c.mirror("XZ")
    if sign < 0:
        c = c.mirror({"x": "YZ", "y": "XZ", "z": "XY"}[ax])
    return c.translate(origin)


def export(part, name):
    OUT.mkdir(exist_ok=True)
    cq.exporters.export(part, str(OUT / f"{name}.step"))
    cq.exporters.export(part, str(OUT / f"{name}.stl"), tolerance=0.02, angularTolerance=0.1)
    print(f"  {name}.step / .stl")


def export_assembly(assy, name):
    OUT.mkdir(exist_ok=True)
    assy.export(str(OUT / f"{name}.step"))
    print(f"  {name}.step (assembly)")


def solid_volume(wp):
    return sum(s.Volume() for s in wp.solids().vals())


def interference(a, b):
    """Volume shared by two parts (0 means they don't collide)."""
    try:
        return solid_volume(a.intersect(b))
    except Exception:
        return 0.0
