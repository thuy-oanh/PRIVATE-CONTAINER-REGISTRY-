from app import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.data == b"ok"


def test_index_has_version():
    client = app.test_client()
    data = client.get("/").get_json()
    assert "version" in data
