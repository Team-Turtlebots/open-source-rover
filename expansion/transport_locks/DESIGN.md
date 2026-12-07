# Transport locks and wheel-well tray — design

Date: 2026-12-07
Status: draft, awaiting approval

## Intent

When the rover is lifted by hand or carried in a car, its suspension, steering and
wheels all move freely: two rockers (tied together by the differential pivot), two
bogie joints, four steering corners and six wheels. We want a set of 3D-printed
parts that turn it into one rigid piece for transport and come off quickly before
driving.

The most important job is protecting the four **corner assemblies**. Each corner
(drive motor, wheel, clamping mount and channels) hangs from the ServoBlock hub
shaft. Its only axial retention is the small set screw in the hub, which the build
guide describes as only there to keep the corner from falling off while driving.
When the rover is lifted, the whole corner's weight hangs on that screw. Forcing
an unpowered steering servo also strips its gears (see
[servo_gear_replacement](../../mechanical/servo_gear_replacement/README.md)).

## Goals

1. **Corner locks (×4):** carry the corner assembly's weight through a second load
   path that bypasses the servo and its set screw, and stop the steering from
   turning. They must hold while the rover is lifted and while it rides in a car.
2. **Bogie locks (×2):** stop each bogie joint from rotating.
3. **Differential lock (×1):** stop the rockers from rocking relative to the body.
   Because the differential pivot links both rockers, one lock should be enough.
4. **Wheel-well tray:** six printed wheel wells fixed to a baseboard, so the rover
   sits on its wheels in the car without rolling, steering or rocking.
5. Everything prints on a **Bambu A1** (256 × 256 × 256 mm build volume) without
   supports where possible.
6. Fitting or removing the whole lock kit takes no tools.

## Non-goals

- Lifting handles or a carry frame for the rover body.
- A protective case or cover.
- Changes to the rover's own structure, such as drilled holes or replaced parts.
  The locks attach only to existing features.
- Locking the wheel spin. The geared drive motors already resist rotation, and the
  wheel wells hold the wheels when the rover rides in the car.

## Our rover

- **Wheels:** goBILDA Wasteland **192 mm diameter × 72 mm wide**
  ([extra_parts.md](../../parts_list/extra_parts.md), shopping list item 35B),
  not the stock 144 × 52 mm. The rover software's `osr_params_mod.yaml` on the Pi
  holds the matching `wheel_radius` override. It is gitignored and wasn't
  reachable when this was written, so M1–M2 confirm the size.
- **Rover dimensions** from the software's `osr_params.yaml` (stock build), with
  x pointing forward and the origin on the middle-wheel axle at the rover's
  centreline:
  - corner wheels at y = ±177 mm (`d1`)
  - rear wheels at x = −310 mm (`d2`)
  - front wheels at x = +274 mm (`d3`)
  - middle wheels at y = ±253 mm (`d4`)
- The rover is **built**, so every dimension the parts depend on is measured
  on it (see the appendix) and checked against the nominal values here.

## Anti-goals (failure even if it "works")

- A lock that can fall off over a bump in the car, letting a corner drop onto its
  set screw.
- A lock that pinches or chafes the wiring running inside the goRail and U-channels.
- A lock that loads the servo or ServoBlock spline in any direction.
- Parts that soften in a hot car. A car interior in summer can pass 60 °C, which
  is above PLA's softening point.
- Locks that are easy to forget on the rover when driving.

## Constraints

- **Printer:** Bambu A1, open frame. **Material: PETG** (my call). It tolerates
  hot cars better than PLA and is tougher, and the A1 prints it well without an
  enclosure. ASA/ABS would be better still but warp on an open-frame printer.
- **goBILDA geometry:** all the attach points are goBILDA parts with published
  dimensions and STEP files: the 8 mm grid hole pattern with 4 mm clearance holes,
  the 1120 U-channel, the 1121 low-side U-channel, the 1118 goRail and the 3202
  ServoBlock. The channel holes are **clearance holes, not threaded**, so a
  thumbscrew needs a nut on the far side.
- **Wiring runs inside the channels** (goRail, the corner low-side U-channel and
  the bogie channels). Any screw passing through a channel must use holes the
  wiring doesn't run past. Otherwise the lock must clamp from the outside.
