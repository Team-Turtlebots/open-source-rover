"""Corner lock: one half of the collar that ties a corner assembly to the fixed
servo mount above it, so the corner's weight and the steering are held by the
lock instead of the servo spline and its set screw.

Frame (rover coordinates, mm):
  origin  on the steering axis, at the top face of the corner's low-side
          U-channel (1121-0004-0120)
  +x      forward, +y left, +z up

What the lock grips:
  * the corner channel's two flanges, which face front and back (x = +-24).
    They are 12 mm tall, with 4 mm holes every 8 mm, 8 mm below the top face.
  * the fixed part's two side walls, which face sideways (y = +-24) and start
    GAP above the channel. That's the rear 48 mm U-channel (1120-0001-0048)
    or the front angle pattern bracket (1111-0003-0001). Their grid rows are
    8 and 16 mm above the bottom edge.

One half sits on the +x side of the steering axis. The other half is the same
part turned 180 degrees about z. Either half on its own carries the corner and
locks the steering, so two per corner give redundancy.

Fitting a half: push it toward the axis (-x) so its two pegs enter the
flange holes, with the corner pushed up. Then screw an M4 x 12 thumbscrew
through each arm's heat-set insert into a wall hole. The thumbscrews stop it
backing out and carry the load in shear. The thumbscrew tips stop inside the
wall thickness, so nothing pokes into the channels where the servo and wiring
are.

Print: lie the half on its outer face (the +x face) on the bed. The pegs then
point up and the load runs along the layers.
"""
import cadquery as cq

from common import CHANNEL_W, HOLE_D, SHEET_T, box, cyl, export, export_assembly, interference

# ---- measured on our rover -------------------------------------------------
GAP = 7.0             # M8: corner channel top to fixed part bottom (6-7.5, mostly 7)

# ---- goBILDA geometry (from goBILDA STEP files) ------------------------------
HALF_W = CHANNEL_W / 2   # 24: outside half-width of both channels
CH_FLANGE_H = 12.0       # 1121 low-side channel: flange height incl. base
CH_HOLE_Z = 8.0          # flange holes, distance below the channel top face
FIX_ROW_Z = 8.0          # fixed part: first grid row above its bottom edge
HUB_Z = 24.0             # fixed part: servo-block screw diamond centre above bottom edge

# ---- design choices ------------------------------------------------------------
CLEAR = 0.3           # gap between the printed jaws and the aluminium
JAW_T = 6.0           # lower jaw thickness (x)
ARM_T = 9.7           # arm thickness (y): with an M4 x 12 thumbscrew the tip goes 2 mm into the 2.5 mm wall
ARM_X0 = 5.5          # arms stop short of the axis to clear the screw head below the hub
ARM_Z0 = 4.5          # arms clear bolt heads on top of the corner channel
ARM_TOP = GAP + 19.5  # arms stop below the screw heads beside the hub
PEG_Y = (-8.0, 8.0)   # pegs into the flange holes either side of the axis
PEG_D = 3.6           # into 4 mm holes: +-0.2 mm of slack for the gap variation
PEG_LEN = CLEAR + 2.2  # stops inside the 2.5 mm flange
SCREW_X = 16.0        # thumbscrew column on the fixed part's walls
INSERT_D = 5.6        # M4 heat-set insert hole (M4 x 8.1 insert)
INSERT_DEPTH = 8.1
SCREW_CLEAR_D = 4.4
TAB_H = 10.0          # lanyard tab below the lower jaw
LANYARD_D = 5.0
LABEL = "REMOVE"

X_IN = HALF_W + CLEAR
X_OUT = X_IN + JAW_T
Y_IN = HALF_W + CLEAR
Y_OUT = Y_IN + ARM_T
SCREW_Z = GAP + FIX_ROW_Z


def half():
    z_bot = -CH_FLANGE_H
    body = box(X_IN, X_OUT, -Y_OUT, Y_OUT, z_bot, ARM_Z0)           # lower jaw
    for s in (1, -1):
        y0, y1 = sorted((s * Y_IN, s * Y_OUT))
        body = body.union(box(X_IN, X_OUT, y0, y1, z_bot, ARM_TOP))  # corner post
        body = body.union(box(ARM_X0, X_OUT, y0, y1, ARM_Z0, ARM_TOP))  # arm
    # lanyard tab
    body = body.union(box(X_IN, X_OUT, -7, 7, z_bot - TAB_H, z_bot))
    body = body.cut(cyl(LANYARD_D, JAW_T + 2, (X_IN - 1, 0, z_bot - TAB_H / 2), "x"))
    # pegs into the flange holes
    for y in PEG_Y:
        peg = cyl(PEG_D, PEG_LEN, (X_IN, y, -CH_HOLE_Z), "-x").faces("<X").chamfer(0.4)
        body = body.union(peg)
    # heat-set insert and screw clearance in each arm
    for s in (1, -1):
        d = "-y" if s > 0 else "y"
        body = body.cut(cyl(INSERT_D, INSERT_DEPTH, (SCREW_X, s * Y_OUT, SCREW_Z), d))
        body = body.cut(cyl(SCREW_CLEAR_D, ARM_T + 2, (SCREW_X, s * (Y_OUT + 1), SCREW_Z), d))
    # label, cut 0.6 mm into the top of each arm
    for s in (1, -1):
        txt = (cq.Workplane("XY").text(LABEL, 4.5, -0.6, combine=False)
               .translate(((ARM_X0 + X_OUT) / 2, s * (Y_IN + Y_OUT) / 2, ARM_TOP)))
        body = body.cut(txt)
    return body


