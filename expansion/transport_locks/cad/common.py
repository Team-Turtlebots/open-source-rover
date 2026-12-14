"""Shared helpers for the transport-lock CAD scripts.

Every part is exported as STEP (AP214, millimetres) for OnShape and as STL for
slicing. Outputs go to ../3d_models/. The exports are reproducible: the same
sources always give byte-identical files, so after a rebuild `git status` shows
whether the committed files match the sources.
"""
import re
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
    reproducible_step(OUT / f"{name}.step")
    cq.exporters.export(part, str(OUT / f"{name}.stl"), tolerance=0.02, angularTolerance=0.1)
    print(f"  {name}.step / .stl")


def export_assembly(assy, name):
    OUT.mkdir(exist_ok=True)
    assy.export(str(OUT / f"{name}.step"))
    reproducible_step(OUT / f"{name}.step")
    print(f"  {name}.step (assembly)")


# ---- reproducible STEP files ----------------------------------------------------
# OpenCascade makes two things vary from run to run even when the geometry is
# the same: the export time in the header, and, in assemblies, the order of the
# colour entities. It writes those last in the DATA section, in an order that
# depends on memory addresses. The geometry entities before them are always
# numbered the same, so the colours can be put in an order taken from the
# geometry they colour.

STEP_TIMESTAMP = "1970-01-01T00:00:00"
_FILE_NAME = re.compile(r"(FILE_NAME\('[^']*',')[^']*(')")
_ENTITY = re.compile(r"^#(\d+) = (\w*)", re.M)
_REF = re.compile(r"#(\d+)")
_PRESENTATION = "MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION"
_STYLE_TYPES = {
    _PRESENTATION, "STYLED_ITEM", "PRESENTATION_STYLE_ASSIGNMENT",
    "SURFACE_STYLE_USAGE", "SURFACE_SIDE_STYLE", "SURFACE_STYLE_FILL_AREA",
    "FILL_AREA_STYLE", "FILL_AREA_STYLE_COLOUR", "COLOUR_RGB",
}


def reproducible_step(path):
    """Rewrite a STEP file so that the same model always gives the same bytes."""
    text = path.read_text()
    text, n = _FILE_NAME.subn(rf"\g<1>{STEP_TIMESTAMP}\g<2>", text, count=1)
    if n != 1:
        raise RuntimeError(f"{path.name}: no FILE_NAME header to fix the timestamp in")
    first = re.search(rf"^#\d+ = {_PRESENTATION}\(", text, re.M)
    if first:
        end = text.index("\nENDSEC;", first.start()) + 1
        text = text[:first.start()] + _sorted_styles(text[:first.start()], text[first.start():end], path) + text[end:]
    path.write_text(text)


def _sorted_styles(head, tail, path):
    """Renumber the colour entities at the end of the DATA section in a fixed order.

    Each presentation entity lists the styled items of one part. Each styled
    item points to a piece of geometry, which has a stable number. Sort the
    presentations, and the items in each, by those geometry numbers, then
    number the entities in the order they're reached from there.
    """
    def fail(why):
        raise RuntimeError(f"{path.name}: unexpected STEP colour section ({why}); "
                           "check reproducible_step() against this CadQuery version")

    matches = list(_ENTITY.finditer(tail))
    ends = [m.start() for m in matches[1:]] + [len(tail)]
    ents = {int(m.group(1)): tail[m.start():e] for m, e in zip(matches, ends)}
    kind = {int(m.group(1)): m.group(2) for m in matches}
    if set(kind.values()) - _STYLE_TYPES:
        fail(f"other entities among the colours: {sorted(set(kind.values()) - _STYLE_TYPES)}")
    lo = min(ents)
    if sorted(ents) != list(range(lo, lo + len(ents))):
        fail("entity numbers not consecutive")
    if any(int(r) >= lo for r in _REF.findall(head)):
        fail("geometry refers to a colour entity")

    def body(i):
        return ents[i].split("=", 1)[1]

    def inner_refs(i):
        return [int(r) for r in _REF.findall(body(i)) if int(r) in ents]

    def target(i):  # STYLED_ITEM('color',(#style),#geometry): the geometry
        return int(_REF.findall(body(i))[-1])

    presentations = [i for i in ents if kind[i] == _PRESENTATION]

    def key(i):  # (#context, items): the context is the part's geometry
        items = sorted(target(s) for s in inner_refs(i) if kind[s] == "STYLED_ITEM")
        return int(_REF.findall(body(i))[-1]), items

    keys = [key(i) for i in presentations]
    if len(set(map(repr, keys))) != len(keys) or any(len(set(k[1])) != len(k[1]) for k in keys):
        fail("two colour entries for the same geometry")

    order, seen = [], set()

    def visit(i):
        if i in seen:
            return
        seen.add(i)
        order.append(i)
        kids = inner_refs(i)
        if kind[i] == _PRESENTATION:
            kids = sorted(kids, key=target)
        for k in kids:
            visit(k)

    for p in sorted(presentations, key=key):
        visit(p)
    if len(order) != len(ents):
        fail("colour entities not reached from any presentation")

    new = {old: lo + n for n, old in enumerate(order)}
    out = []
    for old in order:
        e = _REF.sub(lambda m: f"#{new[int(m.group(1))]}" if int(m.group(1)) in new else m.group(0), ents[old])
        if kind[old] == _PRESENTATION:
            # The renumbered items are now in sorted order: write the list in that order.
            def sort_items(m):
                nums = iter(sorted(int(r) for r in _REF.findall(m.group(2))))
                return m.group(1) + _REF.sub(lambda _: f"#{next(nums)}", m.group(2)) + ")"
            e = re.sub(rf"({_PRESENTATION}\('[^']*',\()([^)]*)\)", sort_items, e, count=1)
        out.append(e)
    return "".join(out)


def solid_volume(wp):
    return sum(s.Volume() for s in wp.solids().vals())


def interference(a, b):
    """Volume shared by two parts (0 means they don't collide).

    A failed boolean raises: it must not be read as "no collision".
    """
    return solid_volume(a.intersect(b))
