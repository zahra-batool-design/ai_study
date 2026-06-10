import pandas as pd

def calculate_progress(df):

    if len(df)==0:
        return 0

    completed = len(
        df[df["Status"]=="Completed"]
    )

    return round(
        completed/len(df)*100,
        2
    )