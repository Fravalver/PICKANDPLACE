from __future__ import annotations

from pathlib import Path

from valver_pnp.importers.pdf_importer import PdfImporter
from valver_pnp.utils.errors import ImporterError


class AiImporter(PdfImporter):
    def import_file(self, path: Path):
        try:
            return super().import_file(path)
        except ImporterError as exc:
            raise ImporterError(
                "El archivo .ai no parece compatible con PDF. Guárdelo desde Illustrator con "
                "'Crear archivo compatible con PDF' o use el PDF equivalente."
            ) from exc
