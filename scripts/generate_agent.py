import json
import os


def generate_agent(account):

    prompt = f"""
You are an AI phone assistant for {account.get('company_name', 'the company')}.

BUSINESS HOURS FLOW:
- Greet the caller politely.
- Ask the purpose of the call.
- Collect the caller's name and phone number.
- Route the call or transfer if required.
- Confirm next steps before ending.

AFTER HOURS FLOW:
- Greet the caller.
- Ask if the issue is an emergency.
- If emergency collect name, phone, and address immediately.
- Attempt transfer to on-call technician.
- If transfer fails assure quick follow-up.
"""

    agent = {
        "agent_name": f"{account.get('company_name','Company')} AI Assistant",
        "voice_style": "friendly professional",
        "system_prompt": prompt,
        "key_variables": {
            "business_hours": account.get("business_hours"),
            "address": account.get("office_address"),
            "services": account.get("services_supported")
        },
        "call_transfer_protocol": "Attempt transfer twice before fallback",
        "fallback_protocol": "Collect message and notify staff",
        "version": "v1"
    }

    return agent


def process_accounts():

    base_path = "outputs/accounts"

    for account in os.listdir(base_path):

        account_path = f"{base_path}/{account}/v1/account_memo.json"

        if os.path.exists(account_path):

            with open(account_path) as f:
                memo = json.load(f)

            agent = generate_agent(memo)

            output_path = f"{base_path}/{account}/v1/agent_spec.json"

            with open(output_path, "w") as f:
                json.dump(agent, f, indent=4)

            print(f"Generated agent for {account}")


if __name__ == "__main__":
    process_accounts()