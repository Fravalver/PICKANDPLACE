from valver_pnp.geometry.rotation import normalize_rotation, to_360


def test_normalize_rotation():
    assert normalize_rotation(190) == -170
    assert normalize_rotation(-190) == 170
    assert to_360(-90) == 270
