# Team task assignments

## Aljouri Alhawaj — @aljouri03 — Product Owner
- Confirmed Scenario B, product goal, business rules, and acceptance criteria.
- Maintained the project overview, README, workbook, and submission checklist.
- Coordinated the final repository and workbook submission.
- Implemented and verified delivery-share validation in PR #8.

## Salma Almutawah — @salmathesalad — Software Developer
- Verified the existing order-status threshold behavior.
- The correct comparison against MIN_ORDER_SAR was already present on main.
- Her earlier PR #5 was closed as redundant; the threshold explanation is documented in README.md.

## Danah Algarni — @2wull — QA Tester
- Completed the QA bug report in PR #11, documenting the order_status(99) scenario and expected on_hold result.
- Added subtotal eligibility regression tests and QA evidence in PR #18; PR #18 was reviewed by Joory5464 and merged into main.
- The clean-checkout verification recorded in QA_EVIDENCE.md reports 16 passing tests (`py -m pytest -v`).

## Joory Almutahar — @Joory5464 — QA Engineer
- Added the missing group-size boundary cases (1 and 6) and updated test instructions in PR #12.
- PR #12 was reviewed and merged into main.
- The earlier test suite contained 9 passing tests; the expanded suite now reports 16 passing tests in the PR #18 clean-checkout evidence.

All contributions above are described according to the repository records. No unrecorded review or code change is claimed.
