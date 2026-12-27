# QA Evidence - Group Order Split

- Branch: `danah-qa`
- PR #5 Review: Closed as superseded (`salmathesalad-rules-fix`); `MIN_ORDER_SAR` fix is already present in `main`, PR only updated `README.md`.
- Test Suite: `py -m pytest -q` -> `9 passed in 0.09s`.
- Boundary Cases:
  - `order_status(99)` -> `"on_hold"`
  - `order_status(100)` -> `"ready"`
- `person_share`: Matches original starter formula (`items_sar + delivery_sar / people`, `ValueError` when `people <= 0`).
- Modules Check: Verified `rules` functions (`True on_hold ready 24.0`) and repository files together without errors.
