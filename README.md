# Claude Coworker Open-Source Template

A ready-to-use GitHub repository template for open-source Python projects with:

- contributor-friendly documentation
- issue and pull request templates
- CI/CD for linting and testing
- Claude as an AI coworker for code review and issue/PR help
- safe defaults for open-source repositories

> Replace this README content with your real project description after creating your repo.

## What Claude can do in this repo

Claude is configured as an AI coding coworker through GitHub Actions.

Maintainers can comment in an issue or pull request:

```text
@claude please review this PR and suggest improvements
```

or:

```text
@claude please implement this issue in a small pull request
```

Claude will follow the rules in [`CLAUDE.md`](./CLAUDE.md) and the review policy in [`REVIEW.md`](./REVIEW.md).

## Repository structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       ├── ci.yml
│       ├── claude.yml
│       └── claude-pr-review.yml
├── docs/
│   └── SETUP_CLAUDE.md
├── examples/
│   └── demo.py
├── src/
│   └── claude_coworker_template/
├── tests/
├── CLAUDE.md
├── REVIEW.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── pyproject.toml
└── README.md
```

## Quick start locally

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
ruff check .
```

## Create a new GitHub repo from this template

Option A: create manually on GitHub, then push:

```bash
git init
git add .
git commit -m "Initial open-source template with Claude coworker workflow"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

Option B: use GitHub CLI:

```bash
gh repo create YOUR_USERNAME/YOUR_REPO --public --source=. --remote=origin --push
```

## Required GitHub secret

Add this repository secret:

```text
ANTHROPIC_API_KEY
```

You can add it in GitHub:

```text
Repo → Settings → Secrets and variables → Actions → New repository secret
```

or with GitHub CLI:

```bash
gh secret set ANTHROPIC_API_KEY
```

See [`docs/SETUP_CLAUDE.md`](./docs/SETUP_CLAUDE.md) for the full Claude setup.

## CI/CD

The CI workflow runs on every pull request and push to `main`:

```bash
ruff check .
pytest
```

You can add more checks later, for example `mypy`, `build`, `coverage`, or package publishing.

## Contributing

Contributions are welcome. Please read [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a pull request.

Good first contribution ideas:

- improve the README
- add examples
- add tests
- fix small bugs
- improve documentation

## AI-assisted contributions

AI-assisted changes are allowed, but every AI-generated contribution must be reviewed by a human maintainer before merging.

Recommended disclosure in PRs:

```text
This PR was AI-assisted using Claude. I have reviewed and tested the changes.
```

## License

This project is licensed under the MIT License. See [`LICENSE`](./LICENSE).
