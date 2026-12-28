
import os
import time

from dotenv import load_dotenv
from groq import Groq

from studybuddy.loaders import load_all, load_web_page

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def summarise(text):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful study assistant. Summarise accurately for a beginner. Use clear bullet points and do not invent information."
            },
            {
                "role": "user",
                "content": f"Summarise this content in 5 to 7 useful bullet points:\n\n{text}"
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# Load documents
documents = load_all("data")
pdf_pages = [
    doc for doc in documents
    if doc["metadata"]["source"].lower().endswith(".pdf")
]

web_doc = load_web_page(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

# STUFF METHOD: Entire web text in one prompt
print("\n===== STUFF SUMMARISATION =====")

start = time.time()

stuff_summary = summarise(
    web_doc["page_content"][:8000]
)

stuff_time = time.time() - start

print(stuff_summary)
print(f"\nStuff time: {stuff_time:.2f} seconds")


# MAP-REDUCE METHOD: Summarise PDF in smaller groups
print("\n===== MAP-REDUCE SUMMARISATION =====")

start = time.time()

page_summaries = []

# Map: summarise groups of 5 PDF pages
for i in range(0, len(pdf_pages), 5):
    group = pdf_pages[i:i + 5]

    group_text = "\n\n".join(
        page["page_content"] for page in group
    )

    summary = summarise(group_text)
    page_summaries.append(summary)

    print(f"Processed pages {i + 1} to {i + len(group)}")

# Reduce: combine the smaller summaries
final_summary = summarise(
    "\n\n".join(page_summaries)
)

map_reduce_time = time.time() - start

print("\nFINAL PDF SUMMARY:")
print(final_summary)

print(f"\nMap-reduce time: {map_reduce_time:.2f} seconds")
