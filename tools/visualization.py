
import matplotlib.pyplot as plt
import pandas as pd
from pandas.api.types import is_numeric_dtype


def create_histogram(df: pd.DataFrame, column: str):

    # Check that the column exists
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    # Check that the column contains numerical data
    if not is_numeric_dtype(df[column]):
        raise ValueError(f"Column '{column}' is not numerical.")

    # Remove missing values
    values = df[column].dropna()

    if values.empty:
        raise ValueError(f"Column '{column}' contains no values to plot.")

    # Create the histogram
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.hist(values, bins="auto")

    ax.set_title(f"Distribution of {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")

    fig.tight_layout()

    # Return the chart
    return fig
