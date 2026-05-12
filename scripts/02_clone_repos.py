#!/usr/bin/env python3
"""
Step 2: Locate or clone repositories.

The scanner can work from local repositories. This script first looks for an
existing local copy. If it cannot find one, it tries to clone the repo.

It prefers GitHub CLI when available, but can also use git directly.
"""

import json
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
METADATA_DIR = ROOT / "output" / "metadata"
CLONED_REPOS_DIR = ROOT / "cloned-repos"
REPOS_DIR = ROOT / "repos"


def safe_filename(value):
    """Turn a repo name into a safe folder or file name."""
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
    parsed = urlparse(repo_url or "")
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


def repo_name_from_url(repo_url):
    """Get the last path part of the URL as a fallback folder name."""
    parsed = urlparse(repo_url or "")
    name = Path(parsed.path).name
    if name.endswith(".git"):
        name = name[:-4]
    return name


def command_exists(command_name):
    """Return True when a command is available on PATH."""
    return shutil.which(command_name) is not None


def run_clone_command(command):
    """Run a clone command and return status text instead of crashing."""
    try:
        return subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=900,
            check=False,
        )
    except subprocess.TimeoutExpired:
        class TimeoutResult:
            returncode = 1
            stdout = ""
            stderr = "Clone command timed out after 15 minutes."

        return TimeoutResult()
    except Exception as error:
        class ErrorResult:
            returncode = 1
            stdout = ""
            stderr = str(error)

        return ErrorResult()


def load_metadata():
    """Read the metadata index created by step 1."""
    index_path = METADATA_DIR / "repos.json"
    if not index_path.exists():
        raise FileNotFoundError("Run scripts/01_collect_repo_metadata.py first.")

    with index_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def folder_has_files(path):
    """A simple check that a folder is present and not empty."""
    return path.exists() and path.is_dir() and any(path.iterdir())


def find_existing_repo(repo):
    """
    Look for a local repo in the most common project folders.

    This lets you manually clone or copy repos when git/gh are unavailable.
    """
    repo_name = safe_filename(repo.get("repo_name", "repo"))
    url_name_raw = repo_name_from_url(repo.get("repo_url", ""))
    url_name = safe_filename(url_name_raw) if url_name_raw else ""

    candidates = [
        CLONED_REPOS_DIR / repo_name,
        REPOS_DIR / repo_name,
    ]

    if url_name and url_name != repo_name:
        candidates.extend(
            [
                CLONED_REPOS_DIR / url_name,
                REPOS_DIR / url_name,
            ]
        )

    for candidate in candidates:
        if folder_has_files(candidate):
            return candidate
    return None


def clone_repo(repo, target_path):
    """Try to clone a repo using gh first, then git."""
    repo_url = repo.get("repo_url", "")
    github_repo = repo.get("github_repo") or parse_github_repo(repo_url)

    if command_exists("gh") and github_repo:
        command = ["gh", "repo", "clone", github_repo, str(target_path)]
        result = run_clone_command(command)
        if result.returncode == 0:
            return "cloned", "gh repo clone", ""

        # Keep the error and try git next if git is available.
        gh_message = (result.stderr or result.stdout or "gh clone failed").strip()
    else:
        gh_message = "GitHub CLI is not available or the repo URL is not a GitHub owner/repo URL."

    if command_exists("git") and repo_url:
        command = ["git", "clone", repo_url, str(target_path)]
        result = run_clone_command(command)
        if result.returncode == 0:
            return "cloned", "git clone", ""

        git_message = (result.stderr or result.stdout or "git clone failed").strip()
        return "not_cloned", "git clone", f"{gh_message} | {git_message}"

    return "not_cloned", "none", f"{gh_message} Git is not available on PATH."


def main():
    CLONED_REPOS_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    repos = load_metadata()

    for repo in repos:
        repo_name = safe_filename(repo.get("repo_name", "repo"))
        existing_path = find_existing_repo(repo)

        if existing_path:
            local_info = {
                "repo_name": repo.get("repo_name", repo_name),
                "repo_url": repo.get("repo_url", ""),
                "local_path": str(existing_path),
                "scan_available": True,
                "clone_status": "existing",
                "clone_method": "local folder",
                "message": "Using an existing local repository folder.",
            }
        else:
            target_path = CLONED_REPOS_DIR / repo_name
            clone_status, clone_method, message = clone_repo(repo, target_path)
            local_info = {
                "repo_name": repo.get("repo_name", repo_name),
                "repo_url": repo.get("repo_url", ""),
                "local_path": str(target_path) if folder_has_files(target_path) else "",
                "scan_available": folder_has_files(target_path),
                "clone_status": clone_status,
                "clone_method": clone_method,
                "message": message,
            }

        output_path = METADATA_DIR / f"{repo_name}.local.json"
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(local_info, file, indent=2, sort_keys=True)

        print(f"Wrote local repo info: {output_path}")


if __name__ == "__main__":
    main()
