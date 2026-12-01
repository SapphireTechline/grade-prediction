import joblib
from pathlib import Path
from django.conf import settings

MODEL_PATH = (
    Path(settings.BASE_DIR)
    / 'core'
    / 'ml_models'
    / 'best_student_model.joblib'
)

model = joblib.load(MODEL_PATH)


def predict_student_performance(input_data):
    prediction = model.predict(input_data)

    probabilities = model.predict_proba(input_data)

    return {
        'predicted_grade': prediction[0],
        'probabilities': probabilities[0],
    }