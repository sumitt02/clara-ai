import os
import json
import uuid
import re
import ollama

DATASET = "dataset/transcripts"
OUTPUT = "outputs/accounts"

print("Reading transcripts from:", DATASET)

def extract_json(text):
    """
    Extract the first complete JSON object from text
    """

    text = re.sub(r"```json|```", "", text).strip()

    start = text.find("{")
    if start == -1:
        return None

    brace_count = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            brace_count += 1
        elif text[i] == "}":
            brace_count -= 1

        if brace_count == 0:
            return text[start:i+1]

    return None


def process_calls():

    files = sorted(os.listdir(DATASET))

    for i, file in enumerate(files):

        if not file.endswith(".txt"):
            continue

        with open(f"{DATASET}/{file}") as f:
            transcript = f.read()

        if not transcript.strip():
            print(f"Skipping empty transcript: {file}")
            continue

        transcript = transcript[:2000]

        prompt = f"""
You are an information extraction system.

Your job is to extract structured business information from a sales/demo call transcript.

IMPORTANT RULES:
1. Only extract information explicitly stated about the BUSINESS.
2. Ignore names of speakers, timestamps, filler words, or AI demo content.
3. If the information is not clearly mentioned, return null.
4. Never guess or hallucinate.
5. The company in the transcript is an electrical contractor business owned by Ben.

Return JSON only with this EXACT structure:

{{
  "account_id": null,
  "company_name": null,

  "business_hours": {{
    "days": null,
    "start": null,
    "end": null,
    "timezone": null
  }},

  "office_address": null,

  "services_supported": [],

  "emergency_definition": null,

  "emergency_routing_rules": null,

  "non_emergency_routing_rules": null,

  "call_transfer_rules": {{
    "timeout_seconds": null,
    "retry_attempts": null,
    "fallback_message": null
  }},

  "integration_constraints": null,

  "after_hours_flow_summary": null,

  "office_hours_flow_summary": null,

  "questions_or_unknowns": [],

  "notes": null
}}

Transcript:
{transcript}
"""

        response = ollama.chat(
            model="phi3",
            options={
                "temperature": 0
            },
            messages=[
                {
                    "role": "system",
                    "content": "You are a strict JSON extraction API. Return JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        raw = response["message"]["content"]

        cleaned = extract_json(raw)

        if cleaned:
            try:
                data = json.loads(cleaned)
            except Exception as e:
                data = {
                    "error": "JSON parsing failed",
                    "raw": raw
                }
        else:
            data = {
                "error": "No JSON detected",
                "raw": raw
            }

        required_fields = [
            "company_name",
            "business_hours",
            "office_address",
            "services_supported",
            "emergency_definition"
        ]

        for field in required_fields:
            if field not in data:
                data[field] = None

        data["account_id"] = str(uuid.uuid4())[:8]

        account = f"acc_{i+1:03d}"
        folder = f"{OUTPUT}/{account}/v1"

        os.makedirs(folder, exist_ok=True)

        with open(f"{folder}/account_memo.json", "w") as f:
            json.dump(data, f, indent=4)

        print(f"Processed {file} → {account}")


if __name__ == "__main__":
    process_calls()