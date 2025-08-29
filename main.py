from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model='llama3.2')

template = """
You are an expert in answering questions about a pizza restaurant.

Here are some relevant reviews: {reviews}

Here are some question to answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

while True:
    print("\n\n--------------------")
    user_input = input("Enter your question (or 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break

    reviews = retriever.invoke(user_input)
    formatted_prompt = prompt.format(reviews=reviews, question=user_input)
    result = model.invoke(formatted_prompt)
    print(result)
    print("--------------------\n\n")
