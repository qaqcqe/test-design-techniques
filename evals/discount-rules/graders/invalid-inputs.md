---
type: llm
weight: 1
---

Pass only if the test cases include ALL of:
- subtotal 0.00 (or 0) rejected with INVALID_SUBTOTAL
- subtotal 10,000.01 rejected with INVALID_SUBTOTAL, and 10,000.00 accepted
- a negative subtotal or a non-numeric / missing subtotal rejected
- an unknown coupon code rejected with INVALID_COUPON
Fail if any item is missing.
