RULES = []

def rule(fn):
    RULES.append(fn)
    return fn

@rule
def check_wildcard_action(statement, findings):
    actions = statement.get("Action", [])
    if isinstance(actions, str):
        actions = [actions]
    if "*" in actions and statement.get("Effect") == "Allow":
        findings.append({
            "severity": "CRITICAL",
            "message": "Wildcard action (*) grants unrestricted access to all AWS services."
        })

@rule
def check_wildcard_resource(statement, findings):
    resource = statement.get("Resource", "")
    actions = statement.get("Action", [])
    if isinstance(actions, str):
        actions = [actions]
    if resource == "*" and statement.get("Effect") == "Allow" and "*" not in actions:
        findings.append({
            "severity": "HIGH",
            "message": f"Actions {actions} are allowed on ALL resources (*). Scope down to specific ARNs."
        })

@rule
def check_iam_privilege_escalation(statement, findings):
    dangerous = {
        "iam:CreateUser", "iam:DeleteUser", "iam:AttachUserPolicy",
        "iam:PutUserPolicy", "iam:CreateAccessKey", "iam:UpdateAssumeRolePolicy"
    }
    actions = statement.get("Action", [])
    if isinstance(actions, str):
        actions = [actions]
    matched = dangerous.intersection(set(actions))
    if matched and statement.get("Effect") == "Allow":
        findings.append({
            "severity": "HIGH",
            "message": f"IAM privilege escalation risk — dangerous actions detected: {', '.join(matched)}"
        })

@rule
def check_no_condition(statement, findings):
    actions = statement.get("Action", [])
    if isinstance(actions, str):
        actions = [actions]
    resource = statement.get("Resource", "")
    has_condition = bool(statement.get("Condition"))
    if resource == "*" and not has_condition and statement.get("Effect") == "Allow" and "*" not in actions:
        findings.append({
            "severity": "MEDIUM",
            "message": "No Condition block — consider restricting by IP, MFA, or time of access."
        })

def analyze_policy(policy):
    findings = []
    statements = policy.get("Statement", [])
    for statement in statements:
        for rule_fn in RULES:
            rule_fn(statement, findings)
    return findings
