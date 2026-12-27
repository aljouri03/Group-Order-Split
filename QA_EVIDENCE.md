# QA Evidence - Group Order Split

- Branch: `danah-qa`
- PR #5 Review: Closed as superseded (`salmathesalad-rules-fix`); `MIN_ORDER_SAR` fix is already present in `main`, PR only updated `README.md`.
- Test Suite: `py -m pytest -q` -> `9 passed in 0.09s`.
- Boundary Cases:
  - `order_status(99)` -> `"on_hold"`
  - `order_status(100)` -> `"ready"`
- `person_share`: Matches original starter formula (`items_sar + delivery_sar / people`, `ValueError` when `people <= 0`).
- Modules Check: Verified `rules` functions (`True on_hold ready 24.0`) and repository files together without errors.

## Additional QA — subtotal eligibility (2026-12-27)

Baseline: main as inspected; local copies of rules.py and test_rules.py were
transcribed from the connector's file contents (not a full Git checkout).
The local rules.py blob matched 58a8bf0022fef7fe184462cae23c8c344e75bc45;
the local test_rules.py blob did NOT match the reported GitHub blob, so the
local run below is not a byte-verified run of the full repository.

- Baseline local pytest: 9 passed.
- Added test_qa_scenarios.py; local python -m pytest -v: 16 passed.
- New cases: can_create(2/4/6, 99) expected False, actual False;
  can_create(2/4/6, 101) expected True, actual True.
  order_status(101) expected ready, actual ready.
- No new defect observed in these cases. No production changes.
- Re-run on a clean checkout before approval to confirm the exact repository suite.

### PR #11 approval record
PR #11 was merged on 2026-12-23 at 10:34:50 UTC. The recorded review
by aljouri03 is DISMISSED, not an approval. It requested clearer historical
labeling and actual test evidence. No valid approval is established by
the available review record. This is a retrospective disclosure, not
retroactive approval; request an independent teammate review of this PR.
PR #16 has an APPROVED review by Joory5464, explicitly without independent
test execution. PR #17 is open and reports Salma's historical reproduction;
no submitted reviews were returned at inspection. Its claims are not our
independent execution. No new production threshold fix is present in that PR.
## Clean Checkout Verification (PR #18)
- **Branch:** `qa/subtotal-regression`
- **Commit SHA Tested:** `14eb086264f0e7bd2fc0ac606aa05c49cdda9ce6`
- **Command Executed:** `py -m pytest -v`
- **Result:** `16 passed in 0.07s`
- **Source Confirmation:** Confirmed that the test files (`test_qa_scenarios.py` and `test_rules.py`) were executed directly from a clean checkout of the actual PR #18 branch (`qa/subtotal-regression`) fetched from `https://github.com/aljouri03/Group-Order-Split.git`, not from manually copied or reconstructed files.
