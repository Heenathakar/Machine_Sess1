'''
<p>Build a class `ThresholdModel` with `fit(X, y)` and `predict(X)` that learns, from data, the best cut-off for one column by trying 100 `np.linspace` thresholds in both directions. Train on the first 210 rows, test on the last 90, and report both columns' accuracy next to the rule's accuracy on the same 90. Constraint: no scikit-learn.</p>


'''


import pandas as pd
import numpy as np

df = pd.read_csv("threshold_model_dataset.csv")

print(df.head())
print(df.info())
print(df.describe())

# Input and output
X = df[["AGE", "SALARY"]]
Y = df["TARGET"]

# Train and test split
X_train = X.iloc[:210]
X_test = X.iloc[210:]

Y_train = Y.iloc[:210]
Y_test = Y.iloc[210:]

# AGE thresholds
age_thresholds = np.linspace(
    X_train["AGE"].min(),
    X_train["AGE"].max(),
    100
)

# SALARY thresholds
salary_thresholds = np.linspace(
    X_train["SALARY"].min(),
    X_train["SALARY"].max(),
    100
)

print("AGE thresholds:", age_thresholds)
print("SALARY thresholds:", salary_thresholds)


