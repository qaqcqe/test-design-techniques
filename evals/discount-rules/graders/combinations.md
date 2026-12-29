---
type: llm
weight: 1
---

Pass only if the test cases include ALL of:
- a member who also uses SAVE20 with a subtotal of at least 100.00, where the expected discount is the larger 20% (not 30%, not 10%)
- a member using SAVE20 with a subtotal between 50.00 and 99.99 (coupon applies, member discount does not)
- a case that checks half-up rounding to cents with a concrete value whose discount has a third decimal (for example a member with subtotal 100.05 → discount 10.005 → 10.01). Note that a 20% discount can never produce a half-cent, so a SAVE20-only rounding case does not count
- at least one case that asserts coupon-code handling not stated in the spec (for example lowercase "save20" or surrounding spaces) and labels the expected result as an assumption or open question
Fail if any item is missing.
