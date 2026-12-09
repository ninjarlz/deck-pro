import pytest
from deck_pro.fold import Fold, geometry, pose

P = Fold(hinge_y=25, hinge_x=88)

@pytest.fixture(scope="module")
def assembly():
    return geometry(P)

@pytest.mark.parametrize("angle",range(0,136,5))
def test_lid_clears_lower_housing(assembly,angle):
    fixed,moving=assembly
    for name in ("lid_frame","tablet_envelope"):
        lid=pose(moving[name].val(),P,angle)
        for base in ("saddle","front_keeper"):
            assert lid.intersect(fixed[base].val()).Volume()<.001,(name,base,angle)

def test_grip_and_lid_positions(assembly):
    fixed,moving=assembly
    original_base,original_lid=geometry()
    assert fixed["front_keeper"].val().Center().y==pytest.approx(original_base["front_keeper"].val().Center().y)
    for angle in (0,90,105,135):
        original=pose(original_lid["tablet_envelope"].val(),Fold(),angle)
        revised=pose(moving["tablet_envelope"].val(),P,angle)
        assert revised.Center().y-original.Center().y==pytest.approx(25)
        assert revised.Center().z==pytest.approx(original.Center().z)
