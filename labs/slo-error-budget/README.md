# SLO Error Budget Lab

An offline SRE exercise: decide whether a service has exhausted its request-based availability budget. Unlike a simple outage alert, this aggregates traffic-weighted failure counts across a reporting period.

## Architecture

Synthetic request counts → Python validation → exact rational SLO calculation → JSON report and exit status.

## Setup

Python 3.10+; no dependencies, credentials, network or cloud resources.

From the repository root:

```sh
cd labs/slo-error-budget
python -m unittest -v
python budget.py example.json --target 0.999
```

The fixture has 10,000 requests and 12 errors. At a 99.9% target the allowance is 10 errors, remaining budget is -2, availability is 99.88%, and burn rate is 1.2. Expected exit status: 1 (breach). Exit 0 means within SLO; 2 means invalid or missing input.

## Operational interpretation

A burn rate above 1 means errors exceeded the allowance for the supplied period. Investigate recent releases and dependencies before deciding whether to pause deployment. Input rows must represent disjoint windows from the same service; overlapping windows would double count traffic. Zero traffic is unknown, not healthy.

## Testing and limitations

Six unit tests cover boundary behavior, breaches, weighted aggregation, no traffic, invalid counts and invalid targets. This is a local teaching tool, not a live Prometheus integration or multi-window alerting system. No test results are claimed until execution. Next step: export disjoint request/error deltas from monitoring and add short/long-window alert policies.
