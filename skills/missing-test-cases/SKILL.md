---
name: missing-test-cases
description: Also called missed-test-case. Find missing test cases, edge cases and regression risks when reviewing a pull request, fixing a bug, adding a feature or auditing test coverage. Use for test design from code, specs, APIs and UI flows. Review unit, API and end-to-end tests for weak assertions and mutation testing gaps. Check existing assertions, then prioritize gaps with concrete inputs and expected results. Apply equivalence partitioning, boundary value analysis, decision tables, pairwise testing and state transitions where relevant.
---

# Missing Test Cases

Produces a test case list you can audit: every case tied to a technique, the rule it covers and a priority, followed by a missing-case sweep, a coverage count and the assumptions that need confirming. If code was asked for, it then writes and runs the tests.

The usual gaps it is built to close: happy path only, one value per partition, no boundaries, no invalid partitions, rules tested one at a time, no state history, and no time, concurrency or failure cases.

The process is **model → techniques → cases → missing-case sweep → coverage → level → tests**. A case list is not done until every element of the model is covered and the sweep finds nothing new.

For failure scenarios, use synthetic inputs and in-process fakes only. Leave host settings, services, shared resources and live traffic untouched. If no fake is available, propose a test seam and label the case unexecuted.

## Find more faults per case

For broad regression or a missed-bug audit, build an independent oracle before expanding inputs. Follow the user's budget. Keep focused reviews small.

1. Draw a dependency map from each input through derived values, guards and transformations to observable results. List plausible faults per rule: swapped precedence, comparison on the wrong side, wrong rounding stage, stale state, omitted charge, accidental discount or cap. A candidate earns priority when the expected result would differ under one of those faults.
2. **Unmask each check.** Start with valid, active companion fields. Change one field across a boundary while keeping later clamps, waivers and early exits from hiding the difference. For invalid partitions, test one invalid field at a time and each pair of simultaneous failures to verify precedence. Include nonzero companions when a neutral value can bypass validation.
3. **Cross effective boundaries.** Solve for thresholds on derived totals, remainders, dates and remaining capacity, then test just below, at and above in raw inputs. For repeating bands, include interior transitions and the final partial band. Cross these witnesses with applicable modes, especially interacting flags and exceptional categories. For staged computations, choose values that distinguish per-item from aggregate rounding and one operation order from another.
4. **Generate in layers.** First retain a small core of distinct fault witnesses. Then parameterize feature-specific partitions and constrained pairwise combinations. For a small set of coupled factors, exhaust the relevant decision table at each critical boundary. Check each observable component. Include an example where two correct-looking paths diverge. Avoid a blind Cartesian product of all fields.
5. **Measure separately.** Deduplicate by typed inputs and ordered history. Report passing distinct cases, distinct reproducible faults detected, and unresolved risks separately. If a budget is fixed, replace redundant rows only after checking earlier fault coverage survives. Separate post-hoc fixes from blind evaluation. Never treat simulated faults as production bugs.

## Large configuration spaces

When many categorical inputs jointly affect a result, a large row count can conceal missing combinations. Use a deterministic covering array with a reference oracle. For broad regression with cheap pure functions and at least eight coupled factors, first cover every valid pair, then escalate through triples and higher strengths while feasible. Choose the highest practical strength from the budget and execution cost. For independent factors, a useful construction is to place every assignment of the largest interacting subset into rows and fill other columns with balanced permutations that vary across those rows. Measure uncovered tuples on other subsets, then add rows for missing combinations. Do not stop at a fixed interaction strength. Given a broad coverage request, raise strength while the space is tractable. For each strength t, compute the product of the t largest domain sizes as a lower bound on exhaustive rows for independent factors. Try to cover the strongest feasible interactions under budget. Where exhaustive tables are too expensive, stratify rows over large domains and vary remaining columns independently across cycles. Quantify the holes by enumerating uncovered tuples when feasible and generate targeted repairs. Reserve some budget for guard and arithmetic witnesses. Stop when further rows would repeat tested interactions without a new fault hypothesis, or at the user's limit. Include guard-specific witnesses separately. Keep the small directed core first. Never claim exhaustive coverage from a sample.

