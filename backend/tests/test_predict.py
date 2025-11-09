from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_predict_risk():
    """Test risk prediction endpoint."""
    response = client.post(
        "/api/predict",
        json={
            "symptoms": {
                "fever": True,
                "diarrhea": False,
                "jaundice": False,
                "vomiting": True,
                "stomach_pain": False
            },
            "env": {
                "pH": 7.0,
                "turbidity": 0.5,
                "bacteria_index": 20.0,
                "rainfall_mm": 50.0,
                "temperature_c": 25.0
            }
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "risk_score" in data
    assert "label" in data
    assert "advice" in data
    assert data["label"] in ["RED", "YELLOW", "GREEN"]
    assert 0.0 <= data["risk_score"] <= 1.0


def test_predict_high_risk():
    """Test prediction with high risk symptoms."""
    response = client.post(
        "/api/predict",
        json={
            "symptoms": {
                "fever": True,
                "diarrhea": True,
                "jaundice": True,
                "vomiting": True,
                "stomach_pain": True
            },
            "env": {
                "pH": 5.0,
                "turbidity": 4.0,
                "bacteria_index": 80.0,
                "rainfall_mm": 150.0,
                "temperature_c": 35.0
            }
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_score"] >= 0.4  # Should be at least yellow
    assert data["label"] in ["RED", "YELLOW"]


def test_predict_low_risk():
    """Test prediction with low risk symptoms."""
    response = client.post(
        "/api/predict",
        json={
            "symptoms": {
                "fever": False,
                "diarrhea": False,
                "jaundice": False,
                "vomiting": False,
                "stomach_pain": False
            },
            "env": {
                "pH": 7.2,
                "turbidity": 0.1,
                "bacteria_index": 5.0,
                "rainfall_mm": 10.0,
                "temperature_c": 22.0
            }
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_score"] < 0.7
    assert data["label"] in ["GREEN", "YELLOW"]

