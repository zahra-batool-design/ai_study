import joblib

model = joblib.load(
    "model/study_model.pkl"
)

def predict_hours(
        difficulty,
        days_left,
        syllabus_hours
):

    prediction = model.predict([
        [
            difficulty,
            days_left,
            syllabus_hours
        ]
    ])

    return prediction[0]