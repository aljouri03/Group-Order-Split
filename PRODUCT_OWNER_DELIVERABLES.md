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

| Student | Username | Role |
|---|---|---|
| Aljouri Alhawaj | @aljouri03 | Product Owner |
| Salma Almutawah | @salmathesalad | Software Developer |
| Danah Algarni | @2wull | QA Tester |
| Joory Almutahar | @Joory5464 | QA Engineer |

## Product Owner completion checklist
- [x] Confirm Scenario B and the product goal.
- [x] Document business rules and acceptance criteria in README.
- [x] Document team members and roles.
- [x] Maintain the team submission checklist.
- [x] Merge Product Owner PR #6.
- [x] Add delivery-share validation and tests in PR #8.
- [x] Run the updated tests locally: 7 passed.
- [x] Align team task documentation with the verified code.
- [x] Close the redundant Salma threshold PR #5 and issue #4 after copying its useful documentation into README.
- [x] Remove the duplicate root-level pull request template.
- [x] Create QA task issue #9 for Danah (assignment is blocked until repository access is corrected).
- [ ] Confirm each teammate has accepted repository write access.
- [ ] Review Joory and Danah's actual pull requests.
- [ ] Confirm the final workbook includes the real repository URL.
- [ ] Publish the approved release after all team work is merged and tests pass.

## Important
This document records the Product Owner's project definition and coordination tasks. Teammate contributions, code reviews, and approvals must be performed by the named teammates themselves.
