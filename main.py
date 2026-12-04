from tools.data_loader import load_dataset
from workflow.graph import data_pilot_graph

# Load dataset
df = load_dataset("data/sales.csv")

# Questions to test
questions = [
    "How many rows and columns are in my dataset?",
    "What is the average sales amount?",
    "Are there any missing values?"
]

# Test each question
for question in questions:

    print("\nUSER QUESTION:")
    print(question)

    initial_state = {
        "df": df,
        "user_question": question
    }

    results = data_pilot_graph.invoke(initial_state)

    print("\nSELECTED TOOL:")
    print(results["selected_tool"])

    print("\nANALYSIS RESULTS:")
    print(results[results["selected_tool"]])

    print("\nDATAPILOT AI:")
    print(results["answer"])

    print("\n" + "=" * 50)