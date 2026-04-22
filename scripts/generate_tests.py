import requests, os, json
from dotenv import load_dotenv
load_dotenv()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"  # change to "codellama" if you pulled that

JIRA_STORY = """
User Story: As a user I want a calculator that can add, subtract,
multiply and divide numbers. Division by zero should raise an error.
"""

def call_ollama(prompt: str) -> str:
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

from base64 import b64encode

def get_jira_story(issue_key: str) -> str:
    url = f"{os.environ['JIRA_BASE_URL']}/rest/api/3/issue/{issue_key}"
    token = b64encode(
        f"{os.environ['JIRA_EMAIL']}:{os.environ['JIRA_API_TOKEN']}".encode()
    ).decode()
    resp = requests.get(url, headers={"Authorization": f"Basic {token}"})
    data = resp.json()
    summary = data["fields"]["summary"]
    desc = data["fields"].get("description", "")
    return f"{summary}\n{desc}"

# Then call it:
# story = get_jira_story("PRESENT-1")
# tests = generate_tests(story)

def generate_tests(story: str) -> str:
    prompt = f"""You are a senior QA engineer. Generate comprehensive pytest test cases for this requirement:


{story}



Rules:
- Use pytest framework only
- Import functions from src.calculator
- Include happy path, edge cases, and negative tests
- Add a short docstring to each test function
- Return ONLY valid Python code with no explanation, no markdown fences

Write the complete test file now:"""

    return call_ollama(prompt)

if __name__ == "__main__":
    print("⏳ Generating tests via Ollama...")
    tests = generate_tests(JIRA_STORY)

    # Strip markdown fences if model adds them anyway
    tests = tests.replace("```python", "").replace("```", "").strip()

    with open("tests/test_calculator.py", "w") as f:
        f.write(tests)
    print("✅ Tests saved to tests/test_calculator.py")
    print(tests)