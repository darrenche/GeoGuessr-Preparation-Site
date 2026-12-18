from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_list_metas():
    r = client.get("/metas")
    assert r.status_code == 200
    assert len(r.json()) >= 1


def test_filter_by_country_case_insensitive():
    r = client.get("/metas", params={"country": "japan"})
    assert r.status_code == 200
    assert all(m["country"] == "Japan" for m in r.json())


def test_filter_unknown_country_returns_empty():
    r = client.get("/metas", params={"country": "Atlantis"})
    assert r.status_code == 200
    assert r.json() == []


def test_get_meta_and_404():
    assert client.get("/metas/1").status_code == 200
    assert client.get("/metas/9999").status_code == 404


def test_index_page():
    r = client.get("/")
    assert r.status_code == 200
    assert "GeoGuessr Prep" in r.text
