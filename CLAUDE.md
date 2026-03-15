# CLAUDE.md — Python Development Standards

This guide establishes coding standards for Python 3.14 projects created from this
reference template. Follow these standards consistently across all repositories derived
from this template.

## Key Standards Summary

**Python Version**: Target 3.14+ with native syntax (no `__future__` imports needed).

**Project Structure**: Mandatory src-layout with `src/<package_name>/` for code and
`tests/` mirroring the structure. Never create `setup.py`.

**Dependency Management**: Use `uv` as primary tool; fallback to `pip` + `venv`.
Always commit `uv.lock`; generate `requirements.txt` via `uv export`.

**Code Style**: 100-character lines, double quotes, trailing commas required,
f-strings preferred. Run `ruff format` and `ruff check` before commits.

**Type Annotations**: All public APIs fully annotated. Use built-in generics
(`list[str]`, `dict[str, int]`), never import `List`, `Dict`, `Optional` from typing.
Enable mypy strict mode.

**Testing**: Minimum 80% coverage via pytest with branch coverage enabled. Split tests
into `unit/` and `integration/` directories. Use fixtures, never bare `try/except` in tests.

**Documentation**: Google-style docstrings for all public symbols. Every module starts
with a docstring. Examples must be doctest-runnable.

**Logging**: Use shared `common.ecs_logging.get_logger()` exclusively—never
`logging.getLogger()` directly. All logs must follow Elasticsearch Common Schema format.
Never log secrets.

**APM Instrumentation**: Decorate every public function with `@elasticapm.capture_span()`.
Create transactions only at top-level entry points. Call `apm.capture_exception()` in
every `except` block.

**Configuration**: Load all secrets via environment variables through `pydantic-settings`.
Provide `.env.example`; never commit `.env`.

**Security**: Validate all external input through Pydantic models. Use parameterized
queries, never shell=True. Compare secrets with `hmac.compare_digest()`.
Audit dependencies with pip-audit.

**Data Validation**: Pydantic v2 is mandatory across trust boundaries. Always set
`strict=True` and `frozen=True` for value objects.

**Git Conventions**: Follow Conventional Commits. Feature branches must start with
`claude/`. Always reference issues. Push requires matching session ID in branch name.

**CI Checks**: Mypy strict, pytest with coverage ≥80%, ruff format/check all pass,
requirements files match lock.

---

## Project Layout

```
<repo-root>/
├── .devcontainer/
│   ├── devcontainer.json   # VS Code dev container configuration
│   └── Dockerfile          # Python 3.14-slim with uv, git, build tools
├── src/
│   └── <package_name>/     # Replace with your actual package name
│       ├── __init__.py
│       └── ...
├── tests/
│   ├── __init__.py
│   ├── conftest.py         # Shared pytest fixtures
│   ├── unit/               # Fast, isolated tests
│   │   └── __init__.py
│   └── integration/        # Tests requiring external dependencies
│       └── __init__.py
├── .env.example            # Template for required environment variables
├── .gitignore
├── CLAUDE.md               # This file
├── pyproject.toml          # Project metadata, dependencies, and tool config
├── README.md
└── uv.lock                 # Committed lock file
```

---

## Setting Up a New Project from This Template

1. Clone or fork this repository.
2. Rename `src/your_package/` to your actual package name.
3. Update `pyproject.toml`: set `name`, `description`, and adjust dependencies.
4. Copy `.env.example` to `.env` and fill in real values (never commit `.env`).
5. Run `uv sync --all-groups` to install all dependencies.
6. Verify setup: `uv run pytest` and `uv run mypy src/`.

---

## Dependency Management

```bash
# Install all dependencies (including dev groups)
uv sync --all-groups

# Add a runtime dependency
uv add <package>

# Add a dev-only dependency
uv add --group dev <package>

# Export requirements.txt from the lock file
uv export --no-hashes > requirements.txt

# Audit dependencies for known vulnerabilities
uv run pip-audit
```

---

