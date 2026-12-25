from pydantic import BaseModel, Field, field_validator

class Flashcard(BaseModel):
    question: str = Field(description = "A short question")
    answer: str = Field( description = "A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    correct_index: int

    @field_validator("options")
    @classmethod
    def validate_options(cls, value):
        if len(value) != 4:
            raise ValueError("A quiz must have exactly four options")
        return value

    @field_validator("correct_index")
    @classmethod
    def validate_correct_index(cls, value):
            if value < 0 or value > 3:
                raise ValueError("Correct index must be between 0 and 3")
            return value
    

class QuizSet(BaseModel):
     questions: list[QuizQuestion]
     
    