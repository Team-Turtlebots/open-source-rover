"""Wheel well: one of six identical cradles screwed to the plywood baseboard.

Frame: well centre at the origin, x along the rover's driving direction, y
across, z up from the board's top face. The wheel sits in a cylindrical
cradle with its axle above x = 0.

The well is open underneath: the tire stands on the board, which carries the
rover's weight. The well only has to stop the wheel rolling and steering, so
it is two end chocks (the steep part of the cradle, full-height side walls)
joined by low side rails. The middle of the cradle, which is under 9 mm high
there and takes no load, is cut away.

Sized for the goBILDA Wasteland wheel, 192 x 72 mm (M1-M2 measured 193 x 70).
Print it flat on its base, 15 % infill.
"""
import cadquery as cq

from common import box, cyl, export, interference

TIRE_D = 192.0
TIRE_W = 72.0
CLEAR_R = 2.0                 # cradle radius = tire radius + 2
CRADLE_R = TIRE_D / 2 + CLEAR_R
SIDE_CLEAR = 2.0              # each side of the tire
INNER_W = TIRE_W + 2 * SIDE_CLEAR   # 76
WALL = 6.0
DEPTH = 30.0                  # cradle depth below the rim; the tire stands on the board
BODY_H = DEPTH
BODY_L = 152.0
BODY_W = INNER_W + 2 * WALL   # 88
WINDOW_X = 40.0               # open middle: |x| < 40, where the cradle is under 9 mm high
RAIL_H = 12.0                 # side rails joining the two chocks
TAB_L = 24.0                  # screw ears, one per screw
TAB_W = 16.0
TAB_T = 4.0
SCREW_X = 88.0
SCREW_Y = 28.0
SCREW_D = 4.5                 # #8 or M4 flat-head wood screw
CSK_D = 9.0                   # 90 degree countersink
LEAD_IN = 5.0                 # chamfer on the cradle's top edges


def well():
    w = box(-BODY_L / 2, BODY_L / 2, -BODY_W / 2, BODY_W / 2, 0, BODY_H)
    for sx in (1, -1):
        x0, x1 = sorted((sx * BODY_L / 2, sx * (BODY_L / 2 + TAB_L)))
        for sy in (1, -1):
            ear = box(x0, x1, sy * SCREW_Y - TAB_W / 2, sy * SCREW_Y + TAB_W / 2, 0, TAB_T)
            w = w.union(ear.edges("|Z").fillet(3.0))
    w = w.cut(cyl(2 * CRADLE_R, INNER_W, (0, -INNER_W / 2, CRADLE_R), "y"))
    # lead-in chamfers on the four top edges of the cradle opening
    sel = cq.selectors.BoxSelector((-BODY_L / 2 + 0.5, -INNER_W / 2 - 0.5, BODY_H - 0.5),
                                   (BODY_L / 2 - 0.5, INNER_W / 2 + 0.5, BODY_H + 0.5))
    w = w.edges(sel).chamfer(LEAD_IN * 0.999)
    # open middle and low side rails
    w = w.cut(box(-WINDOW_X, WINDOW_X, -INNER_W / 2, INNER_W / 2, -1, BODY_H + 1))
    w = w.cut(box(-WINDOW_X, WINDOW_X, -BODY_W / 2 - 1, BODY_W / 2 + 1, RAIL_H, BODY_H + 1))
    for sx in (1, -1):
        for sy in (1, -1):
            x, y = sx * SCREW_X, sy * SCREW_Y
            w = w.cut(cyl(SCREW_D, TAB_T + 2, (x, y, -1), "z"))
            cone = cq.Solid.makeCone(SCREW_D / 2, CSK_D / 2 + 0.01, (CSK_D - SCREW_D) / 2,
                                     cq.Vector(x, y, TAB_T - (CSK_D - SCREW_D) / 2), cq.Vector(0, 0, 1))
            w = w.cut(cq.Workplane().add(cone)).cut(cyl(CSK_D, 2, (x, y, TAB_T), "z"))
    return w


def tire():
    return cyl(TIRE_D, TIRE_W, (0, -TIRE_W / 2, CRADLE_R - CLEAR_R + 0.01), "y")


def build():
    w = well()
    v = interference(w, tire())
    print(f"wheel well: tire interference {v:.3f} mm^3 ({'OK' if v < 0.01 else 'PROBLEM'})")
    bb = w.val().BoundingBox()
    print(f"  overall {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
    export(w, "wheel_well")
    return v < 0.01


if __name__ == "__main__":
    build()
