# Black-box (specification-based) techniques

These techniques derive cases from what the system is supposed to do. No code is needed.

Each entry gives: **Use when**, **Procedure**, **Example**, and **Often missed**.

Running example used below: *an order discount rule. Subtotal is 0.01–10,000.00. Members get 10% off when the subtotal is ≥ 100.00. Coupon `SAVE20` gives 20% off when the subtotal is ≥ 50.00. The two do not stack: the larger discount applies. Shipping is free when the amount after discount is ≥ 75.00, otherwise 5.00.*

---

## 1. Equivalence partitioning (EP)

**Use when** an input or output has ranges or classes that the system treats the same way.

**Procedure**
1. For each input, split its domain into partitions the spec treats identically.
2. Include **invalid** partitions: below range, above range, wrong type, empty, missing.
3. Valid partitions may be combined into one case. Each invalid partition gets its own case, with all other inputs valid.

**Example**: subtotal → invalid `≤ 0`, valid `0.01–49.99`, valid `50.00–99.99`, valid `100.00–10,000.00`, invalid `> 10,000.00`, invalid non-numeric `"abc"`, invalid missing.

**Often missed**: the invalid partitions, and partitions created by *other* rules. Here the 50 and 100 thresholds split the valid range into three partitions, not one.

## 2. Boundary value analysis (BVA)

**Use when** a partition is ordered: numbers, dates, lengths, counts, sizes.

**Procedure**
- **2-value BVA**: each boundary value and its closest neighbour on the other side: `min-1, min, max, max+1`.
- **3-value BVA**: the boundary and both neighbours: `min-1, min, min+1, max-1, max, max+1`. Use it for risky boundaries.
- The step is the smallest meaningful increment: 1 for integers, 0.01 for cents, 1 byte, 1 second, 1 character.

**Example**: `0.00, 0.01, 49.99, 50.00, 99.99, 100.00, 10,000.00, 10,000.01`. Also the shipping boundary *after discount*: 74.99 vs 75.00 of the discounted amount.

**Often missed**: derived boundaries (a computed value crossing a threshold), length boundaries of strings and lists, and both sides of every internal threshold.

## 3. Domain analysis (ON/OFF/IN/OUT points)

**Use when** several numeric inputs constrain each other, for example `start < end` or `width × height ≤ 1,000,000`.

**Procedure**: for each boundary condition, pick an **ON** point (on the boundary), an **OFF** point (just across it), an **IN** point (inside the domain) and an **OUT** point (outside it). Vary one boundary at a time, with the other variables at typical IN values.

**Example**: booking with `checkIn < checkOut ≤ checkIn + 30 days`. Closed upper bound: ON `checkOut = checkIn + 30` (valid), OFF `+31` (invalid). Open lower bound `checkIn < checkOut`: ON `checkOut = checkIn` (invalid, because the bound is open), OFF `checkOut = checkIn + 1` (valid).

**Often missed**: boundaries that only exist when two values are combined.

## 4. Output partitioning

**Use when** the system can produce several distinct kinds of output.

**Procedure**: list every distinct output class (messages, statuses, result categories), then work backwards to an input that produces each one.

**Example**: discount output classes are *no discount*, *member 10%*, *coupon 20%*, *both apply and the coupon wins*, *coupon entered but not applied (subtotal < 50)*, and *order rejected (invalid subtotal)*. Shipping output classes are *free* and *5.00*.

**Often missed**: rare outputs such as warnings, partial success, or an empty result.

## 5. Decision table

**Use when** several conditions combine to select an action.

**Procedure**
1. List the conditions (rows) and actions (rows).
2. Make one column per combination: `2^n` for n boolean conditions.
3. Merge columns whose action does not depend on a condition (mark it `–`), but keep a note of what you merged.
4. Mark impossible combinations explicitly. Never drop them silently.
5. Each remaining column is a test case.

**Example**

| | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| Member | N | N | Y | Y | Y | Y |
| SAVE20 valid (≥ 50) | N | Y | N | N | Y | Y |
| Subtotal ≥ 100 | – | – | N | Y | N | Y |
| **Discount** | 0 | 20% | 0 | 10% | 20% | 20% (larger wins) |

