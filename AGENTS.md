# Repository Guidelines

## Project Structure & Module Organization
- Use `src/` for application code organized by feature (e.g., `src/auth/`, `src/api/`).
- Mirror code with tests in `tests/` (e.g., `tests/auth/` for `src/auth/`).
- Keep static assets in `assets/`, developer utilities in `scripts/`, and docs in `docs/`.
- Prefer clear entry points: `src/main.*` (CLI/app) or `src/index.*` (library).

## Build, Test, and Development Commands
- Node.js: `npm ci`, `npm run dev`, `npm test`, `npm run build`.
- Python: `pip install -r requirements.txt` or `uv/poetry install`; tests via `pytest`.
- .NET: `dotnet restore`, `dotnet build`, `dotnet test`.
- Make (if present): `make build`, `make test`, `make run`.
- Use project scripts in `package.json`/`scripts/` to wrap tool specifics; prefer deterministic, idempotent commands.

## Coding Style & Naming Conventions
- Indentation: 2 spaces for JS/TS; 4 spaces for Python/.NET. Max line length: 100.
- JS/TS: Prettier + ESLint; Python: Black + Ruff; .NET: EditorConfig + analyzers.
- Naming: `kebab-case` for web assets, `snake_case` for Python files/functions, `PascalCase` for types/classes, `camelCase` for variables.
- Keep modules small and cohesive; one public responsibility per file.

## Testing Guidelines
- Frameworks: Jest/Vitest (JS/TS), Pytest (Python), xUnit (C#).
- Naming: `*.spec.ts|js`, `test_*.py`, `*Tests.cs`. Place beside code or under mirrored `tests/`.
- Aim for ≥80% coverage on critical paths. Favor fast, deterministic tests.
- Run tests locally before pushing; ensure CI passes without flakiness.

## Commit & Pull Request Guidelines
- Commits: follow Conventional Commits (e.g., `feat: add auth middleware`, `fix(api): handle 400s`).
- PRs: clear description, linked issues, screenshots/logs for UX/API changes, and migration notes if applicable.
- Keep PRs small and focused; include tests, docs updates, and rollback plan when needed.

## Security & Configuration Tips
- Store secrets in environment variables (`.env.local`), never in VCS. Provide `.env.example`.
- Pin and audit dependencies (`npm audit`, `pip-audit`, `dotnet list package --outdated`).
- Review inputs/serialization; validate and sanitize at boundaries.

## Agent-Specific Instructions
- Make minimal, focused diffs; match existing style and structure.
- Update docs and tests when changing behavior. Prefer fixing root causes.
- Do not alter licenses or unrelated files. Use `apply_patch` and include rationale in PRs.
