import json
import re
import uuid
import os

def extract_information(transcript):

    text = transcript.lower()

    data = {}

    data["account_id"] = str(uuid.uuid4())[:8]

    # ---------- Company Name ----------
    company_match = re.search(r"welcome to ([a-zA-Z ]+)", text)

    if company_match:
        data["company_name"] = company_match.group(1).title()
    else:
        company_match = re.search(r"company name is ([a-zA-Z ]+)", text)
        data["company_name"] = company_match.group(1).title() if company_match else ""

    # ---------- Business Hours ----------
    hours_match = re.search(r"(\d+\s?am)\s?to\s?(\d+\s?pm)", text)

    if hours_match:
        data["business_hours"] = {
            "days": "Mon-Fri",
            "start": hours_match.group(1).upper(),
            "end": hours_match.group(2).upper(),
            "timezone": "Unknown"
        }
    else:
        data["business_hours"] = {}

    # ---------- Address ----------
    address_match = re.search(r"address is ([a-zA-Z0-9 ,]+)", text)

    if address_match:
        data["office_address"] = address_match.group(1).title()
    else:
        data["office_address"] = ""

    # ---------- Services ----------
    service_keywords = [
        "plumbing",
        "repair",
        "installation",
        "maintenance",
        "electrical",
        "heating",
        "cooling",
        "sprinkler"
    ]

    services = []

    for keyword in service_keywords:
        if keyword in text:
            services.append(keyword)

    data["services_supported"] = services

    # ---------- Remaining required fields ----------
    data["emergency_definition"] = []
    data["emergency_routing_rules"] = {}
    data["non_emergency_routing_rules"] = {}
    data["call_transfer_rules"] = {}
    data["integration_constraints"] = []
    data["after_hours_flow_summary"] = ""
    data["office_hours_flow_summary"] = ""
    data["notes"] = ""

    # ---------- Unknown fields ----------
    unknown = []

    if not data["company_name"]:
        unknown.append("company_name")

    if not data["business_hours"]:
        unknown.append("business_hours")

    if not services:
        unknown.append("services_supported")

    data["questions_or_unknowns"] = unknown

    return data


def process_demo_calls():

    dataset_path = "dataset/demo_calls"
    output_base = "outputs/accounts"

    files = sorted(os.listdir(dataset_path))

    for i, file in enumerate(files):

        if file.endswith(".txt"):

            with open(os.path.join(dataset_path, file)) as f:
                transcript = f.read()

            extracted = extract_information(transcript)

            account_id = f"acc_{i+1:03d}"

            account_folder = f"{output_base}/{account_id}/v1"

            os.makedirs(account_folder, exist_ok=True)

            with open(f"{account_folder}/account_memo.json", "w") as f:
                json.dump(extracted, f, indent=4)

            print(f"Processed {file} -> {account_id}")


if __name__ == "__main__":
    process_demo_calls()