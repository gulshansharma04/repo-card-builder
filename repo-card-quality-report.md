# Repo Card Quality Report

Repo: `apm0015942-dpd-checkoutms`

Generated card files reviewed:

- `output/repo-cards-json/apm0015942-dpd-checkoutms.json`
- `output/repo-cards-md/apm0015942-dpd-checkoutms.md`

Local repo reviewed:

- `cloned-repos/apm0015942-dpd-checkoutms/`

## Quality Flags

| Check | Flagged? | Finding | Evidence |
| --- | --- | --- | --- |
| Missing README | No | README exists. | `README.md` |
| Missing CODEOWNERS | Yes | No CODEOWNERS file found in the repo root, `.github/`, or `docs/`. | Checked `CODEOWNERS`, `.github/CODEOWNERS`, and `docs/CODEOWNERS` |
| Missing tests | No | Test folders exist. | `src/test/ist`, `src/test/java`, `src/test/resources` |
| Missing business capability | No | Business capabilities were generated. | `Checkout`, `Account`, `Auth`, `Billing`, `Cart`, `Order`, `Payment`, `Shipping`, and others |
| Weak evidence | Yes | Evidence exists, but it is too broad for several inferred fields. It does not include direct evidence for actual API endpoints, scheduled jobs, catalog owner, or repo type. | Card evidence only includes CSV metadata, GitHub metadata, README, dependency manifest count, and secret-skip count |
| Low confidence | No | The generated confidence is high. | `confidence.level = high`, `confidence.score = 0.9` |

## Notes

The card is usable, but the quality report should flag weak evidence because several important conclusions are based on broad filename and folder-name matches.

Examples:

- `repo_type` says `full-stack application`, but the repo appears to be a Java backend service/API.
- `ui_components` points to component tests, not actual UI components.
- `scheduled_jobs` includes schedule-related API/test names, while the actual scheduled methods are Java `@Scheduled` annotations.
- `database_objects` includes many generic model classes instead of focused persistence, repository, DAO, schema, or Cassandra evidence.

## Recommended Scanner Improvements

- Parse `catalog-info.yaml` for service description, owner, lifecycle, and type.
- Treat `src/test` as test evidence only, unless a field is specifically about tests.
- Extract API routes from `docs/api-endpoints.md`, `swagger.json`, and Java route annotations.
- Detect scheduled jobs from `@Scheduled`, cron expressions, or scheduler framework files only.
- Detect UI components only from real frontend structures, not Swagger UI assets or component test folders.
- Strengthen secret/path exclusions for `aws_secret`, `keys`, `truststore`, `.jks`, `.keystore`, and keyfile-like names.
- Make confidence field-specific, so noisy fields lower the overall quality score.

