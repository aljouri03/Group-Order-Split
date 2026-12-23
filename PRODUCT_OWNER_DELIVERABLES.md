# Product Owner deliverables — Aljouri Alhawaj

**GitHub:** @aljouri03  
**Role:** Product Owner  
**Scenario:** B — Group Order Split

## Product goal
Help a group of 2–6 people place a combined order worth at least SAR 100, split delivery fairly, and decide whether the order can continue after a member leaves.

## Scope
- Validate group size.
- Validate the minimum order subtotal.
- Calculate each person's item cost plus an equal share of delivery.
- Mark an order as ready or on hold after a member leaves.

## Acceptance criteria
- 2 people and SAR 100: accepted.
- 6 people and SAR 100: accepted.
- 1 person or 7 people: rejected.
- SAR 99 subtotal: order is on_hold.
- SAR 100 subtotal: order is ready.
- Delivery cost is divided equally among group members.
- A zero or negative group size cannot be used for delivery division.

## Team and responsibilities

| Student | Username | Role | Status |
|---|---|---|---|
| Aljouri Alhawaj | @aljouri03 | Product Owner | Completed |
| Salma Almutawah | @salmathesalad | Software Developer | Completed |
| Danah Algarni | @2wull | QA Tester | Completed — PR #11 merged |
| Joory Almutahar | @Joory5464 | QA Engineer | Remaining contribution: final QA review and PR |

## Product Owner completion checklist
- [x] Confirm Scenario B and the product goal.
- [x] Document business rules and acceptance criteria in README.
- [x] Document team members and roles.
- [x] Maintain the team submission checklist.
- [x] Merge Product Owner PR #6.
- [x] Add delivery-share validation and tests in PR #8.
- [x] Run the updated tests locally: 7 passed.
- [x] Align team task documentation with the verified code.
- [x] Close the redundant Salma threshold PR #5 and issue #4 after preserving the useful threshold explanation in README.
- [x] Danah completed QA bug documentation in PR #11; merged.
- [x] Confirm the current main branch contains the correct order-status threshold and delivery-share validation.
- [ ] Complete Joory's remaining QA contribution and verify the full final submission against the workbook rubric.
- [ ] Confirm the final workbook is filled and includes the repository URL.
- [ ] Publish release v1.0.0 after the remaining team work is complete and final checks pass.

## Important
This document records the Product Owner's project definition and coordination tasks. Teammate contributions, code reviews, and approvals are recorded only when they actually appear in GitHub.
