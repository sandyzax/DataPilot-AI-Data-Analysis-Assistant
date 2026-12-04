import pandas as pd


def profile_dataset(df):
    profile = {}

    profile["rows"] = df.shape[0]
    profile["columns"] = df.shape[1]
    profile["column_names"] = df.columns.tolist()
    profile["data_types"] = df.dtypes.astype(str).to_dict()
    profile["missing_values"] = df.isnull().sum().to_dict()
    profile["duplicate_rows"] = int(df.duplicated().sum())
    
    profile["numerical_summary"] = df.describe().to_dict()

    # Categorical statistics
    profile["categorical_summary"] = {}

    for column in df.select_dtypes(include="object").columns:

        profile["categorical_summary"][column] = {
            "unique_values": df[column].nunique(),
            "most_frequent": df[column].mode().tolist()
        }

    return profile
