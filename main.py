import streamlit as st
import pandas as pd

st.title("Patient Admission Trends Dashboard")

uploaded_file = st.file_uploader("Upload hospital dataset (CSV)", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    st.subheader("Data Preview")
    st.write("Head:")
    st.dataframe(df.head())
    st.write("Tail:")
    st.dataframe(df.tail())
    
    st.subheader("Statistical Summary")
    st.write(df.describe())
    
    # Assume date column is 'Admission Date'
    if 'Admission Date' in df.columns:
        df['Admission Date'] = pd.to_datetime(df['Admission Date'])
        monthly_admissions = df.groupby(df['Admission Date'].dt.to_period('M')).size()
        
        st.subheader("Number of Admissions per Month")
        st.write(monthly_admissions)
        
        st.subheader("Monthly Admissions Chart")
        st.bar_chart(monthly_admissions)
    else:
        st.error("No 'Admission Date' column found. Please ensure the dataset has a column named 'Admission Date'.")