- The rover's front and rear corners are not identical, and left and right
  are mirrored. The front corner servo sits in the front servo bracket on the
  bogie. The rear servo sits in a 1-hole 48 mm U-channel (`1120-0001-0048`) on the
  rocker's long goRail. Expect at least two corner-lock variants, possibly
  mirrored.
- Fork convention: new files go in their own folder so upstream merges stay
  clean, and they are listed in [TTB-README.md](../../TTB-README.md).

## Approaches considered

### Overall

| Option | What it is | Trade-offs |
| --- | --- | --- |
| **A. Lock kit only** | Clips on the rover's joints | Works while the rover is lifted and in the car, but the rover can still slide or roll in the car. |
| **B. Tray only** | Wheel wells pin every wheel | One printed part type locks suspension and steering, but only while the rover sits in the tray. Lifting it out leaves the corners hanging on their set screws. |
| **C. Both (chosen)** | Lock kit plus wheel-well tray | The kit protects the rover whenever it's off the ground, and the tray locates it in the car. |

The user chose to explore both (C).

### Corner lock attachment

| Option | Trade-offs |
| --- | --- |
| **1. Printed bracket with M4 thumbscrews (chosen)** | Screws carry the load in shear, which is the strongest option. No tools needed, about 30 s per corner. Needs captive nuts or heat-set inserts in the print. |
| 2. Printed bracket with 4 mm quick-release pins | Faster to fit, but the pins cost more and are easy to lose. |
| 3. Snap-on clip, no hardware | Simplest, but a printed snap carrying weight creeps in PETG or PLA, especially when hot, and can pop off. Rejected for the corners. |

The user chose option 1.

### Wheel-well tray

| Option | Trade-offs |
| --- | --- |
| **Printed wells on a non-printed baseboard (chosen, my call)** | Each well fits on the A1 easily. The board can be any size and is stiff. Wheel positions are set by standing the rover on the board. |
| Fully printed tray in interlocking tiles | No board needed, but it takes many tiles to span the rover's footprint, they flex at the joints, and the tiles must match the rover's track and wheelbase exactly. |

The user ruled out a single-piece tray because of the bed size. Printed wells on a
board is my recommendation.

## Design

### Corner lock (×4, front and rear variants, mirrored left/right as needed)

- A printed PETG bracket that **spans the gap** between the corner's top part (the
  1121 low-side U-channel that the ServoBlock hub drives) and the fixed servo
  mount above it (the front servo bracket, or the rear 1-hole U-channel /
  ServoBlock body).
- It attaches to **both** sides with M4 thumbscrews through existing goBILDA grid
  holes. Each thumbscrew goes through the bracket wall, through the channel and
  into a **captive M4 nut or heat-set insert** in the bracket's opposite wall, so
  the bracket straddles the channel and clamps it. No loose nuts, no tools.
- Load path while lifted: corner channel → thumbscrews (shear) → bracket →
  thumbscrews → rover structure. The servo spline and set screw carry nothing.
- The bracket also sets the steering angle at **straight ahead**. Since two screw
  points on the corner side can't rotate relative to two on the fixed side, the
  steering is locked.
- At least **two thumbscrews per side** (four per bracket) so that one loose screw
  doesn't drop the corner. Size the bracket for the corner's weight with a safety
  factor of 5 or more for bumps.
- Hardware: M4 knurled-head thumbscrews (length set by the bracket and channel
  stack), M4 nuts or M4 heat-set inserts. A purchase list goes in the README.

### Bogie lock (×2)

- A tool-free snap-on wedge or fork that bridges the bogie joint. It grips the
  rocker side and the bogie side of the joint (goRail or flat beam near the
  control-arm hub) so the joint can't rotate.
- It carries no weight, only stops rotation, so a snap fit or friction fit is
  acceptable. It must not depend on gravity to stay on, because it has to hold
  with the rover held at any angle.
- The lock should hold the bogie at its **level** position, the angle it sits at
  on flat ground. That way the rover can still stand on all six wheels or sit in
  the tray while locked.

### Differential lock (×1)

- A tool-free wedge or clip between the body and the differential pivot bar (or
  between the bar and one pivot leg) that holds the rockers level.
- One lock is enough because the differential links both rockers. If testing shows
  play, add a second one on the other side.

### Wheel-well tray

