"""The FastAPI application factory, the module-level app, and the test client helper."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.main import app, create_app
from app_server.testing import web_client


def test_create_app_returns_fastapi_instance() -> None:
    assert isinstance(create_app(), FastAPI)


def test_create_app_returns_a_new_application_each_call() -> None:
    assert create_app() is not create_app()


def test_module_level_app_is_fastapi_instance() -> None:
    assert isinstance(app, FastAPI)


def test_only_the_declared_endpoints_are_documented() -> None:
    declared_paths = {
        "/health",
        "/currencies",
        "/stats",
        "/history/{code}",
        "/rates/latest",
        "/rates/{date}",
        "/convert",
    }
    documented = set(create_app().openapi()["paths"])

    assert documented == declared_paths


def test_web_client_returns_test_client() -> None:
    assert isinstance(web_client(), TestClient)


def test_web_client_serves_the_openapi_document() -> None:
    response = web_client().get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["title"] == "fxrates"


def test_unknown_path_returns_404() -> None:
    response = web_client().get("/no-such-endpoint")

    assert response.status_code == 404
