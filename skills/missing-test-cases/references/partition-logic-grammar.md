# Test design for partitions, predicates and structured inputs

Choose the smallest criterion that exposes the suspected fault. Give each obligation a witness input, an expected observation and a reason for any infeasibility. All business rules below are example fixtures.

## 1. Four equivalence class strategies

A quote accepts quantity 1–5 at $10 each or 6–10 at $8 each. Shipping is standard (+$0) or express (+$5). Invalid classes are below 1, above 10 and unknown shipping. Use representatives 2, 8, 0, 11 and S, E, X. Other format checks are outside this model.

| Criterion | Construct the suite | Example coverage |
|---|---|---|
| Weak normal | Cover each valid class at least once, sharing rows across factors. | (2,S) → $20 and (8,E) → $69. Both valid classes per factor appear. |
| Strong normal | Cross all valid classes when interactions matter. | Add (2,E) → $25 and (8,S) → $64. All four valid cells. |
| Weak robust | Extend weak normal with one invalid class at a time, keeping other inputs nominal. | Add (0,S), (11,S), (2,X). Expect the corresponding field error and no quote. Five rows total. |
| Strong robust | Cross valid and invalid classes. Check precedence only when specified. | 4 × 3 = 12 cells, including (0,X) and (11,X). Both must reject. Error ordering is an open question. |

A bug that drops the express fee only for small orders survives the weak normal suite. Retain separate boundary points 5 and 6. Count feasible combinations after constraints, and keep externally reachable rejection cases separate from impossible fixtures.

## 2. MUMCUT for Boolean rules

Use a minimal disjunctive normal form (OR of AND terms) for a pure Boolean decision. Keep a mapping back to the original rule and its literal occurrences. Check equivalence before simplifying. Do not reorder expressions with side effects. For example, grant a benefit if (member AND active) OR (invite AND verified). Use ABCD in that order.

| Term | Unique true points | Near false for first literal | Near false for second literal |
|---|---|---|---|
| AB | 1101, 1110 | 0101, 0110 | 1001, 1010 |
| CD | 0111, 1011 | 0101, 1001 | 0110, 1010 |

Read each column in matching row order. For example, 1101 → 0101 removes only membership and must revoke the benefit.

1. **MUTP** (multiple unique true points). For each term, make only that term true. Across its witnesses, every variable outside the term must take both values. For AB, C and D each vary across 1101 and 1110. A single 1100 would miss an accidentally added condition such as NOT C.
2. **CUTPNFP** (corresponding unique true point and near false point pairs). For every literal occurrence, pair a unique true point with a false result by changing that literal alone. Record a pair for each of the four occurrences.
3. **MNFP** (multiple near false points). For each literal in each term, falsify just that literal within the term while the entire decision remains false. Across those false rows, vary each variable outside the term both ways. Check each literal separately.
4. **MUMCUT** requires the union of all three criteria. The table reuses four rejection rows across terms. Eight distinct inputs cover this example. Record unique-true variation per term, pairs per occurrence and near-false variation per occurrence separately. Where no outside variables exist, still require the base witnesses. If constraints or overlapping terms block a required variation, report the exact missing obligation. Never claim full coverage from a single pair per term.

Test the actual grant or denial. An unchanged success status is insufficient. If the written expression matters, retain structural checks on the original code alongside this logical model.

## 3. Grammar coverage

For a filter parser, use the grammar below. Spaces separate tokens. A successful parse must yield the expected field and operator.

```text
Filter → Price | Stock
Price  → "price" Op "5"
Stock  → "stock" Op "5"
Op     → "=" | ">"
```

- **Terminal coverage**. Exercise each distinct terminal token. The strings "price = 5" and "stock > 5" cover 5/5 tokens. Check lexical interpretation, including the numeric token.
- **Production coverage**. Count each alternative as one production. The same two strings cover 6/6 alternatives. Confirm the derivation with a parse tree when available. With no trace, label this as designed coverage.
- **Grammar k-path coverage**. Build the grammar graph with choice and expansion nodes. Enumerate feasible paths of k nodes in derivation trees, including paths below the root. State the representation and k before counting. In the local nonterminal → expansion → nonterminal → expansion representation, k=4 captures Price → its expansion → Op → "=" and its three field/operator peers. The two strings cover 2/4 of this selected family. Add "price > 5" and "stock = 5". Check the AST and evaluate a record with both fields equal to 5. Equality must match and greater-than must fail. Report this family separately from whole-grammar coverage.

A parser that silently converts "stock =" into "stock >" passes the first two criteria on the initial strings. For recursive grammars bound derivation depth, mark truncated paths, and keep invalid syntax mutations separate.

## 4. Fixed-size candidate set adaptive random testing (FSCS-ART)

For a numeric space where nearby inputs may fail together, normalize dimensions to comparable ranges. Seed with a random feasible point. At each step sample a fresh fixed number of feasible candidates, compute each candidate's minimum distance to prior tests, and execute the candidate maximizing that distance. Fix tie order and save seed, distance metric, candidates and selected points.

Example: previous 0.10 and 0.70, candidates 0.12, 0.40 and 0.85. Nearest distances are 0.02, 0.30 and 0.15. Pick 0.40. For a rate capped at 0.35, the expected applied rate is 0.35. Stop at a stated budget or first failure for a fault-finding experiment. Report sample size and uncovered explicit obligations. Geometric spread gives no proof of partition coverage. Avoid arbitrary numeric encodings for unordered labels.

## Sources

- [Equivalence class variants and examples](https://bca.klesnc.edu.in/wp-content/uploads/2025/07/Chapter-3-Unit-II-Equivalence-Class-Testing.pdf)
- [GMU syntactic logic coverage, MUTP through MUMCUT](https://cs.gmu.edu/~johnsonb/spring22/lecture_slides/Lecture_10_syntacticLogicCoverage.pdf)
- [GMU syntax-based testing](https://people.cs.gmu.edu/~johnsonb/fall24/slides/Lecture_13_syntaxAndMutationTesting.pdf) and [Havrikov et al., Systematically Covering Input Structure](https://havrikov.github.io/publications/ase2019_havrikov.pdf)
- [Chen et al., Adaptive Random Testing](https://www.cs.nmsu.edu/~hleung/adaptiveRandomTesting.pdf)
