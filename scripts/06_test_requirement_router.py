#!/usr/bin/env python3
"""
Interactive requirement router.

This script asks for a plain-English requirement, searches all generated Repo
Card JSON files, ranks the most relevant repos, and explains why each repo
matched.
"""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JSON_OUTPUT_DIR = ROOT / "output" / "repo-cards-json"


STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "i",
    "in",
    "into",
    "is",
    "it",
    "of",
    "on",
    "or",
    "our",
    "that",
    "the",
    "this",
    "to",
    "we",
    "with",
}


WEIGHTS = {
    "keyword_overlap": 2,
    "business_capability": 6,
    "route_api": 8,
    "requirement_keywords": 5,
}


def load_json(path):
    """Load one Repo Card JSON file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def tokenize(value):
    """Turn text into simple lowercase search tokens."""
    text = str(value or "")
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    text = text.replace("_", " ").replace("-", " ").replace("/", " ")
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return {
        token
        for token in tokens
        if len(token) >= 3 and token not in STOP_WORDS
    }


def normalize_text(value):
    """Normalize text for phrase matching."""
    return " ".join(tokenize(value))


def collect_card_search_text(card):
    """Gather broad searchable text from a Repo Card."""
    values = [
        card.get("repo_name", ""),
        card.get("description", ""),
        card.get("repo_type", ""),
        card.get("application_role", ""),
        card.get("ai_summary", ""),
    ]

    for key in (
        "business_capabilities",
        "requirement_keywords",
        "topics",
        "key_directories",
        "important_files",
        "apis_or_routes",
        "scheduled_jobs",
        "ui_components",
        "configs",
        "database_objects",
        "external_integrations",
        "dependencies",
        "test_locations",
    ):
        values.extend(card.get(key, []))

    return " ".join(str(value) for value in values)


def phrase_or_token_match(requirement_tokens, requirement_text, values):
    """Find matching values using phrase contains or token overlap."""
    matches = []
    for value in values:
        text = str(value or "")
        value_tokens = tokenize(text)
        overlap = sorted(requirement_tokens.intersection(value_tokens))
        normalized_value = normalize_text(text)

        phrase_match = normalized_value and normalized_value in requirement_text
        if phrase_match or overlap:
            matches.append(
                {
                    "value": text,
                    "tokens": overlap,
                    "phrase_match": phrase_match,
                }
            )
    return matches


def score_card(card, requirement):
    """Score one Repo Card against a requirement."""
    requirement_tokens = tokenize(requirement)
    requirement_text = normalize_text(requirement)
    total_score = 0
    reasons = []

    card_tokens = tokenize(collect_card_search_text(card))
    overlap = sorted(requirement_tokens.intersection(card_tokens))
    if overlap:
        points = len(overlap) * WEIGHTS["keyword_overlap"]
        total_score += points
        reasons.append(
            f"Keyword overlap (+{points}): {', '.join(overlap[:12])}"
        )

    capability_matches = phrase_or_token_match(
        requirement_tokens,
        requirement_text,
        card.get("business_capabilities", []),
    )
    if capability_matches:
        points = len(capability_matches) * WEIGHTS["business_capability"]
        total_score += points
        matched = [item["value"] for item in capability_matches[:8]]
        reasons.append(
            f"Business capability match (+{points}): {', '.join(matched)}"
        )

    route_matches = phrase_or_token_match(
        requirement_tokens,
        requirement_text,
        card.get("apis_or_routes", []),
    )
    if route_matches:
        points = min(len(route_matches), 8) * WEIGHTS["route_api"]
        total_score += points
        matched = [item["value"] for item in route_matches[:5]]
        reasons.append(
            f"Route/API match (+{points}): {', '.join(matched)}"
        )

    requirement_keyword_matches = phrase_or_token_match(
        requirement_tokens,
        requirement_text,
        card.get("requirement_keywords", []),
    )
    if requirement_keyword_matches:
        points = len(requirement_keyword_matches) * WEIGHTS["requirement_keywords"]
        total_score += points
        matched = [item["value"] for item in requirement_keyword_matches[:8]]
        reasons.append(
            f"Requirement keyword match (+{points}): {', '.join(matched)}"
        )

    confidence = card.get("confidence", {})
    try:
        confidence_score = float(confidence.get("score", 0))
    except (TypeError, ValueError):
        confidence_score = 0.0

    adjusted_score = round(total_score * (0.5 + confidence_score), 2)

    return {
        "repo_name": card.get("repo_name", "unknown"),
        "repo_url": card.get("repo_url", ""),
        "repo_type": card.get("repo_type", "unknown"),
        "raw_score": total_score,
        "adjusted_score": adjusted_score,
        "confidence_level": confidence.get("level", "unknown"),
        "confidence_score": confidence.get("score", "n/a"),
        "reasons": reasons,
    }


def load_cards():
    """Load all generated Repo Cards."""
    cards = []
    for path in sorted(JSON_OUTPUT_DIR.glob("*.json")):
        card = load_json(path)
        card["_json_path"] = str(path)
        cards.append(card)
    return cards


def print_result(rank, result):
    """Print one ranked routing result."""
    print("")
    print(f"{rank}. {result['repo_name']}")
    print(f"   Type: {result['repo_type']}")
    print(f"   Score: {result['adjusted_score']} adjusted ({result['raw_score']} raw)")
    print(f"   Confidence: {result['confidence_level']} ({result['confidence_score']})")
    if result["repo_url"]:
        print(f"   URL: {result['repo_url']}")
    print("   Why it matched:")
    if result["reasons"]:
        for reason in result["reasons"]:
            print(f"   - {reason}")
    else:
        print("   - No strong match reason found.")


def main():
    cards = load_cards()
    if not cards:
        print("No Repo Card JSON files found. Run scripts/05_run_all.py first.")
        return

    requirement = input("Enter a requirement: ").strip()
    if not requirement:
        print("No requirement entered.")
        return

    results = [score_card(card, requirement) for card in cards]
    results = [result for result in results if result["raw_score"] > 0]
    results.sort(key=lambda item: item["adjusted_score"], reverse=True)

    if not results:
        print("")
        print("No matching repos found.")
        return

    print("")
    print("Top matching repos:")
    for rank, result in enumerate(results[:5], start=1):
        print_result(rank, result)


if __name__ == "__main__":
    main()

