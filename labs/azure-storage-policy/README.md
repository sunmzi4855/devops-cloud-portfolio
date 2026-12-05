# Azure Storage Security Policy Gate

## Problem
Prevent insecure storage configuration from reaching a deployment review. This offline lab models five Azure Storage account properties and fails closed when a required property is absent or incorrect.

## Architecture
JSON configuration → Python policy validator → pass/fail exit code → CI gate.

Controls: HTTPS only, TLS 1.2, no anonymous blob access, disabled public network access, and disabled shared-key authentication. These are intentionally strict lab defaults, not a universal production policy. Private endpoints, DNS, RBAC and managed identities would need separate validation before deployment.

## Run locally
Requires Python 3.10+; no third-party packages, Azure account or credentials.

```bash
cd labs/azure-storage-policy
python -m unittest -v
python policy.py secure.json
python policy.py unsafe.json
```

Expected exit codes: 0 for secure, 1 for policy violations, 2 for unreadable or invalid JSON. The unsafe fixture should report five violations. Tests cover missing properties, incorrect types, invalid document shape and CLI exit codes.

## Scope and next steps
The fixtures represent a flat subset of Azure resource properties, not full ARM templates or live Azure Policy assignments. No cloud resources are provisioned. Extend the validator to extract properties from ARM/Bicep output and test approved private endpoint and identity configurations. Record actual test results before making performance or production claims.
