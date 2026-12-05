"""Offline checks for a deliberately small Azure storage configuration schema."""
import json
import sys
from pathlib import Path

def violations(config):
    if not isinstance(config, dict):
        return ["configuration must be an object"]
    checks = {
        "supportsHttpsTrafficOnly": True,
        "minimumTlsVersion": "TLS1_2",
        "allowBlobPublicAccess": False,
        "publicNetworkAccess": "Disabled",
        "allowSharedKeyAccess": False,
    }
    return [f"{key} must equal {expected!r}" for key, expected in checks.items()
            if type(config.get(key)) is not type(expected) or config.get(key) != expected]

def main():
    if len(sys.argv) != 2:
        print("Usage: python policy.py CONFIG.json", file=sys.stderr)
        return 2
    try:
        config = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    issues = violations(config)
    for issue in issues:
        print(issue)
    if not issues:
        print("PASS: all five storage controls")
    return 1 if issues else 0

if __name__ == "__main__":
    sys.exit(main())
