from fastapi.testclient import TestClient
from app.main import app
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash
from app.models.user import UserRole

client = TestClient(app)


def test_signup():
    """Test user signup."""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "test@example.com",
            "password": "testpass123"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert "token" in data
    assert "user" in data
    assert data["user"]["email"] == "test@example.com"


def test_login():
    """Test user login."""
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "email": "login@example.com",
            "password": "testpass123"
        }
    )
    
    # Then login
    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@example.com",
            "password": "testpass123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "user" in data


def test_protected_route():
    """Test accessing protected route with token."""
    # Signup and get token
    signup_response = client.post(
        "/api/auth/signup",
        json={
            "email": "protected@example.com",
            "password": "testpass123"
        }
    )
    token = signup_response.json()["token"]
    
    # Access protected route
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "protected@example.com"

