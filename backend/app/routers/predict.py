from fastapi import APIRouter
from app.schemas import PredictRequest, PredictResponse
from app.ml.risk_scorer import predict

router = APIRouter(prefix="/predict", tags=["predict"])


@router.post("", response_model=PredictResponse)
def predict_risk(features: PredictRequest):
    """Predict risk score from symptoms and environmental factors."""
    result = predict({
        "symptoms": features.symptoms,
        "env": features.env
    })
    return PredictResponse(**result)

