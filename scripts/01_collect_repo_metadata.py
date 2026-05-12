#!/usr/bin/env python3
"""
Step 1: Collect basic repository metadata.

This script reads repos/repo-list.csv.

If GitHub CLI is installed and authenticated, it also asks GitHub for public
repo facts such as description, default branch, visibility, languages, and
topics.

The output is written to output/metadata/.
"""

import csv
import json
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
REPO_LIST = ROOT / "repos" / "repo-list.csv"
METADATA_DIR = ROOT / "output" / "metadata"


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


def parse_github_repo(repo_url):
    """Return owner/repo from a GitHub URL, or an empty string if not possible."""
    if not repo_url:
        return ""

    parsed = urlparse(repo_url)
    if parsed.netloc.lower() not in ("github.com", "www.github.com"):
        return ""

    parts = [part for part in parsed.path.strip("/").split("/") if part]
    if len(parts) < 2:
        return ""

    owner = parts[0]
    repo = parts[1]
    if repo.endswith(".git"):
        repo = repo[:-4]
    return f"{owner}/{repo}"


def derive_repo_name(repo_url):
    """Use the GitHub URL to guess a repo name when the CSV name is blank."""
    github_repo = parse_github_repo(repo_url)
    if github_repo:
        return github_repo.split("/", 1)[1]

    parsed = urlparse(repo_url)
    path_name = Path(parsed.path).name
    if path_name.endswith(".git"):
        path_name = path_name[:-4]
    return path_name or "repo"


def split_people(value):
    """Split a simple owner field into a clean list."""
    if not value:
        return []
    pieces = value.replace(";", ",").split(",")
    return [piece.strip() for piece in pieces if piece.strip()]


def load_repo_rows():
    """Read repos from the CSV file."""
    if not REPO_LIST.exists():
        raise FileNotFoundError(f"Could not find {REPO_LIST}")

    rows = []
    with REPO_LIST.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            repo_url = (row.get("repo_url") or "").strip()
            repo_name = (row.get("repo_name") or "").strip() or derive_repo_name(repo_url)
            if not repo_name and not repo_url:
                continue

            rows.append(
                {
                    "repo_name": repo_name,
                    "repo_url": repo_url,
                    "business_domain": (row.get("business_domain") or "").strip(),
                    "known_owner": (row.get("known_owner") or "").strip(),
                }
            )
    return rows


def gh_is_available():
    """Check whether GitHub CLI is installed."""
    return shutil.which("gh") is not None


def run_gh_repo_view(github_repo):
    """
    Ask GitHub CLI for repository metadata.

    This can fail if gh is not logged in, the repo is private, or the network is
    unavailable. A failure is not fatal; the CSV metadata is still used.
    """
    fields = ",".join(
        [
            "name",
            "url",
            "description",
            "defaultBranchRef",
            "visibility",
            "updatedAt",
            "primaryLanguage",
            "languages",
            "repositoryTopics",
        ]
    )
    command = ["gh", "repo", "view", github_repo, "--json", fields]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=45,
            check=False,
        )
    except Exception as error:
        return None, str(error)

    if result.returncode != 0:
        message = (result.stderr or result.stdout or "gh repo view failed").strip()
        return None, message

    try:
        return json.loads(result.stdout), ""
    except json.JSONDecodeError as error:
        return None, f"Could not parse gh output: {error}"


def names_from_nodes(value):
    """GitHub CLI often returns lists inside a {'nodes': [...]} object."""
    if not isinstance(value, dict):
        return []

    names = []
    for node in value.get("nodes", []):
        if not isinstance(node, dict):
            continue

        if "name" in node:
            names.append(str(node["name"]))
        elif "topic" in node and isinstance(node["topic"], dict):
            topic_name = node["topic"].get("name")
            if topic_name:
                names.append(str(topic_name))
    return sorted(set(names))


def build_metadata(row):
    """Combine CSV metadata with GitHub CLI metadata when available."""
    github_repo = parse_github_repo(row["repo_url"])
    owners = split_people(row.get("known_owner", ""))

    metadata = {
        "repo_name": row["repo_name"],
        "repo_url": row["repo_url"],
        "github_repo": github_repo,
        "description": "",
        "default_branch": "",
        "visibility": "",
        "last_updated": "",
        "primary_language": "",
        "languages": [],
        "topics": [],
        "business_domain": row.get("business_domain", ""),
        "owners": owners,
        "metadata_sources": ["repos/repo-list.csv"],
        "metadata_warnings": [],
    }

    if not github_repo:
        metadata["metadata_warnings"].append("Repo URL is not a standard github.com owner/repo URL.")
        return metadata

    if not gh_is_available():
        metadata["metadata_warnings"].append("GitHub CLI was not found; using CSV metadata only.")
        return metadata

    gh_data, gh_error = run_gh_repo_view(github_repo)
    if not gh_data:
        metadata["metadata_warnings"].append(f"GitHub CLI metadata unavailable: {gh_error}")
        return metadata

    metadata["repo_name"] = gh_data.get("name") or metadata["repo_name"]
    metadata["repo_url"] = gh_data.get("url") or metadata["repo_url"]
    metadata["description"] = gh_data.get("description") or ""
    metadata["default_branch"] = (gh_data.get("defaultBranchRef") or {}).get("name") or ""
    metadata["visibility"] = gh_data.get("visibility") or ""
    metadata["last_updated"] = gh_data.get("updatedAt") or ""
    metadata["primary_language"] = (gh_data.get("primaryLanguage") or {}).get("name") or ""
    metadata["languages"] = names_from_nodes(gh_data.get("languages"))
    metadata["topics"] = names_from_nodes(gh_data.get("repositoryTopics"))
    metadata["metadata_sources"].append("gh repo view")
    return metadata


def main():
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    repo_rows = load_repo_rows()
    all_metadata = []

    for row in repo_rows:
        metadata = build_metadata(row)
        all_metadata.append(metadata)

        output_path = METADATA_DIR / f"{safe_filename(metadata['repo_name'])}.metadata.json"
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=2, sort_keys=True)

        print(f"Wrote metadata: {output_path}")

    index_path = METADATA_DIR / "repos.json"
    with index_path.open("w", encoding="utf-8") as file:
        json.dump(all_metadata, file, indent=2, sort_keys=True)

    print(f"Wrote repo metadata index: {index_path}")


if __name__ == "__main__":
    main()

