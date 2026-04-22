import requests, json, os

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

def call_ollama(prompt: str) -> str:
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

def analyse_failures():
    with open("reports/results.json") as f:
        results = json.load(f)

    failed = [t for t in results.get("tests", []) if t["outcome"] == "failed"]

    if not failed:
        print("✅ All tests passed — nothing to analyse!")
        return

    failures_text = json.dumps(failed, indent=2)

    prompt = f"""You are a QA engineer reviewing pytest failures. For each failure below:
1. Identify the root cause
2. Suggest a specific code fix
3. Rate priority: High / Medium / Low

Failures:
{failures_text}

Provide a clear, concise analysis:"""

    analysis = call_ollama(prompt)

    with open("reports/failure_analysis.md", "w") as f:
        f.write(analysis)

    print("✅ Analysis saved to reports/failure_analysis.md")
    print(analysis)

if __name__ == "__main__":
    analyse_failures()