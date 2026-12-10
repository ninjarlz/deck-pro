import pytest
from deck_pro.fold import geometry, block

@pytest.fixture(scope="module")
def kit():
    return geometry()

def test_tablet_slides_out_of_open_gate(kit):
    _,moving=kit
    tablet=moving['tablet_envelope'].val()
    box=tablet.BoundingBox()
    # A rectangular swept envelope conservatively bounds the tablet above
    # its seated straight-sided region while the lower corners leave the seat.
    straight=block(box.xlen,box.ylen+180-12,box.zlen,0,
                   (box.ymin+12+box.ymax+180)/2,tablet.Center().z).val()
    for name in ('lid_frame','ear_-1_-1','ear_1_-1'):
        assert straight.intersect(moving[name].val()).Volume()<.001
    cap=moving['tablet_gate'].val()
    for dy in (0,.5,2,6,20):
        assert cap.translate((0,dy,0)).intersect(moving['lid_frame'].val()).Volume()<.001
    assert tablet.translate((0,4,0)).intersect(cap).Volume()>1

def test_keeper_guides_and_hand_screw(kit):
    fixed,_=kit
    keeper=fixed['front_keeper'].val()
    saddle=fixed['saddle'].val()
    for dz in (0,1,4,7,12):
        assert keeper.translate((0,0,dz)).intersect(saddle).Volume()<.001
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        assert keeper.translate((dx,dy,0)).intersect(saddle).Volume()>1

@pytest.mark.parametrize("offset", [
    (-4, 0, 0), (4, 0, 0), (0, -4, 0), (0, 4, 0), (0, 0, -4), (0, 0, 4),
])
def test_closed_frame_arrests_tablet_translation(kit, offset):
    _, moving = kit
    tablet = moving["tablet_envelope"].val().translate(offset)
    stops = ("lid_frame", "tablet_gate", "ear_-1_-1", "ear_1_-1")
    assert any(tablet.intersect(moving[name].val()).Volume() > 1 for name in stops)
