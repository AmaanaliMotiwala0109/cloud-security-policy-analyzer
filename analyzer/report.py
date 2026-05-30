from colorama import Fore, Style, init
init(autoreset=True)

SEVERITY_COLOR = {
    "CRITICAL": Fore.RED,
    "HIGH":     Fore.YELLOW,
    "MEDIUM":   Fore.CYAN,
    "LOW":      Fore.WHITE,
}

def print_report(results):
    total_files = len(results)
    total_findings = sum(len(f) for f in results.values())

    print("\n" + "="*60)
    print("   AWS IAM POLICY SECURITY REPORT")
    print("="*60)
    print(f"  Files scanned : {total_files}")
    print(f"  Total findings: {total_findings}")
    print("="*60)

    for filename, findings in results.items():
        status = Fore.GREEN + "PASS" if not findings else Fore.RED + "FAIL"
        print(f"\n[{status}{Style.RESET_ALL}] {filename}")
        if not findings:
            print(f"  {Fore.GREEN}No issues found.")
        for f in findings:
            color = SEVERITY_COLOR.get(f["severity"], Fore.WHITE)
            print(f"  [{color}{f['severity']}{Style.RESET_ALL}] {f['message']}")

    print("\n" + "="*60)
    if total_findings == 0:
        print(Fore.GREEN + "  All policies passed. No misconfigurations detected.")
    else:
        print(Fore.RED + f"  {total_findings} issue(s) found. Review and remediate above.")
    print("="*60 + "\n")
