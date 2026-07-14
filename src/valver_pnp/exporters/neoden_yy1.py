import csv
from pathlib import Path
from valver_pnp.domain.models import PlacementComponent
EXPERIMENTAL_WARNING = "Este formato es experimental. Verifique el archivo utilizando la función Step de la NeoDen antes de ejecutar un montaje automático."
def export_neoden_experimental(path: Path, components: list[PlacementComponent], template: dict) -> None:
    columns=template["columns"]
    with path.open("w", encoding=template.get("encoding","utf-8"), newline="") as fh:
        writer=csv.DictWriter(fh, fieldnames=[c["header"] for c in columns], delimiter=template.get("delimiter", ",")); writer.writeheader()
        for comp in components:
            writer.writerow({c["header"]: getattr(comp, c["field"], "") for c in columns})
