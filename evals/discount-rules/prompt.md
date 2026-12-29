---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Write the test cases for this checkout pricing function. Return the list of test cases only; do not write code.

Spec:
- `price(subtotal, isMember, coupon)` returns `{ discount, shipping, total }`.
- `subtotal` is a decimal amount from 0.01 to 10,000.00 inclusive; anything else is rejected with error `INVALID_SUBTOTAL`.
- Members get 10% off when the subtotal is at least 100.00.
- Coupon `SAVE20` gives 20% off when the subtotal is at least 50.00. Any other coupon code is rejected with error `INVALID_COUPON`.
- Member discount and coupon do not stack: the larger discount applies.
- Shipping is free when (subtotal − discount) is at least 75.00, otherwise 5.00.
- All amounts are rounded to cents, half up.
