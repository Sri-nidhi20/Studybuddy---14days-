from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.schemas import FlashcardSet, QuizSet 

from studybuddy.llm import get_llm

llm = get_llm()
parser = StrOutputParser()

# explaining a topiic at the learner's level
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert AI and technology tutor. "
        "Explain the given topic specifically in the context of "
        "Artificial Intelligence, Large Language Models and AI agents. "
        "Do not explain unrelated meanings of the topic. "
        "Use simple language, one practical example, and keep the answer "
        "under 120 words. If a topic has multiple meanings, use its AI/LLM meaning."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | parser

# coverting the explanation into revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Create exactly three short, "
        "clear and useful revision bullet points."
    ),
    ("human", "Create revision points from this explanation. \n \n {text}")
])

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm 
    | parser
)


def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
        "Keep each answer short and accurate."
    )

    return result

def make_quiz(topic):
    quiz_maker = llm.with_structured_output(
        QuizSet,
        method = "json_mode"
    )

    result = quiz_maker.invoke(
        f"Create exactly 3 beginner-friendly multiple-choice question "
        f"about {topic}. Each question must have exactly four options "
        "There must be exactly one correct answer. "
        "correct_index must be an integer from 0 to 3. "
        "return a JSON object with this structure: "
        '{"questions": [{question}: "Question text", '
        'options": ["A", "B", "C", "D" ], "correct_index": 0}]}'
    )

    return result.questions

