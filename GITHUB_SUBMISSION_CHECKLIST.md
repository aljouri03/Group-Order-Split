# GitHub submission checklist

1. Keep one team repository and add all four GitHub accounts as collaborators with suitable write access.
2. Each member completes her assigned contribution on her own branch and uses her own GitHub account.
3. Each member opens a pull request that accurately describes the actual changes and links the relevant issue.
4. A teammate reviews each pull request before it is merged when a reviewer is available. Never claim a review or approval that did not happen.
5. Run the full test suite from the repository root using `python -m pytest -v` and record the actual result.
6. Confirm README, team roles, and project documentation match the final implementation.
7. Publish release `v1.0.0` from `main` only after the remaining team work is complete and tests pass.
8. Add the actual GitHub repository URL to the course workbook and submit the workbook plus repository link by 24-12-2026.

Note: The original order-status threshold scenario is documented in `BUG_ISSUE.md`. The main branch already contains the correct `MIN_ORDER_SAR` comparison; do not claim a new code fix for that scenario. Salma's PR #5 is documentation-only and is not required for the implementation.
