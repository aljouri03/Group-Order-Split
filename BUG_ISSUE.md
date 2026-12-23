# Bug: order_status uses the wrong threshold

**Label:** bug

**Test case:** TC3 — `order_status(99)`.

**Wrong line before the fix:** `if total_sar < MIN_PEOPLE:`

**Expected result:** `on_hold`, because 99 SAR is below the 100 SAR minimum order.

**Actual result before the fix:** `ready`, because 99 is not below MIN_PEOPLE (2).

**Fix:** Change only the comparison constant from `MIN_PEOPLE` to `MIN_ORDER_SAR`.

# Bug Report: order_status

The `order_status` function uses the wrong minimum threshold (`MIN_PEOPLE` instead of `MIN_ORDER_SAR`).

## Reproduction Details
- **Test case:** TC3 — `order_status(99)`
- **Wrong line:** `if total_sar < MIN_PEOPLE:`
- **Expected result:** `on_hold`
- **Actual result:** `ready`
