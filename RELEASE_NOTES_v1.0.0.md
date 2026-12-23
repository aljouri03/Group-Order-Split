# Group Order Split v1.0.0

- Group-order eligibility checks for 2–6 people and a minimum subtotal of SAR 100.
- Equal delivery-fee share calculation with validation for non-positive group sizes.
- Order status behavior: totals below SAR 100 are `on_hold`; totals of SAR 100 or more are `ready`.
- Automated tests cover group-size boundaries, subtotal thresholds, and delivery-share validation.
- README, team contribution record, bug-scenario documentation, and test instructions are included.

The final QA boundary-test changes were merged into `main` in PR #12.
