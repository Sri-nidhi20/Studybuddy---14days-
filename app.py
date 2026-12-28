import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

from studybuddy.loaders import load_all

# Configuration
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

st.set_page_config(page_title="StudyBuddy", page_icon="📚")

st.title("📚 StudyBuddy")
st.caption("Your AI-powered study companion")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are StudyBuddy, a friendly study assistant. "
                "Explain concepts in simple language with practical examples. "
                "Do not invent facts. Ask one check-your-understanding question."
            )
        }
    ]

def ask_llm(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2
    )
    return response.choices[0].message.content


# Sidebar
st.sidebar.title("Study Tools")
topic = st.sidebar.text_input("Enter a topic")

if st.sidebar.button("Explain"):
    if topic.strip():
        with st.spinner("Preparing explanation..."):
            result = ask_llm([
                {"role": "system", "content": "Explain topics to beginners using simple language and practical examples."},
                {"role": "user", "content": f"Explain {topic} for a student."}
            ])
            st.session_state["explanation"] = result
    else:
        st.sidebar.warning("Enter a topic first.")

if st.sidebar.button("Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            result = ask_llm([
                {"role": "system", "content": "Create exactly five flashcards. Format each as Question: ... followed by Answer: ..."},
                {"role": "user", "content": f"Create flashcards about {topic}."}
            ])
            st.session_state["flashcards"] = result
    else:
        st.sidebar.warning("Enter a topic first.")

# Display Explain result
if "explanation" in st.session_state:
    st.subheader(f"Explanation: {topic}")
    st.markdown(st.session_state["explanation"])

# Display Flashcards
if "flashcards" in st.session_state:
    st.subheader(f"Flashcards: {topic}")
    st.markdown(st.session_state["flashcards"])

# Chat history
st.divider()
st.subheader("Chat with StudyBuddy")

for message in st.session_state.messages:
    if message["role"] == "system":
        continue
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything you're studying...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("StudyBuddy is thinking..."):
            reply = ask_llm(st.session_state.messages)
            st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

# Summarisation
st.divider()
st.subheader("📄 Summarise My Notes")

if st.button("Generate Notes Summary"):
    with st.spinner("Reading and summarising your documents..."):
        try:
            documents = load_all("data")

            if not documents:
                st.warning("No PDF or TXT documents found.")
            else:
                summaries = []

                for i in range(0, len(documents), 5):
                    group = documents[i:i + 5]

                    text = "\n\n".join(
                        doc["page_content"] for doc in group
                    )

                    summaries.append(
                        ask_llm([
                            {"role": "system", "content": "Summarise these study notes accurately in concise bullet points."},
                            {"role": "user", "content": text}
                        ])
                    )

                final_summary = ask_llm([
                    {"role": "system", "content": "Combine these summaries into one clear, structured study guide. Avoid repetition and do not invent information."},
                    {"role": "user", "content": "\n\n".join(summaries)}
                ])

                st.session_state["notes_summary"] = final_summary

        except Exception as e:
            st.error(f"Summary failed: {e}")

if "notes_summary" in st.session_state:
    st.markdown("### Your Study Notes Summary")
    st.markdown(st.session_state["notes_summary"])