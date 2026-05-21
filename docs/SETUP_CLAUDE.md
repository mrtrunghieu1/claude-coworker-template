# Setup Claude as a GitHub coworker

This repository includes two Claude workflows:

1. `.github/workflows/claude.yml`
   - Maintainer-triggered Claude assistant.
   - Runs when a maintainer comments `@claude` in an issue or PR.
   - Can answer questions, review code, or create changes depending on permissions.

2. `.github/workflows/claude-pr-review.yml`
   - Automatic PR review for branches inside the same repository.
   - Fork PRs are skipped by default for safety because repository secrets are not exposed to untrusted forks.

## 1. Install Claude GitHub integration

Recommended direct API setup:

```bash
claude
/install-github-app
```

You need repository admin permission.

Manual setup:

1. Install the Claude GitHub App for your repository.
2. Add a repository secret called `ANTHROPIC_API_KEY`.
3. Keep the workflow files in `.github/workflows/`.

## 2. Add the API key as a GitHub secret

GitHub UI:

```text
Repository → Settings → Secrets and variables → Actions → New repository secret
```

Secret name:

```text
ANTHROPIC_API_KEY
```

GitHub CLI:

```bash
gh secret set ANTHROPIC_API_KEY
```

## 3. Test Claude in an issue

Create a new issue and comment:

```text
@claude please summarise the repository structure and suggest 3 good first issues.
```

## 4. Test Claude in a pull request

Open a small PR and comment:

```text
@claude please review this PR for bugs, missing tests, and documentation gaps.
```

## 5. Ask Claude to implement an issue

Create a clear issue, then comment:

```text
@claude please implement this issue in a small PR. Add tests and update docs if needed.
```

## Security notes

- Do not use `pull_request_target` unless you fully understand the security risk.
- Do not expose `ANTHROPIC_API_KEY` to workflows triggered by untrusted forks.
- Keep Claude-triggered workflows limited to maintainers/collaborators.
- Require human review before merging Claude-generated changes.
- Keep branch protection enabled on `main`.

## Recommended GitHub branch protection

For `main`, enable:

- Require pull request before merging.
- Require approvals.
- Require status checks to pass.
- Require `CI / test` status check.
- Restrict force pushes.
- Do not allow direct pushes to `main`.
