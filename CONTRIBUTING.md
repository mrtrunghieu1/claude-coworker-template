# Contributing Guide

Thank you for your interest in contributing.

## Ways to contribute

You can help by:

- fixing bugs
- improving documentation
- adding examples
- adding tests
- improving code quality
- reporting issues clearly

## Development setup

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Run checks

```bash
ruff check .
pytest
```

## Contribution workflow

1. Fork the repository.
2. Create a branch:

```bash
git checkout -b fix-short-description
```

3. Make your changes.
4. Add or update tests.
5. Run checks.
6. Commit with a clear message.
7. Open a pull request.

## Pull request checklist

Before opening a PR, make sure:

- [ ] the code runs locally
- [ ] tests pass
- [ ] linting passes
- [ ] docs are updated if needed
- [ ] the PR description explains the change

## AI-assisted contributions

AI tools such as Claude may be used, but contributors are responsible for reviewing and testing their changes.

Please disclose AI assistance in the PR description when significant parts of the PR were generated or edited by AI.

Example:

```text
This PR was AI-assisted using Claude. I reviewed and tested the final changes.
```

## Maintainer review

All pull requests require human maintainer review before merging.
