import pytest
from deck_pro.fold import Fold, geometry, pose

@pytest.fixture(scope="module")
def model():
    return geometry()

def test_printed_parts(model):
    fixed,moving=model
    for name,part in {**fixed,**moving}.items():
        s=part.val()
        assert s.isValid() and len(s.Solids())==1,name
        assert max(s.BoundingBox().xlen,s.BoundingBox().ylen)<220,name

@pytest.mark.parametrize("angle",[0,45,90,105,135])
def test_articulation(model,angle):
    fixed,moving=model
    p=Fold()
    frame=pose(moving["lid_frame"].val(),p,angle)
    assert frame.intersect(fixed["saddle"].val()).Volume()<.001
    for side in (-1,1):
        assert frame.distance(fixed[f"axle_{side}"].val())==pytest.approx(.05,abs=.001)
    tablet=moving["tablet_envelope"].val()
    assert tablet.distance(moving["lid_frame"].val())==pytest.approx(p.gap,abs=.001)

def test_keeper_and_corner_seats(model):
    fixed,moving=model
    keeper=fixed["front_keeper"].val()
    saddle=fixed["saddle"].val()
    assert keeper.distance(saddle)==pytest.approx(0,abs=.001)
    assert keeper.intersect(saddle).Volume()<.001
    for name,part in moving.items():
        if name.startswith("ear"):
            ear=part.val()
            assert ear.distance(moving["lid_frame"].val())==pytest.approx(0,abs=.001)
            assert ear.intersect(moving["lid_frame"].val()).Volume()<.001
            assert ear.distance(moving["tablet_envelope"].val())>0.7

def test_fold_silhouette(model):
    """Guard arms protect both adjoining edges without covering the active image."""
    _,moving=model
    for name,part in moving.items():
        if name.startswith("ear"):
            bounds=part.val().BoundingBox()
            assert bounds.xlen>=32 and bounds.ylen>=30
    p=Fold()
    assert p.pivot+p.lid_offset == pytest.approx(70)
    assert p.lid_offset >= 18
