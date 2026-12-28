
# Day 08 – Document Loading and Summarisation

## Objective
Load PDF, text and web documents and experiment with Stuff and Map-reduce summarisation.

## 1. Document Loading

- PDF: ai-agents.pdf
- PDF pages loaded: 22
- Text file: ai_notes.txt
- Text documents loaded: 1
- Web source: Large Language Model – Wikipedia
- Total local documents: 23

Metadata included source filename and page number for PDF pages.

## 2. Stuff Summarisation

- Input: Large Language Model Wikipedia article
- Method: Entire text passed in one prompt (first 8,000 characters)
- API calls: 1
- Execution time: 1.15 seconds

The summary covered LLM architecture, applications, historical milestones, training and challenges.

## 3. Map-reduce Summarisation

- Input: 22-page AI Agents PDF
- Method: Pages processed in groups of five, followed by a final reduction.
- Map calls: 5
- Reduce calls: 1
- Total API calls: 6
- Execution time: 48.98 seconds

The final summary covered AI agent concepts, agent types, the agent cycle and real-world applications.

## 4. Comparison

| Aspect | Stuff | Map-reduce |
|---|---|---|
| Input | Web article | 22-page PDF |
| API calls | 1 | 6 |
| Time | 1.15 sec | 48.98 sec |
| Approach | One prompt | Multiple summaries |
| Best suited for | Short documents | Longer documents |

### Observations

Stuff was faster in this experiment and produced a useful summary of the web article.

Map-reduce took longer because it processed the PDF in multiple groups and combined their summaries. It provided a broad overview of the longer document.

These timings are specific to this experiment and are not a universal performance comparison.

## 5. Key Learnings

- LangChain Documents contain page content and metadata.
- Document loaders extract information from different sources.
- Context windows limit how much text can be processed in one prompt.
- Stuff summarisation combines text into one prompt.
- Map-reduce summarisation processes smaller sections before combining results.

## 6. Technical Note

Due to a Windows Application Control restriction blocking the uuid_utils native extension, the document-loading experiment used pypdf, BeautifulSoup and Python directly. Summarisation used the Groq API directly.

LangChain-native loader and chain integration remains pending.
