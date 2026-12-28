
from studybuddy.loaders import load_all, load_web_page

documents = load_all("data")

print("TOTAL LOCAL DOCUMENTS:", len(documents))

for doc in documents:
    print("\nSOURCE:", doc["metadata"])
    print("CONTENT:", doc["page_content"][:150])

web_doc = load_web_page(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

print("\nWEB DOCUMENT")
print("SOURCE:", web_doc["metadata"])
print("CONTENT:", web_doc["page_content"][:150])
