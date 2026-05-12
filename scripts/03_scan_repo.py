#!/usr/bin/env python3
"""
Step 3: Deterministically scan local repositories.

This scanner is intentionally conservative:

- It skips common secret and environment files.
- It does not store source code in the Repo Card.
- It reads limited source-file lines only for deterministic framework signals
  such as imports, route annotations, and scheduled-job annotations.
- It mostly uses file names, folder names, README headings, dependency files,
  route/controller names, and deployment files.
- It does not call any AI service.
"""

import json
import os
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
METADATA_DIR = ROOT / "output" / "metadata"
SCANS_DIR = ROOT / "output" / "scans"
BUSINESS_CAPABILITY_KEYWORDS_FILE = ROOT / "business-capability-keywords.yml"


SKIP_DIRECTORIES = {
    ".git",
    ".env",
    ".hg",
    ".svn",
    ".idea",
    ".vscode",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "node_modules",
    "secrets",
    "secret",
    "credentials",
    "credential",
    "aws_secret",
    "keys",
    "certs",
    "vendor",
    "dist",
    "build",
    "target",
    "coverage",
    ".terraform",
    ".serverless",
    ".next",
    ".nuxt",
}

SECRET_FILE_NAMES = {
    ".env",
    "secrets.yml",
    "secrets.yaml",
    "secret.yml",
    "secret.yaml",
    "credentials.json",
    "credential.json",
    "id_rsa",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
}

SECRET_SUFFIXES = (
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".jks",
    ".keystore",
    ".jceks",
)

README_NAMES = {
    "readme",
    "readme.md",
    "readme.txt",
    "readme.rst",
}

PACKAGE_FILES = {
    "package.json",
    "requirements.txt",
    "pyproject.toml",
    "poetry.lock",
    "pipfile",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "go.mod",
    "cargo.toml",
    "composer.json",
    "gemfile",
}

CONFIG_FILE_NAMES = {
    "dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    "makefile",
    "serverless.yml",
    "serverless.yaml",
    "terraform.tf",
    "main.tf",
    "variables.tf",
    "outputs.tf",
    "chart.yaml",
    "values.yaml",
    "application.yml",
    "application.yaml",
    "application.properties",
    "appsettings.json",
    "web.config",
    "tsconfig.json",
    "vite.config.js",
    "vite.config.ts",
    "next.config.js",
    "next.config.mjs",
    "angular.json",
    "nx.json",
    "catalog-info.yaml",
    "jenkinsfile",
    "jenkinsfile-webhook",
    "kustomization.yaml",
    "kustomization.yml",
    "skaffold.yaml",
    "cloudformation.yaml",
    "cloudformation.yml",
}

DEPLOYMENT_FILE_NAMES = {
    "dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    "jenkinsfile",
    "jenkinsfile-webhook",
    "serverless.yml",
    "serverless.yaml",
    "chart.yaml",
    "values.yaml",
    "kustomization.yaml",
    "kustomization.yml",
    "skaffold.yaml",
}

SAFE_SOURCE_EXTENSIONS = {
    ".java",
    ".kt",
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".vue",
    ".svelte",
}

SOURCE_SIGNAL_MAX_SIZE = 250_000

FRONTEND_ASSET_PATH_HINTS = (
    "swagger",
    "swagger-ui",
    "META-INF/resources".lower(),
    "static/vendor",
    "public/vendor",
    "dist/",
    "build/",
)

CLASSIFICATION_LABELS = {
    "java_spring_service": "Java Spring service",
    "react_app": "React frontend application",
    "angular_app": "Angular frontend application",
    "vue_app": "Vue frontend application",
    "node_api_service": "Node API service",
    "python_api_service": "Python API service",
    "infrastructure_repo": "infrastructure repo",
    "config_repo": "config repo",
    "shared_library": "shared library",
    "database_migration_repo": "database/migration repo",
}

IMPORTANT_FILE_NAMES = README_NAMES | PACKAGE_FILES | CONFIG_FILE_NAMES | {
    "codeowners",
    "license",
    "license.md",
    "changelog.md",
}

LANGUAGE_BY_EXTENSION = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".java": "Java",
    ".kt": "Kotlin",
    ".go": "Go",
    ".rs": "Rust",
    ".cs": "C#",
    ".rb": "Ruby",
    ".php": "PHP",
    ".swift": "Swift",
    ".scala": "Scala",
    ".sql": "SQL",
    ".vue": "Vue",
    ".svelte": "Svelte",
}

DEFAULT_BUSINESS_CAPABILITY_KEYWORDS = {
    "checkout": ["checkout", "cart checkout", "submit order", "submitorder"],
    "ordering": ["order", "orders", "ordering", "order management", "submit order", "order status", "order data"],
    "billing": ["billing", "bill", "invoice", "invoices", "bill preference", "installment billing", "payment terms"],
    "customer_profile": ["customer profile", "profile", "personal info", "personal information", "customer details", "account profile"],
    "notifications": ["notification", "notifications", "notify", "alert", "alerts", "email notification", "sms notification"],
    "entitlements": ["entitlement", "entitlements", "eligibility", "eligible", "authorization", "consent"],
    "payments": ["payment", "payments", "pay", "credit card", "paypal", "apple pay", "autopay", "tender"],
    "authentication": ["authentication", "authenticate", "auth", "login", "sign in", "token", "jwt"],
    "support": ["support", "help", "support request", "customer support", "case", "ticket"],
    "analytics": ["analytics", "metric", "metrics", "telemetry", "tracking"],
    "reporting": ["report", "reports", "reporting", "dashboard", "export"],
    "field_service": ["field service", "technician", "dispatch", "appointment", "service visit"],
    "installation": ["installation", "install", "installer", "activation"],
    "provisioning": ["provisioning", "provision", "fulfillment", "service activation", "activation"],
    "messaging": ["messaging", "message", "messages", "sms", "mms", "twilio", "email", "jms", "kafka"],
    "identity_access": ["identity access", "access id", "accessid", "identity", "user access", "authorization", "role", "roles", "permission", "permissions"],
    "account": ["account", "accounts", "account setup", "account details"],
    "cart": ["cart", "basket", "line item", "line items"],
    "catalog": ["catalog", "product catalog", "product", "products", "offer", "offers"],
    "credit_risk": ["credit", "credit check", "credit policy", "fraud", "risk", "risk assessment"],
    "shipping": ["shipping", "shipment", "delivery", "address validation", "service address"],
    "pricing": ["pricing", "price", "prices", "discount", "coupon", "promotion"],
    "subscription": ["subscription", "subscriptions", "recurring"],
}

