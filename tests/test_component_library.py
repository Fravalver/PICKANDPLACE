from valver_pnp.domain.component_library import load_component_library

def test_library_contains_required_entries():
    entries=load_component_library(); names={e.name for e in entries}
    assert 'Nichia NSSW146AT-V1' in names
    assert 'Nichia NSSW088BT' in names
    assert any(e.footprint == '0402' for e in entries)
    assert any(e.footprint == '0603' for e in entries)
    assert any(e.footprint == '0805' for e in entries)
    assert next(e for e in entries if e.manufacturer_part_number == 'NSSW146AT-V1').nozzle_status == 'CUSTOM_REQUIRED'
