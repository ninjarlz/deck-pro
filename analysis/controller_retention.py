"""Neutral-shell extraction and rigid-motion checks. Requires python-fcl 0.7."""
import argparse
import csv
from pathlib import Path
import fcl
import numpy as np
from deck_pro.fold import Fold, controller, geometry, pose

def collider(shape):
    vertices,faces=shape.tessellate(.08,.13)
    mesh=fcl.BVHModel()
    mesh.beginModel(len(vertices),len(faces))
    mesh.addSubModel(np.array([v.toTuple() for v in vertices]),np.asarray(faces))
    mesh.endModel()
    return fcl.CollisionObject(mesh)

def margin(part,others):
    return min(fcl.distance(part,other,fcl.DistanceRequest(),fcl.DistanceResult()) for other in others)

def run(path,output):
    p=Fold()
    fixed,moving=geometry(p)
    pad=collider(controller(path))
    keeper=collider(fixed.pop("front_keeper").val())
    fixed_parts=[collider(s.val()) for s in fixed.values()]
    lid=[collider(pose(s.val(),p,105)) for s in moving.values()]
    with output.open("w") as file:
        rows=csv.writer(file)
        rows.writerow(["check","direction_or_axis","result","unit"])
        def translation(part,start,end,others,label):
            positions=np.linspace(start,end,int(np.ceil(np.linalg.norm(np.subtract(end,start))))+1)
            gaps=[]
            for point in positions:
                part.setTranslation(point)
                gaps.append(margin(part,others))
            assert min(gaps)>.5,label
            rows.writerow([label,"sample minimum",round(min(gaps),3),"mm"])
        # The locating pegs mate with the saddle; that path is tested separately in pytest.
        translation(keeper,[0,0,0],[0,0,65],[pad,*lid],"lift keeper")
        translation(pad,[0,0,0],[0,20,5],fixed_parts+lid,"disengage rear hooks")
        translation(pad,[0,20,5],[0,20,120],fixed_parts+lid,"lift pad free")
        keeper.setTranslation(np.zeros(3))
        catches=[*fixed_parts,keeper]
        for axis in np.eye(3):
            for sign in (-1,1):
                direction=axis*sign
                for i in range(1,61):
                    pad.setTranslation(direction*i*.25)
                    if margin(pad,catches)<=1e-6:break
                else:raise ValueError("Unrestrained translation")
                rows.writerow(["locked: first contact",str(direction.tolist()),i*.25,"mm"])
        # Rotate around a stated grip-centre proxy, not around a contact pivot.
        centre=np.array([0.,67.5,32.])
        for axis in np.eye(3):
            for sign in (-1,1):
                x,y,z=axis
                cross=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
                for degrees in np.arange(.5,30.1,.5):
                    a=np.radians(sign*degrees)
                    rotation=np.eye(3)+np.sin(a)*cross+(1-np.cos(a))*(cross@cross)
                    pad.setTransform(fcl.Transform(rotation,centre-rotation@centre))
                    if margin(pad,catches)<=1e-6:break
                else:raise ValueError("Unrestrained rotation")
                rows.writerow(["locked: first rotational contact",str((axis*sign).tolist()),degrees,"deg"])

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("valve_step",type=Path)
    args=parser.parse_args()
    run(args.valve_step,Path("exports/reinforced/retention.csv"))
