from llm import get_llm
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

question = "Explain customer retention in data analytics using a simple example."

system_prompt = "You are a patient teacher explaing concepts to a beginner. Use simple language."

#Temperature 0
llm_cold = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 0,
    api_key = api_key
)

response_0 = llm_cold.invoke([
    ("system", system_prompt),
    ("human", question)
])

print("\n========= Temperature 0 ==========")
print(response_0.content)


# Temperature 1
llm_warm = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 1,
    api_key = api_key
)

response_1 = llm_warm.invoke([
    ("system", system_prompt),
    ("human", question)
])

print("\n========= Temperature 1 ==========")
print(response_1.content)