from pathlib import Path
from valver_pnp.domain.models import PlacementComponent
from valver_pnp.exporters.generic_csv import export_generic_csv

def test_generic_csv(tmp_path: Path):
    path=tmp_path/'out.csv'; export_generic_csv(path, [PlacementComponent(designator='LED1', x_mm=1.2, y_mm=3.4, rotation_deg=90, footprint='LED')])
    text=path.read_text(encoding='utf-8')
    assert 'Designator,Mid X,Mid Y,Rotation' in text
    assert 'LED1,1.200,3.400,90.000' in text