All numbers below are **nominal**. They come from the software's rover dimensions
and the 192 mm wheel spec, and are finalised from the measurements in the
appendix (IDs like M3 refer to it).

#### Wheel wells (×6, all identical)

Sized for the **192 mm × 72 mm Wasteland wheel** (`wheel_radius: 0.096`). The
software default is 0.075 m for the 144 mm wheel, and our override file on the Pi
should say 0.096. Confirm with M1–M2.

| Feature | Nominal value | Why |
| --- | --- | --- |
| Cradle | Cylindrical, radius 98 mm (tire + 2 mm), axis across the well | The tire settles in without touching the ends first. |
| Cradle depth | 30 mm below the rim of the well | Gives a 139 mm cradle opening. About ⅓ of the radius is enough to stop rolling, while the wheel still lifts straight out. |
| Inside width | 76 mm (tire + 2 mm each side) | Close enough that the wheel can't steer more than about 1°. |
| Floor under tire | 3 mm | |
| Walls | 6 mm | |
| Well body | about 152 × 88 × 33 mm | |
| Screw tabs | one 24 mm tab at each end, 4 mm thick | Gives about 200 × 88 mm overall, which fits the 256 mm A1 bed lying flat. |
| Screws | **4 per well**, at (±88, ±28) mm from the well's centre, countersunk | **#8 × ⅝" (or M4 × 16) flat-head wood screws** for the ⅝" (15.9 mm) board. That gives 12 mm of bite. A ¾" screw would leave its tip under 1 mm from the underside and could split it. |
| Lead-in | 5 mm chamfer on the cradle's top edges | Makes it easy to drop the rover in. |

#### Baseboard

- **Material:** a **⅝" (15.9 mm) plywood sheet, 37" × 48"**, which we already
  have. Cut to size it weighs about 5.5 kg. It's carried by hand-holds at its
  ends, so it spans about 840 mm between them. Treated as a beam with 15 kg spread
  along it, ⅝" plywood sags under 1.5 mm even with a low stiffness value
  (4 GPa, i.e. bending across the face grain). That's negligible for the wells.
  Before using it, check that it lies flat (it shouldn't rock more than 3 mm on a
  flat floor) and has no delaminated or water-swollen areas.
- **Size: 940 × 700 mm**, made with **one cut**: keep the sheet's 37" (940 mm)
  edge as the length and cut the 48" side down to 700 mm. The length needed is
  784 mm well-to-well plus margins for the slots and hand-holds. The width is
  594 mm across the outside of the middle wells plus about 50 mm a side. The
  offcut is a 940 × 519 mm strip. **Check against the car's cargo space (M14)
  before cutting.** If it doesn't fit, the width can drop to 650 mm by moving the
  body-strap slots inboard (see below).
- Round the corners with a 20 mm radius, and seal or paint the board so it
  doesn't shed splinters.

