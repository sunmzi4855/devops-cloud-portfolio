"""Offline audit of Azure NSG rule exports."""
import json
import sys

def findings(document):
    result = []
    for rule in document["properties"]["securityRules"]:
        p = rule["properties"]
        sources = p.get("sourceAddressPrefixes") or [p.get("sourceAddressPrefix")]
        ports = p.get("destinationPortRanges") or [p.get("destinationPortRange")]
        if p["direction"].lower() != "inbound" or p["access"].lower() != "allow":
            continue
        if not set(sources) & {"*", "Internet", "0.0.0.0/0", "::/0"}:
            continue
        if p["protocol"].lower() not in {"tcp", "*"}:
            continue
        for port in ports:
            if port == "*":
                result.append(rule["name"])
                break
            bounds = [int(x) for x in port.split("-")]
            if any(bounds[0] <= target <= bounds[-1] for target in (22, 3389)):
                result.append(rule["name"])
                break
    return result

def main():
    try:
        with open(sys.argv[1], encoding="utf-8") as stream:
            risks = findings(json.load(stream))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"potential_exposures": risks}, indent=2))
    return int(bool(risks))

if __name__ == "__main__":
    sys.exit(main())
