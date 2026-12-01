from django.shortcuts import render
import pandas as pd 
from django.http import HttpResponse
from .forms import StudentPredictionForm
from .model_loader import model


def home(request):
    form = StudentPredictionForm(request.POST or None)

    prediction_result = None
    probabilities = None

    if request.method == "POST":
        if form.is_valid():

            # Collect the validated student information
            student_data = form.cleaned_data

            # Arrange the input in the exact order
            # expected by the trained ML model
            input_data = pd.DataFrame(
                [student_data],
                columns=model.feature_names_in_
            )

            # Make prediction
            prediction = model.predict(input_data)[0]

            # Get prediction probabilities
            probability_values = model.predict_proba(input_data)[0]

            # Match each probability with its grade
            probabilities = [
                {
                    "grade": grade,
                    "percentage": round(float(probability) * 100, 2)
                }
                for grade, probability in zip(
                    model.classes_,
                    probability_values
                )
            ]

            prediction_result = {
                "grade": prediction,
                "confidence": round(
                    float(max(probability_values)) * 100, 2
                )
            }

    context = {
        "form": form,
        "prediction_result": prediction_result,
        "probabilities": probabilities,
    }

    return render(request, "home.html", context)

