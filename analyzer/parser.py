import json
import os

def load_policy(filepath):
    with open(filepath, "r") as f:
        return json.load(f)

def load_all_policies(folder):
    policies = {}
    for filename in os.listdir(folder):
        if filename.endswith(".json"):
            path = os.path.join(folder, filename)
            policies[filename] = load_policy(path)
    return policies
