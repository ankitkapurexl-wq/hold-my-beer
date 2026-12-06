#!/usr/bin/env python3
"""Offline cost and capacity calculator for AI systems.

Standard library only. No network access. Prices come from the input file:
check them on the vendor's pricing page on the day you run this.

Usage:
  python3 cost_model.py inputs.json [--json]

Input format: see assets/cost-inputs-example.json next to this script.
"""
import argparse
import json
import sys

PER_M = 1_000_000


def call_cost(call, price, batch):
    """Cost in currency units of one model call."""
    tin, tout = call["input_tokens"], call["output_tokens"]
    cached = tin * call.get("cached_input_share", 0.0)
    fresh = tin - cached
    cost = (fresh * price["input_per_m"]
            + cached * price.get("cached_input_per_m", price["input_per_m"])
            + tout * price["output_per_m"]) / PER_M
    if batch:
        cost *= 1 - price.get("batch_discount", 0.0)
    return cost


def run_scenario(sc, prices):
    per_request = 0.0
    tokens_per_request = 0.0
    for call in sc["calls"]:
        routes = call.get("routing", {call.get("model"): 1.0})
        share_sum = sum(routes.values())
        if abs(share_sum - 1.0) > 1e-6:
            raise SystemExit(f"error: routing shares for '{call['name']}' in '{sc['name']}' sum to {share_sum}, not 1")
        for model, share in routes.items():
            if model not in prices:
                raise SystemExit(f"error: no price for model '{model}'")
            per_request += share * call_cost(call, prices[model], sc.get("batch", False))
        tokens_per_request += call["input_tokens"] + call["output_tokens"]
    monthly_requests = sc["requests_per_month"]
    model_monthly = per_request * monthly_requests
    fixed = sc.get("fixed_monthly", 0.0)
    total = model_monthly + fixed
    outcomes = monthly_requests * sc.get("success_rate", 1.0) / sc.get("requests_per_outcome", 1.0)
    peak_tpm = sc.get("peak_requests_per_s", 0.0) * 60 * tokens_per_request
    return {
        "scenario": sc["name"],
        "cost_per_request": per_request,
        "model_cost_monthly": model_monthly,
        "fixed_monthly": fixed,
        "total_monthly": total,
        "cost_per_outcome": total / outcomes if outcomes else None,
        "tokens_per_request": tokens_per_request,
        "peak_tokens_per_minute": peak_tpm,
        "at_2x_volume": per_request * monthly_requests * 2 + fixed,
        "at_2x_tokens": model_monthly * 2 + fixed,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    with open(args.inputs, encoding="utf-8") as f:
        data = json.load(f)
    cur = data.get("currency", "USD")
    rows = [run_scenario(sc, data["prices"]) for sc in data["scenarios"]]
    if args.json:
        print(json.dumps({"currency": cur, "prices_checked_on": data.get("prices_checked_on"), "results": rows}, indent=2))
        return 0
    print(f"Prices checked on: {data.get('prices_checked_on', 'NOT RECORDED')}  ({data.get('prices_source', 'source not recorded')})")
    for r in rows:
        print(f"\n== {r['scenario']} ==")
        print(f"  cost per request        {cur} {r['cost_per_request']:.5f}")
        print(f"  model cost per month    {cur} {r['model_cost_monthly']:,.2f}")
        print(f"  fixed cost per month    {cur} {r['fixed_monthly']:,.2f}")
        print(f"  total per month         {cur} {r['total_monthly']:,.2f}")
        if r["cost_per_outcome"] is not None:
            print(f"  cost per outcome        {cur} {r['cost_per_outcome']:.4f}")
        print(f"  tokens per request      {r['tokens_per_request']:,.0f}")
        print(f"  peak tokens per minute  {r['peak_tokens_per_minute']:,.0f}  (compare with your rate limits)")
        print(f"  at 2x volume            {cur} {r['at_2x_volume']:,.2f}")
        print(f"  at 2x tokens/request    {cur} {r['at_2x_tokens']:,.2f}")
    base = rows[0]["total_monthly"]
    if len(rows) > 1 and base:
        print("\nVersus first scenario:")
        for r in rows[1:]:
            print(f"  {r['scenario']}: {100 * (r['total_monthly'] - base) / base:+.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
