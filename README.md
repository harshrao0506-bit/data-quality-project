# Intelligent Data Quality and Error Detection System

A beginner-friendly tool that finds errors in CSV data:
- Missing values
- Values outside allowed ranges
- Unusual values (machine learning, IsolationForest)
- Possible duplicate records (fuzzy matching, rapidfuzz)

## How to run
1. Install Python 3.12
2. pip install -r requirements.txt
3. streamlit run app.py
4. Upload customers.csv in the browser

## Files
- make_data.py: creates the sample customers.csv
- step1.py, step2.py, step3.py: individual checks
- data_quality_check.py: all checks in one report
- app.py: Streamlit web app