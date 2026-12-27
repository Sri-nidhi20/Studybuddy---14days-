# Day 03 - Open and Closed Models: Groq vs Ollama

## Objective
Compare cloud and local LLMs and implement provider switching using LangChain.

## Models Tested
1. Groq Large - GPT-OSS 120B
2. Groq Small - GPT-OSS 20B
3. Ollama Local - Llama 3.2 (3B)

## Experiment Results

| PROMPT             | Groq 120B | Groq 20B | Ollama    |
|--------------------|-----------|----------|-----------|
| Customer churn     | 3.30 Sec  | 2.31 Sec | 64.65 Sec |
| Churn calculation  | 1.21 Sec  | 0.90 Sec | 19.08 Sec |
| Retention analysis | 1.45 Sec  | 1.33 Sec | 52.24 Sec |
| Average            | 1.99 Sec  | 1.51 Sec | 45.32 Sec |

## Five Model Evaluation Metrics

1. Response quality - Accuracy and relevance.
2. Latency - Response generation time.
3. Cost - API pricing and usage limits.
4. Context window - Amount of information processed.
5. Privacy - How user data is handled.

Free-tier limits were also considered.

## Observations

- Groq 20B had the lowest average response time.
- Groq 120B produced detailed explanations.
- Ollama was significantly slower on my laptop.
- All three models calculated the churn rate correctly as 8%.
- Model outputs need human validation.

## LangChain Ecosystem

- langchain-core: Core abstractions.
- langchain: Application development.
- langchain-groq: Groq integration.
- langchain-ollama: Local model integration.
- LangGraph: Stateful agent workflows.
- LangSmith: Tracing and evaluation.

## Project Implementation

Updated studybuddy/llm.py to select Groq or Ollama through LLM_PROVIDER in .env.

The application can switch providers without changing the calling code.

## Initial Model Selection

Groq GPT-OSS 20B is the provisional choice for StudyBuddy because it had the fastest average response time in this experiment.

Final selection also depends on quality, cost, privacy and application requirements.

## Reflection

This experiment demonstrated that the most popular or largest model is not automatically the best choice. Model selection should be based on application requirements and measured performance.