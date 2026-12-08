from itertools import combinations
import cadquery as cq
import pytest
from deck_pro.assembly import Layout, parts

P = Layout()

@pytest.mark.parametrize("angle",[0,15,30,45,60,75,90,105,110,120,135])
def test_sampled_pose(angle):
    items = parts(angle=angle)
    for n,s in items.items():
        assert s.val().isValid() and len(s.solids().vals())==1,n
    for (n,a),(m,b) in combinations(items.items(),2):
        if a.val().distance(b.val()) < 0.001:
            assert a.val().intersect(b.val()).Volume()<0.001,(angle,n,m)


def test_closed_gap_and_rim():
    s=parts(angle=0)
    assert s["panel_proxy"].val().distance(s["controller_proxy"].val()) == pytest.approx(P.axis_z-P.control_peak)
    assert s["tablet_frame"].val().distance(s["panel_proxy"].val()) == pytest.approx(P.gap)


def test_individual_bed_footprints():
    for n,s in parts(angle=0).items():
        if "proxy" not in n:
            b=s.val().BoundingBox()
            assert b.xlen <= 220.001 and b.ylen <= 220.001,n


def test_axis_and_pin_clearance():
    s=parts()
    for tag in ("L","R"):
        for n in ("tablet_frame","bracket_"+tag):
            assert s["pin_proxy_"+tag].val().distance(s[n].val()) == pytest.approx((P.bore-3)/2,abs=1e-5)
