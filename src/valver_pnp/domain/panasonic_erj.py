from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class PanasonicErjDecoded:
    series: str
    family: str
    tolerance: str
    value_code: str
    packaging: str
    proposed_value: str
    requires_confirmation: bool = True


_ERJ_RE = re.compile(r"^(ERJ)(?P<family>[A-Z0-9]{2,4})(?P<tolerance>[A-Z])(?P<value>\d{4})(?P<packaging>[A-Z])$")
_TOLERANCES = {
    "F": "±1 %",
    "G": "±2 %",
    "J": "±5 %",
}


def decode_panasonic_erj_mpn(mpn: str) -> PanasonicErjDecoded | None:
    """Decode common Panasonic ERJ thick-film resistor value codes conservatively.

    The returned value is a proposal that must be confirmed by the user/datasheet because
    Panasonic families may use variants not covered by the simple 4-digit scheme.
    """
    match = _ERJ_RE.match(mpn.strip().upper())
    if not match:
        return None
    code = match.group("value")
    ohms = int(code[:3]) * (10 ** int(code[3]))
    return PanasonicErjDecoded(
        series="ERJ",
        family=match.group("family"),
        tolerance=_TOLERANCES.get(match.group("tolerance"), match.group("tolerance")),
        value_code=code,
        packaging=match.group("packaging"),
        proposed_value=_format_ohms(ohms),
    )


def _format_ohms(ohms: int) -> str:
    if ohms >= 1_000_000 and ohms % 1_000_000 == 0:
        return f"{ohms // 1_000_000}M"
    if ohms >= 1_000 and ohms % 1_000 == 0:
        return f"{ohms // 1_000}K"
    return f"{ohms}R" if ohms < 100 else str(ohms)
