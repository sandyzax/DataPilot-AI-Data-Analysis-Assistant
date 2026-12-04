from workflow.graph import router_node


# Each question has an expected tool
TEST_CASES = [

    # PROFILE QUESTIONS (8)
    ("How many rows are in my dataset?", "profile"),
    ("How many columns does my dataset have?", "profile"),
    ("List all the column names.", "profile"),
    ("What data types are used in my dataset?", "profile"),
    ("Which columns contain categorical information?", "profile"),
    ("How many unique products are there?", "profile"),
    ("How many unique categories exist?", "profile"),
    ("Give me an overview of my dataset structure.", "profile"),

    # STATISTICS QUESTIONS (8)
    ("What is the average Sales value?", "statistics"),
    ("What is the median Sales value?", "statistics"),
    ("What is the maximum Sales amount?", "statistics"),
    ("What is the minimum Sales amount?", "statistics"),
    ("What is the standard deviation of Sales?", "statistics"),
    ("What is the average Quantity?", "statistics"),
    ("What is the median Quantity?", "statistics"),
    ("How many numerical Sales values are there?", "statistics"),

    # MISSING VALUES QUESTIONS (7)
    ("Does my dataset contain missing values?", "missing_values"),
    ("How many missing values are in each column?", "missing_values"),
    ("Which columns have null entries?", "missing_values"),
    ("Are there any NaN values in my dataset?", "missing_values"),
    ("Count the missing cells in my dataset.", "missing_values"),
    ("Does the Sales column have missing values?", "missing_values"),
    ("Check my dataset for null values.", "missing_values"),

    # VISUALIZATION QUESTIONS (7)
    ("Create a histogram of Sales.", "visualization"),
    ("Show the distribution of Quantity.", "visualization"),
    ("Plot a histogram for Sales.", "visualization"),
    ("Visualize the distribution of Quantity values.", "visualization"),
    ("Generate a chart showing how Sales values are distributed.", "visualization"),
    ("I want to see a histogram of the Sales column.", "visualization"),
    ("Create a distribution plot for Quantity.", "visualization")
]
# Track results
correct = 0
total = len(TEST_CASES)

tool_results = {
    "profile": {"correct": 0, "total": 0},
    "statistics": {"correct": 0, "total": 0},
    "missing_values": {"correct": 0, "total": 0},
    "visualization": {"correct": 0, "total": 0}
} 
print("\nSTARTING ROUTER EVALUATION---\n")

for index, (question, expected_tool) in enumerate(TEST_CASES, start=1):
    try:
        result = router_node({
            "user_question": question
        })
        predicted_tool = result["selected_tool"]

        is_correct = predicted_tool == expected_tool

        tool_results[expected_tool]["total"] +=1

        if is_correct:
            correct += 1
            tool_results[expected_tool]["correct"] +=1

            status = "PASS"
        else:
            status = "FAIL"
        
        print(f"{index}. {status}")
        print(f"Question: {question}")
        print(f"Expected: {expected_tool}")
        print(f"Predicted: {predicted_tool}")
        print("-" * 50)

    except Exception as error:

        print(f"{index}. ERROR")
        print(f"Question: {question}")
        print(f"Error: {error}")
        print("-" * 50)

    # Calculate overall accuracy
accuracy = (correct / total) * 100


print("\nROUTER EVALUATION RESULTS")
print("=" * 50)

print(f"Correct predictions: {correct}/{total}")
print(f"Incorrect predictions: {total - correct}/{total}")
print(f"Overall accuracy: {accuracy:.2f}%")

print("\nACCURACY BY TOOL")

for tool, counts in tool_results.items():

    tool_accuracy = (
        counts["correct"] / counts["total"] * 100
        if counts["total"] > 0 else 0
    )

    print(
        f"{tool}: {counts['correct']}/{counts['total']} "
        f"({tool_accuracy:.2f}%)"
    )


