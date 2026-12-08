"""Run from the repository root using python -m deck_pro.export."""
from pathlib import Path
import cadquery as cq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from .assembly import parts

ROOT = Path("exports")
COLORS = {"panel_proxy":"#839bb1","controller_proxy":"#60738e",
          "tablet_frame":"#edaa47","cradle_bridge":"#369985"}


def view(name, shapes, elevation, azimuth, exploded=False):
    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(projection="3d", proj_type="ortho")
    points = []
    for n,s in shapes.items():
        if exploded:
            lift = 65 if n=="panel_proxy" else 35 if n=="tablet_frame" else 18 if "proxy" in n else 0
            s = s.translate((0,0,lift))
        vertices,faces = s.val().tessellate(0.18)
        v = [a.toTuple() for a in vertices]
        points.extend(v)
        ax.add_collection3d(Poly3DCollection([[v[i] for i in f] for f in faces],
            facecolors=COLORS.get(n,"#b87a79"),linewidths=0,shade=True))
    spans = []
    for coords,limit in zip(zip(*points),(ax.set_xlim,ax.set_ylim,ax.set_zlim)):
        lo,hi = min(coords),max(coords)
        limit(lo-2,hi+2)
        spans.append(hi-lo+4)
    ax.set_box_aspect(spans)
    ax.view_init(elevation,azimuth)
    ax.set_axis_off()
    ax.set_title(name.replace("_"," ")+" | V0.1 envelope study")
    fig.savefig(ROOT/"previews"/(name+".png"),bbox_inches="tight")
    plt.close(fig)


def main():
    for sub in ("stl","step","previews"):
        (ROOT/sub).mkdir(parents=True,exist_ok=True)
    shapes = parts()
    asm = cq.Assembly(name="DeckPro_study")
    from matplotlib.colors import to_rgb
    for n,s in shapes.items():
        asm.add(s,name=n,color=cq.Color(*to_rgb(COLORS.get(n,"#b87a79"))))
    asm.save(str(ROOT/"step/open.step"))
    for n,s in parts(angle=0).items():
        if "proxy" not in n:
            cq.exporters.export(s,str(ROOT/"stl"/(n+".stl")))
    for name,e,a in [("open_front",20,70),("rear",20,-110),("side",0,0),("top",90,90),("exploded",23,55)]:
        view(name,shapes,e,a,name=="exploded")
    view("closed_study",parts(angle=0),10,35)
    for name,keys in [("tablet_mount",["tablet_frame"]),("controller_mount",["cradle_bridge","bracket_L","bracket_R"]),("hinge",["bracket_L","pin_proxy_L"])]:
        view(name,{k:shapes[k] for k in keys},25,50)

if __name__=="__main__":
    main()
