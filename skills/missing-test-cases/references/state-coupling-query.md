# Designing tests from transitions, data flow and queries

Use the section matching the test model. Each example defines its own contract. Rebuild the model from the target specification before applying the cases.

## 1. W and Wp methods for finite state machines

Use for a complete, deterministic, minimal Mealy model with reachable states, observable outputs, a reliable reset and a justified upper bound m on implementation states. With hidden data or an unknown bound, use these as bounded probes and state the limits.

Example: a three-mode selector starts in mode 0. Input a advances modulo three and returns OK. Read-only probes p and q return 1 only in modes 1 and 2 respectively. All other probe responses are 0. For this example assume m = n = 3. Reset before every word and compare the entire output sequence.

| Mode | Access word | p output | q output | Local identifier set |
|---|---|---|---|---|
| 0 | ε (empty) | 0 | 0 | {p,q} |
| 1 | a | 1 | 0 | {p} |
| 2 | aa | 0 | 1 | {q} |

**W method.** Choose a state cover S = {ε,a,aa} and a global characterization set W = {p,q}. Check every state pair differs on some probe. Form T by taking S and all words in S followed by one input from {a,p,q}. T has ten distinct words. Append each member of W to each word in T, giving 20 distinct tests. For a larger bound, insert every word of length 0 through m−n between T and W. Budget and disclose any truncation.

**Wp method, equal-bound example.** First test S followed by W (six words). Then for each word in T outside S, append only the identifiers of its expected destination. The prefixes p, q and aaa reach mode 0 and require two probes each. The prefixes ap, aq, aap and aaq require one each. Total 16 distinct tests. Do not apply this reduced equal-bound recipe when extra states are possible. Use the expanded W construction above or a verified general Wp implementation.

A faulty wrap from mode 2 back to mode 1 still emits OK. The word aaap must produce OK, OK, OK, 0. Its last output catches the fault. Track state-pair distinguishability, prefix/suffix obligations and observed outputs separately.

## 2. Process cycle testing

Model a business procedure across human and automated steps. Mark handoffs, decision points, joins and end states. Collapse uninterrupted activities into path segments. Identify feasible adjacent segment combinations and embed them in executable start-to-finish cases. Record required actors and data at each handoff.

Example: a request enters via portal or clerk, joins a common decision, then goes to approve or return. Either channel can take either outcome. Portal→approve and clerk→return cover every alternative individually. Add portal→return and clerk→approve to cover all four channel/outcome pairs. Check that the intended actor receives the correct task and can complete it. For loops declare a traversal bound. Separate policy-forbidden combinations from unreachable routes. A successful procedure can still have an incorrect amount, so derive amount assertions independently.

## 3. Coupling-based data-flow testing

For a parameter crossing a call boundary, identify every possible last definition before the call and every possible first use in the callee. Connect only paths without intervening redefinition. Repeat in the other direction for returned values. Treat separate call sites and dispatch targets as distinct contexts.

Example: checkout passes cents from either a catalog price of 1000 or a promotion of 800. The callee first uses cents in either a pickup total or a shipped total adding 200. The specification permits all four combinations.

| Last definition | First use in pickup | First use in shipped |
|---|---|---|
| Catalog | 1000 | 1200 |
| Promotion | 800 | 1000 |

- **All-coupling-defs**. For each reachable last definition, require a path to at least one first use. The diagonal suffices for this criterion.
- **All-coupling-uses**. Require a witness for every feasible last-definition/first-use pair. The diagonal covers only 2/4. Add both off-diagonal cases. Assert the price source and shipping line as well as total when observable, since both diagonal totals equal 1000.
- **All-coupling-paths**. For each pair, group definition-clear routes by the set of nodes visited between definition and use. Cover each feasible node set. Repeating the same loop body without visiting new nodes adds no set. If standard and gift routing both forward the same price without rewriting it, cover both routes for each applicable pair. If gift routing overwrites the price, start a new definition there. Report path evidence or mark paths unobserved.

## 4. Query-derived test oracles

Use isolated fixtures with stable snapshots and deterministic predicates. These are complementary oracles for a query engine or query builder. Separately check the business rule with hand-derived expected IDs.

Fixture: table t(id, x) contains (1,4), (2,5), (3,NULL), (4,5). Predicate P is x >= 5. No implicit filters, order, aggregation or pagination.

| Technique | Derive related tests | Expected observation |
|---|---|---|
| Ternary Logic Partitioning (TLP) | Compare the unfiltered query with UNION ALL of filters P, NOT P and P IS NULL. Parenthesize P. | IDs {2,4}, {1}, {3}. Combined bags match the original, including both 5 values. A two-way split loses ID 3. |
| Non-optimizing Reference Engine Construction (NoREC) | Compare COUNT(*) under WHERE P against a scan projecting CASE WHEN P THEN 1 ELSE 0 END for each row and summing client-side. | Both counts equal 2. Empty scan sums to zero. The transformation may still be optimized. Equal counts can mask swapped rows. |
| Pivoted Query Synthesis (PQS) | Select ID 3 as pivot. Evaluate P independently on its NULL value. Rectify the condition to (P) IS NULL so that it must select the pivot. Repeat for true and false pivots with P and NOT P. | Require the pivot ID in each result. Inclusion alone cannot detect unrelated extras. |
| Differential Query Execution (DQE) | From three fresh identical fixtures, SELECT IDs, UPDATE a separate marker, and DELETE using exactly P. Compare selected, changed and removed IDs. | All three sets must be {2,4}. Use unique stable IDs, a marker initially false, no triggers or cascades, and inspect before/after snapshots. |

Count each predicate shape × applicable transformation. Keep NULL, duplicates and empty inputs as distinct obligations. These simple transformations need a new equivalence argument for joins, aggregates, volatile functions or LIMIT.

## Sources

- [Moerman, FSM-based test methods](https://cadp.inria.fr/ftp/publications/others/Moerman-19.pdf) and [state identification sets](https://www.cs.ucr.edu/~gupta/teaching/206-12/Chapter-3.pdf)
- [TMAP Process Cycle Test](https://www.tmap.net/wiki/process-cycle-test-pct/)
- [Coupling coverage criteria](https://people.cs.gmu.edu/~tr-admin/papers/ISE-TR-99-05.pdf)
- [SQLancer oracle descriptions and primary papers](https://github.com/sqlancer/sqlancer) and [Rigger and Su, Pivoted Query Synthesis](https://www.usenix.org/conference/osdi20/presentation/rigger)
