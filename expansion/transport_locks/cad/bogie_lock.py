"""Bogie lock: a wedge that fills the V between two arms at the bogie joint,
held in by a 25 mm hook-and-loop strap wrapped round both arms.

The strap squeezes the arms onto the wedge, so the joint can't close, and the
strap itself stops it opening. The wedge has a groove on its top and bottom
faces so the strap can't slide off it.

Frame: bogie pivot at the origin, the V opening along +y (its bisector), the
arms lying in the x-y plane, z out of that plane.

M10: the gap between the arms' facing sides is 33 mm at 60 mm from the pivot.
V_ANGLE (the angle between the arms) is NOT measured yet. It's estimated
from the 33 mm and the 24 mm goRail width. If the wedge only touches at one
end when you try it, change V_ANGLE.

Print it on one of its z faces.
"""
import math

import cadquery as cq

from common import box, cyl, export

GAP_AT_R = 33.0       # M10
R_MEAS = 60.0
RAIL_W = 24.0         # goRail 1118/1109 is 24 x 24
V_ANGLE = 2 * math.degrees(math.asin((GAP_AT_R + RAIL_W) / 2 / R_MEAS))   # about 57 degrees, estimate
R0, R1 = 40.0, 80.0   # wedge extent along the bisector
THICK = RAIL_W        # out of the V plane, same as the rails
STRAP_W = 27.0        # groove for a 25 mm strap
STRAP_DEPTH = 1.5
LANYARD_D = 5.0
LABEL = "REMOVE"


def half_gap(r):
    return GAP_AT_R / 2 + (r - R_MEAS) * math.tan(math.radians(V_ANGLE / 2))


def wedge():
    pts = [(-half_gap(R0), R0), (half_gap(R0), R0), (half_gap(R1), R1), (-half_gap(R1), R1)]
    w = cq.Workplane("XY").polyline(pts).close().extrude(THICK).translate((0, 0, -THICK / 2))
    w = w.edges("|Z").chamfer(1.0)
    y0, y1 = R_MEAS - STRAP_W / 2, R_MEAS + STRAP_W / 2
    w = w.cut(box(-60, 60, y0, y1, THICK / 2 - STRAP_DEPTH, THICK / 2 + 1))     # top groove
    w = w.cut(box(-60, 60, y0, y1, -THICK / 2 - 1, -THICK / 2 + STRAP_DEPTH))   # bottom groove
    w = w.cut(cyl(LANYARD_D, THICK + 2, (0, R1 - 4, -THICK / 2 - 1), "z"))
    txt = cq.Workplane("XY").text(LABEL, 4.0, -0.6, combine=False).translate((0, R0 + 3.2, THICK / 2))
    return w.cut(txt)


def build():
    w = wedge()
    print(f"bogie lock: V angle {V_ANGLE:.1f} deg (estimate), wedge {2 * half_gap(R0):.1f} to {2 * half_gap(R1):.1f} mm thick")
    export(w, "bogie_lock")
    return True


if __name__ == "__main__":
    build()
