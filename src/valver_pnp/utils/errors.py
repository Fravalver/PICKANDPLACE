class ValverPnPError(Exception):
    """Base exception for VALVER PnP STUDIO."""


class ImporterError(ValverPnPError):
    """Raised when a design file cannot be imported safely."""
