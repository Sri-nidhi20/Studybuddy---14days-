from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

print("====== STUDYBUDDY CHAT =======")
print("Type 'exit' to end the conversation. ")

while True:
    user_text = input("\n You: ")

    if user_text.lower() in {"quit", "exit"}:
        break

    reply, history = chat(history, user_text)

    print("\n StudyBuddy: ", reply)

    