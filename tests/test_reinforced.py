import pytest
from deck_pro.fold import Fold, geometry, block, bore, pose, reinforced_shell

@pytest.fixture(scope="module")
def saddles():
    p=Fold()
    fixed,moving=geometry(p)
    return reinforced_shell().val(), fixed["saddle"].val(), moving, p

def test_skin_has_access_and_keeps_grip_regions_open(saddles):
    extra,saddle,_,_=saddles
    assert saddle.isValid() and len(saddle.Solids())==1
    assert extra.Volume()>0
    for side in (-1,1):
        # Added material must stay clear of both forward grip regions and nut approach.
        assert extra.intersect(block(55,70,80,side*65,85,32).val()).Volume()<.001
        assert extra.intersect(bore(side*19,109,4,9.8,13).val()).Volume()<.001
    assert extra.intersect(block(21,32,12,0,63,8).val()).Volume()<.001

@pytest.mark.parametrize("angle",range(0,136,5))
def test_lid_clears_ribbed_base(saddles,angle):
    _,saddle,moving,p=saddles
    for name in ("lid_frame","tablet_envelope","tablet_gate"):
        assert pose(moving[name].val(),p,angle).intersect(saddle).Volume()<.001

def test_rear_beam_section(saddles):
    from deck_pro.beam_section import section
    extra,saddle,_,_=saddles
    _,reinforced=section(saddle)
    assert reinforced==pytest.approx(4917.15,rel=.001)
