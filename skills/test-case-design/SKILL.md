---
name: test-case-design
description: Derive a complete set of test cases from a spec, user story, API, UI flow, bug report or code, so that boundaries, invalid inputs, rule combinations, state transitions, failures and edge cases are not missed. Use when writing test cases, a test plan or tests for a feature or bug fix, when reviewing test coverage, when asked "what should we test?", "what cases are missing?", "write tests for X", or when applying equivalence partitioning, boundary value analysis, decision tables, state transition, pairwise, or any other test design technique.
---

# Test Case Design

Agents and people under-test in the same predictable ways: happy path only, one value per partition, no boundaries, no invalid partitions, rules tested one at a time, no state history, and no time, concurrency or failure cases. This skill replaces "think of some cases" with a process: **model → techniques → cases → missing-case sweep → coverage matrix → level**.

A case list is not done until every element of the model is covered and the sweep finds nothing new.

## The process

Do all six steps, in order. Do not start writing cases before step 1 is written down.

### 1. Build the test model

From the spec, code or conversation, list:

- **Inputs**: every field, parameter, header, query string, config value, feature flag, file, and the clock. For each: type, valid range or format, required or optional, default.
- **Outputs**: return values, UI states, messages, stored data, emitted events, side effects (email, payment, log).
- **Rules**: each business rule as `if <conditions> then <action>`.
- **States**: each entity with a lifecycle, its states and the events that move it.
- **Flows and actors**: main flow, alternate flows, roles and permissions.
- **Dependencies**: database, network, third-party API, queue, filesystem, clock. Each one can be slow, fail, or return garbage.
- **Quality expectations**: performance, security, accessibility, localisation, compatibility.
- **Unknowns**: anything the spec does not say. Write each as a question plus the assumption you will test against, and give every assumption a case so it is visible.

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

Follow each chosen technique's procedure from the references. Each case records ID, technique, the model elements it covers, level, preconditions, input and expected result.

- **Use concrete values.** Write `a@b.co` and `100.00`, not "a valid email" or "a large amount".
- **Make the expected result checkable**: an exact value, message, state, or HTTP status. Never write "works correctly" or "handles it gracefully".
- **Put one invalid input in each negative case**, so that one error cannot hide another.
- **Name the oracle** when the expected value is not obvious: the spec line, the calculation, or the property used.

### 4. Run the missing-case sweep

Go through [references/missing-case-checklist.md](references/missing-case-checklist.md) category by category. For each category write either the case IDs that cover it, or `N/A` with a reason. A category you did not mention counts as missed.

### 5. Build the coverage matrix and gap report

Rows are every element from step 1: each partition, each boundary, each rule combination, each transition, each flow, each dependency failure, each assumption. The cell lists the covering case IDs. An empty row is a gap: add a case, or state why it is out of scope. End with the counts: elements, covered, gaps.

### 6. Put each case at the right level

Use the lowest level that can catch the bug: unit before integration, integration before end-to-end. Keep end-to-end for flows that cross real boundaries. See the `test-strategy` skill.

If a test suite already exists, also use the `mutation-testing` skill to find faults the suite cannot detect.

## Output format

```markdown
## Test model
Inputs, outputs, rules, states, flows, dependencies, quality expectations, unknowns.

## Test cases
| ID | Title | Technique | Covers | Level | Preconditions | Input | Expected |

## Missing-case sweep
| Category | Cases or N/A + reason |

## Coverage matrix
| Model element | Cases |
Elements: N · Covered: N · Gaps: N

## Gaps, assumptions, questions
```

For a small function, keep each section short, but never drop steps 1, 4 or 5. They are what catch the missing cases.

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
