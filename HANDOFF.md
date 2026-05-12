# Project Overview

## Purpose

This project is a Python-based Repo Card generator for GitHub repositories. It reads repositories listed in `repos/repo-list.csv`, collects available GitHub/local metadata, scans local clones with deterministic rules, and generates structured Repo Cards in JSON and Markdown.

The project is intentionally simple and readable for a non-developer owner:

- Python standard library only.
- No OpenAI API calls.
- No full source code sent to any AI model.
- Safe deterministic scanning first: filenames, folder names, dependency files, README signals, framework imports/annotations, routes, configs, and deployment files.

## Business Goal

The business goal is to build an application/repository inventory that helps answer:

- What does each repo do?
- Which business capabilities does it support?
- Which repo is likely responsible for a new requirement?
- Which Repo Cards are strong enough to trust, and which need better metadata or repo content?

This supports faster discovery, dependency mapping, ownership review, and requirement-to-repo routing.

## Current Architecture

The system is a local file-based pipeline:

1. `repos/repo-list.csv` is the source list of repos.
2. `scripts/01_collect_repo_metadata.py` reads the CSV and optionally enriches it with GitHub CLI metadata.
3. `scripts/02_clone_repos.py` finds existing local repos or clones them with `gh`/`git`.
4. `scripts/03_scan_repo.py` scans each local repo for deterministic evidence.
5. `scripts/04_generate_repo_card.py` writes JSON and Markdown Repo Cards.
6. `scripts/06_generate_quality_report.py` ranks Repo Card quality.
7. `scripts/06_test_requirement_router.py` interactively routes a free-text requirement to likely repos.
8. `scripts/05_run_all.py` orchestrates the non-interactive generation pipeline.

The current pipeline is file-oriented rather than service-oriented. There is no database, web UI, scheduler, queue, or external API dependency.

## Repo Structure

```text
C:\AI_SDLC\repo-card-builder
├── README.md
├── HANDOFF.md
├── requirements.txt
├── business-capability-keywords.yml
├── repos/
│   └── repo-list.csv
├── scripts/
│   ├── 01_collect_repo_metadata.py
│   ├── 02_clone_repos.py
│   ├── 03_scan_repo.py
│   ├── 04_generate_repo_card.py
│   ├── 05_run_all.py
│   ├── 06_generate_quality_report.py
│   └── 06_test_requirement_router.py
├── cloned-repos/
│   └── <local repo clones>
└── output/
    ├── metadata/
    ├── scans/
    ├── repo-cards-json/
    ├── repo-cards-md/
    └── repo-card-quality-report.md
```

## Important Scripts And Outputs

- `scripts/05_run_all.py`: runs the main pipeline end to end.
- `scripts/06_generate_quality_report.py`: creates `output/repo-card-quality-report.md`.
- `scripts/06_test_requirement_router.py`: asks for a requirement and ranks likely repos.
- `business-capability-keywords.yml`: editable business capability keyword map.
- `output/repo-cards-json/`: machine-readable Repo Cards.
- `output/repo-cards-md/`: human-readable Repo Cards.
- `output/repo-card-quality-report.md`: ranked quality report for generated Repo Cards.

# Completed Work

## Files Created

- `README.md`: simple setup/run documentation.
- `requirements.txt`: states that only the Python standard library is used.
- `business-capability-keywords.yml`: editable capability-to-keyword map.
- `repo-card-quality-report.md`: earlier single-repo validation report in the project root.
- `HANDOFF.md`: this handoff.
- `scripts/01_collect_repo_metadata.py`
- `scripts/02_clone_repos.py`
- `scripts/03_scan_repo.py`
- `scripts/04_generate_repo_card.py`
- `scripts/05_run_all.py`
- `scripts/06_generate_quality_report.py`
- `scripts/06_test_requirement_router.py`

## Files Modified

- `README.md`: updated as features were added.
- `scripts/03_scan_repo.py`: expanded heavily with classification, evidence, safety, and business capability logic.
- `scripts/05_run_all.py`: updated to also generate the quality report.

## Logic Implemented

Metadata collection:

