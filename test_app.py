from app import app

def test_home():
    r = app.test_client().get("/")
    assert r.status_code == 200

def test_salute():
    r = app.test_client().get("/salute")
    assert r.get_json() == {"stato": "ok"}
