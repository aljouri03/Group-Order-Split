# Group Order Split

## Problem statement
People who want to order from an online store together need a simple way to create a group order, check whether the group and minimum subtotal are valid, and divide the delivery fee fairly. The system must support groups of 2 to 6 people, require a combined item subtotal of at least SAR 100, calculate each person's item cost plus an equal share of delivery, and place an order on hold if the remaining subtotal falls below SAR 100.

## Goal
The goal of Group Order Split is to help 2–6 people place one valid shared online order, calculate each person's fair payment, and prevent an order from proceeding when its remaining subtotal is below SAR 100.

## How to use it
1. Open the project folder and make sure Python 3.9 or later is installed.
2. Install pytest by running `python -m pip install pytest`.
3. Run `python -m pytest -v` to check the rules, or import the functions from `rules.py` into your Python program.

## How to add a change
1. Open a GitHub issue for the task and create your own branch from `main`.
2. Make the change, add or update tests, and commit your work with a clear message.
3. Open a pull request using `.github/pull_request_template.md`, ask a teammate to review it, and merge only after approval.

## Team
- Aljouri Alhawaj (@aljouri03) — Product Owner
- Salma Almutawah (@salmathesalad) — Software Developer
- Danah Algarni (@2wull) — QA Tester
- Joory Almutahar (@Joory5464) — QA Engineer

## Business rules and acceptance criteria
1. A group order is allowed only when the group has between 2 and 6 people, inclusive.
2. The combined item subtotal must be at least SAR 100.
3. Each person's share is their own item cost plus an equal share of the delivery fee.
4. When the updated order subtotal is below SAR 100, its status is `on_hold`.
5. When the updated order subtotal is SAR 100 or more, its status is `ready`.
6. A delivery-share calculation rejects a group size of zero or less.

## Order status threshold
`order_status` compares the remaining order total against `MIN_ORDER_SAR` (100 SAR), not `MIN_PEOPLE`. A total of 99 SAR is `on_hold`, while 100 SAR is `ready`.

## Project files
- `rules.py` — implementation of the group-order business rules.
- `test_rules.py` — automated tests for the rules and boundary cases.
- `BUG_ISSUE.md` — explanation of the reported order-status defect scenario and expected behavior.
- `RELEASE_NOTES_v1.0.0.md` — summary of the completed project.
- `GITHUB_SUBMISSION_CHECKLIST.md` — team workflow and submission checklist.
- `TEAM_TASKS.md` — division and completion status of responsibilities.

## Version
Project version: `v1.0.0`. The repository main branch includes the completed QA boundary tests. Run the test suite before submission.