- Reads `repos/repo-list.csv`.
- Uses `gh repo view` when available for repo name, URL, visibility, default branch, last updated, language, topics, and description.
- Falls back to CSV-only metadata if GitHub CLI fails.

Clone/local repo discovery:

- Looks in `cloned-repos/<repo_name>/` and `repos/<repo_name>/`.
- Uses `gh repo clone` first, then `git clone` if available.
- Writes local clone status to `output/metadata/*.local.json`.

Safe scanning:

- Skips common secret and credential files and folders.
- Skips `.env`, `.pem`, `.key`, `.p12`, `.pfx`, `.jks`, `.keystore`, `.jceks`, credential/secret/key folders, and similar patterns.
- Does not call any AI model.
- Does not store full source code.
- Reads limited source-file lines only for deterministic framework signals such as imports, route annotations, and scheduled-job annotations.

Repo classification:

- Detects Java Spring/JAX-RS services from Maven/Gradle dependencies, Spring imports, controller/resource annotations, and API route annotations.
- Detects React, Angular, Vue frontend apps from dependencies and source imports/components.
- Detects Node API services from Express/Fastify/Koa/Nest dependencies and route handler patterns.
- Detects Python API services from FastAPI/Flask/Django/Sanic/Tornado/Starlette dependencies and decorators.
- Detects infrastructure repos from Terraform, Docker, Jenkins, Helm, Kubernetes, Serverless, Kustomize, and deployment files.
- Detects config repos from config-heavy structure with little/no application source.
- Detects shared libraries from package metadata.
- Detects database/migration repos from SQL, migrations, schemas, repositories, DAO, Cassandra/JPA-style signals.

Business capability matching:

- Loads capabilities from `business-capability-keywords.yml`.
- Matches against repo names, README text, route names, controller/resource names, package names, and config names.
- Writes matched capabilities to `business_capabilities`.
- Writes matched keywords to `requirement_keywords`.
- Adds `business_capability` evidence entries to Repo Cards.

Repo Card generation:

- Produces JSON cards in `output/repo-cards-json/`.
- Produces Markdown cards in `output/repo-cards-md/`.
- Includes requested fields such as repo metadata, repo type, business capabilities, key directories, API/routes, scheduled jobs, configs, dependencies, tests, owners, evidence, confidence, and deterministic `ai_summary`.

Quality report generation:

- `scripts/06_generate_quality_report.py` calculates Repo Card quality scores.
- Writes ranked report to `output/repo-card-quality-report.md`.
- Flags missing README, tests, CODEOWNERS, weak evidence, low confidence, and missing business capability.

Requirement routing:

- `scripts/06_test_requirement_router.py` asks the user to enter a requirement.
- Searches all Repo Card JSON files.
- Ranks repos using keyword overlap, business capability match, route/API match, and requirement keyword match.
- Prints top 5 repos with match reasons and confidence.

## Ranking / Scoring Algorithms

Repo classification scoring:

- Scanner accumulates weighted `classification_signals`.
- Each classification key is capped at 100 to keep confidence explanations readable.
- Strong source/dependency/route evidence increases classification signal scores.
- Final `repo_type` is chosen from weighted rules, prioritizing strong backend/frontend/config/infra/database/library signals.

Confidence scoring:

- Starts from a base score.
- Adds points for metadata, local scan availability, dependencies, README signals, directories, tests, APIs/UI, deployment files, source signal scans, and strong classification evidence.
- Caps final confidence at `0.95`.
- Unknown or weakly classified repos are capped lower.

Quality scoring:

- Each Repo Card starts at 100 points.
- Deductions:
  - Missing README: -15
  - Missing tests: -15
  - Missing CODEOWNERS: -10
  - Weak evidence: -20
  - Low confidence: -20
  - Missing business capability: -15

Requirement router scoring:

- Keyword overlap: `+2` per overlapping token.
- Business capability match: `+6` per matched capability.
- Route/API match: `+8` per matched route/API, capped at 8 route matches.
- Requirement keyword match: `+5` per matched requirement keyword.
- Final adjusted score is `raw_score * (0.5 + confidence_score)`.

## Generators / Reporting Added

