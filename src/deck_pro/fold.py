"""Deck Pro Fold prototype, in millimetres. Run with the Valve STEP path as argument."""
from dataclasses import dataclass
from pathlib import Path
import argparse
import csv
import cadquery as cq
from .assembly import block, Layout


@dataclass(frozen=True)
class Fold:
    tablet: Layout = Layout()
    gap: float = 0.8
    wall: float = 5.2
    pivot: float = 50
    lid_offset: float = 20
    hinge_x: float = 52
    fastener: float = 3.3
    tap_pilot: float = 2.5
    shaft: float = 4.1
    hinge_y: float = 0
    lower_shell: bool = False


def rounded(w,h,t,x,y,z,r):
    return block(w,h,t,x,y,z).edges("|Z").fillet(r)


def bore(x,y,z,d,h):
    return cq.Workplane("XY",origin=(x,y,z)).circle(d/2).extrude(h)


def barrel(x,z,length,p):
    return (cq.Workplane("YZ",origin=(x-length/2,0,z))
            .circle(6).circle(p.shaft/2).extrude(length))


def reinforced_shell():
    """Lower skin, rear box beam and belly channel. Positive Z faces the pad."""
    # Connect the two bearing seats through a closed rear section.
    skin=rounded(182,16,2.4,0,1,7.2,5)
    for y in (-5.2,7.2):
        skin=skin.union(rounded(179,2.8,9,0,y,11.4,1.3))
    # Broad shoulders feed the shell into the narrow centre between the hands.
    half=[(0,-6),(84,-6),(91,1),(91,19),(84,24),(66,23),
          (41,32),(29,47),(29,93),(34,101),(34,109),(28,114),(0,114)]
    outline=half+[(-x,y) for x,y in reversed(half[1:-1])]
    belly=(cq.Workplane("XY",origin=(0,0,8)).polyline(outline).close()
           .extrude(2.8).edges("|Z").fillet(3))
    # Access opening between two continuous ribs; edges stay away from grip tips.
    belly=belly.cut(rounded(30,46,8,0,63,10,8))
    belly=belly.faces(">Z or <Z").edges().fillet(.8)
    skin=skin.union(belly)
    for side in (-1,1):
        rail=rounded(3.2,105,10,side*23.5,59,14.4,1.5)
        shoulder=[(22,37),(26,39),(36,17),(82,12),(83,8),(33,13)]
        gusset=(cq.Workplane("XY",origin=(0,0,10))
                .polyline([(side*x,y) for x,y in shoulder]).close().extrude(6))
        skin=skin.union(rail).union(gusset)
    for x in (-19,19):
        skin=skin.cut(bore(x,109,4,10,16))
    return skin


