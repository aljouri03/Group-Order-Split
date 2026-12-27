# Group Order Split

## Problem statement
People who place one online order together may find that the group no longer meets the store minimum when a member leaves. They also need delivery costs to be shared fairly. This happens when friends or family combine items for an online purchase and a member withdraws before the order is completed. The selected scenario allows 2–6 people per order and requires a minimum subtotal of SAR 100. The goal is zero accepted orders below SAR 100 and 100% of delivery fees divided equally among the remaining members.

## Goal
Keep every accepted group order within the 2–6 person limit and at or above the SAR 100 minimum subtotal. When a member leaves and the remaining subtotal is below SAR 100, the order must be placed on hold. Divide the delivery fee equally among the remaining members.

## About
Group Order Split helps 2 to 6 people place one online group order worth at least SAR 100, share the delivery cost equally, and put the order on hold if someone leaves and the total drops below SAR 100.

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

## Project modules
- `rules.py` — checks group eligibility, calculates a person's share, and determines order status.
- `test_rules.py` — runs automated tests for the business rules and boundary cases.
- `order_summary.py` — formats the order information and current status as a readable summary.

## Version
Project version: `v1.0.0`. Run the test suite before submission.