# ---- context: simplified aluminium parts, for the fit check only --------------
def corner_channel():
    """1121-0004-0120, hub at its end 14 mm hole, running along y."""
    y0, y1 = -24.0, 96.0
    ch = box(-HALF_W, HALF_W, y0, y1, -SHEET_T, 0)
    for s in (1, -1):
        x0, x1 = sorted((s * HALF_W, s * (HALF_W - SHEET_T)))
        ch = ch.union(box(x0, x1, y0, y1, -CH_FLANGE_H, 0))
    for y in range(-16, 96, 8):
        ch = ch.cut(cyl(HOLE_D, CHANNEL_W + 2, (-HALF_W - 1, y, -CH_HOLE_Z), "x"))
    return ch.cut(cyl(14, 5, (0, 0, -4), "z"))


def fixed_mount():
    """Rear servo mount (1120-0001-0048): base at the bottom, walls at y = +-24."""
    z0 = GAP
    m = box(-HALF_W, HALF_W, -HALF_W, HALF_W, z0, z0 + SHEET_T)
    for s in (1, -1):
        y0, y1 = sorted((s * HALF_W, s * (HALF_W - SHEET_T)))
        m = m.union(box(-HALF_W, HALF_W, y0, y1, z0, z0 + CHANNEL_W))
    holes = [(x, z) for x in (-16, -8, 8, 16) for z in (8, 16, 32, 40)]
    holes += [(0, 12.7), (0, 35.3), (-12, 24), (12, 24)]
    for x, z in holes:
        m = m.cut(cyl(HOLE_D, CHANNEL_W + 2, (x, -HALF_W - 1, z0 + z), "y"))
    m = m.cut(cyl(14, CHANNEL_W + 2, (0, -HALF_W - 1, z0 + HUB_Z), "y"))
    return m.cut(cyl(14, 5, (0, 0, z0 - 1), "z"))


def screw_heads():
    """M4 button heads holding the servo block to the walls (diamond round the hub)."""
    heads = None
    for s in (1, -1):
        for x, z in ((0, 12.7), (0, 35.3), (-12, 24), (12, 24)):
            h = cyl(7.6, 2.2, (x, s * HALF_W, GAP + z), "y" if s > 0 else "-y")
            heads = h if heads is None else heads.union(h)
    return heads


def hub_and_leg():
    hub = cyl(30, GAP, (0, 0, 0), "z")
    leg = box(-12, 12, -12, 12, -100, -SHEET_T)    # 1109 goRail down to the wheel
    return hub.union(leg)


def thumbscrews(part_x_sign=1):
    s_all = None
    for s in (1, -1):
        d_in = "-y" if s > 0 else "y"
        d_out = "y" if s > 0 else "-y"
        x = part_x_sign * SCREW_X
        shank = cyl(3.9, 12, (x, s * Y_OUT, SCREW_Z), d_in)
        head = cyl(14, 5, (x, s * Y_OUT, SCREW_Z), d_out)
        t = shank.union(head)
        s_all = t if s_all is None else s_all.union(t)
    return s_all


def build():
    a = half()
    b = a.rotate((0, 0, 0), (0, 0, 1), 180)
    ctx = {
        "corner channel 1121": corner_channel(),
        "fixed mount 1120": fixed_mount(),
        "servo block screw heads": screw_heads(),
        "hub and goRail leg": hub_and_leg(),
    }
    screws_a, screws_b = thumbscrews(1), thumbscrews(-1)

    print("corner lock fit check (interference volume, mm^3; 0 means clear):")
    ok = True
    for name, c in ctx.items():
        for label, p in (("half A", a), ("half B", b), ("screws", screws_a.union(screws_b))):
            v = interference(p, c)
            ok &= v < 0.01
            print(f"  {label:7s} vs {name:24s} {v:8.3f}")
    v = interference(a, b)
    ok &= v < 0.01
    print(f"  half A  vs half B {v:8.3f}")
    print("  FIT OK" if ok else "  FIT PROBLEM")

    export(a, "corner_lock_half")
    assy = cq.Assembly(name="corner_lock_fit_check")
    orange = cq.Color(1.0, 0.45, 0.0)
    alu = cq.Color(0.75, 0.75, 0.78)
    dark = cq.Color(0.2, 0.2, 0.2)
    assy.add(a, name="lock_half_A", color=orange)
    assy.add(b, name="lock_half_B", color=orange)
    for name, c in ctx.items():
        assy.add(c, name=name.replace(" ", "_"), color=alu)
    assy.add(screws_a, name="thumbscrews_A", color=dark)
    assy.add(screws_b, name="thumbscrews_B", color=dark)
    export_assembly(assy, "corner_lock_fit_check")
    return ok


if __name__ == "__main__":
    build()
