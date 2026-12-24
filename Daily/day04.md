# Day 04 – Prompt Templates and First Chain

## Objective
Built reusable LLM workflows using LangChain Expression Language (LCEL).

## Concepts Learned
- Prompt templates use variables such as `{topic}` and `{level}`.
- LCEL connects prompts, models and parsers using `|`.
- `StrOutputParser` converts AI messages into plain text.
- `.batch()` processes multiple inputs.
- A workflow follows predefined steps, while an agent can decide which steps or tools to use.

## Project Implementation
Created `studybuddy/chains.py`.

**1. Explain Chain**
- Input: Topic and learner level.
- Output: Simple explanation with an example.

**2. Study Chain**
- Step 1: Generate a topic explanation.
- Step 2: Generate three revision points from that explanation.

## Batch Experiment
Tested three topics:
1. Tokens
2. Temperature
3. Context Window

The chain successfully generated explanations and three revision points for all three topics.

## Reflection
I built my first two-step LLM workflow using prompt templates and LCEL. I also improved prompt instructions to generate topic-specific explanations.