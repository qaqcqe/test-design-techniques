---
type: llm
weight: 1
---

Pass only if the test cases include values on BOTH sides of EACH of these boundaries (a value exactly at the boundary and the closest value on the other side, at 0.01 precision):
- subtotal 99.99 and 100.00 for the member discount
- subtotal 49.99 and 50.00 for the SAVE20 coupon
- the shipping threshold on the amount AFTER discount: one case where (subtotal − discount) is exactly 75.00 and one where it is 74.99 (or within 0.01 below 75.00)
Fail if any of the three boundaries is tested on one side only or not at all.
