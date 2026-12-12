import os

from langchain_ollama import ChatOllama

model_name = os.getenv("OLLAMA_MODEL")

if not model_name:
    raise ValueError(
        "Set OLLAMA_MODEL to a model shown by 'ollama list'."
    )

llm = ChatOllama(
    model=model_name,
    temperature=0
)

response = llm.invoke(
    "Explain the purpose of an AML alert investigation in two sentences."
)

print(response.content)