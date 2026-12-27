# Software Developer — historical bug verification

Related: #10, #5, #8, #11, #7.

## Findings — two distinct historical artifacts

- **Original student starter ZIP:** According to the reviewer's inspection of the ZIP, its `rules.py` contained `if total_sar < MIN_PEOPLE:`. This is the original production bug recorded in issue #10. With `MIN_PEOPLE = 2`, a 99 SAR order incorrectly returns `ready` instead of `on_hold`.
- **Initial GitHub repository upload:** Commit `1d1c736b82a5b17cdafa8da72208c35c8dfe63b7` already contained `if total_sar < MIN_ORDER_SAR:` (100 SAR). The correction was therefore already present when the repository was initially uploaded, not introduced by a later PR.

PR #5 was closed without merging. PR #11 was merged as historical QA documentation; it did not introduce the original production threshold fix. Issue #10 is already closed. PR #17 documents the historical bug and teacher feedback only; it does not introduce a new production fix. The working threshold must remain unchanged.

## Actual test execution (2026-12-27)
The two Python files retrieved from main were copied into an isolated local directory. `git hash-object` matched the GitHub blob IDs exactly:
- rules.py: `58a8bf0022fef7fe184462cae23c8c344e75bc45`
- test_rules.py: `2a3a01438111b85245e231fe7257fa572b0980c6`

`python -m pytest -q`: **9 passed in 0.07s**.

In a second isolated local copy, only the threshold comparison was changed back to the historical incorrect constant, for reproduction only (not committed). The same suite returned **1 failed, 8 passed in 0.06s**. The failure was `test_rules.py::test_special_rule[99-on_hold]`, actual `ready`, expected `on_hold`. The 100 SAR boundary passed. This demonstrates the historical defect and why the existing correction resolves it, without reintroducing the defect in the shared repository.

## person_share scope
The initial upload contains `return items_sar + delivery_sar / people`. PR #8 (merge commit `204c1b5d8c0afabe19a7a8ea83e667637ea946f5`) kept that formula but added a ValueError for zero or negative group sizes. This is a behavior change for invalid inputs, separate from the threshold defect. It is explicitly authorized by team issue #7 and current README acceptance criterion 6. The teacher questioned the change; it was not part of the threshold correction. Preserve it pending confirmation whether original assignment forbids additional validation. If exact starter behavior is required, a coordinated reviewed revert of the validation, its two tests and related documentation is appropriate.

## Submission decision
Do not create a misleading `Fix:` commit for an already-correct line or rewrite shared history. This PR records evidence, not a new production fix. If the rubric requires an actual fix commit, ask the teacher to accept the isolated reproduction or authorize a separate clearly labeled demonstration branch based on the original starter snapshot, without changing main or misrepresenting the original history.
