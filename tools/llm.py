from ollama import chat

MODEL_NAME = "llama3.2"

def ask_llm(question: str) -> str:

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response["message"]["content"]
    return answer

