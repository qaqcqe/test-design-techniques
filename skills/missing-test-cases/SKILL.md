---
name: missing-test-cases
description: Find missing test cases, edge cases and regression risks when reviewing a pull request, fixing a bug, adding a feature or auditing test coverage. Use for test design from code, specs, APIs and UI flows. Check existing assertions, then prioritize gaps with concrete inputs and expected results. Apply equivalence partitioning, boundary value analysis, decision tables, pairwise testing and state transitions where relevant.
---

# Missing Test Cases

Produces a test case list you can audit: every case tied to a technique, the rule it covers and a priority, followed by a missing-case sweep, a coverage count and the assumptions that need confirming. If code was asked for, it then writes and runs the tests.

The usual gaps it is built to close: happy path only, one value per partition, no boundaries, no invalid partitions, rules tested one at a time, no state history, and no time, concurrency or failure cases.

The process is **model → techniques → cases → missing-case sweep → coverage → level → tests**. A case list is not done until every element of the model is covered and the sweep finds nothing new.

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
| Dependencies | Fault injection: fail, time out, slow, malformed, duplicate | Several services → contract testing |
| Code is available | Branch coverage; MC/DC on critical decisions; loop testing | Data passed through many variables → data-flow testing |
| Everything | Error guessing through the missing-case sweep (step 4) | Limited time → risk-based prioritisation, never silent deletion |

How to apply each technique, with worked examples:

- [references/black-box.md](references/black-box.md): specification-based techniques
- [references/white-box.md](references/white-box.md): structure-based techniques
- [references/experience-based.md](references/experience-based.md): error guessing, exploratory, attacks, tours, heuristics
- [references/collaboration.md](references/collaboration.md): acceptance criteria, ATDD, example mapping
- [references/modern.md](references/modern.md): metamorphic, property-based, fuzzing, contract, golden master, chaos, LLM evals and more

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

If a test suite already exists, also use the `mutation-testing` skill, if it is installed, to find faults the suite cannot detect.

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