## Code Quality Commands

```bash
# Format code
uv run ruff format .

# Lint code
uv run ruff check .

# Type check (strict mode)
uv run mypy src/

# Run tests with coverage
uv run pytest --cov=src --cov-branch --cov-report=term-missing

# Run all checks (use before committing)
uv run ruff format . && uv run ruff check . && uv run mypy src/ && uv run pytest --cov=src --cov-branch
```

---

## Code Style Rules

### Formatting

- **Line length**: 100 characters (configured in `pyproject.toml`)
- **Quotes**: Double quotes (`"`) everywhere
- **Trailing commas**: Required in multi-line collections and function signatures
- **Indentation**: 4 spaces, never tabs

### Type Annotations

```python
# CORRECT — built-in generics (Python 3.9+, required for 3.14)
def process(items: list[str]) -> dict[str, int]: ...
def get(key: str) -> str | None: ...

# WRONG — legacy typing imports
from typing import List, Dict, Optional  # Never do this
def process(items: List[str]) -> Dict[str, int]: ...
```

### Docstrings

Every public module, class, and function requires a Google-style docstring:

```python
def fetch_data(url: str, timeout: int = 30) -> bytes:
    """Fetch raw bytes from the given URL.

    Args:
        url: The fully-qualified URL to fetch.
        timeout: Request timeout in seconds.

    Returns:
        Raw response body as bytes.

    Raises:
        ValueError: If the URL scheme is not https.
        httpx.HTTPError: On network or HTTP errors.

    Example:
        >>> data = fetch_data("https://example.com/api")
        >>> len(data) > 0
        True
    """
```

### Pydantic Models

```python
from pydantic import BaseModel

class UserInput(BaseModel):
    model_config = {"strict": True, "frozen": True}

    name: str
    age: int
```

---

## Logging Standards

```python
# CORRECT — use shared ECS logger
from common.ecs_logging import get_logger

logger = get_logger(__name__)
logger.info("Processing item", extra={"item_id": item_id})

# WRONG — never use the standard library logger directly
import logging
logger = logging.getLogger(__name__)  # Forbidden
```

---

## APM Instrumentation

```python
import elasticapm

@elasticapm.capture_span()
def my_function(data: str) -> str:
    """All public functions must be decorated."""
    try:
        return process(data)
    except Exception:
        apm = elasticapm.get_client()
        apm.capture_exception()
        raise
```

---

## Testing Standards

```python
# tests/unit/test_example.py
"""Unit tests for the example module."""
import pytest
from your_package.example import compute


@pytest.fixture
def sample_input() -> dict[str, int]:
    return {"a": 1, "b": 2}


def test_compute_returns_expected(sample_input: dict[str, int]) -> None:
    result = compute(sample_input)
    assert result == 3
```

- Never use bare `try/except` in tests — let pytest catch exceptions
- Each test function tests exactly one behaviour
- Use descriptive names: `test_<function>_<scenario>_<expected_outcome>`

---

## Security Checklist

- [ ] All external input validated through Pydantic models
- [ ] No SQL constructed via string concatenation
- [ ] `shell=True` never used in subprocess calls
- [ ] Secrets compared with `hmac.compare_digest()`
- [ ] `.env` is in `.gitignore`
- [ ] `pip-audit` passes with no critical vulnerabilities
- [ ] No `pickle` used with untrusted data

---

## Critical "Must NOT" Rules

Claude must not:
- Add `# type: ignore` without a comment explaining why
- Use deprecated typing imports (`List`, `Dict`, `Optional`, `Tuple`, etc.)
- Call `logging.getLogger()` directly — use `common.ecs_logging.get_logger()`
- Log secrets or PII in any form
- Write functions longer than 40 lines
- Catch exceptions without APM capture
- Construct SQL queries by string concatenation
- Use `pickle` for untrusted data
- Perform I/O in `__init__` methods
- Allow circular imports
- Commit `.env` files or credentials
- Use `shell=True` in subprocess calls
