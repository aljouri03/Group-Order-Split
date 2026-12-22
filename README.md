# Group Order Split

## Scenario B — Group Order Split

Group Order Split helps 2 to 6 people place one online group order worth at least SAR 100. It checks whether the group and order meet the rules, calculates a person's cost including an equal share of delivery, and checks whether an order can continue if someone leaves.

## Business rules and acceptance criteria

1. A group order is allowed only when the group has between 2 and 6 people, inclusive.
2. The combined item subtotal must be at least SAR 100.
3. Each person's share is their own item cost plus an equal share of the delivery fee.
4. When the updated order subtotal is below SAR 100, its status is `on_hold`.
5. When the updated order subtotal is SAR 100 or more, its status is `ready`.
6. A delivery-share calculation must reject a group size of zero or less.

## Order status threshold

`order_status` compares the remaining order total against `MIN_ORDER_SAR` (100 SAR), not `MIN_PEOPLE`. A total of 99 SAR is `on_hold`, while 100 SAR is `ready`. Run the boundary tests with `python -m pytest -v`.

## How to use the Python project

1. Install Python 3.9 or later.
2. Install the test dependency: `python -m pip install pytest`.
3. From this repository folder, run: `python -m pytest -v`.
4. Import the functions from `rules.py` into a Python program to validate a group, calculate a person's share, or check the order status.

## Project files

- `rules.py` — implementation of the group-order business rules.
- `test_rules.py` — automated tests for the rules and boundary cases.
- `BUG_ISSUE.md` — explanation of the original order-status defect scenario and its expected behavior.
- `RELEASE_NOTES_v1.0.0.md` — proposed release notes.
- `GITHUB_SUBMISSION_CHECKLIST.md` — team workflow and submission checklist.
- `TEAM_TASKS.md` — suggested division of responsibilities.

## Team

| Student | GitHub username | Role |
|---|---|---|
| Aljouri Alhawaj | @aljouri03 | Product Owner |
| Salma Almutawah | @salmathesalad | Software Developer |
| Danah Algarni | @2wull | QA Tester |
| Joory Almutahar | @Joory5464 | QA Engineer |

## Team workflow

Each student must complete her assigned work using her own GitHub account. Work on a separate branch, make meaningful commits, open a pull request, and request a review from another teammate. Do not claim commits or approvals made by someone else.

## Version

Target release: `v1.0.0`. Publish the release only after the team has reviewed the work and the tests pass.
