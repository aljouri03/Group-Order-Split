# Bug report: order_status threshold scenario

**Affected function:** `order_status(total_sar)`

**Test case:** TC3 — `order_status(99)`

**Expected result:** `on_hold`, because 99 SAR is below the 100 SAR minimum order.

**Correct rule:** Compare the remaining total with `MIN_ORDER_SAR`, not `MIN_PEOPLE`.

**Verification:** The current implementation in `rules.py` uses `MIN_ORDER_SAR`. The repository's initial committed implementation already contains this correct comparison, so this document records the reported defect scenario and its expected behavior; it does not claim that a separate historical code-fix commit exists.

## Boundary check
- `order_status(99)` returns `on_hold`.
- `order_status(100)` returns `ready`.