INTEGRATION_HINTS = {
    "AWS": ["aws", "boto3", "dynamodb", "lambda", "s3", "sns", "sqs"],
    "Azure": ["azure"],
    "Google Cloud": ["gcp", "google-cloud", "pubsub"],
    "Kafka": ["kafka"],
    "RabbitMQ": ["rabbitmq", "amqp"],
    "Redis": ["redis"],
    "PostgreSQL": ["postgres", "postgresql", "psycopg"],
    "MySQL": ["mysql", "mariadb"],
    "MongoDB": ["mongo", "mongodb", "mongoose"],
    "Elasticsearch": ["elastic", "elasticsearch", "opensearch"],
    "Stripe": ["stripe"],
    "PayPal": ["paypal"],
    "SendGrid": ["sendgrid"],
    "Twilio": ["twilio"],
    "Salesforce": ["salesforce"],
    "Okta": ["okta"],
    "Auth0": ["auth0"],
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
    """Read JSON if the file exists; otherwise return a default value."""
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def strip_yaml_value(value):
    """Clean a simple YAML scalar value."""
    return value.strip().strip("\"'")


def load_business_capability_keywords():
    """
    Load business capability keywords from business-capability-keywords.yml.

    This is a tiny parser for the simple YAML shape used by this project. It
    keeps the project dependency-free and falls back to defaults if the file is
    missing or malformed.
    """
    defaults = {
        capability: list(keywords)
        for capability, keywords in DEFAULT_BUSINESS_CAPABILITY_KEYWORDS.items()
    }

    if not BUSINESS_CAPABILITY_KEYWORDS_FILE.exists():
        return defaults

    parsed = {}
    current_capability = ""
    in_capabilities = False

    try:
        lines = BUSINESS_CAPABILITY_KEYWORDS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        return defaults

    for line in lines:
        without_comment = line.split("#", 1)[0].rstrip()
        if not without_comment.strip():
            continue

        stripped = without_comment.strip()
        if stripped == "capabilities:":
            in_capabilities = True
            continue

        if not in_capabilities:
            continue

        if without_comment.startswith("  ") and not without_comment.startswith("    ") and stripped.endswith(":"):
            current_capability = strip_yaml_value(stripped[:-1])
            if current_capability:
                parsed.setdefault(current_capability, [])
            continue

        if current_capability and without_comment.startswith("    - "):
            keyword = strip_yaml_value(stripped[2:].strip())
            if keyword:
                parsed.setdefault(current_capability, []).append(keyword)

    if not parsed:
        return defaults

    # Merge with defaults so accidental edits do not remove important built-ins.
    for capability, keywords in parsed.items():
        existing = defaults.setdefault(capability, [])
        for keyword in keywords:
            if keyword not in existing:
                existing.append(keyword)
    return defaults


def is_secret_file(path):
    """Return True when a file should never be scanned."""
    name = path.name.lower()
    suffix = path.suffix.lower()
    parts = {part.lower() for part in path.parts}

    if name in SECRET_FILE_NAMES:
        return True
    if name.startswith(".env"):
        return True
    if suffix in SECRET_SUFFIXES:
        return True
    if "secret" in name or "credential" in name:
        return True
    if parts.intersection({"secrets", "secret", "credentials", "credential", "aws_secret", "keys"}):
        return True
    if "truststore" in name or "keyfile" in name:
        return True
    return False


def should_skip_directory(name):
    """Return True for generated, dependency, or hidden tool folders."""
    return name.lower() in SKIP_DIRECTORIES


def relative_path(path, root):
    """Return a path with forward slashes so output is easy to read."""
    return path.relative_to(root).as_posix()


def add_limited(target, value, limit=50):
    """Append a unique value while keeping lists small."""
    if value and value not in target and len(target) < limit:
        target.append(value)


def read_small_text_file(path, max_size=200_000):
    """
    Read a safe metadata file.

    This is only used for README files, dependency manifests, and CODEOWNERS.
    """
    if is_secret_file(path):
        return ""
    try:
        if path.stat().st_size > max_size:
            return ""
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def extract_readme_signals(text):
    """Keep only README headings and a few short descriptive lines."""
    headings = []
    first_lines = []

    for line in text.splitlines():
        clean = line.strip()
        if not clean:
            continue
        if clean.startswith("#"):
            heading = clean.lstrip("#").strip()
            add_limited(headings, heading, limit=20)
        elif len(first_lines) < 5 and len(clean) <= 180:
            first_lines.append(clean)

    return {
        "headings": headings,
        "short_signals": first_lines,
    }


def clean_dependency_name(value):
    """Normalize a dependency string such as 'requests>=2' to 'requests'."""
    value = value.strip()
    value = re.split(r"[<>=~!;\[\]\s]", value, maxsplit=1)[0]
    return value.strip("\"' ,")


def parse_package_json(text):
    """Read dependency names from package.json."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []

    dependencies = []
    for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
        values = data.get(section, {})
        if isinstance(values, dict):
            dependencies.extend(values.keys())
    return dependencies


def parse_requirements(text):
    """Read dependency names from requirements.txt."""
    dependencies = []
    for line in text.splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#") or clean.startswith("-"):
            continue
        name = clean_dependency_name(clean)
        if name:
            dependencies.append(name)
    return dependencies


def parse_pyproject(text):
    """Read simple dependency strings from pyproject.toml."""
    dependencies = []
    for match in re.findall(r'"([^"]+)"|\'([^\']+)\'', text):
        value = match[0] or match[1]
        name = clean_dependency_name(value)
        if name and not name.startswith("http"):
            dependencies.append(name)
    return dependencies


def parse_pom(text):
    """Read artifactId values from a Maven pom.xml file."""
    return re.findall(r"<artifactId>\s*([^<\s]+)\s*</artifactId>", text)


def parse_gradle(text):
    """Read common Gradle dependency coordinates."""
    dependencies = []
    for group, name in re.findall(r"['\"]([A-Za-z0-9_.-]+):([A-Za-z0-9_.-]+):", text):
        dependencies.append(f"{group}:{name}")
    return dependencies


def parse_go_mod(text):
    """Read module names from go.mod require lines."""
    dependencies = []
    for line in text.splitlines():
        clean = line.strip()
        if not clean or clean.startswith("//"):
            continue
        if clean.startswith("require "):
            clean = clean.replace("require ", "", 1).strip()
        if "/" in clean and not clean.startswith("module "):
            dependencies.append(clean.split()[0])
    return dependencies


def parse_cargo_toml(text):
    """Read dependency keys from Cargo.toml dependency sections."""
    dependencies = []
    in_dependency_section = False

    for line in text.splitlines():
        clean = line.strip()
        if clean.startswith("[") and clean.endswith("]"):
            in_dependency_section = clean in ("[dependencies]", "[dev-dependencies]")
            continue
        if in_dependency_section and "=" in clean and not clean.startswith("#"):
            dependencies.append(clean.split("=", 1)[0].strip())
    return dependencies


def parse_composer_json(text):
    """Read PHP dependency names from composer.json."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []

    dependencies = []
    for section in ("require", "require-dev"):
        values = data.get(section, {})
        if isinstance(values, dict):
            dependencies.extend(values.keys())
    return dependencies


def parse_gemfile(text):
    """Read Ruby gem names from a Gemfile."""
    return re.findall(r"gem\s+['\"]([^'\"]+)['\"]", text)


def dependencies_from_file(path):
    """Dispatch to a dependency parser based on file name."""
    name = path.name.lower()
    text = read_small_text_file(path)
    if not text:
        return []

    if name == "package.json":
        return parse_package_json(text)
    if name == "requirements.txt":
        return parse_requirements(text)
    if name == "pyproject.toml":
        return parse_pyproject(text)
    if name == "pom.xml":
        return parse_pom(text)
    if name in ("build.gradle", "build.gradle.kts"):
        return parse_gradle(text)
    if name == "go.mod":
        return parse_go_mod(text)
    if name == "cargo.toml":
        return parse_cargo_toml(text)
    if name == "composer.json":
        return parse_composer_json(text)
    if name == "gemfile":
        return parse_gemfile(text)
    return []


def add_classification_signal(scan, signal_key, weight, path, detail):
    """
    Add weighted evidence for a repo classification.

    The scanner keeps this evidence short and human-readable. It never stores
    source code; it stores only the safe fact that a signal was found.
    """
    signals = scan.setdefault("classification_signals", {})
    signal = signals.setdefault(signal_key, {"score": 0, "evidence": []})
    signal["score"] = min(signal["score"] + weight, 100)

    evidence_item = {
        "path": path,
        "detail": detail,
        "weight": weight,
    }
    if evidence_item not in signal["evidence"] and len(signal["evidence"]) < 20:
        signal["evidence"].append(evidence_item)


def is_test_path(rel_path):
    """Return True when a path is inside an obvious test area."""
    lower = rel_path.lower()
    return lower.startswith("src/test/") or "/test/" in lower or "/tests/" in lower or lower.startswith("test/")


def is_frontend_asset_path(rel_path):
    """Return True for bundled assets that should not imply a frontend app."""
    lower = rel_path.lower()
    return any(hint in lower for hint in FRONTEND_ASSET_PATH_HINTS)


def has_any_dependency(dependencies, hints):
    """Check dependency names using lowercase contains matching."""
    return any(any(hint in dependency for dependency in dependencies) for hint in hints)


def path_has_word(rel_path, words):
    """Match path words without accidental substring hits such as 'dag' in 'agreement'."""
    parts = set(re.split(r"[^a-z0-9]+", rel_path.lower()))
    return bool(parts.intersection(words))


def normalize_match_text(values):
    """
    Normalize names for business capability matching.

    This splits paths, snake_case, kebab-case, and simple camelCase names into
    lowercase words.
    """
    if isinstance(values, str):
        values = [values]

    pieces = []
    for value in values:
        text = str(value or "")
        text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
        text = text.replace("_", " ").replace("-", " ").replace("/", " ").replace("\\", " ")
        text = re.sub(r"[^A-Za-z0-9]+", " ", text)
        pieces.append(text.lower())

    return " ".join(" ".join(pieces).split())


def keyword_matches_values(keyword, values):
    """Return True when a keyword matches normalized repo/card signals."""
    signal_text = normalize_match_text(values)
    keyword_text = normalize_match_text(keyword)
    if not signal_text or not keyword_text:
        return False

    signal_tokens = set(signal_text.split())
    keyword_tokens = keyword_text.split()

    if len(keyword_tokens) == 1:
        token = keyword_tokens[0]
        return token in signal_tokens

    return keyword_text in signal_text or all(token in signal_tokens for token in keyword_tokens)


def manifest_dependencies_lower(scan):
    """Return dependency names in lowercase for classification."""
    return [dependency.lower() for dependency in scan.get("dependencies", [])]


def inspect_manifest_for_classification(path, rel_file, scan):
    """Use dependency and build files as classification evidence."""
    lower_name = path.name.lower()
    lower_rel = rel_file.lower()
    text = read_small_text_file(path)
    text_lower = text.lower()
    dependencies = manifest_dependencies_lower(scan)

    if lower_name == "package.json":
        try:
            package = json.loads(text) if text else {}
        except json.JSONDecodeError:
            package = {}

        sections = ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
        package_dependencies = []
        for section in sections:
            values = package.get(section, {})
            if isinstance(values, dict):
                package_dependencies.extend(name.lower() for name in values)
        dependencies = sorted(set(dependencies + package_dependencies))

        if has_any_dependency(dependencies, ["react", "next"]):
            add_classification_signal(scan, "react_app", 5, rel_file, "package.json contains React/Next dependency.")
        if has_any_dependency(dependencies, ["@angular/core", "angular"]):
            add_classification_signal(scan, "angular_app", 5, rel_file, "package.json contains Angular dependency.")
        if has_any_dependency(dependencies, ["vue", "nuxt"]):
            add_classification_signal(scan, "vue_app", 5, rel_file, "package.json contains Vue/Nuxt dependency.")
        if has_any_dependency(dependencies, ["express", "fastify", "koa", "@nestjs/common", "hapi", "restify"]):
            add_classification_signal(scan, "node_api_service", 5, rel_file, "package.json contains Node API framework dependency.")
        if any(key in package for key in ("main", "module", "exports", "types")):
            add_classification_signal(scan, "shared_library", 2, rel_file, "package.json exposes library entry points.")

    if lower_name in ("requirements.txt", "pyproject.toml", "pipfile"):
        if has_any_dependency(dependencies, ["fastapi", "flask", "django", "sanic", "tornado", "starlette"]):
            add_classification_signal(scan, "python_api_service", 5, rel_file, "Python dependency file contains API framework dependency.")
        if has_any_dependency(dependencies, ["alembic", "sqlalchemy", "dbt", "psycopg", "pymysql"]):
            add_classification_signal(scan, "database_migration_repo", 3, rel_file, "Python dependency file contains database/migration dependency.")
        if lower_name == "pyproject.toml" and "[project]" in text_lower:
            add_classification_signal(scan, "shared_library", 2, rel_file, "pyproject.toml defines a Python package.")

    if lower_name in ("pom.xml", "build.gradle", "build.gradle.kts"):
        if any(
            hint in text_lower
            for hint in (
                "spring-boot-starter-web",
                "spring-boot-starter-webflux",
                "spring-web",
                "spring-webmvc",
                "spring-boot",
                "javax.ws.rs-api",
                "jersey",
            )
        ):
            add_classification_signal(scan, "java_spring_service", 5, rel_file, "Java build file contains Spring/JAX-RS web service dependencies.")
        if any(hint in text_lower for hint in ("flyway-core", "liquibase-core", "databasechangelog")):
            add_classification_signal(scan, "database_migration_repo", 4, rel_file, "Java build file contains database migration dependency.")
        if "<packaging>jar</packaging>" in text_lower and "spring-boot-starter-web" not in text_lower:
            add_classification_signal(scan, "shared_library", 1, rel_file, "Maven package is a jar without obvious web starter evidence.")

    if lower_name in DEPLOYMENT_FILE_NAMES or path.suffix.lower() == ".tf":
        add_classification_signal(scan, "infrastructure_repo", 2, rel_file, "Deployment or infrastructure file found.")

    if lower_name in CONFIG_FILE_NAMES or lower_name.endswith((".yml", ".yaml", ".properties", ".toml")):
        add_classification_signal(scan, "config_repo", 1, rel_file, "Configuration file found.")

    if (
        path.suffix.lower() == ".sql"
        or "migration" in lower_rel
        or "migrations" in lower_rel
        or "db/changelog" in lower_rel
        or "databasechangelog" in lower_rel
    ):
        add_classification_signal(scan, "database_migration_repo", 4, rel_file, "Database schema or migration path found.")


def read_source_signal_lines(path):
    """
    Read only source lines that contain framework/routing tokens.

    The result is used for deterministic detection. It is not included as full
    source code in any output.
    """
    if is_secret_file(path):
        return []

    tokens = (
        "@RestController",
        "@Controller",
        "@RequestMapping",
        "@GetMapping",
        "@PostMapping",
        "@PutMapping",
        "@DeleteMapping",
        "@Path",
        "@GET",
        "@POST",
        "@PUT",
        "@DELETE",
        "@Scheduled",
        "org.springframework",
        "javax.ws.rs",
        "jakarta.ws.rs",
        "from fastapi",
        "import fastapi",
        "from flask",
        "import flask",
        "Flask(",
        "APIRouter",
        "@app.route",
        "@router.",
        "express",
        "fastify",
        "koa",
        "@nestjs",
        "router.",
        "app.get",
        "app.post",
        "app.put",
        "app.delete",
        "from 'react'",
        'from "react"',
        "@angular/core",
        "createApp",
        "from 'vue'",
        'from "vue"',
        "@Entity",
        "@Table",
        "@Repository",
        "CassandraRepository",
        "JpaRepository",
        "CrudRepository",
    )

    try:
        if path.stat().st_size > SOURCE_SIGNAL_MAX_SIZE:
            return []
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return []

    signal_lines = []
    for line in lines:
        if any(token in line for token in tokens):
            clean = line.strip()
            if clean:
                signal_lines.append(clean[:220])
    return signal_lines


def route_annotation_detail(line):
    """Create a short route evidence label from a source line."""
    match = re.search(r'@(GetMapping|PostMapping|PutMapping|DeleteMapping|RequestMapping|Path)\s*\(([^)]*)\)', line)
    if match:
        return f"@{match.group(1)}({match.group(2)[:80]})"

    for annotation in ("@GET", "@POST", "@PUT", "@DELETE"):
        if annotation in line:
            return annotation
    return ""


def inspect_source_for_classification(path, rel_file, scan):
    """Use safe import and annotation signals from source files."""
    suffix = path.suffix.lower()
    lower_rel = rel_file.lower()

    if suffix not in SAFE_SOURCE_EXTENSIONS:
        return
    if is_test_path(rel_file):
        return
    if is_frontend_asset_path(rel_file):
        return

    signal_lines = read_source_signal_lines(path)
    if not signal_lines:
        return

    scan["source_signal_files_scanned"] += 1
    joined = "\n".join(signal_lines).lower()

    if suffix in (".java", ".kt"):
        if "org.springframework" in joined or "@restcontroller" in joined or "@controller" in joined:
            add_classification_signal(scan, "java_spring_service", 4, rel_file, "Spring framework import or controller annotation found.")
        if "javax.ws.rs" in joined or "jakarta.ws.rs" in joined or "@path" in joined:
            add_classification_signal(scan, "java_spring_service", 3, rel_file, "JAX-RS route annotation/import found.")
        if "@scheduled" in joined:
            add_limited(scan["scheduled_jobs"], rel_file)
            add_classification_signal(scan, "java_spring_service", 1, rel_file, "Java @Scheduled method found.")
        if any(hint in joined for hint in ("@entity", "@table", "@repository", "cassandrarepository", "jparepository", "crudrepository")):
            add_limited(scan["database_objects"], rel_file)
            add_classification_signal(scan, "database_migration_repo", 1, rel_file, "Java persistence annotation/repository signal found.")
        for line in signal_lines:
            detail = route_annotation_detail(line)
            if detail:
                add_limited(scan["apis_or_routes"], f"{rel_file}: {detail}")

    if suffix == ".py":
        if any(hint in joined for hint in ("from fastapi", "import fastapi", "apirouter", "from flask", "import flask", "flask(")):
            add_classification_signal(scan, "python_api_service", 5, rel_file, "Python API framework import or app object found.")
        if "@app.route" in joined or "@router." in joined:
            add_limited(scan["apis_or_routes"], rel_file)
            add_classification_signal(scan, "python_api_service", 3, rel_file, "Python route decorator found.")

    if suffix in (".js", ".jsx", ".ts", ".tsx"):
        if any(hint in joined for hint in ("express", "fastify", "koa", "@nestjs")):
            add_classification_signal(scan, "node_api_service", 4, rel_file, "Node API framework import found.")
        if any(hint in joined for hint in ("app.get", "app.post", "app.put", "app.delete", "router.")):
            add_limited(scan["apis_or_routes"], rel_file)
            add_classification_signal(scan, "node_api_service", 3, rel_file, "Node route handler pattern found.")
        if "from 'react'" in joined or 'from "react"' in joined:
            add_classification_signal(scan, "react_app", 4, rel_file, "React import found in application source.")
        if "@angular/core" in joined:
            add_classification_signal(scan, "angular_app", 4, rel_file, "Angular import found in application source.")
        if "from 'vue'" in joined or 'from "vue"' in joined or "createapp" in joined:
            add_classification_signal(scan, "vue_app", 4, rel_file, "Vue import/createApp signal found in application source.")

    if suffix == ".vue":
        add_classification_signal(scan, "vue_app", 4, rel_file, "Vue single-file component found.")


def collect_source_name_signals(path, rel_file, scan):
    """Collect package and controller/resource names for capability matching."""
    suffix = path.suffix.lower()
    lower_name = path.name.lower()
    lower_rel = rel_file.lower()

    if suffix not in SAFE_SOURCE_EXTENSIONS:
        return
    if is_test_path(rel_file) or is_frontend_asset_path(rel_file):
        return

    if lower_rel.startswith("src/main/java/") and suffix in (".java", ".kt"):
        package_path = Path(rel_file).parent.as_posix().replace("src/main/java/", "", 1)
        package_name = package_path.replace("/", ".")
        if package_name:
            add_limited(scan["package_names"], package_name, limit=200)

    if lower_rel.startswith("src/") and suffix in (".py", ".js", ".jsx", ".ts", ".tsx"):
        package_path = Path(rel_file).parent.as_posix()
        if package_path and package_path != ".":
            add_limited(scan["package_names"], package_path, limit=200)

    if (
        lower_name.endswith(("controller.java", "controller.kt", "resource.java", "restservice.java"))
        or "/controller" in lower_rel
        or "/controllers/" in lower_rel
        or "/resource/" in lower_rel
        or "/resources/" in lower_rel
        or "/routes/" in lower_rel
    ):
        add_limited(scan["controller_names"], path.stem, limit=200)


def extract_api_markdown_routes(path, rel_file, scan):
    """Pull route headings from API Markdown docs."""
    if "api" not in path.name.lower():
        return

    text = read_small_text_file(path)
    if not text:
        return

    found = 0
    for line in text.splitlines():
        clean = line.strip("# ").strip()
        if re.match(r"^(GET|POST|PUT|PATCH|DELETE|OPTIONS|HEAD)(,\s*(GET|POST|PUT|PATCH|DELETE|OPTIONS|HEAD))*\s+/", clean):
            add_limited(scan["apis_or_routes"], clean)
            found += 1

    if found:
        add_classification_signal(scan, "java_spring_service", 2, rel_file, f"API Markdown documents {found} route heading(s).")


def extract_openapi_routes(path, rel_file, scan):
    """Pull path keys from a Swagger/OpenAPI JSON file."""
    lower_name = path.name.lower()
    if lower_name not in ("swagger.json", "openapi.json"):
        return

    text = read_small_text_file(path, max_size=1_000_000)
    if not text:
        return

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return

    paths = data.get("paths", {})
    if not isinstance(paths, dict):
        return

    count = 0
    for route, methods in paths.items():
        if not isinstance(methods, dict):
            continue
        method_names = sorted(method.upper() for method in methods if method.lower() in {"get", "post", "put", "patch", "delete"})
        if method_names:
            add_limited(scan["apis_or_routes"], f"{', '.join(method_names)} {route}")
            count += 1

    if count:
        add_classification_signal(scan, "java_spring_service", 2, rel_file, f"OpenAPI/Swagger file documents {count} route(s).")


def owners_from_codeowners(path):
    """Read owner names from a CODEOWNERS file."""
    owners = []
    text = read_small_text_file(path)
    for line in text.splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#"):
            continue
        parts = clean.split()
        for owner in parts[1:]:
            add_limited(owners, owner, limit=30)
    return owners


def infer_languages(extension_counts):
    """Infer languages from file extensions."""
    language_counts = Counter()
    for extension, count in extension_counts.items():
        language = LANGUAGE_BY_EXTENSION.get(extension)
        if language:
            language_counts[language] += count
    return [language for language, _count in language_counts.most_common()]


def text_signals(scan):
    """Collect names that are useful for classification."""
    values = []
    for key in (
        "key_directories",
        "important_files",
        "apis_or_routes",
        "scheduled_jobs",
        "ui_components",
        "configs",
        "deployment_files",
        "database_objects",
        "dependencies",
        "test_locations",
        "package_names",
        "controller_names",
    ):
        values.extend(scan.get(key, []))
    for readme in scan.get("readme_signals", []):
        values.extend(readme.get("headings", []))
        values.extend(readme.get("short_signals", []))
    return " ".join(values).lower()


def classification_score(scan, signal_key):
    """Return the score for one classification signal."""
    return scan.get("classification_signals", {}).get(signal_key, {}).get("score", 0)


def ranked_classifications(scan):
    """Return classifications sorted by score, highest first."""
    scores = []
    for signal_key, label in CLASSIFICATION_LABELS.items():
        score = classification_score(scan, signal_key)
        if score > 0:
            scores.append((signal_key, label, score))
    return sorted(scores, key=lambda item: item[2], reverse=True)


def infer_repo_type(scan):
    """Classify the repo from weighted deterministic signals."""
    source_count = scan.get("file_counts", {}).get("source_files", 0)
    backend_score = max(
        classification_score(scan, "java_spring_service"),
        classification_score(scan, "node_api_service"),
        classification_score(scan, "python_api_service"),
    )
    frontend_scores = {
        "react_app": classification_score(scan, "react_app"),
        "angular_app": classification_score(scan, "angular_app"),
        "vue_app": classification_score(scan, "vue_app"),
    }
    frontend_key, frontend_score = max(frontend_scores.items(), key=lambda item: item[1])
    infra_score = classification_score(scan, "infrastructure_repo")
    config_score = classification_score(scan, "config_repo")
    database_score = classification_score(scan, "database_migration_repo")
    shared_library_score = classification_score(scan, "shared_library")

    if infra_score >= 8 and backend_score < 5 and frontend_score < 5:
        return "infrastructure repo"
    if database_score >= 8 and backend_score < 5 and frontend_score < 5:
        return "database/migration repo"
    if config_score >= 10 and source_count <= 5 and backend_score < 5 and frontend_score < 5:
        return "config repo"
    if frontend_score >= 8 and backend_score >= 8:
        return "full-stack application"

    if classification_score(scan, "java_spring_service") >= 6:
        return "Java Spring service"
    if classification_score(scan, "node_api_service") >= 6:
        return "Node API service"
    if classification_score(scan, "python_api_service") >= 6:
        return "Python API service"
    if frontend_score >= 6:
        return CLASSIFICATION_LABELS[frontend_key]
    if shared_library_score >= 5 and backend_score < 5 and frontend_score < 5:
        return "shared library"
    if infra_score >= 5:
        return "infrastructure project"
    if database_score >= 5:
        return "database/migration repo"
    if config_score >= 6 and source_count <= 5:
        return "config repo"
    if scan.get("dependencies"):
        return "library or application"
    return "unknown"


def infer_application_role(repo_type):
    """Turn the repo type into a plain-English application role."""
    if repo_type == "full-stack application":
        return "Provides both user interface and backend behavior."
    if repo_type == "Java Spring service":
        return "Provides backend service or API behavior using Java and Spring/JAX-RS style signals."
    if repo_type == "Node API service":
        return "Provides backend API behavior using Node.js framework signals."
    if repo_type == "Python API service":
        return "Provides backend API behavior using Python framework signals."
    if repo_type in ("React frontend application", "Angular frontend application", "Vue frontend application"):
        return "Provides a user interface."
    if repo_type in ("infrastructure repo", "infrastructure project"):
        return "Defines deployment or infrastructure configuration."
    if repo_type == "config repo":
        return "Stores application or environment configuration."
    if repo_type == "shared library":
        return "Provides reusable code or package functionality for other applications."
    if repo_type == "database/migration repo":
        return "Defines database schema, persistence, or migration behavior."
    if repo_type == "library or application":
        return "Contains package/dependency evidence, but the application role is not specific yet."
    return "Role could not be determined from safe scan signals."


def business_signal_groups(scan, metadata):
    """Return named signal groups for business capability matching."""
    readme_values = []
    for readme in scan.get("readme_signals", []):
        readme_values.extend(readme.get("headings", []))
        readme_values.extend(readme.get("short_signals", []))

    return {
        "repo names": [
            metadata.get("repo_name", ""),
            metadata.get("repo_url", ""),
            metadata.get("description", ""),
            metadata.get("business_domain", ""),
        ],
        "README": readme_values,
        "route names": scan.get("apis_or_routes", []),
        "controller names": scan.get("controller_names", []),
        "package names": scan.get("package_names", []),
        "config names": scan.get("configs", []) + scan.get("important_files", []),
    }


def add_capability(capabilities, value):
    """Append a capability without creating cosmetic duplicates."""
    if not value:
        return

    normalized_value = normalize_match_text(value).replace(" ", "_")
    existing = {normalize_match_text(item).replace(" ", "_") for item in capabilities}
    if normalized_value not in existing:
        capabilities.append(value)


def analyze_business_capabilities(scan, metadata):
    """Infer business capabilities and keep concise evidence for each match."""
    capability_keywords = load_business_capability_keywords()
    signal_groups = business_signal_groups(scan, metadata)
    capabilities = []
    matched_keywords = []
    evidence = []

    business_domain = metadata.get("business_domain")
    if business_domain:
        add_capability(capabilities, business_domain)

    for capability, keywords in sorted(capability_keywords.items()):
        capability_matches = []
        for keyword in keywords:
            for source_name, values in signal_groups.items():
                if keyword_matches_values(keyword, values):
                    capability_matches.append((keyword, source_name))
                    break

        if not capability_matches:
            continue

        add_capability(capabilities, capability)
        for keyword, _source_name in capability_matches:
            add_limited(matched_keywords, keyword, limit=150)

        first_keyword, first_source = capability_matches[0]
        evidence.append(
            {
                "type": "business_capability",
                "path": first_source,
                "detail": f"Matched {capability} using keyword '{first_keyword}'.",
            }
        )

    return capabilities, matched_keywords, evidence


def infer_external_integrations(scan):
    """Infer external integrations from dependency and file-name hints."""
    signals = text_signals(scan)
    integrations = []
    for integration, hints in INTEGRATION_HINTS.items():
        if any(hint.lower() in signals for hint in hints):
            integrations.append(integration)
    return sorted(set(integrations))


def confidence_for_scan(scan, metadata):
    """Create a confidence score from evidence strength and specificity."""
    score = 0.10

    if metadata.get("description"):
        score += 0.05
    if metadata.get("primary_language") or metadata.get("languages"):
        score += 0.05
    if scan.get("scan_available"):
        score += 0.15
    if scan.get("dependencies"):
        score += 0.10
    if scan.get("readme_signals"):
        score += 0.05
    if scan.get("key_directories"):
        score += 0.05
    if scan.get("test_locations"):
        score += 0.05
    if scan.get("apis_or_routes") or scan.get("ui_components"):
        score += 0.10
    if scan.get("deployment_files"):
        score += 0.05

    ranked = ranked_classifications(scan)
    top_score = ranked[0][2] if ranked else 0
    second_score = ranked[1][2] if len(ranked) > 1 else 0

    if top_score >= 14:
        score += 0.25
    elif top_score >= 8:
        score += 0.18
    elif top_score >= 4:
        score += 0.10
    elif top_score > 0:
        score += 0.05

    if top_score and top_score - second_score >= 4:
        score += 0.05
    elif top_score and top_score - second_score <= 1:
        score -= 0.05

    if scan.get("source_signal_files_scanned", 0) > 0:
        score += 0.10

    if scan.get("repo_type") == "unknown":
        score = min(score, 0.40)
    elif top_score < 4:
        score = min(score, 0.55)

    score = min(score, 0.95)
    score = max(score, 0.05)
    if score >= 0.75:
        level = "high"
    elif score >= 0.45:
        level = "medium"
    else:
        level = "low"

    if ranked:
        reason = (
            f"Confidence is based on weighted deterministic evidence. "
            f"Top classification signal: {ranked[0][1]} with score {top_score}."
        )
    else:
        reason = "Confidence is low because no strong deterministic classification signal was found."

    return {
        "level": level,
        "score": round(score, 2),
        "reason": reason,
    }


def add_classification_evidence_to_scan(scan):
    """Copy the strongest classification signals into the public evidence list."""
    for _signal_key, label, _score in ranked_classifications(scan)[:4]:
        signal = scan.get("classification_signals", {}).get(_signal_key, {})
        for item in signal.get("evidence", [])[:3]:
            scan["evidence"].append(
                {
                    "type": "classification",
                    "path": item.get("path", ""),
                    "detail": f"{label}: {item.get('detail', '')}",
                }
            )


def scan_repo(repo_path, metadata):
    """Scan one repository folder without reading normal source code."""
    scan = {
        "repo_name": metadata.get("repo_name", repo_path.name),
        "repo_url": metadata.get("repo_url", ""),
        "local_path": str(repo_path),
        "scan_available": True,
        "scan_policy": {
            "secret_files_skipped": True,
            "source_files_sampled_for_framework_signals": True,
            "full_source_code_sent_to_ai": False,
            "ai_model_called": False,
        },
        "key_directories": [],
        "important_files": [],
        "apis_or_routes": [],
        "scheduled_jobs": [],
        "ui_components": [],
        "configs": [],
        "deployment_files": [],
        "database_objects": [],
        "dependencies": [],
        "test_locations": [],
        "owners": [],
        "requirement_keywords": [],
        "readme_signals": [],
        "package_names": [],
        "controller_names": [],
        "skipped_sensitive_files": [],
        "languages_inferred_from_extensions": [],
        "classification_signals": {},
        "source_signal_files_scanned": 0,
        "file_counts": {},
        "evidence": [],
    }

    extension_counts = Counter()
    top_directory_counts = Counter()
    file_counts = Counter()

    for current_root, directory_names, file_names in os.walk(repo_path):
        current_path = Path(current_root)

        directory_names[:] = [name for name in directory_names if not should_skip_directory(name)]

        rel_dir = "." if current_path == repo_path else relative_path(current_path, repo_path)
        if rel_dir != ".":
            top_part = rel_dir.split("/", 1)[0]
            top_directory_counts[top_part] += 1

            lower_dir = rel_dir.lower()
            dir_parts = set(lower_dir.split("/"))
            is_test_dir = is_test_path(rel_dir)

            if not is_test_dir and dir_parts.intersection({"api", "apis", "route", "routes", "controller", "controllers", "resource", "resources"}):
                add_limited(scan["apis_or_routes"], rel_dir)
            if not is_test_dir and dir_parts.intersection({"job", "jobs", "cron", "scheduler", "schedulers", "dag", "dags", "worker", "workers"}):
                add_limited(scan["scheduled_jobs"], rel_dir)
            if not is_test_dir and dir_parts.intersection({"component", "components", "page", "pages", "view", "views", "screen", "screens"}):
                add_limited(scan["ui_components"], rel_dir)
            if not is_test_dir and dir_parts.intersection({"migration", "migrations", "schema", "schemas", "entity", "entities", "database", "repository", "repositories", "dao"}):
                add_limited(scan["database_objects"], rel_dir)
                add_classification_signal(scan, "database_migration_repo", 2, rel_dir, "Database/persistence directory found.")
            if "test" in lower_dir or "spec" in lower_dir:
                add_limited(scan["test_locations"], rel_dir)
            if dir_parts.intersection({"terraform", "helm", "charts", "k8s", "kubernetes", ".github"}):
                add_classification_signal(scan, "infrastructure_repo", 2, rel_dir, "Infrastructure/deployment directory found.")
            if dir_parts.intersection({"config", "configs", "configuration", "configrole", "playbook", "playbooks"}):
                add_classification_signal(scan, "config_repo", 2, rel_dir, "Configuration-focused directory found.")

        for file_name in file_names:
            file_path = current_path / file_name
            rel_file = relative_path(file_path, repo_path)
            lower_name = file_name.lower()
            lower_rel = rel_file.lower()
            is_test_file = is_test_path(rel_file)

            if is_secret_file(file_path):
                add_limited(scan["skipped_sensitive_files"], rel_file, limit=100)
                continue

            file_counts["total_files"] += 1
            extension_counts[file_path.suffix.lower()] += 1
            if file_path.suffix.lower() in SAFE_SOURCE_EXTENSIONS and not is_frontend_asset_path(rel_file):
                file_counts["source_files"] += 1
            if file_path.suffix.lower() == ".tf":
                file_counts["terraform_files"] += 1

            if lower_name in IMPORTANT_FILE_NAMES:
                add_limited(scan["important_files"], rel_file)

            if lower_name in DEPLOYMENT_FILE_NAMES or file_path.suffix.lower() == ".tf":
                add_limited(scan["deployment_files"], rel_file)

            if (
                lower_name in CONFIG_FILE_NAMES
                or lower_name in PACKAGE_FILES
                or lower_name in DEPLOYMENT_FILE_NAMES
                or lower_name.endswith((".yml", ".yaml", ".toml", ".properties"))
                or (lower_name.endswith(".json") and not is_test_file and not is_frontend_asset_path(rel_file))
            ):
                add_limited(scan["configs"], rel_file)

            if lower_name in PACKAGE_FILES:
                add_limited(scan["configs"], rel_file)
                for dependency in dependencies_from_file(file_path):
                    add_limited(scan["dependencies"], dependency, limit=200)

            if (
                lower_name in PACKAGE_FILES
                or lower_name in CONFIG_FILE_NAMES
                or lower_name in DEPLOYMENT_FILE_NAMES
                or file_path.suffix.lower() in (".tf", ".sql")
            ):
                inspect_manifest_for_classification(file_path, rel_file, scan)

            if lower_name in README_NAMES:
                readme_text = read_small_text_file(file_path)
                signals = extract_readme_signals(readme_text)
                signals["path"] = rel_file
                scan["readme_signals"].append(signals)
                scan["evidence"].append(
                    {
                        "type": "readme",
                        "path": rel_file,
                        "detail": "README headings and short descriptive lines were used.",
                    }
                )

            if lower_name == "codeowners":
                for owner in owners_from_codeowners(file_path):
                    add_limited(scan["owners"], owner)

            if lower_name.endswith((".md", ".markdown")):
                extract_api_markdown_routes(file_path, rel_file, scan)
            if lower_name in ("swagger.json", "openapi.json"):
                extract_openapi_routes(file_path, rel_file, scan)

            collect_source_name_signals(file_path, rel_file, scan)
            inspect_source_for_classification(file_path, rel_file, scan)

            if not is_test_file and (
                lower_name.endswith(("controller.java", "resource.java", "restservice.java"))
                or any(hint in lower_rel for hint in ("/routes/", "/controllers/", "/resource/", "/resources/"))
            ):
                add_limited(scan["apis_or_routes"], rel_file)
            if not is_test_file and path_has_word(lower_rel, {"cron", "job", "jobs", "scheduler", "schedulers", "dag", "dags", "worker", "workers"}):
                add_limited(scan["scheduled_jobs"], rel_file)
            if not is_test_file and any(hint in lower_rel for hint in ("component", "page", "view", "screen")) and file_path.suffix.lower() in (
                ".js",
                ".jsx",
                ".ts",
                ".tsx",
                ".vue",
                ".svelte",
            ):
                add_limited(scan["ui_components"], rel_file)
            if not is_test_file and (
                path_has_word(lower_rel, {"migration", "migrations", "schema", "schemas", "entity", "entities", "database", "repository", "repositories", "dao"})
                or lower_name.endswith(".sql")
            ):
                add_limited(scan["database_objects"], rel_file)
            if "test" in lower_rel or "spec" in lower_rel:
                add_limited(scan["test_locations"], rel_file)

    for directory, _count in top_directory_counts.most_common(30):
        add_limited(scan["key_directories"], directory)

    if file_counts["source_files"] == 0 and len(scan["configs"]) >= 5:
        add_classification_signal(scan, "config_repo", 4, "repository structure", "Config files exist without application source files.")
    if file_counts["terraform_files"] > 0:
        add_classification_signal(scan, "infrastructure_repo", 4, "Terraform files", "Terraform file(s) found.")

    scan["file_counts"] = dict(file_counts)
    scan["languages_inferred_from_extensions"] = infer_languages(extension_counts)
    scan["repo_type"] = infer_repo_type(scan)
    scan["application_role"] = infer_application_role(scan["repo_type"])
    business_capabilities, matched_business_keywords, business_evidence = analyze_business_capabilities(scan, metadata)
    scan["business_capabilities"] = business_capabilities
    scan["requirement_keywords"] = matched_business_keywords
    scan["external_integrations"] = infer_external_integrations(scan)
    add_classification_evidence_to_scan(scan)
    scan["evidence"].extend(business_evidence[:20])

    if scan["dependencies"]:
        scan["evidence"].append(
            {
                "type": "dependencies",
                "path": "dependency manifests",
                "detail": f"Found {len(scan['dependencies'])} dependency name(s).",
            }
        )

    if scan["skipped_sensitive_files"]:
        scan["evidence"].append(
            {
                "type": "safety",
                "path": "secret/environment patterns",
                "detail": f"Skipped {len(scan['skipped_sensitive_files'])} sensitive-looking file(s).",
            }
        )

    scan["confidence"] = confidence_for_scan(scan, metadata)
    return scan


def empty_scan(metadata, message):
    """Create a scan file even when no local repo is available."""
    return {
        "repo_name": metadata.get("repo_name", "repo"),
        "repo_url": metadata.get("repo_url", ""),
        "local_path": "",
        "scan_available": False,
        "scan_policy": {
            "secret_files_skipped": True,
            "normal_source_files_read": False,
            "ai_model_called": False,
        },
        "key_directories": [],
        "important_files": [],
        "apis_or_routes": [],
        "scheduled_jobs": [],
        "ui_components": [],
        "configs": [],
        "database_objects": [],
        "external_integrations": [],
        "dependencies": [],
        "test_locations": [],
        "owners": [],
        "repo_type": "unknown",
        "business_capabilities": [metadata.get("business_domain")] if metadata.get("business_domain") else [],
        "application_role": "No local repository was available to scan.",
        "requirement_keywords": [],
        "readme_signals": [],
        "package_names": [],
        "controller_names": [],
        "skipped_sensitive_files": [],
        "languages_inferred_from_extensions": [],
        "confidence": {
            "level": "low",
            "score": 0.2,
            "reason": "Only CSV/GitHub metadata was available; no local repository was scanned.",
        },
        "evidence": [
            {
                "type": "scan_status",
                "path": "",
                "detail": message,
            }
        ],
    }


def main():
    SCANS_DIR.mkdir(parents=True, exist_ok=True)

    repos = load_json(METADATA_DIR / "repos.json", [])
    if not repos:
        raise FileNotFoundError("Run scripts/01_collect_repo_metadata.py first.")

    for metadata in repos:
        repo_name = safe_filename(metadata.get("repo_name", "repo"))
        local_info = load_json(METADATA_DIR / f"{repo_name}.local.json", {})
        local_path_value = local_info.get("local_path", "")
        local_path = Path(local_path_value) if local_path_value else None

        if local_path and local_path.exists() and local_path.is_dir():
            scan = scan_repo(local_path, metadata)
        else:
            message = local_info.get("message") or "No local repository folder found."
            scan = empty_scan(metadata, message)

        output_path = SCANS_DIR / f"{repo_name}.scan.json"
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(scan, file, indent=2, sort_keys=True)

        print(f"Wrote scan: {output_path}")


if __name__ == "__main__":
    main()
