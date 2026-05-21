# Claude Review Policy

Use this file to guide Claude's automated pull request reviews.

## Review scope

Claude should review pull requests for:

- logic errors
- edge cases
- security vulnerabilities
- broken tests or missing tests
- backwards-incompatible changes
- unclear documentation
- unnecessary dependencies
- maintainability problems

## Severity levels

Use these categories in comments:

- **Important**: likely bug, security issue, broken test, or regression. Should be fixed before merge.
- **Suggestion**: improves quality but does not block merge.
- **Nit**: minor readability or style point. Avoid too many nits.

## Project-specific checklist

For Python changes, check:

- Does the code work on Python 3.10+?
- Are public functions typed?
- Are edge cases tested?
- Does the change avoid global mutable state unless justified?
- Does it avoid hidden network calls in tests?
- Does it avoid writing files outside temporary directories in tests?

## Documentation checklist

For user-facing changes, check:

- README or docs updated.
- Example usage still works.
- Error messages are understandable.

## Security checklist

Flag any PR that:

- logs secrets or tokens
- adds unsafe shell execution
- downloads and executes remote scripts
- weakens GitHub Actions permissions
- uses `pull_request_target` unsafely
- accepts untrusted input without validation

## Review tone

Be direct, helpful, and concise. Explain the risk and suggest a concrete fix.
