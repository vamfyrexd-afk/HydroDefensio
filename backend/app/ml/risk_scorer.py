"""
Deterministic logistic-style risk scorer for water-borne disease prediction.
Can be hot-swapped with sklearn models later.
"""

from typing import Dict, Any


def predict(features: Dict[str, Any]) -> Dict[str, Any]:
    """
    Predict risk score from symptoms and environmental factors.
    
    Args:
        features: Dict with 'symptoms' and 'env' keys
        
    Returns:
        Dict with 'risk_score', 'label', 'advice'
    """
    symptoms = features.get("symptoms", {})
    env = features.get("env", {})
    
    # Symptom weights
    symptom_weights = {
        "fever": 0.9,
        "diarrhea": 1.2,
        "jaundice": 1.1,
        "vomiting": 0.8,
        "stomach_pain": 0.5,
    }
    
    # Calculate symptom score
    symptom_score = 0.0
    for symptom, weight in symptom_weights.items():
        if symptoms.get(symptom, False):
            symptom_score += weight
    
    # Normalize symptom score (max possible = 4.5)
    symptom_score = min(symptom_score / 4.5, 1.0)
    
    # Environmental factors
    env_score = 0.0
    
    # pH penalty (optimal range: 6.5-8.5)
    pH = env.get("pH", 7.0)
    if pH < 6.5 or pH > 8.5:
        deviation = min(abs(pH - 6.5), abs(pH - 8.5)) / 2.0
        env_score += min(deviation * 0.15, 0.3)
    
    # Turbidity (higher is worse, normalize to 0-1)
    turbidity = env.get("turbidity", 0.0)
    env_score += min(turbidity / 5.0, 0.2)
    
    # Bacteria index (higher is worse)
    bacteria_index = env.get("bacteria_index", 0.0)
    env_score += min(bacteria_index / 100.0, 0.4)
    
    # Rainfall (higher rainfall increases risk)
    rainfall = env.get("rainfall_mm", 0.0)
    env_score += min(rainfall / 200.0, 0.15)
    
    # Temperature (moderate effect, optimal around 20-25°C)
    temperature = env.get("temperature_c", 20.0)
    if temperature < 15 or temperature > 30:
        env_score += 0.1
    
    # Combine scores with weights
    # Symptoms: 60%, Environment: 40%
    risk_score = (symptom_score * 0.6) + (env_score * 0.4)
    
    # Clamp to [0, 1]
    risk_score = max(0.0, min(1.0, risk_score))
    
    # Determine label
    if risk_score >= 0.7:
        label = "RED"
        advice = (
            "High risk detected. Please seek immediate medical attention. "
            "Avoid consuming untreated water and maintain proper hygiene."
        )
    elif risk_score >= 0.4:
        label = "YELLOW"
        advice = (
            "Moderate risk detected. Monitor symptoms closely. "
            "Consider consulting a healthcare provider and use boiled/filtered water."
        )
    else:
        label = "GREEN"
        advice = (
            "Low risk detected. Maintain good hygiene practices and "
            "ensure water is properly treated before consumption."
        )
    
    return {
        "risk_score": round(risk_score, 4),
        "label": label,
        "advice": advice,
    }


# Future sklearn stub (commented for hot-swap)
"""
from sklearn.linear_model import LogisticRegression
import pickle
import os

MODEL_PATH = os.getenv("ML_MODEL_PATH", "models/risk_model.pkl")

def predict_sklearn(features: Dict[str, Any]) -> Dict[str, Any]:
    # Load model if exists
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        
        # Feature engineering
        X = extract_features(features)
        proba = model.predict_proba([X])[0][1]
        
        risk_score = float(proba)
        if risk_score >= 0.7:
            label = "RED"
        elif risk_score >= 0.4:
            label = "YELLOW"
        else:
            label = "GREEN"
        
        return {
            "risk_score": risk_score,
            "label": label,
            "advice": get_advice(label)
        }
    else:
        # Fallback to deterministic
        return predict(features)

def extract_features(features: Dict[str, Any]) -> List[float]:
    # Convert features dict to feature vector
    # Implementation for sklearn compatibility
    pass
"""

