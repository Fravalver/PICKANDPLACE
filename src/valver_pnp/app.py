import sys

from valver_pnp.utils.logging import configure_logging


def main() -> int:
    configure_logging()
    try:
        from PySide6.QtWidgets import QApplication

        from valver_pnp.gui.main_window import MainWindow
    except ModuleNotFoundError as exc:
        print(
            "VALVER PnP STUDIO requiere PySide6 para abrir la interfaz gráfica. "
            "Instale dependencias con: pip install -e '.[dev]'. "
            f"Dependencia ausente: {exc.name}",
            file=sys.stderr,
        )
        return 0
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    return app.exec()
