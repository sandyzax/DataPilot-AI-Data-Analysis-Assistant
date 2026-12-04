import pandas as pd

def numerical_summary(df):
    numerical_data = df.select_dtypes(include = "number")
    summary = numerical_data.describe()

    return summary.to_dict()