def geometry(p=Fold()):
    w,h,t=p.tablet.panel_w,p.tablet.panel_h,p.tablet.panel_t
    z=p.pivot+p.lid_offset
    cy=15+h/2
    wi,hi=w+2*p.gap,h+2*p.gap
    wo,ho=wi+2*p.wall,hi+2*p.wall
    height=t+2*p.gap+2
    outside=rounded(wo,ho,height,0,cy,z+height/2,8)
    pocket=rounded(wi,hi,height+2,0,cy,z+height/2,6)
    rim=outside.cut(pocket)
    tablet=rounded(w,h,t,0,cy,z+p.gap+t/2,5.2)
    moving={"tablet_envelope":tablet}
    fixed={}
    # Side cutouts leave continuous outer bands above and below the openings.
    for side in (-1,1):
        for offset in (-40,0,40):
            window=block(20,31,14,side*wo/2,cy+offset,z+height/2).edges("|X").fillet(3)
            rim=rim.cut(window)
    # Four rear corner ledges and four separately removable front retaining ears.
    for sx in (-1,1):
        for sy in (-1,1):
            cx=sx*(wo/2-11); yy=cy+sy*(ho/2-8)
            ledge=rounded(22,16,2,cx,yy,z+height-1,4)
            rim=rim.union(ledge)
            outline=[(33,0),(8,0),(0,8),(0,31),(6,31),(9,27),
                     (9,14),(14,9),(29,9),(33,6)]
            points=[(sx*(wo/2-u),cy+sy*(ho/2-v)) for u,v in outline]
            ear=(cq.Workplane("XY",origin=(0,0,z-4)).polyline(points).close()
                 .extrude(4).faces("<Z").edges().chamfer(.65))
            for dx in (12,23):
                x=sx*(wo/2-dx); y=cy+sy*(ho/2-2.8)
                rim=rim.cut(bore(x,y,z-.1,p.tap_pilot,8.1))
                ear=ear.cut(bore(x,y,z-4.1,p.fastener,4.2))
            moving[f"ear_{sx}_{sy}"]=ear
    # Deep rear crossmember with two integral webs. Central opening for cable routing.
    # An offset spine brings the pivot low in gaming position while carrying
    # the closed lid above the controls. Its underside is continuous across X.
    spine=(cq.Workplane("YZ",origin=(-72,0,0)).polyline([
        (1,z-8),(6,z-13),(12,z-9),(13,z+3),(8,z+5),(2,z+1)])
        .close().extrude(144).edges("|X").fillet(1.3))
    if not p.hinge_y:
        rim=rim.union(spine)
    if p.hinge_y:
        bridge=rounded(2*p.hinge_x+12,16,9,0,1,17,5)
        # Open belly and central access for the puck. Rear deck widens into
        # two side flanges; both grip tips and the thumb surface remain exposed.
        for side in (-1,1):
            wing=[(13,-6),(86,-6),(93,0),(93,56),(84,59),
                  (80,32),(74,20),(46,12),(15,12)]
            deck=(cq.Workplane("XY",origin=(0,0,15))
                  .polyline([(side*x,y) for x,y in wing]).close().extrude(4)
                  .edges("|Z").fillet(2))
            bridge=bridge.union(deck)
    else:
        bridge=rounded(127,12,12,0,1,36,3)
    for sx in (-1,1):
        x=sx*p.hinge_x
        outer=x+sx*14
        neck=(cq.Workplane("YZ",origin=(outer-6,0,0)).polyline([
            (-4,p.pivot),(3,p.pivot-2),(12,z-7),(9,z+1),(2,z-4)])
            .close().extrude(12))
        rim=rim.union(neck).union(barrel(outer,p.pivot,12,p))
        web=(cq.Workplane("YZ",origin=(x-6,0,0)).polyline([
            (-5,33),(7,33),(7,p.pivot-8),(4,p.pivot),(0,p.pivot+2),(-5,p.pivot)]).close().extrude(12))
        if p.hinge_y:
            # Taper below the lid sweep at the rear; stop before the grip horns.
            profile=[(-3,14),(6,12),(69,14),(77,20),(76,26),
                     (43,34),(32,47),(26,51),(19,45),(8,25),(-3,21)]
            web=(cq.Workplane("YZ",origin=(x-6,0,0)).polyline(profile).close()
                 .extrude(12).edges("|X").fillet(2))
        bridge=bridge.union(web).union(barrel(x,p.pivot,12,p).translate((0,p.hinge_y,0)))
        for xx in (outer,x):
            tool=cq.Workplane("YZ",origin=(xx-8,0,p.pivot)).circle(p.shaft/2).extrude(16)
            if xx==outer: rim=rim.cut(tool)
            else: bridge=bridge.cut(tool.translate((0,p.hinge_y,0)))
        fixed[f"axle_{sx}"]=cq.Workplane("YZ",origin=(min(x,outer)-7,0,p.pivot)).circle(2).extrude(28).translate((0,p.hinge_y,0))
        # Twin underside rails run between the user's hands, clear of the outer grips.
        rib=(cq.Workplane("YZ",origin=(sx*22-5,0,0)).polyline([
            (-4,32),(8,38),(17,25),(91,25),(108,28),(112,27),
            (112,18),(92,17),(16,17),(4,29),(-4,30)]).close().extrude(10))
        if p.hinge_y:
            rib=(cq.Workplane("YZ",origin=(sx*22-5,0,0)).polyline([
                (0,15),(3,21),(18,25),(91,25),(108,28),(112,27),
                (112,18),(92,17),(17,17),(8,14)]).close().extrude(10))
        bridge=bridge.union(rib)
    bridge=bridge.union(rounded(57,12,10,0,108,22,3))
    keeper=rounded(57,8,21,0,110,37.5,3).union(rounded(55,14,4,0,107,47,3))
    # Chamfered shoulders retain the two mounting bosses and free the centre.
    relief=(cq.Workplane("XZ",origin=(0,120,0)).polyline([
        (-16,52),(-16,47),(-10,39),(10,39),(16,47),(16,52)])
        .close().extrude(24))
    keeper=keeper.cut(relief)
    if p.lower_shell:
        bridge=bridge.union(reinforced_shell())
    bridge=bridge.cut(keeper)  # Seat the keeper flush across both rail tips.
    for x in (-19,19):
        bridge=bridge.cut(bore(x,109,16,p.fastener,13))
        keeper=keeper.cut(bore(x,109,26,p.fastener,25))
    fixed.update(saddle=bridge,front_keeper=keeper)
    moving["lid_frame"]=rim
    if p.hinge_y:
        moving={name:part.translate((0,p.hinge_y,0)) for name,part in moving.items()}
    return fixed,moving


