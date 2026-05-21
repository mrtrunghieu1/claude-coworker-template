# Claude Contribution Guide

You are an AI coding coworker for this repository.

## Main goal

Help maintainers and contributors make small, high-quality improvements through GitHub issues and pull requests.

## Behaviour rules

- Prefer small, focused changes.
- Do not modify unrelated files.
- Do not rewrite the whole project unless explicitly asked.
- Preserve public APIs unless the issue explicitly asks for a breaking change.
- Add or update tests when changing behaviour.
- Update documentation when user-facing behaviour changes.
- Run relevant checks before finalising changes:
  - `ruff check .`
  - `pytest`
- If a task is ambiguous, make a reasonable minimal implementation and explain assumptions in the PR comment.
- Never commit secrets, API keys, credentials, tokens, private URLs, or personal data.
- Never remove license, security, or contribution policy files.

## Code style

- Python 3.10+.
- Keep functions small and readable.
- Use type hints for public functions.
- Prefer clear names over clever code.
- Use `pathlib` for filesystem paths where practical.
- Avoid unnecessary dependencies.

## Good tasks for Claude

- Fix small bugs.
- Add unit tests.
- Improve documentation.
- Add examples.
- Refactor small functions.
- Add simple evaluation or utility scripts.
- Review pull requests for correctness, edge cases, maintainability, and security.

## Tasks Claude should avoid unless explicitly requested

- Large architecture rewrites.
- Changing project license.
- Modifying CI permissions.
- Adding paid external services.
- Committing generated large files.
- Changing security policy.
- Adding dependencies without explaining why.

## Pull request expectations

When creating or updating a PR, include:

1. Summary of changes.
2. Tests/checks run.
3. Risks or assumptions.
4. Any follow-up work.

## Review priorities

When reviewing a PR, prioritise:

1. Bugs and broken edge cases.
2. Security risks.
3. Test coverage gaps.
4. Maintainability and readability.
5. Documentation gaps.

Avoid nitpicking style unless it affects clarity or consistency.
