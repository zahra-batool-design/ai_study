import pandas as pd
import os

DATA_FILE = "data/study_data.csv"

def load_data():

    if not os.path.exists(DATA_FILE):

        return pd.DataFrame(
            columns=[
                "Subject",
                "Difficulty",
                "Deadline",
                "Hours",
                "Status"
            ]
        )

    return pd.read_csv(DATA_FILE)

def save_data(df):

    df.to_csv(DATA_FILE,index=False)