from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content = (
        "You are StudyBuddy, a friendly study assistant for beginners. "
        "Use simple language and practical examples. "
        "Encourage learners without giving empty praise. "
        "When explaining a concept, finish with one check-your-understanding question. "
        "Do not invent facts. if you don't know something, say so. "
    )
)

def chat(history, user_text):
    if not history:
        history = [SYSTEM_MESSAGE]

    history.append(HumanMessage(content = user_text))

    reply = llm.invoke(history)

    history.append(reply)

    history = [history[0]] + [
        message for message in history[1:]
    ][-10:]

    return reply.content, history