**Often missed**: columns where two rules apply at once (R6), and the rule that picks between them (here the larger discount, which is always the coupon's 20%).

## 6. Cause-effect graphing

**Use when** the logic is too tangled to fill a decision table directly.

**Procedure**: list causes (input conditions) and effects (outputs). Connect them with AND, OR and NOT. Add constraints between causes (Exclusive, Inclusive, One-and-only-one, Requires) and between effects (Masks). Convert the graph to a decision table and derive one case per column.

**Example**: cause "coupon applied" *Requires* cause "coupon code valid"; effect "member discount" = member AND subtotal ≥ 100 AND NOT coupon applied; effect "free shipping" = after-discount ≥ 75.

**Often missed**: constraints that make some combinations impossible, so cases get written for states the system can never reach.

## 7. Classification tree method

**Use when** an input space has many aspects, each with several classes, and you want a visible map of the combinations.

**Procedure**: draw the test object as a root. Add one branch per aspect (classification) and leaves per class. Each test case is a row that picks one leaf per classification. Use pairwise rules or risk to choose the rows.

**Example**: checkout → *customer* {guest, member} · *payment* {card, wallet, invoice} · *country* {domestic, EU, other} · *basket* {1 item, many items, gift card only}.

**Often missed**: a classification that nobody drew, such as currency or device.

## 8. Category-partition method

**Use when** you want a systematic, written path from spec to test frames. It is the textual ancestor of the classification tree.

**Procedure** (Ostrand & Balcer, 1988)
1. Split the spec into functional units.
2. For each unit, list its parameters and environment conditions, then the **categories** of each.
3. Split each category into **choices**.
4. Add constraints such as `[error]`, `[single]`, `[if X]` to prune impossible or redundant combinations.
5. Generate the test frames and fill in concrete values.

**Example**: `find(pattern, file)` → pattern size {empty, 1 char, many chars, longer than any line}, quoting {quoted, unquoted, improperly quoted}, file {missing, empty, has matches, no matches}.

**Often missed**: environment categories, such as the file not existing.

## 9. Combinatorial techniques: each-choice, base-choice, pairwise, n-wise, orthogonal arrays

**Use when** there are many independent parameters and the full product is too large.

| Variant | Guarantee | Size for 4 parameters × 3 values |
|---|---|---|
| Each-choice | Every value appears at least once | 3 |
| Base-choice | One base case, then vary one parameter at a time | 1 + 4×2 = 9 |
| Pairwise (2-way) | Every pair of values appears together | about 9–10 |
| N-wise (t-way) | Every t-tuple appears together | grows quickly with t |
| Orthogonal array | Each pair appears equally often (balanced) | 9 (L9 array) |
| Exhaustive | Every combination | 81 |

**Procedure**: list parameters and values, add constraints (for example "invoice only for business accounts"), and generate with a tool: PICT, allpairspy, ACTS, or a covering-array generator.

**Often missed**: constraints, which produce impossible rows, and the fact that pairwise does not cover 3-way interactions. Use 3-way for high-risk areas.

## 10. State transition testing

**Use when** behaviour depends on history: orders, accounts, sessions, devices, wizards.

**Procedure**
1. Draw the states, the events, and the transitions with their guards and actions.
2. Build the state table: every state × every event. Each cell is either a transition or "invalid".
3. Choose a coverage level:
   - **All states**: each state is visited.
   - **All transitions (0-switch)**: each valid transition is taken once.
   - **Invalid transitions**: each "invalid" cell is tried once, and the expected result is rejection with no state change.
   - **N-switch**: every sequence of N+1 consecutive transitions. Use 1-switch when history matters.

**Example**: order `Created → Paid → Shipped → Delivered`, with `Cancelled` reachable from Created and Paid. Invalid examples: `ship` while Created, `pay` while Cancelled, `cancel` while Delivered. 1-switch example (two consecutive transitions): `Created -pay→ Paid -cancel→ Cancelled`, then check that exactly one refund was issued.

**Often missed**: invalid events (the state × event cells), repeated events (pay twice), and transitions back to an earlier state.

## 11. Use case testing

**Use when** testing end-to-end business flows with actors.

**Procedure**: for each use case, write one case for the main success scenario, one case per alternate flow, and one case per exception at each step (the actor cancels, the system fails, data is invalid). Check postconditions on both success and failure.

**Example**: "Customer pays order". Main flow: card accepted. Alternates: saved card; wallet. Exceptions: card declined at step 3, 3-D Secure abandoned, payment gateway times out after charging.

**Often missed**: what state is left after a failure in the middle of a flow.

## 12. Scenario testing

**Use when** you want realistic, complex, story-driven cases that a stakeholder would care about (Cem Kaner).

**Procedure**: write a story that is credible, motivating, complex (several features together) and easy to judge. Base it on real users, competitors' failures, support tickets, or the most demanding customer.

**Example**: "A member adds 12 items, applies SAVE20, switches currency, removes an item that drops the subtotal below 50, and returns to checkout after the session expires."

**Often missed**: interactions between features that each pass on their own.

## 13. Syntax testing

**Use when** the input has a grammar: dates, emails, phone numbers, IDs, query languages, file formats, command lines.

**Procedure**
1. Write the grammar (BNF or a regex) from the spec.
2. Valid cases: cover every production and every option at least once.
3. Invalid cases: mutate the grammar one element at a time: missing element, extra element, wrong order, wrong character, wrong length, empty, duplicate separator.

**Example**: date `YYYY-MM-DD` → valid `2024-02-29`. Invalid: `2023-02-29`, `2024-13-01`, `2024-1-01`, `2024/01/01`, `20240101`, `2024-01-01T00:00`, an empty string, a trailing space.

**Often missed**: values that match the regex but are semantically invalid, such as Feb 30.

## 14. CRUD testing

**Use when** an entity is created, read, updated and deleted, especially across screens, APIs or roles.

**Procedure**: build a matrix of entity × operation × actor. For each cell, test that the operation works or is denied as expected. Add the sequences: read after create, update then read, delete then read, update after delete, create a duplicate, and the effect on related entities (cascade, orphan).

**Example**: product → admin can do all four; editor can C/R/U but not D; viewer R only. Deleting a product that is used in an open order is rejected or soft-deleted.

**Often missed**: operations on a deleted or not-found entity, and cascade effects.

## 15. Requirements-based testing

**Use when** requirements are numbered or written as acceptance criteria and traceability matters.

**Procedure**: give every requirement or acceptance criterion at least one positive case and one negative case. Keep a traceability matrix (requirement → cases). A requirement without a case is a gap. A case without a requirement either reveals a missing requirement or is waste.

**Often missed**: implicit requirements such as performance, security, and the error messages.
