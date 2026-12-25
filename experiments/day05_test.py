from studybuddy.chains import make_flashcards, make_quiz

# Generating Flashcards
print("\n ====== STUDYBUDDY FLASHCARDS ====== ")

flashcard_set = make_flashcards(
    "Modern Product Analytics and AI-Driven Decision Intelligence"
)

print("Topic: ", flashcard_set.topic)

for card in flashcard_set.cards:
    print("\n Q: ", card.question)
    print("A: ", card.answer)


# Generating Quiz Questions
print("\n ====== STUDYBUDDY QUIZ ====== ")

questions = make_quiz(
    "Modern Product Analytics and AI-Driven Decision Intelligence"
)

score = 0

for number, question in enumerate(questions, start = 1):
    print(f"\n Question {number}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    answer = int(input("\n Your Answer (1-4): ")) - 1

    if answer == question.correct_index:
        print("Correct!")
        score += 1

    else:
        print(
            "Incorrect! Correct Answer: ",
            question.options[question.correct_index] 
        ) 

print("\n ====== FINAL SCORE ======= ")
print(f"You Scored {score}/{len(questions)}")

