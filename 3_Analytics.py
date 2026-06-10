import streamlit as st
import plotly.express as px
from utils.data_handler import load_data

st.title("📈 Analytics")

df = load_data()

if len(df)==0:

    st.warning("No Data Available")

else:

    fig = px.pie(
        df,
        names="Status",
        title="Study Progress"
    )

    st.plotly_chart(fig)

    fig2 = px.bar(
        df,
        x="Subject",
        y="Hours",
        color="Difficulty"
    )

    st.plotly_chart(fig2)