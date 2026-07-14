from valver_pnp.domain.component_library import load_component_library


def test_library_contains_required_entries():
    entries = load_component_library()
    names = {entry.name for entry in entries}
    assert "Nichia NSSW146AT-V1" in names
    assert "Nichia NSSW088BT" in names
    assert any(entry.footprint == "0402" for entry in entries)
    assert any(entry.footprint == "0603" for entry in entries)
    assert any(entry.footprint == "0805" for entry in entries)
    nssw146 = next(entry for entry in entries if entry.manufacturer_part_number == "NSSW146AT-V1")
    assert nssw146.nozzle_status == "CUSTOM_REQUIRED"
    assert nssw146.nozzle_validation_required is True
