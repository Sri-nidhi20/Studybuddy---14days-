# StudyBuddy - 14 Days of AI Agents

An AI-Powered study companion built as part of my 14-day journey to understand AI agents and develop practical AI applications.

## About 

StudyBuddy is a learning project focused on understanding how Large Language Models (LLMs), prompts, tools, structured outputs, conversation memory, and agent workflows work together. 

The project gradually evolves from basic LLM experiments into an interactive AI-powered study assistant.

# Features

- **AI Chat:** Ask questions and inetract with StudyBuddy
- **Topic Explanation:** Generate explanations of technical concepts.
- **Flashcard Generation:** Create question-and-answer flashcards for revision.
- **Coversation History:** Maintain context throughout a chat session.
- **Interactive Web App:** Access StudyBuddy through a Streamlit Interface.

## Technology Stack

- Python
- LangChain
- Groq API
- OpenAI GPT-OSS 20B
- Streamlit
- Pydantic
- Git and GitHub

## Application Preview

![StudyBuddy Application](screenshots/StudyBuddy-app.png)

![StudyBuddy Flashcards](screenshots/StudyBuddy-flashcards.png)

## Project Structure

'''text
StudyBuddy/
|-- daily/
|-- experiments/
|-- studybuddy/
|       |-- chat.py
|       |-- chains.py
|       |-- llm.py
|       |-- main.py
|       |-- schemas.py
|-- screenshots/
|-- app.py
|-- requirements.txt
|-- .env.example
|-- README.md
'''

## Getting Started

### 1. Clone the repository

'''bash
git clone https://github.com/Sri-nidhi20/Studybuddy---14days-.git
cd Studybuddy---14days-
'''

### 2. Create a virtual environment

'''bash
python -m venv .venv
'''

### 3. Activate the environment
Windows PowerShell:

'''powershell
.venv\Scripts\Activate.ps1
'''

### 4. Install dependencies

'''bash
pip install -r requirements.txt
'''

### 5. Configure your API key

Create a '.env' file in the project root:

'''env
GROQ_API_KEY = your_groq_api_key
LLM_PROVIDER = groq
GROQ_MODEL = openai/gpt-oss-20b
'''

Never Commit your actual API Key

### 6. Run StudyBuddy

'''bash
streamlit run app.py
'''

## Daily Learning Progress

|    Day    |               Topic                    |   Status    |
|-----------|----------------------------------------|-------------|
| Day 01    | Introduction to AI Agents              | Completed   |
| Day 02    | First LLM API Call                     | Completed   |
| Day 03    | Open and Closed Models: Groq vs Ollama | Completed   |
| Day 04    | Prompt templates and LCEL Chains       | Completed   |
| Day 05    | Structured Output with Pydantic        | Completed   |
| Day 06    | Conversation History and Memory        | Completed   |
| Day 07    | StudyBuddy Streamlit Web App           | Completed   |
| Day 08-14 | Upcoming Learning Modules              | In Progress |


## Learning Goals

- Understand Ai, ML, Deep Learning, and Generative AI
- Explore LLMs and Prompt Engineering.
- Understand AI agent architectures.
- Experiment with tools, memory and automation.
- Build practical AI-powered applications.

## Project Information

**Challenge:** 14 days of AI Agents
**Project:** StudyBuddy
**Version:** v0.1

More updates coming as the project evolves.