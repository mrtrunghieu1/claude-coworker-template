#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./scripts/bootstrap_github_repo.sh YOUR_USERNAME/YOUR_REPO
#
# Requirements:
#   - git
#   - GitHub CLI: gh auth login
#   - ANTHROPIC_API_KEY available in your shell if you want to set the secret automatically

REPO_FULL_NAME="${1:-}"

if [[ -z "$REPO_FULL_NAME" ]]; then
  echo "Usage: $0 YOUR_USERNAME/YOUR_REPO"
  exit 1
fi

git init
git add .
git commit -m "Initial open-source template with Claude coworker workflow"
git branch -M main

gh repo create "$REPO_FULL_NAME" --public --source=. --remote=origin --push

if [[ -n "${ANTHROPIC_API_KEY:-}" ]]; then
  gh secret set ANTHROPIC_API_KEY --body "$ANTHROPIC_API_KEY"
  echo "ANTHROPIC_API_KEY secret added."
else
  echo "ANTHROPIC_API_KEY environment variable not found. Add it manually in GitHub repository settings."
fi

echo "Done. Next: configure branch protection for main in GitHub settings."
