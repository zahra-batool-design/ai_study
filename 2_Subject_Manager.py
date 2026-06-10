import streamlit as st
import pandas as pd
from utils.data_handler import load_data,save_data

st.title("📚 Subject Manager")

df = load_data()

subject = st.text_input("Subject Name")

difficulty = st.selectbox(
    "Difficulty",
    ["Easy","Medium","Hard"]
)

deadline = st.date_input(
    "Deadline"
)

hours = st.number_input(
    "Syllabus Hours",
    1,
    100
)

status = st.selectbox(
    "Status",
    ["Pending","Completed"]
)

if st.button("Add Subject"):

    new = pd.DataFrame(
        [[
            subject,
            difficulty,
            deadline,
            hours,
            status
        ]],
        columns=[
            "Subject",
            "Difficulty",
            "Deadline",
            "Hours",
            "Status"
        ]
    )

    df = pd.concat(
        [df,new],
        ignore_index=True
    )

    save_data(df)

    st.success("Subject Added Successfully")

st.dataframe(df)

if st.button("Clear All Data"):

    empty = pd.DataFrame(
        columns=df.columns
    )

    save_data(empty)

    st.success("Data Cleared")