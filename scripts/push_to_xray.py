import requests, os
from dotenv import load_dotenv
load_dotenv()

def get_xray_token():
    resp = requests.post(
        "https://xray.cloud.getxray.app/api/v2/authenticate",
        json={
            "client_id": os.environ["XRAY_CLIENT_ID"],
            "client_secret": os.environ["XRAY_CLIENT_SECRET"]
        }
    )
    return resp.text.strip('"')

def push_results(results_json_path: str, project_key: str):
    token = get_xray_token()
    with open(results_json_path, "rb") as f:
        resp = requests.post(
            "https://xray.cloud.getxray.app/api/v2/import/execution/pytest",
            headers={"Authorization": f"Bearer {token}"},
            params={"projectKey": project_key},
            files={"file": f}
        )
    print(f"Xray push: {resp.status_code} — {resp.text}")

if __name__ == "__main__":
    push_results("reports/results.json", "YOUR_PROJECT_KEY")