## Deep coverage for stateful features

For a broad regression suite on a complex feature, expand by **distinct failure opportunities**. Keep focused reviews small. Honor explicit limits and retain the existing concurrency and boundary checks.

1. Derive an independent expected-state table from the contract. For a small finite workflow enumerate all reachable histories up to completion, including intermediate and terminal prefixes. Keep histories with the same totals when their committed requests, order or side effects differ. For cycles, bound depth and document the cutoff.
2. Generate a parameterized transition matrix. At each prefix try each legal action shape, a representative over-limit action per dimension, and each relevant invalid class. Cross validation with real state changes such as an exhausted dimension. Verify response and full state after every step.
3. For each committed operation in each history, revisit its identity after intervening work. Try the original payload and each materially different valid payload under that identity, including cases where validation precedence matters. Check the historical response and absence of new effects.
4. At each reachable failure point, combine a failed attempt with each distinct recovery action: same request, changed payload on the same key, intervening successful work then retry, and repeated failure. Check rollback and subsequent progress. Test racing duplicates, competing actions and failure versus success against all legal serial outcomes.
5. Keep one case per distinct precondition, ordered action sequence and expected observation. Deduplicate equivalent traces, cosmetic key changes and repeated examples within a partition. Never split assertions for a count. Report the matrix dimensions, exclusions and remaining risks. If the space is large, cover high-risk interactions first and sample the rest with a recorded seed.

## The process

Do the steps in order. Do not start writing cases before step 1 is written down.

If tests already exist for the target, read them first. Map them into the model and coverage matrix, and report only the gaps, highest risk first. Cite the closest existing test and explain which assertion is missing. Label unverified assumptions and distinguish proposed tests from tests actually run.

### 1. Build the test model

From the spec, code or conversation, list the elements below and give each one a short ID (`I1` input, `O1` output, `R1` rule, `S1` state, `F1` flow, `D1` dependency, `A1` assumption). Cases refer to these IDs.

- **Inputs**: every field, parameter, header, query string, config value, feature flag, file, and the clock. For each: type, valid range or format, required or optional, default.
- **Outputs**: return values, UI states, messages, stored data, emitted events, side effects (email, payment, log).
- **Rules**: each business rule as `if <conditions> then <action>`.
- **States**: each entity with a lifecycle, its states and the events that move it.
- **Flows and actors**: main flow, alternate flows, roles and permissions.
- **Dependencies**: database, network, third-party API, queue, filesystem, clock. Each one can be slow, fail, or return garbage.
- **Quality expectations**: performance, security, accessibility, localisation, compatibility.
- **Unknowns**: anything the spec does not say. Write each as a question plus the assumption you will test against, and give every assumption a case so it is visible. If one unknown changes many expected results (rounding mode, reject vs truncate, which discount wins), ask the user before writing the cases.

### 2. Choose techniques for every model element

| Model element | Always apply | Add when |
|---|---|---|
| Each input | Equivalence partitioning (valid **and** invalid partitions) + boundary value analysis | Inputs constrain each other → domain analysis. Structured format (date, email, JSON, ID) → syntax testing |
| Each output | Output partitioning (one case per distinct output class) | No exact expected value is known → metamorphic or property-based testing |
| Rules | Decision table over the combinations of conditions | Tangled logic → cause-effect graph. Many independent parameters → pairwise or classification tree |
| States | State transition: every valid transition **and** invalid events in each state | Sequences matter → N-switch coverage. Large model → model-based testing |
| Flows | Use case: main, alternate and exception flows | Realistic messy usage → scenario testing |
| Stored entities | CRUD matrix | Old data or old clients exist → backward-compatibility cases |
| Dependencies | Simulate failures, timeouts, delays, malformed or duplicate replies with local test doubles | Several services → contract testing |
| Code is available | Branch coverage; MC/DC on critical decisions; loop testing | Data passed through many variables → data-flow testing |
| Everything | Error guessing through the missing-case sweep (step 4) | Limited time → risk-based prioritisation, never silent deletion |

