---
type: llm
weight: 1
---

Pass only if the test cases include values on BOTH sides of EACH of these boundaries (a value exactly at the boundary and the closest value on the other side, at 0.01 precision):
- subtotal 99.99 and 100.00 for the member discount
- subtotal 49.99 and 50.00 for the SAVE20 coupon
- the shipping threshold on the amount AFTER discount, with a discount greater than 0 on at least one side: for example SAVE20 with subtotal 93.75 → 75.00, free shipping, and 93.74 → 74.99, shipping 5.00. A non-member case with no discount at 75.00 does not count
Fail if any of the three boundaries is tested on one side only or not at all.
