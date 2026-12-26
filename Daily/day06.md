# Day 06 — Building a Chatbot That Remembers

## What I learned

- LLMs are stateless between API calls.
- Conversation history provides short-term memory.
- `SystemMessage` defines the chatbot's persona.
- `HumanMessage` stores user input.
- `AIMessage` stores the model's response.
- Longer conversation history increases token usage and response time.
- Trimming controls how much conversation history is retained.

## What I built

- Created `studybuddy/chat.py`.
- Implemented a terminal-based chatbot.
- Designed StudyBuddy's system persona.
- Stored user and AI messages in conversation history.
- Implemented a trimming rule to retain the system message and last 10 conversation messages.

## Experiments and observations

### Experiment 1 — Last 4 messages

**Process:**
- Shared my name: Srinidhi.
- Shared my exam date: December 31.
- Discussed context windows.
- Asked StudyBuddy to recall my name and exam date.

**Result:**
- Name was removed from retained history.
- Exam date was still present.
- StudyBuddy recalled the exam date but failed to recall the name.

### Experiment 2 — Last 10 messages (long conversation)

**Process:**
- Increased the history limit from 4 to 10 messages.
- Discussed context windows, customer churn, product analytics and regression.
- Asked StudyBuddy to recall my name and exam date.

**Result:**
- Name was removed from retained history.
- Exam date was still available.
- StudyBuddy failed to recall both details.

### Experiment 3 — Last 10 messages (shorter conversation)

**Process:**
- Shared my name: Srinidhi.
- Shared my exam date: December 31.
- Discussed context windows and customer churn.
- Asked StudyBuddy to recall both details.

**Result:**
- StudyBuddy correctly recalled my name.
- StudyBuddy correctly recalled my exam date.

## Experiment comparison

| Experiment   | History limit | Name recalled? | Exam date recalled? |
|--------------|-------------|------------------|---------------------|
| Experiment 1 | 4 messages    |       No       |         Yes         |
| Experiment 2 | 10 messages   |       No       |         No          |
| Experiment 3 | 10 messages   |       Yes      |         Yes         |

## Key takeaways

1. Conversation history allows an LLM to use previous messages as short-term context.
2. Trimming can remove older information.
3. Information present in history can still be missed by the model.
4. Increasing the history limit can improve information availability but does not guarantee accurate recall.
5. Persistent memory can help retain important information independently of recent conversation history.

## Files created

- `studybuddy/chat.py`
- `experiments/day06_test.py`
- `daily/day06.md`