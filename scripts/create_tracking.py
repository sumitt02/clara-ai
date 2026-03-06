import csv
import json
import os

ACCOUNTS_PATH = "outputs/accounts"
TRACK_FILE = "tracking/accounts.csv"


def add_tracking_entry(account_id, company_name):

    with open(TRACK_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            account_id,
            company_name,
            "v1",
            "Agent Created"
        ])


def process_accounts():

    for account in os.listdir(ACCOUNTS_PATH):

        memo_path = f"{ACCOUNTS_PATH}/{account}/v1/account_memo.json"

        if os.path.exists(memo_path):

            with open(memo_path) as f:
                memo = json.load(f)

            add_tracking_entry(
                memo["account_id"],
                memo["company_name"]
            )

            print(f"Tracking entry created for {account}")


if __name__ == "__main__":
    process_accounts()