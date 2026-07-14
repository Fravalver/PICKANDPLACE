from importlib.resources import files
from pathlib import Path


def resource_path(name: str) -> Path:
    return Path(str(files("valver_pnp.resources").joinpath(name)))
