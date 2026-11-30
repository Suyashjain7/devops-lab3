import pytest
from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_feature_flag_disabled(client, monkeypatch):
    monkeypatch.setenv("FEATURE_NEW_DASHBOARD", "false")
    response = client.get("/")
    assert response.status_code == 200
    assert b"Classic Dashboard" in response.data
    assert b"DISABLED" in response.data


def test_feature_flag_enabled(client, monkeypatch):
    monkeypatch.setenv("FEATURE_NEW_DASHBOARD", "true")
    response = client.get("/")
    assert response.status_code == 200
    assert b"New Dashboard" in response.data
    assert b"ENABLED" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_feature_flags_api(client, monkeypatch):
    monkeypatch.setenv("FEATURE_NEW_DASHBOARD", "true")
    response = client.get("/api/flags")
    assert response.status_code == 200
    assert response.json["new_dashboard"] is True


def test_application_data(client, monkeypatch):
    monkeypatch.setenv("FEATURE_NEW_DASHBOARD", "true")
    response = client.get("/api/data")
    assert response.status_code == 200
    assert response.json["feature_enabled"] is True
