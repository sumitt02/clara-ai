import os
import json
import ollama

ONBOARDING_TRANSCRIPTS = "dataset/onboarding_calls"
ACCOUNTS_PATH = "outputs/accounts"


def extract_updates(transcript):

    prompt = f"""
Extract business updates from this onboarding call.

Return JSON only.

Fields:
{{
 "business_hours": string or null,
 "office_address": string or null,
 "services_supported": list of strings or null,
 "emergency_definition": string or null
}}

Transcript:
{transcript}
"""

    response = ollama.chat(
        model="phi3",
        options={"temperature": 0},
        messages=[
            {"role": "system", "content": "Return JSON only."},
            {"role": "user", "content": prompt}
        ]
    )

    raw = response["message"]["content"]

    start = raw.find("{")
    end = raw.rfind("}")

    if start != -1 and end != -1:
        cleaned = raw[start:end+1]
        return json.loads(cleaned)

    return None


def update_account(account_id, updates):

    v1_path = f"{ACCOUNTS_PATH}/{account_id}/v1/account_memo.json"

    with open(v1_path) as f:
        memo = json.load(f)

    for key, value in updates.items():
        if value:
            memo[key] = value

    v2_folder = f"{ACCOUNTS_PATH}/{account_id}/v2"
    os.makedirs(v2_folder, exist_ok=True)

    with open(f"{v2_folder}/account_memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    return memo


def generate_agent(account):

    prompt = f"""
You are an AI phone assistant for {account['company_name']}.
"""

    agent = {
        "agent_name": f"{account['company_name']} AI Assistant",
        "voice_style": "friendly professional",
        "system_prompt": prompt,
        "key_variables": {
            "business_hours": account["business_hours"],
            "address": account["office_address"],
            "services": account["services_supported"]
        },
        "version": "v2"
    }

    return agent


def process_updates():

    files = sorted(os.listdir(ONBOARDING_TRANSCRIPTS))

    for i, file in enumerate(files):

        if not file.endswith(".txt"):
            continue

        with open(f"{ONBOARDING_TRANSCRIPTS}/{file}") as f:
            transcript = f.read()

        updates = extract_updates(transcript)

        account_id = f"acc_{i+1:03d}"

        updated_memo = update_account(account_id, updates)

        agent = generate_agent(updated_memo)

        with open(f"{ACCOUNTS_PATH}/{account_id}/v2/agent_spec.json", "w") as f:
            json.dump(agent, f, indent=4)

        print(f"Updated {account_id}")


if __name__ == "__main__":
    process_updates()