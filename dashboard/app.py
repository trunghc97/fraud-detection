import streamlit as st
import pandas as pd
import joblib

st.title("Fraud Detection Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("trainer/labeled.csv")
    return df

@st.cache_resource
def load_model():
    clf = joblib.load("model/supervised_model.joblib")
    return clf

df = load_data()
st.sidebar.header("Filter")
hour_filter = st.sidebar.slider("Hour", 0, 23, (0, 23))
df_filtered = df[(df['hour'] >= hour_filter[0]) & (df['hour'] <= hour_filter[1])]

st.write("### Transactions", df_filtered)

st.write("### Anomaly Distribution")
st.bar_chart(df_filtered['anomaly'].value_counts())

if st.sidebar.button("Refresh Model"):
    load_model()
    st.sidebar.success("Model reloaded")