- Repo Card JSON generator.
- Repo Card Markdown generator.
- Quality report generator.
- Interactive requirement router.

## Automation Updates

- No Codex scheduled automation was created.
- The local pipeline automation was updated by adding `scripts/06_generate_quality_report.py` to `scripts/05_run_all.py`.
- `scripts/06_test_requirement_router.py` is intentionally interactive and is not part of `05_run_all.py`.

# Current State

## Current Branch

Unknown. `git` is not available in the current shell environment, so branch could not be verified with `git branch --show-current`.

## Uncommitted Changes

Unknown. `git status --short` could not be run because `git` is not available in the current shell environment.

Known files created/modified during this work include:

- `README.md`
- `HANDOFF.md`
- `business-capability-keywords.yml`
- `requirements.txt`
- `repo-card-quality-report.md`
- `scripts/01_collect_repo_metadata.py`
- `scripts/02_clone_repos.py`
- `scripts/03_scan_repo.py`
- `scripts/04_generate_repo_card.py`
- `scripts/05_run_all.py`
- `scripts/06_generate_quality_report.py`
- `scripts/06_test_requirement_router.py`
- generated files under `output/`
- cloned repos under `cloned-repos/`

## Generated Artifacts

Current generated Repo Card JSON files:

- `output/repo-cards-json/apm0015942-dpd-checkoutms.json`
- `output/repo-cards-json/apm0015942-dpd-videoservicesms.json`
- `output/repo-cards-json/apm0015942-ollie-offers-backend-app.json`
- `output/repo-cards-json/apm0015942-ollie-offers-frontend-app.json`

Current generated Repo Card Markdown files:

- `output/repo-cards-md/apm0015942-dpd-checkoutms.md`
- `output/repo-cards-md/apm0015942-dpd-videoservicesms.md`
- `output/repo-cards-md/apm0015942-ollie-offers-backend-app.md`
- `output/repo-cards-md/apm0015942-ollie-offers-frontend-app.md`

Current generated report:

- `output/repo-card-quality-report.md`

Intermediate generated artifacts:

- `output/metadata/*.metadata.json`
- `output/metadata/*.local.json`
- `output/metadata/repos.json`
- `output/scans/*.scan.json`

## Known Working Flows

Full pipeline:

```powershell
python scripts\05_run_all.py
```

Quality report only:

```powershell
python scripts\06_generate_quality_report.py
```

Interactive requirement router:

```powershell
python scripts\06_test_requirement_router.py
```

Syntax checks:

```powershell
python -m py_compile scripts\03_scan_repo.py
python -m py_compile scripts\06_generate_quality_report.py scripts\06_test_requirement_router.py
```

Smoke-tested router example:

```powershell
"payment checkout order" | python scripts\06_test_requirement_router.py
```

## Assumptions Made

- Repos are listed in `repos/repo-list.csv`.
- `repo_name` and `repo_url` are required.
- `business_domain` and `known_owner` are optional but useful.
- GitHub CLI `gh` may be installed and authenticated.
- Git may not be installed or may not be on PATH.
- Python is installed but may only be visible when running outside the default sandboxed shell.
- Empty/sparse repos should remain low-confidence instead of being over-classified.
- Business capability matching should be deterministic and editable without installing dependencies.

# Key Files

## `scripts/05_run_all.py`

Runs the main non-interactive pipeline in order:

1. `01_collect_repo_metadata.py`
2. `02_clone_repos.py`
3. `03_scan_repo.py`
4. `04_generate_repo_card.py`
5. `06_generate_quality_report.py`

It prints the output folders at the end. It does not run the interactive requirement router.

## `scripts/06_generate_quality_report.py`

Reads all JSON Repo Cards in `output/repo-cards-json/`, finds their corresponding scan files, calculates quality scores, flags gaps, and writes:

```text
output/repo-card-quality-report.md
```

Quality flags include:

- missing README
- missing tests
- missing CODEOWNERS
- weak evidence
- low confidence
- missing business capability

## `scripts/06_test_requirement_router.py`

Interactive script for routing a free-text requirement to likely repositories.

It:

- prompts for a requirement
- loads all JSON Repo Cards
- calculates keyword overlap
- checks business capability matches
- checks route/API matches
- checks `requirement_keywords`
- adjusts score by card confidence
- prints top 5 repos with explanations

This script is intentionally not included in `05_run_all.py` because it requires user input.

## `output/repo-card-quality-report.md`

Generated Markdown report that ranks all Repo Cards by quality. It is safe to regenerate.

Current ranking at time of handoff:

```text
1. apm0015942-dpd-checkoutms             90  Excellent
2. apm0015942-dpd-videoservicesms        90  Excellent
3. apm0015942-ollie-offers-backend-app   35  Poor
4. apm0015942-ollie-offers-frontend-app  35  Poor
```

## `business-capability-keywords.yml`

Editable config file for business capability matching.

Current capability groups include:

- checkout
- ordering
- billing
- customer_profile
- notifications
- entitlements
- payments
- authentication
- support
- analytics
- reporting
- field_service
- installation
- provisioning
- messaging
- identity_access
- account
- cart
- catalog
- credit_risk
- shipping
- pricing
- subscription

## `AGENTS.md`

No `AGENTS.md` file exists in the project root at this time.

If one is added later, a future agent should read it before editing because it may contain local project instructions.

# Repo Ranking Logic

## Requirement Router Scoring Methodology

The requirement router loads each Repo Card JSON and computes four match categories:

1. Keyword overlap
2. Business capability match
3. Route/API match
4. Requirement keyword match

It then applies confidence adjustment:

```text
adjusted_score = raw_score * (0.5 + confidence_score)
```

This means a high-confidence card with the same raw match beats a low-confidence card.

## Keyword Overlap Logic

The router tokenizes:

- the user requirement
- repo name
- description
- repo type
- application role
- AI summary
- business capabilities
- requirement keywords
- topics
- key directories
- important files
- routes/APIs
- scheduled jobs
- UI components
- configs
- database objects
- external integrations
- dependencies
- test locations

Tokenization:

- lowercases text
- splits camelCase, snake_case, kebab-case, slashes, and punctuation
- removes common stop words
- ignores tokens shorter than 3 characters

Scoring:

```text
+2 per overlapping token
```

## Business Capability Matching

Business capabilities come from each Repo Card’s `business_capabilities` field, which is generated by `scripts/03_scan_repo.py`.

The scanner uses `business-capability-keywords.yml` and matches against:

- repo names
- README snippets
- route names
- controller/resource names
- package names
- config names

Router scoring:

```text
+6 per matched business capability
```

## Route/API Matching

Routes and APIs come from `apis_or_routes`.

Scanner sources include:

- API Markdown docs
- Swagger/OpenAPI JSON paths
- Java JAX-RS annotations such as `@Path`, `@GET`, `@POST`
- Spring mappings such as `@RequestMapping`, `@GetMapping`, `@PostMapping`
- Node/Python route patterns when present
- route/controller/resource filenames

Router scoring:

```text
+8 per matched route/API, capped at 8 route matches
```

## Requirement Keywords Matching

`requirement_keywords` are generated from the capability keyword map and matched scan signals.

Router scoring:

```text
+5 per matched requirement keyword
```

## Confidence Score Logic

Confidence is generated in `scripts/03_scan_repo.py`.

Signals that increase confidence include:

- GitHub metadata
- local repo availability
- dependency manifests
- README signals
- key directories
- tests
- APIs/routes or UI signals
- deployment files
- source framework signals
- strong weighted classification evidence

Confidence is capped at `0.95`.

Unknown repos or repos without strong classification evidence are capped lower.

## Weighting Strategy

Classification weighting emphasizes strong deterministic signals:

- Framework dependencies and imports are stronger than generic filenames.
- Route/controller annotations are strong backend evidence.
- Frontend dependencies and real app source imports are strong frontend evidence.
- Deployment files and Terraform/Helm/Kubernetes patterns drive infrastructure classification.
- Empty or sparse repos are intentionally low-confidence.

Requirement routing weighting emphasizes:

- routes/APIs most heavily
- business capabilities next
- requirement keywords next
- broad keyword overlap last

## Limitations

