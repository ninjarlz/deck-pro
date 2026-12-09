"""Section comparison for the middle of the rear crossmember. Outputs mm units."""
import csv
import sys
import cadquery as cq
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.gp import gp_Ax1, gp_Dir
from .fold import Fold, geometry

def section(saddle):
    # Same transverse beam station and rear-beam window for both saddles.
    vertices=[cq.Vector(0,y,z) for y,z in [(-8,-6),(10,-6),(10,34),(-8,34)]]
    plane=cq.Face.makeFromWires(cq.Wire.makePolygon(vertices,close=True))
    cut=saddle.intersect(plane)
    props=GProp_GProps()
    BRepGProp.SurfaceProperties_s(cut.wrapped,props)
    assert props.Mass()>0
    axis=gp_Ax1(props.CentreOfMass(),gp_Dir(0,1,0))
    return props.Mass(),props.MomentOfInertia(axis)

if __name__=="__main__":
    rows=csv.writer(sys.stdout)
    rows.writerow(["variant","area_mm2","centroidal_Iy_mm4"])
    for label,enabled in [("semi-open",False),("reinforced",True)]:
        fixed,_=geometry(Fold(hinge_y=25,hinge_x=88,lower_shell=enabled))
        rows.writerow([label,*[round(x,3) for x in section(fixed["saddle"].val())]])
