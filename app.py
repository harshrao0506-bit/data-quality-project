import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
from rapidfuzz import fuzz

st.title("Data Quality Checker")

file = st.file_uploader("Upload a CSV file", type="csv")

if file is not None:
    df = pd.read_csv(file)
    st.write("Total rows:", len(df))
    st.dataframe(df)

    # Check 1: Missing values
    st.header("1. Missing values")
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if len(missing) == 0:
        st.success("No missing values found")
    else:
        st.bar_chart(missing)

    # Check 2: Unusual values (machine learning)
    st.header("2. Unusual values (ML)")
    share = st.slider("Expected share of unusual rows", 0.01, 0.5, 0.35)
    numbers = df.select_dtypes(include="number").dropna()
    if numbers.shape[1] == 0:
        st.warning("No number columns found")
    else:
        model = IsolationForest(contamination=share, random_state=0)
        flags = model.fit_predict(numbers)
        st.dataframe(df.loc[numbers.index[flags == -1]])

    # Check 3: Possible duplicates
    st.header("3. Possible duplicates")
    text_columns = df.select_dtypes(exclude="number").columns.tolist()
    if len(text_columns) == 0:
        st.warning("No text columns found")
    else:
        column = st.selectbox("Column to check", text_columns)
        values = df[column].dropna().astype(str).tolist()
        found = False
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                score = fuzz.ratio(values[i], values[j])
                if score > 90:
                    st.write(values[i], "and", values[j], "- similarity:", round(score))
                    found = True
        if not found:
            st.success("No duplicates found")