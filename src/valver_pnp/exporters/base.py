from __future__ import annotations

from pathlib import Path
from typing import Protocol

from valver_pnp.domain.models import PlacementComponent


class Exporter(Protocol):
    def export(self, path: Path, components: list[PlacementComponent]) -> None:
        """Write placement components to a target file."""
