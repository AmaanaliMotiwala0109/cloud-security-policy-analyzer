from analyzer.parser import load_all_policies
from analyzer.rules import analyze_policy
from analyzer.report import print_report
import sys
import os
import json

POLICY_FOLDER = "sample_policies"

def get_policy_from_user():
    print("\n" + "="*60)
    print("   AWS IAM POLICY SECURITY ANALYZER")
    print("="*60)
    print("\nChoose an option:")
    print("  [1] Paste your own IAM policy JSON")
    print("  [2] Scan sample_policies/ folder")
    print("  [3] Scan a custom folder path")
    print()
    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        print("\nPaste your IAM policy JSON below.")
        print("When done, type END on a new line and press Enter:")
        print("-"*60)
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        raw = "\n".join(lines)
        try:
            policy = json.loads(raw)
            return {"pasted_policy.json": policy}
        except json.JSONDecodeError as e:
            print(f"\n[ERROR] Invalid JSON: {e}")
            print("Make sure your policy is valid JSON and try again.")
            sys.exit(1)

    elif choice == "2":
        return load_all_policies(POLICY_FOLDER)

    elif choice == "3":
        folder = input("Enter folder path: ").strip()
        if not os.path.exists(folder):
            print(f"[ERROR] Folder '{folder}' not found.")
            sys.exit(1)
        return load_all_policies(folder)

    else:
        print("[ERROR] Invalid choice.")
        sys.exit(1)

def main():
    # If a folder arg is passed, skip the menu
    if len(sys.argv) > 1:
        folder = sys.argv[1]
        if not os.path.exists(folder):
            print(f"Error: folder '{folder}' not found.")
            sys.exit(1)
        policies = load_all_policies(folder)
    else:
        policies = get_policy_from_user()

    results = {}
    for filename, policy in policies.items():
        results[filename] = analyze_policy(policy)

    print_report(results)

if __name__ == "__main__":
    main()
