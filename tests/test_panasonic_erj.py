from valver_pnp.domain.panasonic_erj import decode_panasonic_erj_mpn


def test_decode_panasonic_erj_value_examples():
    decoded = decode_panasonic_erj_mpn("ERJ6ENF3000V")
    assert decoded is not None
    assert decoded.series == "ERJ"
    assert decoded.family == "6EN"
    assert decoded.tolerance == "±1 %"
    assert decoded.value_code == "3000"
    assert decoded.proposed_value == "300"
    assert decoded.requires_confirmation is True


def test_decode_panasonic_erj_kiloohms():
    decoded = decode_panasonic_erj_mpn("ERJ6ENF1002V")
    assert decoded is not None
    assert decoded.proposed_value == "10K"
