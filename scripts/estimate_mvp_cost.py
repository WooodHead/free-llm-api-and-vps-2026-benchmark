#!/usr/bin/env python3
"""Zero-dependency MVP monthly infrastructure cost estimator (2026 verified dataset)."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "providers.csv"

PRESETS = {
    "prototype": ["gemini-ai-studio", "cf-workers-ai"],
    "lean-eu": ["gemini-ai-studio", "groq-cloud", "hetzner"],
    "lean-global": ["gemini-ai-studio", "openrouter-free", "linode"],
}


def load_providers() -> dict[str, dict[str, str]]:
    with DATA_PATH.open("r", encoding="utf-8", newline="") as fh:
        return {row["slug"]: row for row in csv.DictReader(fh)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate monthly MVP cost from verified 2026 LLM & VPS data.")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), default="lean-eu")
    parser.add_argument("--include", nargs="*", help="Custom provider slugs to sum instead of preset")
    parser.add_argument("--list", action="store_true", help="List available provider slugs and catches")
    args = parser.parse_args()

    providers = load_providers()
    if args.list:
        for slug, row in providers.items():
            print(f"{slug:18s} | {row['category']:3s} | {row['entry_price']:10s} | {row['catch_or_tradeoff']}")
        return 0

    chosen = args.include if args.include else PRESETS[args.preset]
    total = 0.0
    print(f"Stack estimate ({'custom' if args.include else args.preset}):")
    for slug in chosen:
        if slug not in providers:
            raise SystemExit(f"Unknown slug: {slug}. Run with --list to see valid options.")
        row = providers[slug]
        cost = float(row["monthly_est_usd"])
        total += cost
        print(f"  - {row['provider']} ({row['entry_price']}): {row['quota_or_specs']}")
        print(f"    Note: {row['catch_or_tradeoff']}")
    print(f"\nTotal estimated monthly burn: ${total:.2f}/mo")
    print("Interactive calculator: https://credits.windsail.link/")
    print("SaaS fee calc & $20 custom competitor pack: https://audit.windtask.com/payment-fees")
    print("MarketScope MCP (10 free calls/day): https://marketscope.windseed.app/#pricing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
