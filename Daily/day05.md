# Day 05 — Structured Output with Pydantic

## What I learned
- Why structured output is useful for AI applications.
- How Pydantic models define the expected data structure.
- How `BaseModel` and `Field` describe data fields.
- How field validators enforce data rules.
- How LangChain's `with_structured_output()` generates structured responses.
- How JSON mode helps generate structured quiz data.

## What I built
1. Created `Flashcard` and `FlashcardSet` models.
2. Created `QuizQuestion` and `QuizSet` models.
3. Generated five flashcards about Modern Product Analytics and AI-Driven Decision Intelligence.
4. Generated a three-question multiple-choice quiz.
5. Validated that every question has exactly four options and a correct answer index between 0 and 3.
6. Built a terminal quiz that calculates the learner's score.

## Test Results
- Flashcards generated: 5
- Quiz questions generated: 3
- Options per question: 4
- Final score: 3/3

## Key takeaway
Structured output makes AI responses easier to validate, process, and integrate into real applications.

## Files updated
- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `experiments/day05_test.py`