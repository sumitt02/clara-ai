from flask import Flask, render_template_string
import os
import subprocess
import json

app = Flask(__name__)

BASE_PATH = "outputs/accounts"


@app.route("/")
def home():
    return "Clara AI API Server Running"


@app.route("/transcribe")
def transcribe():
    subprocess.run(["python", "scripts/transcribe_audio.py"])
    return {"status": "transcription complete"}


@app.route("/extract")
def extract():
    subprocess.run(["python", "scripts/llm_extract.py"])
    return {"status": "extraction complete"}


@app.route("/generate-agent")
def generate_agent():
    subprocess.run(["python", "scripts/generate_agent.py"])
    return {"status": "agent generated"}


@app.route("/update-agent")
def update_agent():
    subprocess.run(["python", "scripts/update_agent.py"])
    return {"status": "agent updated"}


@app.route("/changelog")
def changelog():
    subprocess.run(["python", "scripts/create_changelog.py"])
    return {"status": "changelog created"}


@app.route("/dashboard")
def dashboard():

    accounts = []

    if os.path.exists(BASE_PATH):
        for acc in os.listdir(BASE_PATH):

            memo_path = f"{BASE_PATH}/{acc}/v1/account_memo.json"

            if os.path.exists(memo_path):
                with open(memo_path) as f:
                    accounts.append(json.load(f))

    html = """
    <h1>Clara AI Accounts Dashboard</h1>

    <table border="1" cellpadding="8">
    <tr>
        <th>Account ID</th>
        <th>Company</th>
        <th>Services</th>
        <th>Notes</th>
    </tr>

    {% for a in accounts %}
    <tr>
        <td>{{a.account_id}}</td>
        <td>{{a.company_name}}</td>
        <td>{{a.services_supported}}</td>
        <td>{{a.notes}}</td>
    </tr>
    {% endfor %}
    </table>
    """

    return render_template_string(html, accounts=accounts)


if __name__ == "__main__":
    app.run(port=8000)