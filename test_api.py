from status_api import app

def test_ping():
    client = app.test_client()   #flask has an inbuild test_client(), similar to requests has .get(). 
    response = client.get("/ping")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}