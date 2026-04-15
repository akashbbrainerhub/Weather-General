from fastapi.testclient import TestClient
from app.main import app

Client = TestClient(app)

def test_register_user():
    response = Client.post(
        "/register",
        data={
            "name": "Test User",
            "email": "test2@gmail.com",
            "password": "testpassword"
        }
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Test User"
    assert response.json()["email"] == "test2@gmail.com"

def test_login_user():
    response = Client.post(
        "/login",
        json={
            "email": "test@gmail.com",
            "password": "testpassword"
        }
    )
    assert response.status_code == 200
    assert "user" in response.json()
    assert "access_token" in response.json()    