def pose(shape,p,angle):
    return shape.rotate((0,p.hinge_y,p.pivot),(1,p.hinge_y,p.pivot),angle)


def controller(path):
    # Native (X,Y,Z) -> (-X,Z,Y), a rigid half-turn about (0,1,1).
    s=cq.importers.importStep(str(path)).val().rotate((0,0,0),(0,1,1),180)
    b=s.BoundingBox()
    return s.translate((-(b.xmin+b.xmax)/2,12-b.ymin,-b.zmin))


def box_distance(a,b):
    """Lower bound on separation of two faces enclosed by axis-aligned boxes."""
    gaps=(max(0.,a.xmin-b.xmax,b.xmin-a.xmax),
          max(0.,a.ymin-b.ymax,b.ymin-a.ymax),
          max(0.,a.zmin-b.zmax,b.zmin-a.zmax))
    return sum(d*d for d in gaps)**.5


def shell_clearance(shapes,faces):
    # Prune independent face pairs only when their box distance already exceeds
    # the exact distance to a previously examined pair.
    candidates=[]
    for shape in shapes:
        for face in shape.Faces():
            box=face.BoundingBox()
            for other,other_box in faces:
                candidates.append((box_distance(box,other_box),face,other))
    candidates.sort(key=lambda item:item[0])
    best=float("inf")
    for bound,a,b in candidates:
        if bound>best+.001:
            break
        best=min(best,a.distance(b))
    return best


def balance(out,p,fixed,moving):
    """Illustrative gravity load using proxy centroids and a common wrist line."""
    with (out/"balance.csv").open("w") as f:
        rows=csv.writer(f)
        rows.writerow(["angle_deg","total_kg","cg_y_mm","hinge_pair_Nm","wrist_pair_Nm"])
        for angle in (0,90,105,120,135):
            mass=0.292
            moment=mass*67.5
            hinge=0.
            for name,part in {**fixed,**moving}.items():
                shape=part.val()
                density=7.85 if name.startswith("axle") else 1.27
                m=.710 if name=="tablet_envelope" else shape.Volume()*density*1.e-6
                if name in moving:
                    shape=pose(shape,p,angle)
                    hinge+=m*(shape.Center().y-p.hinge_y)*.00981
                mass+=m
                moment+=m*shape.Center().y
            rows.writerow([angle,round(mass,3),round(moment/mass,2),
                           round(abs(hinge),3),round(abs(moment-60*mass)*.00981,3)])


def generate(path,out,p=Fold()):
    fixed,moving=geometry(p)
    sc=controller(path)
    out.mkdir(parents=True,exist_ok=True)
    balance(out,p,fixed,moving)
    assembly=cq.Assembly(name="DeckPro_Fold")
    assembly.add(sc,name="Steam_Controller_Valve",color=cq.Color(.18,.20,.22))
    for name,part in {**fixed,**moving}.items():
        shape=part.val()
        assert shape.isValid() and len(shape.Solids())==1,name
        placed=pose(shape,p,105) if name in moving else shape
        color=(.30,.36,.41) if name=="tablet_envelope" else (.69,.71,.72) if 'axle' in name else (.23,.26,.28)
        assembly.add(placed,name=name,color=cq.Color(*color))
        if name!='tablet_envelope' and 'axle' not in name:
            cq.exporters.export(shape,str(out/(name+'.stl')))
    assembly.save(str(out/"deck-pro-fold.step"))
    faces=[(f,f.BoundingBox()) for f in sc.Faces()]
    with (out/"clearance.csv").open("w",buffering=1) as f:
        rows=csv.writer(f)
        rows.writerow(["part","angle_deg","gap_to_valve_shell_mm"])
        for name in ("front_keeper","saddle"):
            rows.writerow([name,105,round(shell_clearance([fixed[name].val()],faces),3)])
        for a in (0,30,60,90,105,120,135):
            lid=[pose(s.val(),p,a) for s in moving.values()]
            rows.writerow(["lid_and_tablet",a,round(shell_clearance(lid,faces),3)])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("valve_step",type=Path)
    parser.add_argument("output",type=Path)
    variants=parser.add_mutually_exclusive_group()
    variants.add_argument("--reinforced",action="store_true",help="Forward axis with ribbed belly shell")
    variants.add_argument("--semi-open",action="store_true",help="Forward axis and open-sided lower housing")
    args=parser.parse_args()
    generate(args.valve_step,args.output,Fold(hinge_y=25,hinge_x=88,lower_shell=args.reinforced) if args.semi_open or args.reinforced else Fold())
