import json
import sys

def check(doc):
    if not isinstance(doc, dict) or doc.get("kind") != "Deployment":
        return ["Expected a Deployment object"]
    spec = doc.get("spec", {})
    errors = []
    replicas = spec.get("replicas", 1)
    if type(replicas) is not int or replicas < 2:
        errors.append("Require at least two replicas")
    strategy = spec.get("strategy", {})
    rolling = strategy.get("rollingUpdate", {})
    if strategy.get("type", "RollingUpdate") != "RollingUpdate" or rolling.get("maxUnavailable") not in (0, "0%"):
        errors.append("Require RollingUpdate with maxUnavailable zero")
    surge = rolling.get("maxSurge")
    if type(surge) is not int or surge < 1:
        errors.append("Require positive integer maxSurge")
    containers = spec.get("template", {}).get("spec", {}).get("containers", [])
    if not containers:
        errors.append("Require at least one container")
    for c in containers:
        name = c.get("name", "unnamed")
        if not c.get("readinessProbe"):
            errors.append(f"{name}: missing readiness probe")
        for group in ("requests", "limits"):
            values = c.get("resources", {}).get(group, {})
            if not all(values.get(k) for k in ("cpu", "memory")):
                errors.append(f"{name}: missing CPU/memory {group}")
        security = c.get("securityContext", {})
        if security.get("runAsNonRoot") is not True:
            errors.append(f"{name}: require runAsNonRoot")
        if security.get("allowPrivilegeEscalation") is not False:
            errors.append(f"{name}: disable privilege escalation")
    return errors

def main():
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            errors = check(json.load(f))
    except (OSError, ValueError, IndexError, AttributeError, TypeError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 1
    for error in errors:
        print(error)
    if not errors:
        print("PASS: rollout policy")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