How to apply each technique, with worked examples:

- [references/black-box.md](references/black-box.md): specification-based techniques
- [references/white-box.md](references/white-box.md): structure-based techniques
- [references/experience-based.md](references/experience-based.md): error guessing, exploratory, attacks, tours, heuristics
- [references/collaboration.md](references/collaboration.md): acceptance criteria, ATDD, example mapping
- [references/modern.md](references/modern.md): metamorphic, property-based, fuzzing, contract, golden master, simulated dependency failures, LLM evals and more

### 3. Derive the cases

Follow each chosen technique's procedure from the references. Each case records ID, technique, the model element IDs it covers, level, priority (`P1` high risk, `P2`, `P3`), preconditions, input and expected result.

- **Use concrete values.** Write `a@b.co` and `100.00`, not "a valid email" or "a large amount".
- **Make the expected result checkable**: an exact value, message, state, or HTTP status. Never write "works correctly" or "handles it gracefully".
- **Put one invalid input in each negative case**, so that one error cannot hide another.
- **Take expected values from the spec, never from the implementation.** Code under test cannot be its own oracle.
- **Name the oracle** when the expected value is not obvious: the spec line, the calculation, or the property used.

### 4. Run the missing-case sweep

Go through [references/missing-case-checklist.md](references/missing-case-checklist.md) category by category. For each category write either the case IDs that cover it, or `N/A` with a reason. Categories that are N/A for the same reason can share one line, for example `N/A (pure function, no I/O): 7, 8, 9, 11`. A category you did not mention counts as missed.

### 5. Build the coverage matrix and gap report

Check that every element ID from step 1 (and every partition, boundary, rule combination and transition within it) appears in the `Covers` column of at least one case. An element with no case is a gap: add a case, or state why it is out of scope. Report: `Elements: N · Covered: N · Gaps: <IDs or none>`.

### 6. Put each case at the right level

Use the lowest level that can catch the bug: unit before integration, integration before end-to-end. Keep end-to-end for flows that cross real boundaries. See the `test-pyramid` skill, if it is installed.

### 6a. Challenge the strongest existing test

For a changed rule, bug fix or coverage audit, start with the highest-impact observable failure. Work within the requested scope. In review or design mode, reason on paper only. A green suite alone cannot show which faults it detects.

1. **Pin the rule.** Cite the requirement, contract or confirmed incident and the closest existing assertion. Separate conflicting sources or inferred rules into questions. Without an independent expected result, report an unresolved oracle and skip the verdict.
2. **Try to fool the suite.** Pick one plausible wrong behavior at a time, such as an inverted boundary, dropped side effect, stale state or duplicate retry. State a concrete input or sequence where correct and faulty outcomes diverge. Check whether any current assertion observes that difference. Distinguish a missing input from a weak assertion or a mock that bypasses the risk.
3. **Verify when execution is in scope.** Use the project's configured mutation runner or a disposable isolated copy with synthetic data and external effects disabled. Never edit the working implementation to seed faults. Run a stable green baseline first. Apply one fault, run the same focused tests, then discard the copy. If isolation, tooling or a stable baseline is unavailable, give a proposed check and the blocker. Stop on baseline failure and investigate separately.
4. **Interpret evidence.** A relevant assertion failure kills the fault. Passing tests on a reached, behavior-changing fault mean it survived. Report unreached code separately. A timeout, build error, unrelated failure or flake is inconclusive. Claim equivalence only with a domain argument. Otherwise mark unknown. Never count a prediction as a run.
5. **Close the gap.** When test edits are requested, add the smallest discriminating check at the lowest faithful level. Show it fails for the intended reason on the faulty variant and passes on clean code, then rerun the affected suite. Keep unresolved risk visible. Stop once the selected risk is demonstrated or the time budget expires.
6. **Reuse incident evidence.** For a confirmed escape, derive a regression from the sanitized trigger, violated rule and observable consequence. Inspect sibling paths sharing that rule for the same omission. Link the case ID to the issue in existing project tests or notes when edits are in scope. Never copy customer data or assume a sibling is broken.

