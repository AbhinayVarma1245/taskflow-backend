from app import create_app

def test_invalid_transition():
    app = create_app()
    client = app.test_client()

    client.post("/tasks/", json={"title":"Test Task"})
    response = client.patch("/tasks/1/status", json={"status":"DONE"})
    assert response.status_code == 400
