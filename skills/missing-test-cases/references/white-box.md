# White-box (structure-based) techniques

These techniques derive cases from the code's structure. Use them when the code is available, to find logic that no black-box case exercised.

Coverage numbers show **what ran**, not **what was checked**. A test that runs every line without asserting anything still reaches 100%. Pair these techniques with strong assertions, and with mutation testing (see the `mutation-testing` skill).

Running example:

```js
function canWithdraw(balance, amount, isVip, overdraftOk) {
  if (amount <= 0) return false;                         // D1
  if (amount <= balance || (isVip && overdraftOk)) {     // D2: A || (B && C)
    for (let i = 0; i < 3; i++) { if (audit(i)) break; } // L1
    return true;
  }
  return false;
}
```

---

## 1. Statement coverage

Every executable statement runs at least once. This is the weakest criterion: it misses the case where a decision is false and nothing happens (a missing `else`).

## 2. Branch / decision coverage

Every decision takes both its true and its false outcome. Example: D1 true (`amount = 0`) and false. D2 true and false. 100% branch coverage implies 100% statement coverage.

## 3. Condition coverage

Every atomic condition (`A`, `B`, `C` in D2) is both true and false at least once. On its own it does **not** guarantee that the decision takes both outcomes. Combine it with branch coverage (**condition/decision coverage**).

## 4. Modified condition/decision coverage (MC/DC)

Each atomic condition is shown to **independently** change the decision's outcome while the other conditions are held fixed. It usually needs `N + 1` cases for N conditions. It is required for avionics (DO-178C level A) and is useful for any critical rule.

For `A || (B && C)`:

| Case | A | B | C | D2 | Shows |
|---|---|---|---|---|---|
| 1 | T | F | T | T | A: cases 1 and 2 differ only in A |
| 2 | F | F | T | F | B: cases 2 and 3 differ only in B |
| 3 | F | T | T | T | C: cases 3 and 4 differ only in C |
| 4 | F | T | F | F | |

## 5. Multiple-condition coverage

Every combination of atomic conditions in a decision: `2^N` cases. Use it only for small, critical decisions, or when the conditions are known to interact.

## 6. Path coverage

Every distinct path from entry to exit. Loops make the number of paths infinite, so use basis path testing or loop testing instead.

## 7. Basis path testing (McCabe)

Compute the cyclomatic complexity `V(G) = E − N + 2P`, or simply the number of decisions + 1. Then choose that many **linearly independent** paths, each adding at least one new edge. Testing all V(G) basis paths guarantees branch coverage. V(G) is an upper bound: fewer cases can reach full branch coverage.

Example: `canWithdraw` has 4 decisions (D1, D2, the loop's `for` and its `if`), so `V(G) = 5`. Counting the atomic conditions of D2 separately, as some tools do, gives 7. About 4 cases already reach full branch coverage.

## 8. Loop testing

For a simple loop with a maximum of `n` iterations, test: skip the loop entirely, 1 pass, 2 passes, a typical number `m`, `n − 1`, `n`, and `n + 1` if it can be forced.

For nested loops, start with the innermost loop and keep the outer loops at their minimum. For loops that follow each other and share data, treat them as nested.

Example L1: `audit` breaks on iteration 0, on iteration 1, on iteration 2, and never.

## 9. Data-flow testing

Follow each variable from where it is **defined** (assigned) to where it is **used**: in a computation (c-use) or in a decision (p-use).

- **All-defs**: each definition reaches at least one use.
- **All-uses**: each definition reaches every use it can reach.
- **All-du-paths**: every path from each definition to each use.

This finds variables used before they are assigned, values overwritten before they are used, and stale values on one branch.

## 10. Function and call coverage

Every function is called at least once, and every call site is executed at least once. It is useful at integration level to find dead code and interfaces that are never exercised.

## Choosing a criterion

| Situation | Criterion |
|---|---|
| Baseline for any codebase | Branch coverage |
| Safety, money, security or access-control decisions | MC/DC |
| A small decision with interacting conditions | Multiple-condition |
| Loops with limits (batches, retries, pagination) | Loop testing |
| Complex state passed through many variables | Data-flow testing |
| Integration of modules or services | Function and call coverage |
