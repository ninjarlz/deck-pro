"""Feasibility fixture, millimetres. +Y points from pivot towards player at closure."""
from dataclasses import dataclass
import cadquery as cq


@dataclass(frozen=True)
class Layout:
    # Device envelope sources and axis mapping are documented in references/README.md.
    panel_w: float = 206
    panel_h: float = 136.7
    panel_t: float = 22.95


def block(dx, dy, dz, x, y, z):
    return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z))
