---
name: missing-test-cases
description: Find missing test cases, edge cases and regression risks when reviewing a pull request, fixing a bug, adding a feature or auditing test coverage. Use for test design from code, specs, APIs and UI flows. Check existing assertions, then prioritize gaps with concrete inputs and expected results. Apply equivalence partitioning, boundary value analysis, decision tables, pairwise testing and state transitions where relevant.
---

# Missing Test Cases

Produces a test case list you can audit: every case tied to a technique, the rule it covers and a priority, followed by a missing-case sweep, a coverage count and the assumptions that need confirming. If code was asked for, it then writes and runs the tests.

The usual gaps it is built to close: happy path only, one value per partition, no boundaries, no invalid partitions, rules tested one at a time, no state history, and no time, concurrency or failure cases.

The process is **model → techniques → cases → missing-case sweep → coverage → level → tests**. Stop when the chosen obligations have witnesses or explicit gaps and the sweep is accounted for. A finite sweep cannot prove completeness.

## The process

Do the steps in order. Do not start writing cases before step 1 is written down.

For a patch, trace changed behavior through callers, stored data and downstream effects. Derive one regression that distinguishes the previous behavior from the intended one and one nearby unchanged control. If behavior should be preserved, compare both versions against a trusted contract. Record what could not be inspected.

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
| Each input | Equivalence partitioning (valid **and** invalid partitions) + boundary value analysis for ordered domains | Inputs constrain each other → domain analysis. Structured format (date, email, JSON, ID) → syntax testing |
| Each output | Output partitioning (one case per distinct output class) | No exact expected value is known → metamorphic or property-based testing |
| Rules | Decision table over the combinations of conditions | Tangled logic → cause-effect graph. Many independent parameters → pairwise or classification tree |
| States | State transition: every valid transition **and** invalid events in each state | Sequences matter → N-switch coverage. Large model → model-based testing |
| Flows | Use case: main, alternate and exception flows | Realistic messy usage → scenario testing |
| Stored entities | CRUD matrix | Old data or old clients exist → backward-compatibility cases |
| Dependencies | Fault injection: fail, time out, slow, malformed, duplicate | Several services → contract testing |
| Code is available | Branch coverage; MC/DC on critical decisions; loop testing | Data passed through many variables → data-flow testing |
| Everything | Error guessing through the missing-case sweep (step 4) | Limited time → risk-based prioritisation, never silent deletion |

For every relevant row select a criterion and state the bug it could reveal. Load only applicable guides. For large spaces name the bound, constraints and remaining risk. Keep explicit business rules even when sampling configurations.

- [Boundary and operator design](references/boundary-operators.md) for independent range products, sloped thresholds, Boolean gates and relational substitutions. Choose the smallest design exposing the target fault.
- [Interaction and history design](references/interactions-history.md) for distinguishing fault-producing combinations, repeated tuple coverage, legal and forbidden event pairs, return paths and cross-process data lifecycles.
- [Partitions, Boolean rules and grammar](references/partition-logic-grammar.md) for weak/strong normal and robust classes, MUMCUT, grammar k-paths and adaptive random sampling.
- [State, coupling and query design](references/state-coupling-query.md) for W/Wp conformance, process cycles, cross-call definitions and uses, or SQL predicates involving NULL and duplicates.
- [Advanced design](references/advanced-design.md) §1 for coupled boundaries, competing validations and constrained or mixed-strength combinations, §2 for clause independence, masking, paths and weak assertions, §3 for event order, clocks and stateful generation. For small Boolean models optionally run [the interaction audit](scripts/interactions.py) as shown in §1.
- [System design](references/system-design.md) for concurrent data, retries, recovery, migration, workload, accessibility, Unicode and agent actions. Select the matching recipe and record its observable evidence.

- [references/black-box.md](references/black-box.md): specification-based techniques
- [references/white-box.md](references/white-box.md): structure-based techniques
- [references/experience-based.md](references/experience-based.md): error guessing, exploratory, attacks, tours, heuristics
- [references/collaboration.md](references/collaboration.md): acceptance criteria, ATDD, example mapping
- [references/modern.md](references/modern.md): metamorphic, property-based, fuzzing, contract, golden master, chaos, LLM evals and more

### 3. Derive the cases

Follow each chosen technique's procedure from the references. Each case records ID, technique, the model element IDs it covers, level, priority (`P1` high risk, `P2`, `P3`), preconditions, input and expected result.

- **Use concrete values.** Write `a@b.co` and `100.00`, not "a valid email" or "a large amount".
- **Make the expected result checkable**: an exact value, message, state, or HTTP status. Never write "works correctly" or "handles it gracefully".
- **Isolate each invalid input first** to prevent masking. Add multi-error cases for precedence, aggregation or interaction risks.
- **Take expected values from the spec, never from the implementation.** Code under test cannot be its own oracle.
- **Name the oracle** when the expected value is not obvious: the spec line, the calculation, or the property used.

### 4. Run the missing-case sweep

Go through [references/missing-case-checklist.md](references/missing-case-checklist.md) category by category. For each category write either the case IDs that cover it, or `N/A` with a reason. Categories that are N/A for the same reason can share one line, for example `N/A (pure function, no I/O): 7, 8, 9, 11`. A category you did not mention counts as missed.

### 5. Build the coverage matrix and gap report

Break each element into named obligations such as R1.row3 or S1.paid.cancel. For each criterion list the feasible set or explain why its size is unknown. Record exclusions with evidence. Keep unknown feasibility, missing oracles and deferred work visible. A budget cut never makes an obligation infeasible.

Map each obligation to a concrete stimulus, case ID and observable check. For existing tests cite the file and assertion. A matching ID, line hit or HTTP 200 alone cannot establish a fee check. Count distinct obligations once per criterion. Separate proposed designs, existing assertions and observed run results. A failed assertion is evidence of a check and a failing result. Never count a proposed test as passed.

Report element coverage only when all selected obligations for that element have checkable cases. Include partial elements in gaps. For incomplete models label the denominator unknown and list known witnesses. Do not combine unrelated criteria into a percentage.

### 6. Put each case at the right level

Use the lowest level that can catch the bug: unit before integration, integration before end-to-end. Keep end-to-end for flows that cross real boundaries. See the `test-pyramid` skill, if it is installed.

If a test suite already exists, also use the `mutation-testing` skill, if it is installed, to find faults the suite cannot detect.

### 7. Write the tests, if code was asked for

If the user asked for tests rather than a list of cases, write one test per case ID in the project's existing framework, style and folder layout. Use parameterised tests (table-driven) for partition and boundary rows. Put the case ID in each test name. Run the tests.

A failing test is a possible bug in the code: report it with the case ID. Never change an expected value to match the actual output unless the spec says the expected value was wrong.

## Output format

```markdown
## Test model
I1… inputs, O1… outputs, R1… rules, S1… states, F1… flows, D1… dependencies, A1… assumptions

## Test cases
| ID | Title | Technique | Covers | Level | Priority | Preconditions | Input | Expected / oracle |

## Missing-case sweep
| Category | Cases or N/A + reason |

## Coverage
| Criterion | Feasible | Designed | Existing checks | Run evidence or unrun | Gap IDs / exclusions |

Elements: N · Covered: N · Gaps: <IDs or none>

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
| "There are too many combinations" | Model constraints, cover critical clusters and report untested combinations |
| "Coverage is 90%, so we're done" | Coverage shows what ran, not what was checked. Use mutation testing |
| "We'll catch it in E2E" | Test it at the lowest level that can catch it |
| "Expected: shows an error" | Which error, which text, which status, and what state is left behind? |
