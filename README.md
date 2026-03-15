# PythonRefRepo

Reference template for Python 3.14 projects. Clone this repository as the starting point for
new Python services and applications.

## Quick Start

### Using the Dev Container (recommended)

1. Open the repository in VS Code.
2. When prompted, click **Reopen in Container** (requires the Dev Containers extension).
3. The container will build and run `uv sync --all-groups` automatically.
4. You're ready to develop.

### Local Setup

```bash
# Install uv (https://docs.astral.sh/uv/)
curl -Ls https://astral.sh/uv/install.sh | sh

# Create virtual environment and install dependencies
uv sync --all-groups

# Activate the virtual environment
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate      # Windows
```

## Creating a New Project from This Template

1. Fork or use this repository as a template.
2. Rename `src/your_package/` to your actual package name.
3. Update `pyproject.toml`: change `name`, `description`, authors, and the `[tool.hatch.build.targets.wheel] packages` entry.
4. Copy `.env.example` → `.env` and fill in real values.
5. Run `uv sync --all-groups` to install dependencies.
6. Verify: `uv run pytest` and `uv run mypy src/`.

## Project Structure

```
.
├── .devcontainer/          # VS Code Dev Container configuration
│   ├── devcontainer.json
│   └── Dockerfile
├── src/
│   └── your_package/       # Rename to your package name
│       └── __init__.py
├── tests/
│   ├── conftest.py
│   ├── unit/
│   └── integration/
├── .env.example            # Required environment variables (template)
├── .gitignore
├── CLAUDE.md               # Development standards and conventions
├── pyproject.toml          # Project metadata and tool configuration
└── uv.lock                 # Pinned dependency versions (committed)
```

## Common Commands

```bash
# Run tests with coverage
uv run pytest --cov=src --cov-branch --cov-report=term-missing

# Type check
uv run mypy src/

# Format code
uv run ruff format .

# Lint code
uv run ruff check .

# Security audit
uv run pip-audit

# All checks in one shot
uv run ruff format . && uv run ruff check . && uv run mypy src/ && uv run pytest --cov=src --cov-branch
```

## Standards

See [CLAUDE.md](CLAUDE.md) for the full development standards, including code style,
type annotation rules, testing requirements, logging, and security guidelines.
