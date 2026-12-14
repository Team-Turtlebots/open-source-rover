# Transport locks and wheel-well tray — design

Date: 2026-12-07
Status: draft CAD for review (2026-12-09). Bogie and differential locks dropped
(2026-12-14).

## Intent

When the rover is lifted by hand or carried in a car, its suspension, steering and
wheels all move freely: two rockers (tied together by the differential pivot), two
bogie joints, four steering corners and six wheels. We want a set of 3D-printed
parts that protect it for transport and come off quickly before driving.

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
2. **Wheel-well tray:** six printed wheel wells fixed to a baseboard, so the rover
   sits on its wheels in the car without rolling, steering or rocking.
3. Everything prints on a **Bambu A1** (256 × 256 × 256 mm build volume) without
   supports where possible.
4. Fitting or removing the whole lock kit takes no tools.

## Non-goals

- Lifting handles or a carry frame for the rover body.
- A protective case or cover.
- Changes to the rover's own structure, such as drilled holes or replaced parts.
  The locks attach only to existing features.
- Locking the bogie joints or the differential (dropped 2026-12-14, see
  [Bogie and differential: no lock](#bogie-and-differential-no-lock)).
- Locking the wheel spin. The geared drive motors already resist rotation, and the
  wheel wells hold the wheels when the rover rides in the car.

## Our rover

- **Wheels:** goBILDA Wasteland **192 mm diameter × 72 mm wide**
  ([extra_parts.md](../../parts_list/extra_parts.md), shopping list item 35B),
  not the stock 144 × 52 mm. The rover software's `osr_params_mod.yaml` on the Pi
  holds the matching `wheel_radius` override. It is gitignored and wasn't
  reachable when this was written. M1–M2 (193 × 70 mm) confirm the size.
- **Rover dimensions** from the software's `osr_params.yaml` (stock build), with
  x pointing forward and the origin on the middle-wheel axle at the rover's
  centreline:
  - corner wheels at y = ±177 mm (`d1`)
  - rear wheels at x = −310 mm (`d2`)
  - front wheels at x = +274 mm (`d3`)
  - middle wheels at y = ±253 mm (`d4`)
- The rover is **built**, so every dimension the parts depend on is measured
  on it (see the appendix) and checked against the nominal values here.
- **Measured on 2026-12-09 (M1–M7, ±5 mm):** the wheel positions differ from the
  stock values. Wheel centres are worked out from the outside-to-outside tracks
  minus half the 72 mm tire width:
  - corner wheels at y ≈ ±194 mm (stock 177, so 17 mm further out each side)
  - rear wheels at x ≈ −310 mm (M3 − M4, the same as stock)
  - front wheels at x ≈ +280 mm (M4, stock 274)
  - middle wheels at y ≈ ±288 mm (stock 253, so 35 mm further out each side)

  Part of the outward shift comes from the wider wheels: on the same hub face, a
  72 mm wheel's centre sits 10 mm further out than a 52 mm wheel's. The rest
  probably comes from the hub or adapter stack-up. If `osr_params_mod.yaml`
  only overrides `wheel_radius`, it's worth checking whether `d1`, `d3` and
  `d4` should be updated too, because the steering geometry uses them.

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
  **TPU was considered and rejected (2026-12-14).** The corner locks carry load
  through pegs, heat-set inserts and thumbscrews, which need a stiff material.
  TPU would flex and creep, more so in a hot car. The wheel wells need a rigid
  cradle and firm countersinks, and the tires are already rubber. TPU would
  also print much more slowly and can't be fed from the A1's AMS lite.
- **goBILDA geometry:** all the attach points are goBILDA parts with published
  dimensions and STEP files: the 8 mm grid hole pattern with 4 mm clearance holes,
  the 1120 U-channel, the 1121 low-side U-channel, the 1118 goRail and the 3202
  ServoBlock. The channel holes are **clearance holes, not threaded**, so a
  thumbscrew needs a nut on the far side, or (as the corner lock does) a
  heat-set insert in the printed part, with the screw tip only engaging the hole.
- **Wiring runs inside the channels** (goRail, the corner low-side U-channel and
  the bogie channels). Any screw passing through a channel must use holes the
  wiring doesn't run past. Otherwise the lock must clamp from the outside.
- The rover's front and rear corners are not identical, and left and right
  are mirrored. The front corner servo sits in the front servo bracket on the
  bogie. The rear servo sits in a 1-hole 48 mm U-channel (`1120-0001-0048`) on the
  rocker's long goRail. Expect at least two corner-lock variants, possibly
  mirrored. (In the end one part fits all four corners: see
  [Corner lock](#corner-lock-4-corners-two-identical-halves-each).)
- Fork convention: new files go in their own folder so upstream merges stay
  clean, and they are listed in [TTB-README.md](../../TTB-README.md).

## Approaches considered

### Overall

| Option | What it is | Trade-offs |
| --- | --- | --- |
| **A. Lock kit only** | Locks on the rover's joints | Works while the rover is lifted and in the car, but the rover can still slide or roll in the car. |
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

### What the photos show (P1–P3, 2026-12-09)

The photos are in `reference_photos/`, which is kept out of git.

- **Side:** in the side views, the front of the rover is on the right of the
  frame. Using this document's convention, that means the photos are of the
  rover's **right** side, even though the file names say left. The parts are
  designed from these photos and mirrored for the other side.
- **Corners (P1):** the corner's low-side U-channel is turned **90° to the
  fixed part above it**.
  - The fixed part (the front servo bracket on the bogie, or the rear 48 mm
    U-channel on the rocker goRail) has its two side walls facing **sideways**
    (±y), 48 mm apart.
  - The corner's low-side U-channel runs **across** the rover. It opens
    downward, its two flanges face **front and back** (±x), and the goRail leg
    hangs from it. The corner motor and encoder wires go down through grommets
    in its top face.
  - So a bracket can't grip the two parts on the same pair of faces. The corner
    lock becomes a **square collar** around the steering axis: upper jaws grip
    the fixed part's side walls, lower jaws grip the channel's flanges, and
    four corner posts outside both parts join them across the 7 mm gap.
- **Bogie joint (P2):** black printed plates sandwich the goRails at the joint.
  The rocker arm comes down from the body sleeve, and the bogie arms go up to
  the front corner and back to the middle wheel. Wiring bundles run along both
  arms and are strapped through the V at the joint.
- **Differential (P3):** the differential bar is a long goBILDA pattern beam.
  It **yaws** about a vertical pivot at its centre, on a hub that sits in a
  semicircular notch in the edge of the white body top plate. Ball-joint
  turnbuckles at each end connect it to levers on the rocker sleeves.

### Corner lock (×4 corners, two identical halves each)

Draft CAD: [`cad/corner_lock.py`](cad/corner_lock.py), which exports
`3d_models/corner_lock_half.step` and `corner_lock_fit_check.step`.

- **Shape:** a U-shaped half-collar that sits on one side (front or back) of the
  steering axis. Its **lower jaw** lies against the corner channel's flange on
  that side, with **two printed pegs** (Ø3.6, 2.5 mm long) in the flange holes
  either side of the axis. Two **arms** reach up past the 7 mm gap and lie
  along the outside of the fixed part's two side walls. Each arm holds an
  **M4 heat-set insert** with an **M4 × 12 knurled thumbscrew** that goes into a
  wall hole, 16 mm from the axis and 8 mm above the wall's bottom edge.
- **Fitting it:** push the corner up, slide the half toward the axis so the
  pegs drop into the flange holes, then turn in the two thumbscrews. The second
  half goes on the other side, turned 180°. Removing it is the reverse. No
  tools.
- **Load path:** corner channel → pegs (shear) → half → thumbscrews (shear) →
  fixed mount. The servo spline and set screw carry nothing. Steering is
  locked because the pegs and the screws are on parts that would otherwise
  turn relative to each other.
- **Redundancy:** either half alone carries the corner and locks the steering,
  so a corner with one loose thumbscrew is still held.
- **Strength:** a corner weighs 1.3 kg (M9b). With a safety factor of 5 that's
  64 N, so 32 N per peg if one half carries it all. That's about 3 MPa on a
  Ø3.6 peg, against roughly 20 MPa for PETG across layers. The thumbscrews see
  even less.
- **Nothing goes inside a channel.** The thumbscrew tips stop 0.5 mm short of
  the inside of the 2.5 mm wall, and the pegs stop inside the flange. The servo
  block and wiring are untouched.
- **Clearances, all checked in the fit-check model:**
  - the arms stop 5.5 mm from the axis and 19.5 mm above the wall's bottom
    edge, which clears the servo-block screw heads around the hub;
  - the arms sit 4.5 mm above the corner channel, clear of the bolt heads on
    its top face;
  - the jaws sit 0.3 mm off the aluminium.
- **Front and rear use the same part.** The rear mount (1120-0001-0048) and the
  front angle bracket (1111-0003-0001) are both 48 mm across their walls, with
  the hub centred 24 mm above the bottom edge and the same 8 mm grid. Their
  goBILDA STEP files were checked for this. The fit check models the rear
  mount. The halves are symmetric, so the left and right sides need no
  mirrored version.
- **The gap varies 6–7.5 mm (M8).** The part is drawn for 7 mm. The Ø3.6 pegs in
  4 mm holes give ±0.2 mm, and pushing the corner up while fitting takes up
  the hub play. If one corner's gap is clearly different, change `GAP` and
  print a half for that corner.
- **Hardware per corner:** 4 × M4 × 12 knurled thumbscrews and 4 × M4 × 8.1
  heat-set inserts (16 of each for the rover).
- **Print:** 8 halves, lying on the outer face of the lower jaw. The pegs then
  point up and the load runs along the layers. PETG, 4 walls, 40 % infill.

### Bogie and differential: no lock

The 2026-12-09 draft had a strapped wedge for each bogie joint and a pair of
clips on the differential bar. Both were dropped on 2026-12-14:

- **The bogie wedge can't be fitted.** On our rover the wiring runs along both
  arms at the joint and is strapped through the V (P2), so a wedge or strap
  there would sit on the wires and press into them. This happens in every
  direction around the joint.
- **Neither lock is needed in the car.** With all six wheels in their wells,
  the rockers, bogies and differential can't move. The body straps keep the
  wheels in the wells.
- **Free suspension doesn't harm the rover while it's lifted.** The rockers
  and bogies hang and swing through the same range they use while driving.
  The wiring is routed with slack for that range, and driving loads those
  joints far more than carrying does. The corners are different, because they
  hang on their set screws and an unpowered servo can be forced. That's why the
  corner locks stay.
- **Fallback:** if the swinging makes it hard to lower the rover into the
  wells, a plain hook-and-loop strap from a bogie arm to the rocker goRail,
  away from the joint and clear of the wiring, can hold it. Try a test lift
  before printing anything for this.

### Wheel-well tray

All numbers below are **nominal**. They come from the software's rover dimensions
and the 192 mm wheel spec, and are finalised from the measurements in the
appendix (IDs like M3 refer to it).

#### Wheel wells (×6, all identical)

Sized for the **192 mm × 72 mm Wasteland wheel** (`wheel_radius: 0.096`). The
software default is 0.075 m for the 144 mm wheel, and our override file on the Pi
should say 0.096. M1–M2 measured 193 × 70 mm. That's within ±5 mm of the spec, so
the wells use goBILDA's published 192 × 72 mm, which is more precise than a tape.

The well is **open underneath** (changed 2026-12-14 to save weight). The tire
stands on the board, which carries the rover's weight. The well only stops the
wheel rolling and steering. It's two end chocks, made of the steep part of the
cradle with full-height side walls, joined by 12 mm high side rails. The middle
80 mm of the cradle is cut away, because it's under 9 mm high there and takes no
load. The loads are small: about 25 N down per wheel at rest, now taken by the
board, and about the same sideways when braking hard, taken by the chocks. That
cut the estimated print weight from about 120 g to about 75 g per well (0.7 kg
to 0.45 kg for six), with the same cradle depth, side clearance and screws.

| Feature | Nominal value | Why |
| --- | --- | --- |
| Cradle | Cylindrical, radius 98 mm (tire + 2 mm), axis across the well | The tire settles in without touching the ends first. |
| Cradle depth | 30 mm from the rim down to the board | Gives a 141 mm cradle opening. About ⅓ of the radius is enough to stop rolling, while the wheel still lifts straight out. |
| Inside width | 76 mm (tire + 2 mm each side) | Close enough that the wheel can't steer more than about 1°. M2 measured 70 mm, which is within the error band of the 72 mm spec, so the spec value is kept. |
| Floor under tire | none: the tire stands on the board | The floor was the heaviest single feature, because 3 mm prints almost solid, and it carried nothing the board can't. |
| Open middle | \|x\| < 40 mm, through the cradle | The cradle is under 9 mm high there. The rolling stop comes from the steep part near the rim, which is kept. |
| Walls | 6 mm, full height (30 mm) on the chocks | The tire's ends meet the walls here if it tries to steer. 6 mm is also the least that takes the 5 mm lead-in chamfer. |
| Side rails | 6 × 12 mm, joining the chocks | They keep the well one piece, so the chocks stay aligned when it's screwed down. |
| Well body | about 152 × 88 × 30 mm | |
| Screw ears | one 24 × 16 mm ear per screw, 4 mm thick | Gives about 200 × 88 mm overall, which fits the 256 mm A1 bed lying flat. |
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
- **Size: 940 × 760 mm**, made with **one cut**: keep the sheet's 37" (940 mm)
  edge as the length and cut the 48" side down to 760 mm. The length needed is
  790 mm well-to-well (M3 = 590 plus one 200 mm well) plus margins for the
  hand-holds. The width is 664 mm across the outside of the middle wells
  (2 × 288 + 88) plus about 50 mm a side. The offcut is a 940 × 459 mm strip.
  **Before cutting, check that a 940 × 760 mm board fits flat in the car, and
  that the rover standing on it fits under the parcel shelf or through the
  boot opening.** If it doesn't
  fit, the width can drop to **700 mm**, which leaves 18 mm of board outside each
  middle well. It can't go much below that.
- Round the corners with a 20 mm radius, and seal or paint the board so it
  doesn't shed splinters.

**Well positions** (centre of each well = under the wheel's axle).
X is measured forward from the board's **rear edge**. Y is measured left (+) or
right (−) of the board's **centreline**. The wells leave 75 mm of board behind the
rear wells and 75 mm in front of the front wells, for the hand-holds.

| Wells | X (mm) | Y (mm) | Source |
| --- | --- | --- | --- |
| Rear corners | 175 | ±194 | M3 − M4 = 310, M5 = 460 |
| Middle | 485 | ±288 | M6 = 647 |
| Front corners | 765 | ±194 | M4 = 280, M5 = 460 |

These come from M3–M6, which are good to about ±5 mm, and that's enough to size
the board. Still do the final placement by standing the locked rover on the board,
tracing each tire, then fitting each well over its tracing.

**Well screw holes in the board:** none are pre-drilled. Drive the wood screws
straight through the well's screw ears into the board once the wells are placed.
Optional pilot holes: 2.5 mm.

#### Tie-down slots

All slots are **32 × 8 mm**, sized for 1" (25 mm) cam or ratchet straps. Drill
two 8 mm holes 24 mm apart and cut between them with a jigsaw or coping saw, or
use a router. Each slot's long side runs along the board's length (X), so a
strap passing through it runs across the board in Y.

| Slots | Count | X (mm) | Y (mm) | What it's for |
| --- | --- | --- | --- | --- |
| Body strap, rear | 2 | 330 | ±320 | One strap goes under the board, up through both slots and over the rover. It sits in the gap between the rear and middle wheels (rover x −214 to −96). |
| Body strap, front | 2 | 625 | ±320 | The same, in the gap between the middle and front wheels (rover x +96 to +184). |
| Car tie-down | — | — | — | Use the two hand-holds (below). A strap through each one goes to the car's cargo hooks. They hold the board, not the rover. |

- The body straps press the rover down into its wells. Each strap rises
  **outside** the wheels, crosses over the rocker goRail and then over the body.
  Check that the strap clears the wheels, the corner brackets and the wiring
  with the rover in the wells before cutting the slots (see below).
- **Strap pads (deferred):** small PETG saddles where each strap crosses an edge
  of the body's top plate, so the strap doesn't cut into the edge or crush
  anything on top. They aren't in the first print. Add them only if the straps
  mark the body or press on something on top of it.
- **Cut the strap slots last.** M12–M13 weren't measured. Instead, place the
  wells, stand the rover in them, and run a strap around it at each slot
  position to check that the strap clears the wheels, the corner brackets and
  the wiring. Move a slot along X within its gap between wheels if needed, then
  cut it.
- The slots stay at Y = ±320 whether the board is 760 or 700 mm wide. That is
  inside the middle wells' outer edge (Y = 332), which is fine because the slots
  are in the gaps between wheels, not beside them: the middle wells run from
  X = 385 to 585, clear of both slots.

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
  so there's room for fingers. The wells are clear: rear wells start at X = 75,
  but at Y ≥ 150, and front wells end at X = 865, before the front hand-hold
  starts at X = 872. M7 (775 mm) is within error of the tire-to-tire length
  (590 + 192 = 782 mm), so nothing on the rover sticks out past the tires and
  over a hand-hold.
- **Carrying is a two-person job.** One person holds each end. The rover plus
  board weighs about 20 kg, spread over 940 mm, which is too
  awkward for one person. (The 20 kg is an estimate. M15 wasn't measured.)
  A single person should lift the rover by its body,
  with the locks on, onto a board already in the car.
- **Before lifting the board:** all locks on and both body straps tight. The
  straps are what keep the rover in the wells when the board tilts.
- The hand-holds double as the **car tie-down points**.

### Remembering to remove them

- Print all lock parts in a **bright colour** (orange or red). Each corner-lock
  half has "REMOVE" engraved 0.6 mm deep in the top of both arms; the longer
  "REMOVE BEFORE DRIVING" doesn't fit the 25 mm arm at a legible size.
- Each corner-lock half has a lanyard hole in the tab below its lower jaw, so a
  tag or ribbon can be added and the kit can be stored on a single cord. The
  wheel wells stay screwed to the board, so they don't need one.

## Deliverables and where they go

All in `expansion/transport_locks/`, the folder this design lives in, following
the [mast expansion](../mast/README.md) layout:

- `DESIGN.md`: this document. It is **fork-only** and is left out if the folder
  is ever sent upstream, because it holds our rover's and car's specifics.

- `README.md`: what each part does and how to review and change the CAD so
  `3d_models/` stays in sync with the sources. The builder's instructions
  (print settings, hardware list, fitting order, placing the wheel wells) are
  still only in this document, and need to move into the README before the
  folder could go upstream.
- `cad/`: parametric sources, one file per part, with the key dimensions as
  named parameters at the top. `build_all.py` rebuilds everything and runs the
  fit checks. Each check intersects the parts with simplified aluminium parts
  around them, and fails if any volume is shared.
- `3d_models/`: exported STEP (for OnShape) and STL (for slicing) files. The
  `*_fit_check.step` files are assemblies with the surrounding aluminium parts
  included, for looking at the fit in OnShape. Don't print them.
- `.gitignore`: keeps the reference photos (`reference_photos/`) out of git.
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

- **OnShape:** every part is exported as **STEP (AP214, millimetres)**, which
  OnShape imports as editable solid parts (*Insert > Import* or drag the file
  into a Part Studio). STL is exported as well, for slicing.
- **Setup** (CadQuery 2.8, tested on Ubuntu 26.04 / Python 3.14). The repo has
  one venv, `.venv` at the root (gitignored), used for both the MkDocs preview
  and the CAD, and every command runs through `.venv/bin/python`. This
  machine's Python has no `ensurepip`, so the venv is created without pip and
  the system pip installs pip into it once. From the repo root:
  ```sh
  /usr/bin/python3 -m venv --without-pip .venv
  /usr/bin/python3 -m pip --python .venv/bin/python install pip
  .venv/bin/python -m pip install -r requirements.txt
  .venv/bin/python -m pip install -r expansion/transport_locks/cad/requirements.txt
  ```
  `cad/requirements.txt` pins `cadquery` and `ocp_vscode` (for the viewer
  below). It is kept apart from the repo-root `requirements.txt`, which is
  upstream's and is what ReadTheDocs installs for the docs build. Install it
  second, as its own command: it upgrades the root file's `pyparsing==3.0.7`,
  which CadQuery 2.8 can't import with.
- **Rebuilding**, from the repo root:
  ```sh
  .venv/bin/python expansion/transport_locks/cad/build_all.py
  ```
- **Viewing in VS Code:** the **OCP CAD Viewer** extension
  (`bernhard-42.ocp-cad-viewer`) shows the parts in a 3D panel, with the
  aluminium parts around them. It needs the `ocp_vscode` package, at the same
  version as the extension, in the `.venv` (installed by the requirements file
  above; bump the pin there if the extension updates):
  ```sh
  code --install-extension bernhard-42.ocp-cad-viewer
  ```
  Open the viewer (the OCP CAD Viewer icon in the activity bar, then
  *Open viewer*), then from the repo root run
  `.venv/bin/python expansion/transport_locks/cad/view.py corner_lock` (or
  `wheel_well`, or a path to a `.step` file). `view.py` builds the scene from
  the CAD sources, so a changed parameter shows up without a rebuild.
- [README.md](README.md) has the full workflow for reviewing and changing the
  parts.

## Left to the builder

- **Real dimensions.** Take goBILDA part geometry from their published drawings or
  STEP files. Take every spacing between parts from the measurements in the
  appendix, and use the OSR OnShape model only to understand the shapes in the
  photos. The model has known mirroring errors.
- Exactly which grid holes each thumbscrew uses. Holes must not have wiring behind
  them. (Draft: the column 16 mm from the axis, first row, on both walls. Move
  `SCREW_X` if a corner's hole there is blocked.)
- Whether to use captive nuts or heat-set inserts, depending on space. (Draft:
  M4 heat-set inserts.)
- Wall thickness, infill and print orientation, chosen so layer lines are not
  loaded in tension on the corner brackets. (Draft: see the corner lock's
  *Print* line.)
- **Test plan:** print one corner lock first, fit it, then lift the rover. Check
  that the corner doesn't sag and that the set screw gap doesn't open. Only then
  print the other three and the rest of the kit.

## Appendix: measurements to take on the rover

**Setup:** put the rover on a flat floor, powered off, with all wheels pointing
straight ahead (corners centred) and the body level. Use calipers for anything
under 150 mm and a tape measure for the rest. Write values in mm. Tape
measurements are good to about ±5 mm.

**Photos:** for each photo item, put a ruler or the calipers in the shot. Save
the photos in `reference_photos/` in this folder (kept out of git). Front,
rear, left and right are as seen when standing behind the rover, looking forward.

Each measurement is checked against the design as listed. A big difference
changes the part.

### Wheels and footprint (sets the wells and board)

| ID | What to measure | Nominal | Measured | What it checks |
| --- | --- | --- | --- | --- |
| M1 | Tire outside diameter (one wheel) | 192 | 193 | Cradle radius and depth |
| M2 | Tire width at its widest | 72 | 70 | Well inside width |
| M3 | Wheelbase, left side: front-corner axle centre to rear-corner axle centre | 584 | 590 | Front and rear well X |
| M4 | Left side: middle axle centre to front-corner axle centre | 274 | 280 | Middle well X |
| M5 | Track at the corners: outside of the left front tire to outside of the right front tire | 426 | 460 | Corner well Y (`d1` = M5/2 − M2/2) |
| M6 | Track at the middle wheels: outside to outside | 578 | 647 | Middle well Y and board width |
| M7 | Whole rover, longest point front to back (anything, including the body) | ≈ 780 | 775 | Board length |

### Corner locks (×2 sets: front corner and rear corner, left side is enough)

| ID | What to measure | Measured | What it checks |
| --- | --- | --- | --- |
| P1 | **Photos** of the left-front and left-rear corner: one side view, one from behind, one from above, showing the servo, ServoBlock, the hub and the top of the corner's low-side U-channel | Taken (the photos show the right side) | Bracket shape and which faces it can grip |
| M8 | Vertical gap between the top face of the corner's low-side U-channel (the part that turns) and the bottom face of the part it hangs from (the front servo bracket or the rear 1-hole U-channel), for front and rear | 6–7.5, mostly 7 | Bracket height |
| M9 | For both of those parts: which grid holes are **empty** (no screw in them) and have **no wire behind them**. Mark them on the photos, or count from a corner of the channel. | Treat every small hole as available. Blocked ones get marked on the CAD drawing. | Thumbscrew positions |
| M9a | Width across the outside of each of those two parts, and their wall thickness | 48 wide, walls ~3 | Bracket fit and thumbscrew length |
| M9b | Optional: weight of one corner assembly, e.g. with a luggage scale while the corner is still attached and the rover is lifted on one side. Skip if awkward, and an estimate of 1.2 kg is used. | 1.3 kg | Bracket strength |

### Bogie and differential (no longer used)

These were measured for the bogie and differential locks, which have been dropped.
They're kept as a record.

| ID | What to measure | Measured | What it checks |
| --- | --- | --- | --- |
| P2 | **Photo** of the left bogie joint from the side (whole joint visible, including both arms near it) and from above | Taken | Wedge shape |
| M10 | At 60 mm from the bogie pivot centre, the gap between the rocker arm and the bogie arm (the closest faces) | 33 | Wedge thickness |
| P3 | **Photos** of the differential pivot: from above, and from the front at body level, showing the bar, its legs and the body top plate | Taken | Lock shape |
| M11 | Gap between the differential bar and the body top plate, at the bar's centre and at one end | 17 (one value, taken as the same at both points) | Lock height and whether the rocker is level |

### Strap path and car (not measured)

These were dropped as not strictly needed. The strap path is checked with the
rover standing in the wells before the slots are cut. The car fit is checked
before the board is cut. The 20 kg carry weight stays an estimate.

| ID | What to measure | What it checks |
| --- | --- | --- |
| M12 | Body: length, width, and height of the top plate above the floor. Also, what sits on top of the body (mast, camera, Pi case) and its height | Strap path and strap pads |
| M13 | Looking from the side: between the rear wheel and the middle wheel, and between the middle wheel and the front wheel, is there a clear vertical path from floor to body top **outside** the wheels? Measure the clear gap front-to-back in each. | Body-strap slot X positions |
| M14 | The car's cargo space where the board will go: floor length × width, and the height under the parcel shelf or to the boot opening. Also the spacing of the cargo tie-down hooks, if it has any. | Board size, and whether the rover fits standing in it |
| M15 | Rover weight: stand on a bathroom scale holding the rover, and subtract your own weight | Board sag and whether one person can carry it |
