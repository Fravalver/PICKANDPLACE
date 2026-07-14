import csv
from pathlib import Path
from valver_pnp.domain.models import PlacementComponent
DEFAULT_COLUMNS=[("Designator","designator"),("Mid X","x_mm"),("Mid Y","y_mm"),("Rotation","rotation_deg"),("Footprint","footprint"),("ComponentType","component_type"),("Manufacturer","manufacturer"),("PartNumber","manufacturer_part_number"),("Value","value"),("Feeder","feeder"),("FeederType","feeder_type"),("TapeWidth","tape_width_mm"),("TapePitch","tape_pitch_mm"),("Nozzle","nozzle"),("NozzleStatus","nozzle_status"),("PickHeight","pick_height_mm"),("PlaceHeight","place_height_mm"),("MountSpeed","mount_speed_percent"),("RecognitionMode","recognition_mode"),("Polarity","polarity"),("CathodeDirection","cathode_direction"),("Side","side"),("Enabled","enabled"),("Comment","notes")]
def rows_for_components(components: list[PlacementComponent], decimals: int=3, enabled_only: bool=True):
    rows=[]
    for c in components:
        if enabled_only and not c.enabled: continue
        row={}
        for header, field in DEFAULT_COLUMNS:
            value=getattr(c, field)
            if isinstance(value,float): value=f"{value:.{decimals}f}"
            row[header]="" if value is None else value
        rows.append(row)
    return rows
def export_generic_csv(path: Path, components: list[PlacementComponent], delimiter: str=",", decimals: int=3) -> None:
    rows=rows_for_components(sorted(components, key=lambda c:c.designator), decimals)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer=csv.DictWriter(fh, fieldnames=[h for h,_ in DEFAULT_COLUMNS], delimiter=delimiter); writer.writeheader(); writer.writerows(rows)
