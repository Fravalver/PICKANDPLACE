"""Source-tree launcher shim for VALVER PnP STUDIO."""
from pathlib import Path

_SRC_PACKAGE = Path(__file__).resolve().parents[1] / "src" / "valver_pnp"
if _SRC_PACKAGE.exists():
    __path__.append(str(_SRC_PACKAGE))  # type: ignore[name-defined]
