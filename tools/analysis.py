from tools.data_profiler import profile_dataset
from tools.statistics import numerical_summary
from tools.data_cleaning import check_missing_values

def run_analysis(df):

    results = {}

    results["profile"] = profile_dataset(df)

    results["statistics"] = numerical_summary(df)

    results["missing_values"] = check_missing_values(df)

    return results

