# Kubernetes rollout safety gate

A local, dependency-free policy gate for Kubernetes Deployment manifests exported as JSON. It checks rollout availability, readiness probes, resource requests/limits and basic container hardening before deployment.

## Architecture
Deployment JSON → Python policy checks → actionable findings → exit code 0 (pass) or 1 (fail).

## Run locally
Requires Python 3.10+. From the repository root:

```sh
cd labs/kubernetes-rollout-safety
python -m unittest -v
python gate.py safe.json
python gate.py unsafe.json
```

The unsafe example intentionally exits 1. To check a real manifest locally, convert YAML using an installed kubectl client: `kubectl create --dry-run=client -f deployment.yaml -o json > deployment.json` (kubectl may need API discovery depending on configuration), then run `python gate.py deployment.json`. No cluster or cloud account is needed for the supplied fixtures.

## Design decisions
This conservative policy requires at least two replicas, explicit zero maxUnavailable, a positive integer maxSurge, readiness probes, CPU/memory requests and limits, non-root execution and disabled privilege escalation for every regular container. It is not a full Kubernetes schema validator and does not guarantee availability: scheduling capacity, disruption budgets, dependencies and runtime health also matter.

## Portfolio demonstration
Run the tests and capture the passing and failing examples. Explain how a pre-deployment gate prevents risky rollout settings from reaching a cluster. Next: add schema validation, init-container checks and admission-policy integration.
