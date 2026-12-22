# Group Order Split

## About
Group Order Split helps 2 to 6 people place one online group order worth at least 100 SAR and understand whether the order can continue after someone leaves.

## How to use it
1. Enter the number of people and the combined order total; the system checks that there are 2 to 6 people and the total is at least 100 SAR.
2. Use the delivery-sharing rule to calculate each person's item cost plus an equal part of delivery.
3. If someone leaves, check the new total; the order is `ready` at 100 SAR or more and `on_hold` below 100 SAR.

## How to add a change
1. Open the GitHub issue for the task and create your own branch from that issue.
2. Make the change on your branch and commit it with a clear message.
3. Open a pull request using the repository template; a teammate reviews and approves it before it is merged.

## Team
- Aljouri Alhawaj (@aljouri03) — Product Owner
- Salma Almutawah (@salmathesalad) — Software Developer
- Danah Algarni (@2wull) — QA Tester
- Joory Almutahar (@Joory5464) — QA Engineer

## Order status threshold
`order_status` compares the remaining order total against `MIN_ORDER_SAR` (100 SAR), not `MIN_PEOPLE`. A total of 99 SAR is `on_hold`, while 100 SAR is `ready`. The boundary tests can be run with `python -m pytest -q`.
