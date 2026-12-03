from fastapi.testclient import TestClient
from dependency_injection import app, get_current_user

client = TestClient(app)


def mock_current_user():
    print("Returning mock user...")

    return {
        "id": 100,
        "name": "Test User",
        "role": "employee"
    }


def test_get_profile():
    app.dependency_overrides[get_current_user]=mock_current_user
    
    response = client.get("/profile")
    
    assert response.status_code==200
    assert response.json()["name"]=="Test User"
    
    app.dependency_overrides.clear()