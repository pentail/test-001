#!/usr/bin/env python3
"""Score public-cognition market-twin equity candidates.

Input JSON may be a single object or a list. Each object can include numeric
0-5 fields named in WEIGHTS. Missing fields default to 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

WEIGHTS = {
    "demand_pressure": 16,
    "scarce_layer_proximity": 20,
    "supplier_concentration": 12,
    "expansion_difficulty": 12,
    "evidence_quality": 14,
    "financial_translation": 12,
    "valuation_gap": 6,
    "catalyst_timing": 5,
    "risk_control": 3,
}

TEMPLATE = {
    "name": "Example Co",
    "ticker": "EXMPL",
    "notes": "0-5 scores; higher is better. risk_control means risks are understood/manageable, not absent.",
    **{key: 0 for key in WEIGHTS},
}


def clamp_score(value: Any) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(5.0, number))


def score_candidate(candidate: dict[str, Any]) -> dict[str, Any]:
    weighted = 0.0
    max_weighted = 5.0 * sum(WEIGHTS.values())
    components: dict[str, float] = {}
    for key, weight in WEIGHTS.items():
        value = clamp_score(candidate.get(key, 0))
        components[key] = value
        weighted += value * weight
    total = round((weighted / max_weighted) * 100, 1)
    return {
        "name": candidate.get("name", ""),
        "ticker": candidate.get("ticker", ""),
        "score": total,
        "components": components,
        "notes": candidate.get("notes", ""),
    }


def render_markdown(results: list[dict[str, Any]]) -> str:
    lines = [
        "| Rank | Ticker | Name | Score | Key weakness |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for index, result in enumerate(sorted(results, key=lambda item: item["score"], reverse=True), 1):
        components = result["components"]
        weakest = min(components, key=components.get)
        lines.append(
            f"| {index} | {result['ticker']} | {result['name']} | {result['score']} | {weakest}={components[weakest]} |"
        )
    return "\n".join(lines)


def load_input(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return [data]
    if isinstance(data, list) and all(isinstance(item, dict) for item in data):
        return data
    raise SystemExit("Input must be a JSON object or a list of JSON objects")


def main() -> int:
    parser = argparse.ArgumentParser(description="Score market-twin candidates on a 0-100 scale")
    parser.add_argument("input", nargs="?", help="JSON file with candidate scores")
    parser.add_argument("--template", action="store_true", help="print a JSON input template")
    parser.add_argument("--format", choices=["json", "md"], default="md")
    args = parser.parse_args()

    if args.template:
        print(json.dumps(TEMPLATE, indent=2, ensure_ascii=False))
        return 0
    if not args.input:
        parser.error("input is required unless --template is used")

    results = [score_candidate(candidate) for candidate in load_input(Path(args.input))]
    if args.format == "json":
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
