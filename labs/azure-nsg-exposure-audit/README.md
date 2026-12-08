# Azure NSG exposure audit

## Problem
Publicly scoped inbound administrative ports can increase attack surface. This offline Python lab flags potentially exposed SSH (22) and RDP (3389) in Azure Resource Manager-style NSG JSON.

## Architecture
JSON export → rule inspection → JSON findings → exit status suitable for a CI gate.

## Run locally
Requires Python 3.9+; no dependencies, Azure subscription, credentials or deployment.

```bash
cd labs/azure-nsg-exposure-audit
python -m unittest -v
python audit.py example.json
```

The synthetic example intentionally reports demo-public-ssh and exits 1. Exit 0 means no matching rules; exit 2 means input could not be processed.

## Scope and limitations
This is a conservative static rule check, not an effective-access analysis. It does not resolve priority, deny shadowing, service tags other than Internet, partial public CIDRs, application security groups, NIC/subnet associations or public IP reachability. A finding is a review signal, not proof of internet reachability. Do not use this alone as a production security control.

## Next steps
Add schema validation, priority-aware analysis and a path-filtered CI job. Use synthetic fixtures rather than exporting sensitive infrastructure details.

## Cost and security
All examples are synthetic and local. No Azure API calls, secrets or cloud resources are needed.
