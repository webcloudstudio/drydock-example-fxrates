"""HTTP routes: parse input, call the services in ``fxrates_app``, return JSON.

``/health`` never receives the store dependency, so it answers without opening the database.
The other routes receive the per-request store through ``DatabaseDep``.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from app_server.dependencies import DatabaseDep
from app_server.validation import Amount, IsoDate, OptionalIsoDate
from fxrates_app import convert, daily, summary
from fxrates_app.crossrate import RateNotFound

__all__ = ["router"]

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/currencies")
def currencies(db: DatabaseDep) -> dict[str, object]:
    return {"base": summary.BASE_CURRENCY, "currencies": summary.currencies(db)}


@router.get("/stats")
def stats(db: DatabaseDep) -> dict[str, int | str | None]:
    return summary.stats(db)


@router.get("/history/{code}")
def history(code: str, db: DatabaseDep, start: OptionalIsoDate = None, end: OptionalIsoDate = None) -> dict[str, object]:
    try:
        return summary.history(db, code, start, end)
    except summary.UnknownCurrency as exc:
        raise HTTPException(status_code=404, detail=f"no stored rate for {code}") from exc


@router.get("/rates/latest")
def rates_latest(db: DatabaseDep) -> dict[str, object]:
    body = daily.latest(db)
    if body is None:
        raise HTTPException(status_code=404, detail="no rates stored")
    return body


@router.get("/convert")
def convert_amount(
    db: DatabaseDep,
    from_code: Annotated[str, Query(alias="from")],
    to: str,
    amount: Amount,
    date: OptionalIsoDate = None,
) -> dict[str, object]:
    try:
        return convert.convert(db, from_code, to, amount, date)
    except RateNotFound as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


# Registered after the literal /rates/latest so the parameter never shadows it.
@router.get("/rates/{date}")
def rates_on_date(date: IsoDate, db: DatabaseDep) -> dict[str, object]:
    body = daily.rates_on(db, date)
    if body is None:
        raise HTTPException(status_code=404, detail="no publication on or before this date")
    return body
