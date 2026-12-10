"""Measure paths in the released 105-degree STEP (mm); run from repo root."""
import csv
from pathlib import Path
import cadquery as cq
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Lin, gp_Pnt, gp_Dir

ROOT = Path("exports/reinforced")
solids = cq.importers.importStep(str(ROOT / "deck-pro-fold.step")).solids().vals()
# The Valve exterior is the unique solid spanning both grips and the full controller depth.
pads = [s for s in solids if 158 < s.BoundingBox().xlen < 160 and 110 < s.BoundingBox().ylen < 112]
assert len(pads) == 1 and len(solids) == 10
pad = pads[0]
fixture = cq.Compound.makeCompound([s for s in solids if not s.isSame(pad)])

def intersector(shape):
    result = IntCurvesFace_ShapeIntersector()
    result.Load(shape.wrapped, 1.e-6)
    return result

def hits(shape, origin, direction, length):
    shape.Perform(gp_Lin(gp_Pnt(*origin), gp_Dir(*direction)), 0, length)
    return sorted(shape.WParameter(i) for i in range(1,shape.NbPnt()+1))

shell, mount = intersector(pad), intersector(fixture)
with (ROOT/"grip_sections.csv").open("w") as f:
    rows = csv.writer(f)
    rows.writerow(["side_x","y_mm","z_mm","outer_pad_abs_x_mm","next_fixture_abs_x_mm","lateral_slot_mm"])
    for side in (-1,1):
        for y in (22,30,40,50,60,70,80,95,110):
            for z in (15,20,25,30,35,40,45,50):
                start, direction = (0,y,z),(side,0,0)
                controller_hits = hits(shell,start,direction,150)
                if not controller_hits: continue
                outer = max(controller_hits)
                wall = next((x for x in hits(mount,start,direction,150) if x>outer),None)
                rows.writerow([side,y,z,round(outer,2),round(wall,2) if wall else "",round(wall-outer,2) if wall else ""])

# Spherical fingertip travelling on a short straight run up to a nominal
# shoulder contact. Test cradle/lid clearance along the whole approach segment.
with (ROOT/"finger_paths.csv").open("w") as f:
    rows=csv.writer(f)
    rows.writerow(["approach","x_mm","start_y","start_z","surface_y","surface_z","probe_diameter_mm","fixture_margin_mm"])
    for side in (-1,1):
        for x in (44,54,64):
            for approach,level in [("under",23),("rear",40),("rear",46)]:
                origin=(side*x,level,-25) if approach=="under" else (side*x,-18,level)
                direction=(0,0,1) if approach=="under" else (0,1,0)
                crossings=hits(shell,origin,direction,150)
                if not crossings: continue
                offset=cq.Vector(*direction)
                start=cq.Vector(*origin)
                contact=start+offset*crossings[0]
                for diameter in (16,20,24):
                    radius=diameter/2
                    end=contact-offset*radius
                    segment=cq.Edge.makeLine(start,end)
                    margin=segment.distance(fixture)-radius
                    rows.writerow([approach,side*x,origin[1],origin[2],round(contact.y,2),round(contact.z,2),diameter,round(margin,2)])