- The scanner is heuristic and deterministic, not semantically perfect.
- It does not parse Java ASTs, Python ASTs, or TypeScript ASTs.
- It reads limited source signal lines but not full source for semantic analysis.
- Route extraction may include annotation snippets rather than fully resolved full paths.
- Business capability matching can still over-match common terms if keywords are too broad.
- Empty repos can only be classified from metadata and README.
- Git branch/status are not available unless Git is installed and on PATH.

# Remaining Work

## 1. Immediate Next Steps

1. Add tests for `scripts/03_scan_repo.py`, `scripts/06_generate_quality_report.py`, and `scripts/06_test_requirement_router.py`.
2. Regenerate the quality report after any new repo is added:

   ```powershell
   python scripts\05_run_all.py
   ```

3. Review `output/repo-card-quality-report.md` after each run.
4. Add CODEOWNERS files or owner metadata to repos where possible.
5. Manually inspect low-confidence repos and determine whether they are empty, private, wrong branch, or missing source.

## 2. Medium-Term Improvements

1. Improve route extraction to resolve class-level + method-level Java route paths.
2. Parse `catalog-info.yaml` for owner, description, lifecycle, service type, and API metadata.
3. Add support for monorepos with multiple apps/packages.
4. Add CSV or Markdown export for the requirement router results.
5. Add a non-interactive mode to `06_test_requirement_router.py`, for example:

   ```powershell
   python scripts\06_test_requirement_router.py --requirement "payment checkout order"
   ```

6. Split dependency output into runtime, test, plugin/build, and internal dependencies.

## 3. Technical Debt

1. `scripts/03_scan_repo.py` has grown large and should eventually be split into modules:
   - safety rules
   - dependency parsing
   - classification
   - business capability matching
   - route extraction
   - confidence scoring
2. There is duplicated `safe_filename` logic across scripts.
3. The simple YAML parser is intentionally minimal; it only supports the current file shape.
4. Generated `__pycache__` folders exist under `scripts/` and can be ignored or cleaned.
5. Root `README.md.txt` is empty and likely obsolete.

## 4. Missing Tests

Recommended tests:

- YAML keyword loading and fallback behavior.
- Secret file/path skipping.
- Java Spring service classification.
- Empty repo low-confidence classification.
- Quality report scoring flags.
- Requirement router scoring and explanation text.
- Markdown/JSON output consistency.

## 5. Missing Metadata

Known missing or weak metadata:

- CODEOWNERS missing in current repos.
- Some GitHub descriptions are blank.
- Catalog metadata is not yet parsed into Repo Cards.
- Owners currently come mostly from `repos/repo-list.csv`.
- Empty Offers repos have only tiny/empty README files and no useful source/test evidence.

## 6. Scalability Concerns

- `os.walk` scans every repo locally; very large repos may be slower.
- Source signal scanning reads selected files up to a size limit, but many files can still add up.
- `rg --files` output can be huge if used manually on cloned repos.
- Repo Card JSON lists are capped in scanner helpers, but deeply nested repos may still create noisy outputs.
- No caching beyond generated intermediate JSON files.

# Known Issues / Risks

## Missing CODEOWNERS

Current quality report flags missing CODEOWNERS for all generated Repo Cards.

Impact:

- Ownership confidence is weaker.
- Owner data may rely only on `repos/repo-list.csv`.

## Low Confidence Repos

Current low-confidence repos:

- `apm0015942-ollie-offers-backend-app`
- `apm0015942-ollie-offers-frontend-app`

Reason:

- These local clones currently contain only README files and no meaningful source/test/dependency evidence.

## Missing Tests

The two Offers repos are flagged as missing tests.

## Weak Metadata

Risks:

- GitHub descriptions can be empty.
- README files can be tiny or empty.
- `catalog-info.yaml` exists in some repos but is not yet parsed into card fields.

## Edge Cases

- Monorepos can contain multiple apps with different frameworks.
- Generated assets, vendored files, and Swagger UI can look like frontend source if not filtered.
- Common business terms can over-match if added too broadly to `business-capability-keywords.yml`.
- Java route annotations may be split across class and method levels.
- Private repos may clone only when `gh` is authenticated.

