from pathlib import Path
from pypdf import PdfReader


def load_all(folder):
    documents = []
    folder_path = Path(folder)

    for file in folder_path.iterdir():

        if file.suffix.lower() == ".pdf":
            reader = PdfReader(str(file))

            for page_number, page in enumerate(reader.pages):
                documents.append({
                    "page_content": page.extract_text() or "",
                    "metadata": {
                        "source": str(file),
                        "page": page_number
                    }
                })

        elif file.suffix.lower() == ".txt":
            documents.append({
                "page_content": file.read_text(encoding="utf-8"),
                "metadata": {"source": str(file)}
            })

    return documents