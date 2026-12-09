import pytest
from deck_pro.fold import Fold, geometry, block, bore, pose

@pytest.fixture(scope="module")
def saddles():
    base=Fold(hinge_y=25,hinge_x=88)
    reinforced=Fold(hinge_y=25,hinge_x=88,lower_shell=True)
    fixed,moving=geometry(reinforced)
    return geometry(base)[0]["saddle"].val(), fixed["saddle"].val(), moving, reinforced

def test_skin_has_access_and_keeps_grip_regions_open(saddles):
    original,saddle,_,_=saddles
    assert saddle.isValid() and len(saddle.Solids())==1
    extra=saddle.cut(original)
    assert extra.Volume()>0
    for side in (-1,1):
        # Added material must stay clear of both forward grip regions and nut approach.
        assert extra.intersect(block(55,70,80,side*65,85,32).val()).Volume()<.001
        assert extra.intersect(bore(side*19,109,4,9.8,13).val()).Volume()<.001
    assert extra.intersect(block(21,32,12,0,63,8).val()).Volume()<.001

@pytest.mark.parametrize("angle",range(0,136,15))
def test_lid_clears_ribbed_base(saddles,angle):
    _,saddle,moving,p=saddles
    for name in ("lid_frame","tablet_envelope"):
        assert pose(moving[name].val(),p,angle).intersect(saddle).Volume()<.001

def test_rear_beam_section(saddles):
    from deck_pro.beam_section import section
    original,saddle,_,_=saddles
    _,baseline=section(original)
    _,reinforced=section(saddle)
    assert baseline==pytest.approx(16*9**3/12)
    assert reinforced>5*baseline