Example — integer totals qualify for free shipping from 100000 with no upper limit. Checks at 99999, 100000 and 100001 all miss a mistaken cap at 120000. Keep the boundary checks and add 150000 → free. Changing `>= 100000` to `> 99999` is equivalent on this integer domain.

Report one compact line per selected risk, highest impact first. Include rule, nearest test, fault, distinguishing input, expected vs faulty outcome, evidence (predicted or observed with command and result), and remaining risk. If only gaps were requested, omit already detected faults.

Use the `mutation-testing` skill if installed for runner-specific guidance.

### 6b. Challenge a suspected bug before counting it

For each high-impact finding, try to disprove the diagnosis. Identify the strongest alternative (fixture residue, stale mock, clock skew, ambiguous contract, or another test). Choose the smallest control that separates it from a product defect. For example, if a retry appears to create a second order, compare one submission with a retry using the same key on separate clean fixtures. Check persisted order IDs, since two success responses can describe the same order. If the symptom occurs only after another test, preserve that sequence and distinguish legitimate shared state from fixture leakage.

When execution is authorized, replay in isolation with recorded inputs, seed and clock. If the control contradicts the diagnosis, withdraw or reclassify it. Keep unverified observations separate from confirmed defects. Group failures by demonstrated common cause and retain their case IDs. If causality is unclear, report symptom clusters with the check that would split or merge them. For A/B claims, use the same clean snapshot, held-out faults and time budget. Report gains and previously caught faults now missed. When the baseline is zero, give absolute counts.

### 7. Write the tests, if code was asked for

If the user asked for tests rather than a list of cases, write one test per case ID in the project's existing framework, style and folder layout. Use parameterised tests (table-driven) for partition and boundary rows. Put the case ID in each test name. Run the tests.

A failing test is a possible bug in the code: report it with the case ID. Never change an expected value to match the actual output unless the spec says the expected value was wrong.

## Output format

```markdown
## Test model
I1… inputs, O1… outputs, R1… rules, S1… states, F1… flows, D1… dependencies, A1… assumptions

## Test cases
| ID | Title | Technique | Covers | Level | Priority | Input | Expected |

## Missing-case sweep
| Category | Cases or N/A + reason |

## Coverage
Elements: N · Covered: N · Gaps: <IDs or none>

## Fault challenges (when relevant)
Case ID · closest test · fault · witness · evidence · residual risk

## Questions and assumptions
```

For a small function, keep each section short: a few lines of model, one shared N/A line in the sweep. Never drop steps 1, 4 or 5. They are what catch the missing cases.

## Red flags: you are about to miss cases

| Thought | Do this instead |
|---|---|
| "Happy path plus a couple of errors is enough" | Every invalid partition and every boundary gets its own case |
| "I'll test the min and the max" | Test both sides of each boundary: `min-1, min, max, max+1`, and add `min+1, max-1` for the 3-value variant |
| "Each rule gets one test" | Rules interact. Build a decision table over the combinations |
| "The spec doesn't mention it" | Unspecified behaviour is an assumption. List it and give it a case |
| "That edge case is unlikely" | Rank it with risk-based prioritisation; do not delete it |
| "There are too many combinations" | Use pairwise or a classification tree. Do not skip them |
| "Coverage is 90%, so we're done" | Coverage shows what ran, not what was checked. Use mutation testing |
| "We'll catch it in E2E" | Test it at the lowest level that can catch it |
| "Expected: shows an error" | Which error, which text, which status, and what state is left behind? |
