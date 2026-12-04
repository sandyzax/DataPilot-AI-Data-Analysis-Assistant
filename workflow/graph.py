from typing import Any, TypedDict
from tools.visualization import create_histogram
import pandas as pd
import json

from langgraph.graph import StateGraph, START, END

from tools.data_profiler import profile_dataset
from tools.statistics import numerical_summary
from tools.data_cleaning import check_missing_values
from tools.llm import ask_llm

#Define the shared State
class DataPilotState(TypedDict, total=False):
    df: pd.DataFrame
    profile: dict
    statistics: dict
    missing_values: dict
    user_question: str
    selected_tool: str
    answer: str
    visualization: dict
    chart_figure: Any

#Profiler node
def profile_node(state: DataPilotState):
    df = state["df"]

    profile = profile_dataset(df)
    return{
        "profile": profile
    }

#Statistics node
def statistics_node(state: DataPilotState):

    df = state["df"]

    statistics = numerical_summary(df)

    return{
        "statistics": statistics
    }

#Data cleaning node
def cleaning_node(state: DataPilotState):

    df = state["df"]

    missing_values = check_missing_values(df)

    return {
        "missing_values": missing_values
    }

def visualization_node(state: DataPilotState):

    df = state["df"]
    question = state["user_question"].lower()

    # Get all numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Check whether numerical columns exist
    if not numeric_columns:
        return {
            "visualization": {
                "error": "There are no numerical columns to visualize."
            }
        }

    # Find the column mentioned in the user's question
    selected_column = None

    for column in numeric_columns:

        if str(column).lower() in question:
            selected_column = column
            break

    # If there is only one numerical column, use it
    if selected_column is None:

        if len(numeric_columns) == 1:
            selected_column = numeric_columns[0]

        else:
            available_columns = ", ".join(
                str(column) for column in numeric_columns
            )

            return {
                "visualization": {
                    "error": (
                        "Please specify which numerical column "
                        f"you want to visualize. Available columns: "
                        f"{available_columns}"
                    )
                }
            }

    # Generate the histogram
    fig = create_histogram(df, selected_column)

    return {
        "visualization": {
            "chart_type": "histogram",
            "column": str(selected_column)
        },
        "chart_figure": fig
    }

def llm_node(state: DataPilotState):

    question = state["user_question"]

    selected_tool = state["selected_tool"]

    analysis_results = {
        selected_tool: state[selected_tool]
    }

    prompt = f"""
    You are DataPilot, an intelligent data analysis assistant.

    Answer the user's question using the dataset analysis results below.

    Dataset analysis results:
    {json.dumps(analysis_results, indent=2, default=str)}

    User question:
    {question}

    Explain your answer clearly.
    Do not invent values that are not present in the results.
    """
    answer = ask_llm(prompt)

    return {"answer": answer}

def router_node(state: DataPilotState):

    question = state["user_question"]

    prompt = f"""
    You are a tool selection assistant for DataPilot.

    Choose which tool should handle the user's question.

    Available tools:

    1. profile:
       For questions about dataset size, columns,
       data types, and categorical information.

    2. statistics:
       For questions about averages, sums, minimums,
       maximums, medians, and numerical statistics.

    3. missing_values:
       For questions about missing or empty values.
    
    4. visualization:
       For requests to create charts, histograms,
       plots, or show distributions of numerical columns.

    User question:
    {question}

    Return ONLY one of these exact names:
    profile, statistics, missing_values, visualization
    """

    selection = ask_llm(prompt).strip().lower()

    if "missing" in selection:
        selected_tool = "missing_values"

    elif "visual" in selection or "chart" in selection or "histogram" in selection:
        selected_tool = "visualization"

    elif "stat" in selection:
        selected_tool = "statistics"

    elif "profile" in selection:
        selected_tool = "profile"

    else:
        selected_tool = "profile"

    return {"selected_tool": selected_tool}


def route_tool(state: DataPilotState):
    return state["selected_tool"]

builder = StateGraph(DataPilotState)

# Register nodes
builder.add_node("router", router_node)
builder.add_node("profile", profile_node)
builder.add_node("statistics", statistics_node)
builder.add_node("cleaning", cleaning_node)
builder.add_node("visualization", visualization_node)
builder.add_node("llm", llm_node)

# Starting point
builder.add_edge(START, "router")

# Conditional routing
builder.add_conditional_edges(
    "router",
    route_tool,
    {
        "profile": "profile",
        "statistics": "statistics",
        "missing_values": "cleaning",
        "visualization": "visualization"
    }
)

# Connect each analysis node to the LLM
builder.add_edge("profile", "llm")
builder.add_edge("statistics", "llm")
builder.add_edge("cleaning", "llm")
builder.add_edge("visualization", "llm")

# Finish
builder.add_edge("llm", END)

data_pilot_graph = builder.compile()