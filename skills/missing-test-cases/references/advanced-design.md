# Advanced design by failure mechanism

Read only the sections triggered by the change. These extend the five existing guides. A coverage criterion defines what to count. A generation method finds candidates. An oracle decides whether the result is correct. Keep these distinct. All numbers and product rules below are illustrative fixtures.

## 1. Interacting data and rules

| Signal and method | Derive a witness | Check and count |
|---|---|---|
| Different customer defaults · multiple base choice | Start with personal/card and business/invoice. Vary one factor per base, restoring that base before the next change. | Check defaults and each feasible single change per base. Track exceptions separately. |
| Validation order · robust combinations | Isolate each error first. Then combine missing address and expired coupon if precedence or aggregation matters. | Assert specified error set, order if promised, and zero writes. Count invalid pairs separately. |
| Coupled ranges · boundary intersections | For x,y ≥ 0 and x+y ≤ 10 test (0,10), (0,9), (0,11), (−1,10), (1,9), (5,5), (5,6). | Separate vertex, edge interior and exterior. Check each violated inequality independently. Use representable neighbors. |
| Numeric conversion · rounding and representation | For cent rounding compare decimal strings 1.004, 1.005, 1.006 and negative mirrors. Compare rounding each line with rounding total for two 0.005 items. | Under decimal half-up the two totals are 0.02 vs 0.01. Confirm the stage and mode before choosing. |
| Conditional options · constrained covering array | Enumerate full feasible assignments first. Project to t factors. A implies B and B implies C excludes A=1,C=0 even without an explicit A,C ban. | Count distinct feasible tuples. Preserve a separate rejection test for disallowed but externally submit-able inputs. |
| Critical cluster · variable strength | Cover all pairs globally and all triples within the named risk cluster. Add a known four-way regression explicitly. | Compare obligations for each strength. Never replace explicit business rules with sampled interactions. |
| Overlapping rules · extended-entry table | Columns use ranges and enums. For free shipping at ≥50 and express surcharge include express at 49.99 and 50.00. | Check both actions, conflict resolution and default. Merge columns only when all actions and side effects agree for every omitted value. |
| Sparse ongoing regressions · incremental combination repair | Project existing rows onto the new model. Revalidate old defaults. Add the feasible row covering the most remaining high-risk tuples, then recompute. | Report before/after missing sets. Unknown inputs grant no tuple credit. Greedy choice has no minimum-size guarantee. |

### Reproducible counterexample

For independent flags A,B,C, a fault triggered only by 111 survives the suite below. From the skill directory run:

```sh
python3 scripts/interactions.py <<'JSON'
{"factors":["A","B","C"],"strength":2,"groups":[["A","B","C"]],"forbid":[],
"rows":[{"A":0,"B":0,"C":0},{"A":0,"B":1,"C":1},{"A":1,"B":0,"C":1},{"A":1,"B":1,"C":0}]}
JSON
```

Expect exit 2 and 16/20 designed obligations (12/12 pairs plus 4/8 triples). Missing 001, 010, 100, 111. Removing groups gives exit 0 for pairs alone. Exit 1 means invalid input. Each forbid object bans its matching partial assignment. Each group adds a full joint projection. Use unique JSON keys and complete integer rows. Standard library only, 1–12 Boolean factors, exponential enumeration. For larger or multi-valued models use ACTS or PICT and independently audit projections. This script never runs product tests or inspects assertions.

## 2. Predicates and code paths

Use a truth table for the pure predicate first. Record actual evaluation separately for short-circuit logic. For P = A OR (B AND C), bits below are ABC.

