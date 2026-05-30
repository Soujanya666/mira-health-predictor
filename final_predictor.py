from utils.predictor import ml_prediction
from utils.health_api import fetch_health_api

def generate_health_remark(
    glucose,
    haemoglobin,
    cholesterol
):

    disease = ml_prediction(
        glucose,
        haemoglobin,
        cholesterol
    )

    if disease == "Healthy":

        return "Patient appears healthy"

    result = fetch_health_api(disease)

    return result