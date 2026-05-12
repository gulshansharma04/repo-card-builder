#!/usr/bin/env python3
"""
Step 6: Generate a Repo Card quality report.

This report reviews every generated Repo Card and flags common quality gaps:

- missing README
- missing tests
- missing CODEOWNERS
- weak evidence
- low confidence
- missing business capability

The output is written to output/repo-card-quality-report.md.
"""

import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JSON_OUTPUT_DIR = ROOT / "output" / "repo-cards-json"
MD_OUTPUT_DIR = ROOT / "output" / "repo-cards-md"
SCANS_DIR = ROOT / "output" / "scans"
REPORT_PATH = ROOT / "output" / "repo-card-quality-report.md"


DEDUCTIONS = {
    "missing_readme": 15,
    "missing_tests": 15,
    "missing_codeowners": 10,
    "weak_evidence": 20,
    "low_confidence": 20,
    "missing_business_capability": 15,
}


def safe_filename(value):
    """Turn a repo name into a safe file name."""
    cleaned = []
    for character in value:
        if character.isalnum() or character in ("-", "_", "."):
            cleaned.append(character)
        else:
            cleaned.append("-")
    result = "".join(cleaned).strip("-")
    return result or "repo"


def load_json(path, default):
    """Read JSON when the file exists."""
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def relative_path(path):
    """Return a project-relative path for readable Markdown output."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def yes_no(value):
    """Format booleans for the report."""
    return "Yes" if value else "No"


def rating_for_score(score):
    """Convert a numeric score into a simple quality rating."""
    if score >= 90:
        return "Excellent"
    if score >= 75:
        return "Good"
    if score >= 50:
        return "Needs review"
    return "Poor"


def find_scan(card, json_path):
    """Find the scan file that belongs to a Repo Card."""
    repo_name = card.get("repo_name") or json_path.stem
    candidates = [
        SCANS_DIR / f"{json_path.stem}.scan.json",
        SCANS_DIR / f"{safe_filename(repo_name)}.scan.json",
    ]

    for candidate in candidates:
        if candidate.exists():
            return load_json(candidate, {})
    return {}


def local_repo_path(scan):
    """Return the local repo path from scan data, if available."""
    local_path_value = scan.get("local_path", "")
    if not local_path_value:
        return None

    path = Path(local_path_value)
    if path.exists() and path.is_dir():
        return path
    return None


def repo_has_readme(scan, repo_path):
    """Check whether the repo has a README."""
    if scan.get("readme_signals"):
        return True

    if not repo_path:
        return False

    for candidate in repo_path.iterdir():
        if candidate.is_file() and candidate.name.lower().startswith("readme"):
            return True
    return False


def repo_has_tests(card, scan, repo_path):
    """Check whether tests were found."""
    if card.get("test_locations") or scan.get("test_locations"):
        return True

    if not repo_path:
        return False

    common_test_paths = [
        repo_path / "test",
        repo_path / "tests",
        repo_path / "src" / "test",
        repo_path / "__tests__",
    ]
    return any(path.exists() for path in common_test_paths)


def repo_has_codeowners(repo_path):
    """Check common CODEOWNERS locations."""
    if not repo_path:
        return False

    candidates = [
        repo_path / "CODEOWNERS",
        repo_path / ".github" / "CODEOWNERS",
        repo_path / "docs" / "CODEOWNERS",
    ]
    if any(path.exists() for path in candidates):
        return True

    try:
        return any(path.name.lower() == "codeowners" for path in repo_path.rglob("*"))
    except OSError:
        return False


def readme_has_content(scan):
    """Return True when README evidence has useful text."""
    for readme in scan.get("readme_signals", []):
        if readme.get("headings") or readme.get("short_signals"):
            return True
    return False


def evidence_types(card):
    """Return a set of evidence type names from a card."""
    return {item.get("type", "") for item in card.get("evidence", [])}


def has_weak_evidence(card, scan):
    """
    Decide whether the card evidence looks weak.

    A card is weak when it has too few evidence entries, lacks classification
    evidence for a classified repo, lacks business evidence, or has only an
    empty README for repo understanding.
    """
    evidence = card.get("evidence", [])
    types = evidence_types(card)
    repo_type = card.get("repo_type", "unknown")

    if len(evidence) < 6:
        return True
    if repo_type != "unknown" and "classification" not in types:
        return True
    if card.get("business_capabilities") and "business_capability" not in types:
        return True
    if scan.get("readme_signals") and not readme_has_content(scan):
        return True
    return False


def has_low_confidence(card):
    """Check the confidence object from the card."""
    confidence = card.get("confidence", {})
    level = str(confidence.get("level", "")).lower()
    score = confidence.get("score", 0)

    try:
        numeric_score = float(score)
    except (TypeError, ValueError):
        numeric_score = 0

    return level == "low" or numeric_score < 0.45


def analyze_card(json_path):
    """Analyze one Repo Card and return a quality record."""
    card = load_json(json_path, {})
    scan = find_scan(card, json_path)
    repo_path = local_repo_path(scan)

    missing_readme = not repo_has_readme(scan, repo_path)
    missing_tests = not repo_has_tests(card, scan, repo_path)
    missing_codeowners = not repo_has_codeowners(repo_path)
    weak_evidence = has_weak_evidence(card, scan)
    low_confidence = has_low_confidence(card)
    missing_business_capability = not bool(card.get("business_capabilities"))

    flags = {
        "missing_readme": missing_readme,
        "missing_tests": missing_tests,
        "missing_codeowners": missing_codeowners,
        "weak_evidence": weak_evidence,
        "low_confidence": low_confidence,
        "missing_business_capability": missing_business_capability,
    }

    deductions = {
        key: DEDUCTIONS[key]
        for key, is_flagged in flags.items()
        if is_flagged
    }
    quality_score = max(0, 100 - sum(deductions.values()))

    md_path = MD_OUTPUT_DIR / f"{json_path.stem}.md"
    confidence = card.get("confidence", {})

    return {
        "repo_name": card.get("repo_name", json_path.stem),
        "repo_type": card.get("repo_type", "unknown"),
        "quality_score": quality_score,
        "rating": rating_for_score(quality_score),
        "confidence_level": confidence.get("level", "unknown"),
        "confidence_score": confidence.get("score", "n/a"),
        "business_capabilities": card.get("business_capabilities", []),
        "evidence_count": len(card.get("evidence", [])),
        "json_path": relative_path(json_path),
        "md_path": relative_path(md_path),
        "local_path": relative_path(repo_path) if repo_path else "Not found",
        "flags": flags,
        "deductions": deductions,
    }


def markdown_table_row(values):
    """Build one Markdown table row."""
    return "| " + " | ".join(str(value).replace("|", "\\|") for value in values) + " |"


def write_report(records):
    """Write the ranked Markdown quality report."""
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "# Repo Card Quality Report",
        "",
        f"Generated: {generated_at}",
        "",
        "## Scoring",
        "",
        "Each Repo Card starts at 100 points. The report subtracts:",
        "",
        "- 15 points for missing README",
        "- 15 points for missing tests",
        "- 10 points for missing CODEOWNERS",
        "- 20 points for weak evidence",
        "- 20 points for low confidence",
        "- 15 points for missing business capability",
        "",
        "## Ranked Summary",
        "",
        markdown_table_row(
            [
                "Rank",
                "Repo",
                "Score",
                "Rating",
                "Confidence",
                "Missing README",
                "Missing Tests",
                "Missing CODEOWNERS",
                "Weak Evidence",
                "Low Confidence",
                "Missing Business Capability",
            ]
        ),
        markdown_table_row(["---"] * 11),
    ]

    for rank, record in enumerate(records, start=1):
        confidence = f"{record['confidence_level']} ({record['confidence_score']})"
        flags = record["flags"]
        lines.append(
            markdown_table_row(
                [
                    rank,
                    record["repo_name"],
                    record["quality_score"],
                    record["rating"],
                    confidence,
                    yes_no(flags["missing_readme"]),
                    yes_no(flags["missing_tests"]),
                    yes_no(flags["missing_codeowners"]),
                    yes_no(flags["weak_evidence"]),
                    yes_no(flags["low_confidence"]),
                    yes_no(flags["missing_business_capability"]),
                ]
            )
        )

    lines.extend(["", "## Repo Details", ""])

    for record in records:
        flags = record["flags"]
        capabilities = record["business_capabilities"]
        capability_text = ", ".join(capabilities) if capabilities else "Not found"
        deduction_text = (
            ", ".join(f"{key} -{value}" for key, value in record["deductions"].items())
            if record["deductions"]
            else "None"
        )

        lines.extend(
            [
                f"### {record['repo_name']}",
                "",
                f"- Quality score: {record['quality_score']} ({record['rating']})",
                f"- Repo type: {record['repo_type']}",
                f"- Confidence: {record['confidence_level']} ({record['confidence_score']})",
                f"- Evidence entries: {record['evidence_count']}",
                f"- Business capabilities: {capability_text}",
                f"- JSON card: `{record['json_path']}`",
                f"- Markdown card: `{record['md_path']}`",
                f"- Local repo: `{record['local_path']}`",
                f"- Deductions: {deduction_text}",
                "",
                "| Check | Flagged? |",
                "| --- | --- |",
                markdown_table_row(["Missing README", yes_no(flags["missing_readme"])]),
                markdown_table_row(["Missing tests", yes_no(flags["missing_tests"])]),
                markdown_table_row(["Missing CODEOWNERS", yes_no(flags["missing_codeowners"])]),
                markdown_table_row(["Weak evidence", yes_no(flags["weak_evidence"])]),
                markdown_table_row(["Low confidence", yes_no(flags["low_confidence"])]),
                markdown_table_row(["Missing business capability", yes_no(flags["missing_business_capability"])]),
                "",
            ]
        )

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote quality report: {REPORT_PATH}")


def main():
    json_paths = sorted(JSON_OUTPUT_DIR.glob("*.json"))
    if not json_paths:
        raise FileNotFoundError("No Repo Card JSON files found. Run scripts/05_run_all.py first.")

    records = [analyze_card(path) for path in json_paths]
    records.sort(key=lambda record: (-record["quality_score"], record["repo_name"].lower()))
    write_report(records)


if __name__ == "__main__":
    main()

