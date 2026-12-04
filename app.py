
import streamlit as st
import pandas as pd

from workflow.graph import data_pilot_graph


# Configure the application
st.set_page_config(
    page_title="DataPilot",
    page_icon="📊",
    layout="wide"
)

# Application heading
st.title("📊 DataPilot")
st.write("Your AI-powered data analysis assistant.")

# Sidebar: Dataset upload
st.sidebar.header("Dataset Upload")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV or Excel file",
    type=["csv", "xlsx"]
)

# Check whether a dataset has been uploaded
if uploaded_file is None:

    st.info("Upload a CSV dataset to start analyzing your data.")
    st.stop()

# Load the uploaded dataset
try:

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):

        df = pd.read_csv(uploaded_file)

    elif file_name.endswith(".xlsx"):

        df = pd.read_excel(uploaded_file, engine="openpyxl")

except Exception as error:

    st.error(f"Unable to read dataset: {error}")
    st.stop()

# Display dataset information
st.sidebar.success("Dataset uploaded successfully!")

col1, col2 = st.columns(2)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])

st.subheader("Dataset Preview")
st.dataframe(df, width="stretch")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
st.subheader("Chat with DataPilot")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Get a question from the user
prompt = st.chat_input("Ask a question about your dataset...")

if prompt:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Send question to LangGraph
    with st.chat_message("assistant"):

        with st.spinner("DataPilot is analyzing your dataset..."):

            try:
                initial_state = {
                    "df": df,
                    "user_question": prompt
                }

                results = data_pilot_graph.invoke(initial_state)

                answer = results["answer"]

                st.markdown(answer)

                st.caption(
                    f"Selected analysis tool: {results['selected_tool']}"
                )

                # Save AI response in chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")

