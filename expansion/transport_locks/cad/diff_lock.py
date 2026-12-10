"""Differential lock: two identical clips that stop the differential bar yawing.

The differential bar (goBILDA 1101 U-beam, 12 x 12 mm) pivots about a vertical
axis at its centre, just in front of the body top plate's front edge and
17 mm above the plate (M11). Each clip snaps onto the bar, about 80 mm either
side of the pivot, and drops a leg that rests against the plate's front edge.
When the bar tries to yaw, one end swings toward the plate and its clip's leg
stops it. So one clip blocks each direction, and the pair locks the rockers.

Frame: bar along x, its top face at z = 0, its centreline at y = 0. The plate
lies at y >= EDGE_Y with its top face 17 mm below the bar.

NOT MEASURED, estimated from photo P3 and to be checked in the CAD review:
  EDGE_Y   distance from the bar's centreline to the plate's front edge
  PLATE_T  top plate thickness

Print it lying on one of its x faces (the end faces of the clip).
"""
import cadquery as cq

from common import box, cyl, export

BAR = 12.0            # 1101 U-beam section, 12 x 12
BAR_HOLE_PITCH = 8.0
GAP_TO_PLATE = 17.0   # M11
EDGE_Y = 10.0         # estimate (photo P3): bar centre to plate edge
PLATE_T = 6.0         # estimate
CLEAR = 0.2
WALL = 2.5
LIP = 1.0             # snap lips under the bar's side walls
LENGTH = 20.0         # along the bar
LEG_T_MIN = 4.0
EDGE_OVERLAP = 5.0    # how far the leg reaches down the plate edge
PEG_D = 3.6
PEG_LEN = 1.2
LABEL = "REMOVE"

IN_Y = BAR / 2 + CLEAR
OUT_Y = IN_Y + WALL
Z_TOP = CLEAR + WALL
Z_BOT = -BAR - CLEAR - 1.5          # lips' underside
PLATE_TOP = -BAR - GAP_TO_PLATE


def clip():
    x0, x1 = -LENGTH / 2, LENGTH / 2
    c = box(x0, x1, -OUT_Y, OUT_Y, Z_BOT, Z_TOP)
    c = c.cut(box(x0 - 1, x1 + 1, -IN_Y, IN_Y, Z_BOT - 1, CLEAR))          # bar channel
    c = c.union(box(x0, x1, -IN_Y, -IN_Y + LIP, Z_BOT, -BAR - CLEAR))      # snap lips
    c = c.union(box(x0, x1, IN_Y - LIP, IN_Y, Z_BOT, -BAR - CLEAR))
    # peg into a hole in the bar's top face
    c = c.union(cyl(PEG_D, PEG_LEN + CLEAR, (0, 0, CLEAR), "-z").faces("<Z").chamfer(0.3))
    # leg down to the plate's front edge
    leg_y1 = EDGE_Y - CLEAR
    leg_y0 = min(IN_Y, leg_y1 - LEG_T_MIN)
    c = c.union(box(x0, x1, leg_y0, max(leg_y1, OUT_Y), PLATE_TOP - EDGE_OVERLAP, Z_BOT + 0.01))
    if leg_y1 < OUT_Y:
        raise ValueError("EDGE_Y is inside the clip wall: the plate edge is closer than the clip allows")
    # lanyard hole through the leg (along x)
    c = c.cut(cyl(4.0, LENGTH + 2, (x0 - 1, (leg_y0 + leg_y1) / 2, PLATE_TOP + 4), "x"))
    txt = (cq.Workplane("XZ").text(LABEL, 3.5, 0.6, combine=False)
           .translate((0, -OUT_Y, Z_BOT + (Z_TOP - Z_BOT) / 2 - 1)))
    return c.cut(txt)


def bar_and_plate():
    bar = box(-120, 120, -BAR / 2, BAR / 2, -BAR, 0)
    for i in range(-14, 15):
        bar = bar.cut(cyl(4, BAR + 2, (i * BAR_HOLE_PITCH, 0, 1), "-z"))
    plate = box(-150, 150, EDGE_Y, EDGE_Y + 120, PLATE_TOP - PLATE_T, PLATE_TOP)
    return bar, plate


def build():
    from common import interference
    c = clip()
    bar, plate = bar_and_plate()
    clips = [c.translate((s * 80, 0, 0)) for s in (1, -1)]
    v = sum(interference(k, bar) + interference(k, plate) for k in clips)
    print(f"diff lock: clip vs bar/plate interference {v:.3f} mm^3 ({'OK' if v < 0.01 else 'PROBLEM'})")
    export(c, "diff_lock_clip")
    assy = cq.Assembly(name="diff_lock_fit_check")
    assy.add(bar, name="diff_bar_1101", color=cq.Color(0.75, 0.75, 0.78))
    assy.add(plate, name="body_top_plate", color=cq.Color(0.95, 0.95, 0.95))
    for i, k in enumerate(clips):
        assy.add(k, name=f"clip_{i + 1}", color=cq.Color(1.0, 0.45, 0.0))
    from common import export_assembly
    export_assembly(assy, "diff_lock_fit_check")
    return v < 0.01


if __name__ == "__main__":
    build()