**Well positions** (centre of each well = under the wheel's axle).
X is measured forward from the board's **rear edge**. Y is measured left (+) or
right (−) of the board's **centreline**. The wells leave 70 mm of board behind the
rear wells and 86 mm in front of the front wells, for the hand-holds.

| Wells | X (mm) | Y (mm) | Source |
| --- | --- | --- | --- |
| Rear corners | 170 | ±177 | `d2` = 310, `d1` = 177 |
| Middle | 480 | ±253 | `d4` = 253 |
| Front corners | 754 | ±177 | `d3` = 274, `d1` = 177 |

The software's `d1`–`d4` are from the stock build. With 72 mm wheels the wheel
centres may sit a few mm further out. **M3–M6 set the real values.** Even with
measured values, do the final placement by standing the locked rover on the board,
tracing each tire, then fitting each well over its tracing.

**Well screw holes in the board:** none are pre-drilled. Drive the wood screws
straight through the well tabs into the board once the wells are placed. Optional
pilot holes: 2.5 mm.

#### Tie-down slots

All slots are **32 × 8 mm**, sized for 1" (25 mm) cam or ratchet straps. Drill
two 8 mm holes 24 mm apart and cut between them with a jigsaw or coping saw, or
use a router. Each slot's long side runs along the board's length (X), so a
strap passing through it runs across the board in Y.

| Slots | Count | X (mm) | Y (mm) | What it's for |
| --- | --- | --- | --- | --- |
| Body strap, rear | 2 | 325 | ±320 | One strap goes under the board, up through both slots and over the rover. It sits in the gap between the rear and middle wheels (rover x −214 to −96). |
| Body strap, front | 2 | 617 | ±320 | The same, in the gap between the middle and front wheels (rover x +96 to +178). |
| Car tie-down | — | — | — | Use the two hand-holds (below). A strap through each one goes to the car's cargo hooks. They hold the board, not the rover. |

- The body straps press the rover down into its wells. Each strap rises
  **outside** the wheels, crosses over the rocker goRail and then over the body.
  **M12–M13 confirm the strap path is clear** of wheels, the corner brackets and
  wiring, and set where it touches.
- **Strap pads (×4, printed, my call):** small PETG saddles where each strap
  crosses an edge of the body's top plate, so the strap doesn't cut into the
  edge or crush anything on top. Their exact shape comes from M12.
- If the board has to be 650 mm wide, the body-strap slots move to Y = ±300. That
  is still outside the middle wells (outer edge Y = 297), but only because the
  front and rear body-strap slots are in the gaps between wheels, not beside them.

#### Hand-holds (×2)

- **Two cut-out hand-holds, one at each end** of the board. They are slots cut
  through the board, not bolt-on handles, so nothing sticks out to catch on things
  or take room in the car.
- **Size and place:** each is 120 × 35 mm with fully rounded ends, centred on the
  centreline (Y = 0), with its centre 50 mm in from the end edge (X = 50 and
  X = 890). That leaves a 32 mm-wide bar of plywood to grip.
  - Cut them by drilling two 35 mm holes (a Forstner or spade bit) 85 mm apart,
    centre to centre, then cutting the straight sides with a jigsaw.
  - Round over or sand all edges of the hand-holds, top and bottom.
- **Clearance:** nothing on the rover may sit within 80 mm above a hand-hold,
  so there's room for fingers. The wells are clear: rear wells start at X = 70,
  but at Y ≥ 133. Check against the rover's overhang in M7.
- **Carrying is a two-person job.** One person holds each end. The rover plus
  board weighs about 20 kg (M15 confirms), spread over 940 mm, which is too
  awkward for one person. A single person should lift the rover by its body,
  with the locks on, onto a board already in the car.
- **Before lifting the board:** all locks on and both body straps tight. The
  straps are what keep the rover in the wells when the board tilts.
- The hand-holds double as the **car tie-down points**.

### Remembering to remove them

- Print all lock parts in a **bright colour** (orange or red) and emboss
  "REMOVE BEFORE DRIVING" on each.
- Each part gets a lanyard hole, so a tag or ribbon can be added and the kit can
  be stored on a single cord.

## Deliverables and where they go

All in `expansion/transport_locks/`, the folder this design lives in, following
the [mast expansion](../mast/README.md) layout:

- `DESIGN.md`: this document. It is **fork-only** and is left out if the folder
  is ever sent upstream, because it holds our rover's and car's specifics.

- `README.md`: what each part does, print settings (PETG, walls and infill,
  orientation), hardware list, fitting order and how to place the wheel wells.
- `cad/`: parametric sources (see below), one file per part, with the key
  dimensions as named parameters at the top.
- `3d_models/`: exported STL (and STEP) files ready to slice.
- `images/`: photos of the fitted parts, taken by us after a test print.

Plus a row in [TTB-README.md](../../TTB-README.md) for the new folder. The
folder is fork-only for now. If the parts work well, the folder (without
`DESIGN.md`, and with the wheel size as a CAD parameter defaulting to the stock
144 mm wheel) could go upstream later as a separate PR following the upstream-pr
skill.

**CAD tool (my call):** CadQuery (Python), installed with pip. It's parametric
text that lives in git and diffs cleanly, it exports STL and STEP from the
command line, and it can import goBILDA STEP files to check fit. The user can
still open the STEP outputs in OnShape or Bambu Studio.

## Left to the builder

- **Real dimensions.** Take goBILDA part geometry from their published drawings or
  STEP files. Take every spacing between parts from the measurements in the
  appendix, and use the OSR OnShape model only to understand the shapes in the
  photos. The model has known mirroring errors.
- Exactly which grid holes each thumbscrew uses. Holes must not have wiring behind
  them.
- Whether to use captive nuts or heat-set inserts, depending on space.
- Exact snap or friction geometry for the bogie and differential locks.
- Wall thickness, infill and print orientation, chosen so layer lines are not
  loaded in tension on the corner brackets.
- **Test plan:** print one corner lock first, fit it, then lift the rover. Check
  that the corner doesn't sag and that the set screw gap doesn't open. Only then
  print the other three and the rest of the kit.

## Appendix: measurements to take on the rover

**Setup:** put the rover on a flat floor, powered off, with all wheels pointing
straight ahead (corners centred) and the body level. Use calipers for anything
under 150 mm and a tape measure for the rest. Write values in mm.

**Photos:** for each photo item, put a ruler or the calipers in the shot. Save
the photos in a folder, for example `~/rover-photos/`, and share the path. Front,
rear, left and right are as seen when standing behind the rover, looking forward.

Each measurement is checked against the design as listed. A big difference
changes the part.

### Wheels and footprint (sets the wells and board)

| ID | What to measure | Nominal | What it checks |
| --- | --- | --- | --- |
| M1 | Tire outside diameter (one wheel) | 192 | Cradle radius and depth |
| M2 | Tire width at its widest | 72 | Well inside width |
| M3 | Wheelbase, left side: front-corner axle centre to rear-corner axle centre | 584 | Front and rear well X |
| M4 | Left side: middle axle centre to front-corner axle centre | 274 | Middle well X |
| M5 | Track at the corners: outside of the left front tire to outside of the right front tire | 426 | Corner well Y (`d1` = M5/2 − M2/2) |
| M6 | Track at the middle wheels: outside to outside | 578 | Middle well Y and board width |
| M7 | Whole rover, longest point front to back (anything, including the body) | ≈ 780 | Board length |

### Corner locks (×2 sets: front corner and rear corner, left side is enough)

| ID | What to measure | What it checks |
| --- | --- | --- |
| P1 | **Photos** of the left-front and left-rear corner: one side view, one from behind, one from above, showing the servo, ServoBlock, the hub and the top of the corner's low-side U-channel | Bracket shape and which faces it can grip |
| M8 | Vertical gap between the top face of the corner's low-side U-channel (the part that turns) and the bottom face of the part it hangs from (the front servo bracket or the rear 1-hole U-channel), for front and rear | Bracket height |
| M9 | For both of those parts: which grid holes are **empty** (no screw in them) and have **no wire behind them**. Mark them on the photos, or count from a corner of the channel. | Thumbscrew positions |
| M9a | Width across the outside of each of those two parts, and their wall thickness | Bracket fit and thumbscrew length |
| M9b | Optional: weight of one corner assembly, e.g. with a luggage scale while the corner is still attached and the rover is lifted on one side. Skip if awkward, and an estimate of 1.2 kg is used. | Bracket strength |

### Bogie and differential locks

| ID | What to measure | What it checks |
| --- | --- | --- |
| P2 | **Photo** of the left bogie joint from the side (whole joint visible, including both arms near it) and from above | Wedge shape |
| M10 | At 60 mm from the bogie pivot centre, the gap between the rocker arm and the bogie arm (the closest faces) | Wedge thickness |
| P3 | **Photos** of the differential pivot: from above, and from the front at body level, showing the bar, its legs and the body top plate | Lock shape |
| M11 | Gap between the differential bar and the body top plate, at the bar's centre and at one end | Lock height and whether the rocker is level |

### Strap path and car

| ID | What to measure | What it checks |
| --- | --- | --- |
| M12 | Body: length, width, and height of the top plate above the floor. Also, what sits on top of the body (mast, camera, Pi case) and its height | Strap path and strap pads |
| M13 | Looking from the side: between the rear wheel and the middle wheel, and between the middle wheel and the front wheel, is there a clear vertical path from floor to body top **outside** the wheels? Measure the clear gap front-to-back in each. | Body-strap slot X positions |
| M14 | The car's cargo space where the board will go: floor length × width, and the height under the parcel shelf or to the boot opening. Also the spacing of the cargo tie-down hooks, if it has any. | Board size, and whether the rover fits standing in it |
| M15 | Rover weight: stand on a bathroom scale holding the rover, and subtract your own weight | Board sag and whether one person can carry it |
