"""Currency conversion: an amount in one currency expressed in another, with exact decimals.

The rates come from ``crossrate.cross_rate`` on the effective date. ``rate`` is the ratio rounded
half to even to six decimals. ``result`` is computed from the stored rates, not from the rounded
rate, and rounded half to even to two decimals. Rounding is applied only to those two outputs.
"""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal, localcontext

from fxrates_app.crossrate import cross_rate
from persistence import Database

__all__ = ["convert"]

_RATE_QUANTUM = Decimal("0.000001")
_RESULT_QUANTUM = Decimal("0.01")
_PRECISION = 60


def convert(db: Database, from_code: str, to_code: str, amount: str, date: str | None) -> dict[str, object]:
    """Convert ``amount`` (digits as text) from ``from_code`` to ``to_code`` on the effective date.

    ``date=None`` uses the latest publication. Raises ``RateNotFound`` when no publication applies
    or a non-EUR currency has no rate on the effective date.
    """
    found = cross_rate(db, from_code, to_code, date)
    with localcontext() as context:
        context.prec = _PRECISION
        rate = found.ratio.quantize(_RATE_QUANTUM, rounding=ROUND_HALF_EVEN)
        result = (Decimal(amount) * found.to_rate / found.from_rate).quantize(
            _RESULT_QUANTUM, rounding=ROUND_HALF_EVEN
        )
    return {
        "date": found.date,
        "from": from_code,
        "to": to_code,
        "amount": amount,
        "rate": f"{rate:.6f}",
        "result": f"{result:.2f}",
    }