- **General active clause coverage (GACC)**. For each major clause choose both values in contexts where flipping that clause alone flips P. For A, 000 and 110 qualify. Minor values can change. In general the pair need not change P.
- **Correlated active clause coverage (CACC)**. Additionally require opposite P outcomes for the selected pair. For B, 001 and 011 qualify. Record witnesses per clause.
- **Restricted active clause coverage (RACC)**. Keep all minor values fixed. A uses 000/100, B uses 001/011, C uses 010/011. Document coupled clauses that prevent unique-cause pairs.
- **Inactive clause coverage (GICC/RICC)**. Find contexts where flipping the major clause preserves P. For B at P=true use 100/110 and at P=false use 000/010. Restricted pairs fix minors. General pairs may vary minors within an outcome. Track both outcomes and infeasibility per clause. Check observable side effects as well.
- **Unique true and near false points**. For a disjunction of products choose a row satisfying just one term (011 isolates BC). Flip each literal of that term to make the whole predicate false (001,010). Count term and literal witnesses. Do not infer full MUMCUT coverage from these examples.
- **Edge-pair coverage**. Enumerate feasible adjacent edges including loops. On entry→retry→retry→done include retry→retry→retry if permitted. One loop traversal misses this pair. Record paths actually taken.
- **Prime path coverage**. Enumerate simple paths including simple cycles, remove proper contiguous subpaths of others, then extend each remaining path to entry/exit. For a diamond with a cross-edge include both direct arms and the crossover. Name any allowed detours. Cap enumeration explicitly and report unfinished obligations.
- **Definition-use refinements**. Track each definition to computation uses at nodes and predicate uses on edges without intervening redefinition. For price overwritten by discount before tax, test both original→tax and discount→tax. Distinguish one use per definition, every reachable use, and every required definition-clear simple path.
- **RIPR fault reasoning**. For a suspected ≥ changed to > at 50, reach the comparison, cause divergence at 50, remove downstream masking (no other free-shipping rule), then assert the final fee. A status-only test misses the fault. Record the first missing link for each surviving seeded fault.

## 3. Event order and state

| Trigger | Construction | Oracle and stopping criterion |
|---|---|---|
| Distinct events can reorder · sequence covering arrays | For three independent events A,B,C, ABC and CBA contain every ordered pair as a subsequence. AC in ABC is non-adjacent. | Count feasible ordered subsequences of selected length. For adjacency use transition pairs. For repeats add explicit AA and ABA traces. |
| Hidden history · distinguishing sequences | Reach the same visible cart via empty checkout and refund. Apply the same next action, redeem credit. | Compare credit against each history's ledger. Count history pairs distinguished by a suffix. Mark unobservable differences unknown. |
| Large machine · transition cover with suffix checks | Pick a path from reset to each reachable state. Append each outgoing transition and a probe that distinguishes the intended destination from alternatives. | Check response and destination via probe, including self-loops. Record unverified destinations if no probe exists. |
| Guard changes with time · timed transitions | Freeze the clock. For expiry at 60 s, try 59.999, 60, 60.001 from fresh fixtures and advance across expiry while queued. | Assert against the specified acceptance or execution clock. Track each guard × edge × time region. |
| Stateful properties · rule-based generation | Generate create(k), add(k,2), remove(k,1), delete(k), read(k). Reuse returned IDs, maintain an independent map, generate invalid operations separately. | Compare after every step. Save seed and minimized action list. Report step budget, visited transitions and uncovered guards. |
| Commutativity · partial order reasoning | Swap two independent cart additions. Also swap add and clear on the same cart. | Compare normalized snapshots only for promised independence. For dependent pairs check both ordered outcomes. Never prune orders with shared quotas or events. |

## Research map

- [ISO 29119-4 public scope](https://www.iso.org/standard/79430.html) and [ISTQB Advanced Test Analyst v4 chapter 3](https://istqb.org/wp-content/uploads/sdm-uploads/ISTQB-CTAL-TA-Syllabus-v4.0-EN.pdf) anchor the classification. The existing guides already address domain, combinations, random, CRUD, state, scenarios, tables, metamorphic relations, charters and checklists. Crowd testing is a delivery approach. For device diversity recruit an approved cohort with synthetic fixtures and trace results per device.
- [NIST event sequences](https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/combinatorial-methods-in-testing/event-sequence-testing) and [PICT constraints and submodels](https://github.com/microsoft/pict/blob/main/doc/pict.md) inform sections 1 and 3.
- [GMU logic criteria](https://cs.gmu.edu/~johnsonb/fall24/slides/Lecture_10_SemLogicCoverage.pdf) and [graph and logic exercises](https://cs.gmu.edu/~offutt/softwaretest/exer-student.pdf) inform section 2.
- [Hypothesis state machines](https://hypothesis.readthedocs.io/en/latest/stateful.html) supports generated stateful checks.

This is a curated extension with original examples. No exhaustive inventory or ISO conformance claim.
