"""Feasibility fixture, millimetres. +Y points from pivot towards player at closure."""
from dataclasses import dataclass
import cadquery as cq


@dataclass(frozen=True)
class Layout:
    # Device envelope sources and axis mapping are documented in references/README.md.
    panel_w: float = 206
    panel_h: float = 136.7
    panel_t: float = 22.95
    base_w: float = 159
    base_d: float = 111
    control_peak: float = 65
    gap: float = 1
    rim: float = 4
    axis_z: float = 76
    bore: float = 3.3
    bearing_x: float = 58


def block(dx, dy, dz, x, y, z):
    return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z))


def sleeve(x, length, p):
    return (cq.Workplane("YZ", origin=(x-length/2, 0, p.axis_z))
            .circle(5).circle(p.bore/2).extrude(length))


def parts(p=Layout(), angle=110):
    """Return individual solids, with device envelopes excluded from print exports."""
    w, h, t = p.panel_w, p.panel_h, p.panel_t
    edge = 13
    z = p.axis_z
    cy = edge + h/2
    frame = (cq.Workplane("XY").rect(w+2*(p.gap+p.rim), h+2*(p.gap+p.rim))
             .rect(w+2*p.gap, h+2*p.gap).extrude(p.rim)
             .translate((0, cy, z)))
    moving = {"panel_proxy": block(w,h,t,0,cy,z+t/2)}
    fixed = {"controller_proxy": block(p.base_w,p.base_d,p.control_peak,
                                        0,12+p.base_d/2,p.control_peak/2)}
    # Central shelf and two uprights leave the player's grip areas open.
    bridge = block(2*p.bearing_x+20,10,6,0,0,0)
    shelf = block(46,p.base_d+12,4,0,(p.base_d+12)/2,-2)
    fixed["cradle_bridge"] = bridge.union(shelf)
    for side, tag in [(-1,"L"),(1,"R")]:
        x = side*p.bearing_x
        # Aligned removable bolts join each stationary bracket to the bridge.
        bracket = block(8,10,z-3,x,0,(z+3)/2).union(sleeve(x,8,p))
        hole = cq.Workplane("XY").center(x,0).circle(p.bore/2).extrude(14,both=True)
        fixed["cradle_bridge"] = fixed["cradle_bridge"].cut(hole)
        fixed["bracket_"+tag] = bracket.cut(hole).cut(
            cq.Workplane("YZ",origin=(x-5,0,z)).circle(p.bore/2).extrude(10))
        lx = x+side*9
        leaf = sleeve(lx,8,p).union(block(8,11,4,lx,6.5,z+2))
        frame = frame.union(leaf).cut(
            cq.Workplane("YZ",origin=(lx-5,0,z)).circle(p.bore/2).extrude(10))
        fixed["pin_proxy_"+tag] = (cq.Workplane("YZ",origin=(min(x,lx)-5,0,z))
                                  .circle(1.5).extrude(19))
    moving["tablet_frame"] = frame
    fixed.update({n:s.rotate((0,0,z),(1,0,z),angle) for n,s in moving.items()})
    return fixed
