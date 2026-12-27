import streamlit as st

from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import study_chain, make_flashcards

st.set_page_config(
    page_title = "StudyBuddy",
    page_icon = "📚",
    layout = "wide"
)

st.title("📚 StudyBuddy")
st.caption("Your AI-powered study companion")

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a Topic")

if st.sidebar.button("Explain"):
    if topic.strip():
        with st.spinner("Preparing explanation..."):
            result = study_chain.invoke({"topic": topic})

        st.subheader(f"Revision Notes: {topic}")
        st.markdown(result)

    else:
        st.sidebar.warning("Please entera topic.")

if st.sidebar.button("Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            flashcard_set = make_flashcards(topic)

        st.subheader(f"Flashcards: {topic}")

        for card in flashcard_set.cards:
            with st.expander(card.question):
                st.write(card.answer)

    else:
        st.sidebar.warning("Please enter a topic.")
        

if "messages" not in st.session_state:
    st.session_state.messages = [SYSTEM_MESSAGE]

for message in st.session_state.messages:
    if message.type == "system":
        continue

    role = "assistant" if message.type == "ai" else "user"

    with st.chat_message(role):
        st.markdown(message.content)

if prompt := st.chat_input("Ask me anything you're studying..."):

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("StudyBuddy is thinking..."):
        reply, st.session_state.messages = chat(
            st.session_state.messages,
            prompt
        )

    with st.chat_message("assistant"):
        st.markdown(reply)
