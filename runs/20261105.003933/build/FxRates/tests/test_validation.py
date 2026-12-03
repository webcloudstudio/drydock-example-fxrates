"""Shared request validators, exercised as real route parameters over HTTP."""

from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.validation import Amount, IsoDate, OptionalIsoDate

probe = FastAPI()


@probe.get("/d/{d}")
def path_date(d: IsoDate) -> dict:
    return {"d": d}


@probe.get("/a")
def query_amount(amount: Amount) -> dict:
    return {"amount": amount}


@probe.get("/o")
def optional_dates(start: OptionalIsoDate = None, end: OptionalIsoDate = None) -> dict:
    return {"start": start, "end": end}


client = TestClient(probe)


@pytest.mark.parametrize("value", ["2025-01-17", "2024-02-29", "1999-12-31"])
def test_iso_date_accepts_real_calendar_dates(value: str) -> None:
    response = client.get(f"/d/{value}")

    assert response.status_code == 200
    assert response.json() == {"d": value}


@pytest.mark.parametrize(
    "value", ["2025-02-30", "2025-13-01", "2025-02-29", "2025-1-02", "20250102", "abc", "2025-01-02x"]
)
def test_iso_date_refuses_impossible_or_malformed_values(value: str) -> None:
    assert client.get(f"/d/{value}").status_code == 422


@pytest.mark.parametrize("value", ["100", "250.25", "0", "0.50"])
def test_amount_accepts_digits_and_echoes_the_string(value: str) -> None:
    response = client.get("/a", params={"amount": value})

    assert response.status_code == 200
    assert response.json() == {"amount": value}


@pytest.mark.parametrize("value", ["abc", "1.", ".5", "-1", "1e3", "1,5", " 1", ""])
def test_amount_refuses_malformed_values(value: str) -> None:
    assert client.get("/a", params={"amount": value}).status_code == 422


def test_amount_refuses_missing_parameter() -> None:
    assert client.get("/a").status_code == 422


def test_optional_iso_date_is_none_when_omitted() -> None:
    response = client.get("/o")

    assert response.status_code == 200
    assert response.json() == {"start": None, "end": None}


def test_optional_iso_date_passes_valid_dates_through() -> None:
    response = client.get("/o", params={"start": "2025-01-20", "end": "2025-01-24"})

    assert response.status_code == 200
    assert response.json() == {"start": "2025-01-20", "end": "2025-01-24"}


@pytest.mark.parametrize("name", ["start", "end"])
@pytest.mark.parametrize("value", ["2025-01-31-x", "2025-02-30", "nope"])
def test_optional_iso_date_refuses_malformed_values(name: str, value: str) -> None:
    assert client.get("/o", params={name: value}).status_code == 422


def test_validators_are_callable_directly_as_plain_functions() -> None:
    from app_server.validation import _check_amount, _check_iso_date

    assert _check_iso_date("2025-01-17") == "2025-01-17"
    assert _check_amount("0.50") == "0.50"
    with pytest.raises(ValueError):
        _check_iso_date("2025-02-30")
