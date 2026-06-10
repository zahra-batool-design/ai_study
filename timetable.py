import pandas as pd

def generate_timetable(df):

    timetable = []

    for _,row in df.iterrows():

        if row["Status"]=="Pending":

            timetable.append(
                {
                    "Subject":row["Subject"],
                    "Study Hours":
                    row["Hours"]
                }
            )

    return pd.DataFrame(timetable)