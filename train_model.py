import pandas as pd
import joblib

from sklearn.tree import DecisionTreeRegressor

df = pd.read_csv(
    "data/study_dataset.csv"
)

X = df[
    [
        "Difficulty",
        "Days_Left",
        "Syllabus_Hours"
    ]
]

y = df["Recommended_Hours"]

model = DecisionTreeRegressor()

model.fit(X,y)

joblib.dump(
    model,
    "model/study_model.pkl"
)

print("Model Trained Successfully")