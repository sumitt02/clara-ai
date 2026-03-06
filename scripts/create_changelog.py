import json
import os

ACCOUNTS_DIR = "outputs/accounts"
CHANGELOG_DIR = "changelog"

os.makedirs(CHANGELOG_DIR, exist_ok=True)


def load_json(path):
    with open(path) as f:
        return json.load(f)


def generate_diff(v1, v2):
    changes = []

    for key in v2.keys():

        old = v1.get(key)
        new = v2.get(key)

        if old != new:
            changes.append((key, old, new))

    return changes


def process_accounts():

    accounts = os.listdir(ACCOUNTS_DIR)

    for acc in accounts:

        v1_path = f"{ACCOUNTS_DIR}/{acc}/v1/account_memo.json"
        v2_path = f"{ACCOUNTS_DIR}/{acc}/v2/account_memo.json"

        if not os.path.exists(v1_path) or not os.path.exists(v2_path):
            continue

        v1 = load_json(v1_path)
        v2 = load_json(v2_path)

        changes = generate_diff(v1, v2)

        changelog_file = f"{CHANGELOG_DIR}/{acc}_changes.md"

        with open(changelog_file, "w") as f:

            f.write(f"# Changes for {acc}\n\n")

            if not changes:
                f.write("No differences detected between v1 and v2.\n")
            else:
                for key, old, new in changes:

                    f.write(f"## {key}\n")
                    f.write(f"Old: {old}\n\n")
                    f.write(f"New: {new}\n\n")

        print(f"Changelog generated → {changelog_file}")


process_accounts()