import streamlit as st
from utils.data_handler import load_data
from utils.timetable import generate_timetable

st.title("🧠 AI Planner")

df = load_data()

if len(df)==0:

    st.warning(
        "No Subjects Found"
    )

else:

    if st.button(
        "Generate AI Timetable"
    ):

        timetable = generate_timetable(df)

        st.subheader(
            "📅 AI Generated Timetable"
        )

        st.dataframe(timetable)

        hard_subjects = df[
            df["Difficulty"]=="Hard"
        ]

        if len(hard_subjects)>0:

            st.error(
                "⚠ Hard Subjects Detected"
            )

            st.dataframe(
                hard_subjects
            )

        upcoming = df.copy()

        st.subheader(
            "🚨 Exam Risk Detection"
        )

        st.dataframe(
            upcoming.sort_values(
                "Deadline"
            )
        )