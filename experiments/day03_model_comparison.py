import time 
import json
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

#Initialize the three models
models = {
    "Groq Large - GPT OSS 120B": ChatGroq(
        model = "openai/gpt-oss-120b",
        temperature = 0,
    ),
    "Groq Small - GPT OSS 20B": ChatGroq(
        model = "openai/gpt-oss-20b",
        temperature = 0,
    ),
    "Ollama Local - Llama 3.2": ChatOllama(
        model = "llama3.2",
        temperature = 0,
    )
}

prompts = [
    "Explain customer churn in data analytics using a simple business example.",

    "A subscription business had 1000 customers at the beginning of January. "
    "During January, 80 customers cancelled, Calculate the monthly customer"
    "churn rate and explain what it means.",

    "A company's customer retention rate decreased from 75% to 60%. "
    "Give three possible reasons and suggest three data-driven actions."
]

results = []

for model_name, model in models.items():
    print("\n" + "=" * 65)
    print(model_name)
    print("=" * 65)

    for index, prompt in enumerate(prompts, start=1):
        print(f"\nPROMPT {index}: {prompt}")

        start_time = time.perf_counter()

        try:
            response = model.invoke(prompt)
            elapsed = time.perf_counter() - start_time
            answer = response.content

            print(f"\n TIME: {elapsed:.2f} seconds")
            print("ANSWER:\n", answer)

            results.append({
                "model": model_name,
                "prompt_number": index,
                "prompt": prompt,
                "response_time_seconds": round(elapsed, 2),
                "answer": answer,
            })

        except Exception as error:
            print("Error:", error)
            results.append({
                "model": model_name,
                "prompt_number": index,
                "error": str(error)
            })

output_path = Path("experiments/day03_results.json")
output_path.write_text(
    json.dumps(results, indent = 4, ensure_ascii = False),
    encoding = "utf-8"
)

print("\nComparison Finished!!")
print(f"Results saved to: {output_path}")