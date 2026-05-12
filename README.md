# Repo Card Builder

This project creates simple "Repo Cards" for GitHub repositories.

For every repository listed in `repos/repo-list.csv`, it creates:

- JSON cards in `output/repo-cards-json/`
- Markdown cards in `output/repo-cards-md/`
- A quality report in `output/repo-card-quality-report.md`

The scripts are written in plain Python and use only Python's standard library.

## What It Scans

The scanner uses deterministic signals first:

- Repository metadata from `repos/repo-list.csv`
- Business capability keywords from `business-capability-keywords.yml`
- GitHub metadata from the GitHub CLI, if available
- Folder names
- File names
- README headings and short README signals
- Package/dependency files such as `package.json`, `requirements.txt`, `pyproject.toml`, `pom.xml`, and `go.mod`
- Route, controller, job, UI, database, config, and test file names
- Limited framework signals from source files, such as imports and route/job annotations

It does **not** call the OpenAI API.

It does **not** send source code to an AI model.

It avoids secret and environment files such as `.env`, `.pem`, `.key`, `.p12`, `secrets.yml`, and `credentials.json`.

## Setup

1. Install Python 3.10 or newer.

2. Optional, but helpful: install GitHub CLI and Git.

   - GitHub CLI: `gh`
   - Git: `git`

3. Optional: sign in to GitHub CLI.

   ```powershell
   gh auth login
   ```

4. Install Python requirements.

   There are no third-party Python packages right now, but this command is safe to run:

   ```powershell
   python -m pip install -r requirements.txt
   ```

   On some Windows machines, use this instead:

   ```powershell
   py -m pip install -r requirements.txt
   ```

## Repo List Format

Edit `repos/repo-list.csv`.

Example:

```csv
repo_name,repo_url,business_domain,known_owner
checkoutms,https://github.com/example-org/checkoutms,Checkout,Jane Doe
```

Required columns:

- `repo_name`
- `repo_url`

Optional columns:

- `business_domain`
- `known_owner`

## Business Capability Keywords

Edit `business-capability-keywords.yml` to teach the scanner more business terms.

The scanner matches those keywords against:

- repo names
- README text
- route names
- controller/resource names
- package names
- config file names

## How To Run Everything

From this folder:

```powershell
python scripts\05_run_all.py
```

Or, if your machine uses the Windows Python launcher:

```powershell
py scripts\05_run_all.py
```

## How To Run One Step At A Time

```powershell
python scripts\01_collect_repo_metadata.py
python scripts\02_clone_repos.py
python scripts\03_scan_repo.py
python scripts\04_generate_repo_card.py
```

## If Cloning Does Not Work

If `git` is not installed, or if the repository is private and GitHub CLI is not signed in, the clone step may not be able to download the repo.

That is okay. You can manually clone or copy a repository into one of these folders:

```text
cloned-repos/<repo_name>/
repos/<repo_name>/
```

Then run:

```powershell
python scripts\03_scan_repo.py
python scripts\04_generate_repo_card.py
```

## Output Files

For a repo named `checkoutms`, the main outputs are:

```text
output/repo-cards-json/checkoutms.json
output/repo-cards-md/checkoutms.md
```

Intermediate files are also written so you can inspect each step:

```text
output/metadata/
output/scans/
output/repo-card-quality-report.md
```

## Safety Notes

The scanner intentionally skips common secret and environment files.

It does not store full source code in the Repo Card. It only samples limited framework signals, such as imports and route/job annotations, to improve classification.