## Performance Concerns

- Scanning large Java repos is workable now but could become slow at higher repo counts.
- Requirement router loads all Repo Card JSON files each run; this is fine for small/medium inventories but may need indexing later.
- No parallel scanning implemented.

# Commands

## Regenerate Everything

```powershell
cd C:\AI_SDLC\repo-card-builder
python scripts\05_run_all.py
```

## Generate Quality Report Only

```powershell
cd C:\AI_SDLC\repo-card-builder
python scripts\06_generate_quality_report.py
```

## Run Requirement Router

```powershell
cd C:\AI_SDLC\repo-card-builder
python scripts\06_test_requirement_router.py
```

Smoke test:

```powershell
"payment checkout order" | python scripts\06_test_requirement_router.py
```

## Run Individual Pipeline Steps

```powershell
python scripts\01_collect_repo_metadata.py
python scripts\02_clone_repos.py
python scripts\03_scan_repo.py
python scripts\04_generate_repo_card.py
python scripts\06_generate_quality_report.py
```

## Syntax Test Scripts

```powershell
python -m py_compile scripts\01_collect_repo_metadata.py
python -m py_compile scripts\02_clone_repos.py
python -m py_compile scripts\03_scan_repo.py
python -m py_compile scripts\04_generate_repo_card.py
python -m py_compile scripts\05_run_all.py
python -m py_compile scripts\06_generate_quality_report.py
python -m py_compile scripts\06_test_requirement_router.py
```

## Install Requirements

No third-party packages are required, but this is safe:

```powershell
python -m pip install -r requirements.txt
```

# Resume Instructions

## What To Read First

1. `HANDOFF.md`
2. `README.md`
3. `repos/repo-list.csv`
4. `business-capability-keywords.yml`
5. `output/repo-card-quality-report.md`
6. `scripts/03_scan_repo.py`
7. `scripts/06_test_requirement_router.py`

## How To Validate Outputs

1. Run:

   ```powershell
   python scripts\05_run_all.py
   ```

2. Confirm these exist:

   ```text
   output/repo-cards-json/
   output/repo-cards-md/
   output/repo-card-quality-report.md
   ```

3. Open `output/repo-card-quality-report.md` and check:
   - rankings
   - missing README/tests/CODEOWNERS flags
   - weak evidence flags
   - low confidence flags

4. Run a router smoke test:

   ```powershell
   "payment checkout order" | python scripts\06_test_requirement_router.py
   ```

5. Spot-check one JSON card against the local repo:
   - business capabilities
   - `repo_type`
   - `apis_or_routes`
   - `evidence`
   - `confidence`

## Safest Next Tasks

- Add unit tests around existing behavior.
- Add non-interactive CLI args to `06_test_requirement_router.py`.
- Parse `catalog-info.yaml` into description/owner/lifecycle.
- Tune `business-capability-keywords.yml`.
- Improve quality report scoring thresholds after user review.

## Risky Areas To Modify

- `scripts/03_scan_repo.py`: central scanner logic; easy to accidentally reintroduce noisy matches.
- Secret skipping rules: never loosen without careful review.
- Business keyword matching: broad terms can over-match many repos.
- Route extraction: changing it can affect API matching and router ranking.
- Confidence scoring: small changes alter quality report ranking.

# Recommended Next Prompt

Copy-paste this into a fresh Codex session:

```text
You are working in C:\AI_SDLC\repo-card-builder. Read HANDOFF.md, README.md, repos/repo-list.csv, business-capability-keywords.yml, output/repo-card-quality-report.md, and the scripts directory.

Continue the Repo Card Builder project. First, validate the current pipeline with:

python -m py_compile scripts\03_scan_repo.py scripts\06_generate_quality_report.py scripts\06_test_requirement_router.py
python scripts\05_run_all.py

Then improve the safest next item: add tests for the requirement router and quality report scoring without changing scanner behavior. Preserve the project rule that it uses only Python standard library, does not call OpenAI, does not send full source code to an AI model, and skips secret/environment files.

Before editing scanner logic, summarize the current behavior and propose the smallest safe change.
```

