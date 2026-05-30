def ml_prediction(
    glucose,
    haemoglobin,
    cholesterol
):

    if glucose > 140 and cholesterol > 240:

        return "High Risk of Diabetes and Heart Disease"

    elif glucose > 140:

        return "Possible Diabetes Risk"

    elif haemoglobin < 12:

        return "Possible Anemia"

    elif cholesterol > 240:

        return "High Cholesterol Risk"

    else:

        return "Healthy"