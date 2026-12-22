# DAY 02 - Setting Up and Making the First LLM Call


**Date:** 22 December 2026

## 1. Environment Setup

- Installed Python 3.14.11.
- Created a Python virtual environment using `venv`.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Created a `.env` file to store the Groq API key securely.
- Added `.env` and `.venv/` to `.gitignore`.

## 2. First LLM Call

Connected to Groq using LangChain and the GPT-OSS 120B model.

Created a `get_llm()` function in `studybuddy/llm.py` to load the API key and return a ChatGroq model instance.

Successfully generated an explanation of what a Large Language Model is.

## 3. Experiment 1 - Different System Prompts

Tested three system prompts using the same question about customer churn:

1. Patient Teacher
2. Strict Examiner
3. Cricket Friend

### Observation

The system prompt influenced the response style, vocabulary, structure and examples.

## 4. Experiment 2 - Temperature

Compared temperature 0 and temperature 1 using the same question and system prompt.

### Observation

- Temperature 0 produced a focused, structured explanation.
- Temperature 1 produced a different example and more varied wording.
- Temperature does not guarantee correctness or creativity.

## 5. Key Learnings

- An API allows an application to communicate with an external AI model.
- API keys authenticate requests and must remain private.
- A system message guides the model's behaviour.
- Temperature influences response variation.
- LangChain provides a consistent interface for interacting with language models.

## 6. Files Created

- `studybuddy/llm.py`
- `studybuddy/main.py`
- `.env`
- `.env.example`
- `.gitignore`
- `requirements.txt`
- `experiments/day02_system_prompt_experiment.md`

## 7. Reflection

Today I successfully built my first LLM-powered Python application. I learned how to connect an external language model through an API and how system prompts and temperature influence its responses.
