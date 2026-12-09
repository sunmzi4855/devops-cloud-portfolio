"""Offline request-based SLO calculator."""
import argparse
import json
from fractions import Fraction

def evaluate(windows, target="0.999"):
    goal = Fraction(target)
    if not 0 < goal < 1:
        raise ValueError("target must be between zero and one")
    total = errors = 0
    for row in windows:
        n, e = row["requests"], row["errors"]
        if type(n) is not int or type(e) is not int or not 0 <= e <= n:
            raise ValueError("invalid request counts")
        total += n
        errors += e
    if not total:
        raise ValueError("no traffic: SLO unknown")
    allowance = total * (1 - goal)
    return {"requests": total, "errors": errors,
            "availability": float(Fraction(total-errors, total)),
            "budget_remaining": float(allowance-errors),
            "burn_rate": float(errors/allowance),
            "within_slo": errors <= allowance}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--target", default="0.999")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as f:
            result = evaluate(json.load(f), args.target)
    except (ValueError, KeyError, TypeError, OSError, ZeroDivisionError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(json.dumps(result, indent=2))
    return 0 if result["within_slo"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
