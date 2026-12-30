# Modern and cross-cutting techniques

These techniques solve problems the classic ones cannot: there is no known expected value (the oracle problem), the input space is huge, or the system is distributed, visual, or non-deterministic.

---

## 1. Metamorphic testing

**Use when** you cannot know the exact correct output, but you know how outputs must **relate** to each other.

**Procedure**: define metamorphic relations, run a source input and a follow-up input, and check that the relation holds.

**Examples**
- Search: adding a filter returns a **subset** of the unfiltered results.
- Sorting: any permutation of the input gives the same sorted output.
- Pricing: doubling every quantity doubles the subtotal.
- Route planning: the reverse route has the same length on two-way roads.
- ML model: a slightly brighter image gets the same label.

## 2. Property-based testing

**Use when** a rule holds for **all** inputs of a kind.

**Procedure**: state properties (invariants, round trips, idempotence, comparison with a simpler model). A generator produces hundreds of random inputs and the framework **shrinks** any failure to the smallest example.

**Examples**: `decode(encode(x)) == x`; `discount <= subtotal`; `total >= 0`; applying the same migration twice is a no-op.

**Tools**: Hypothesis (Python), fast-check (JS/TS), QuickCheck (Haskell), jqwik (Java), rapid or gopter (Go), proptest (Rust).

## 3. Model-based testing (MBT)

**Use when** the behaviour can be modelled as a state machine or a flow, and there are too many paths to write by hand.

**Procedure**: build a model of the expected behaviour, then let a tool generate test sequences that meet a coverage goal (all states, all transitions, N-switch). Keep the model in version control; changing it regenerates the tests.

## 4. Fuzzing

**Use when** the code parses untrusted input: files, network protocols, APIs, deserialisers.

**Procedure**: feed large numbers of malformed or random inputs and watch for crashes, hangs, memory errors and assertion failures. Coverage-guided fuzzers mutate the inputs that reach new code.

**Tools**: AFL++, libFuzzer, `go test -fuzz`, Jazzer (JVM), Atheris (Python). For APIs: Schemathesis or RESTler, driven by the OpenAPI spec.

## 5. Random and statistical testing

**Use when** you want to estimate reliability as users will experience it.

**Procedure**: build an **operational profile** (how often each operation and each input class occurs in production) and sample test inputs from it (John Musa). Use it for reliability figures, not for finding rare bugs.

## 6. Risk-based test design

**Use when** time is limited, which is always.

**Procedure**: score each feature or each case: `risk = likelihood × impact`, each on a scale of 1 to 5. Likelihood comes from complexity, change rate, defect history and new technology. Impact comes from money, safety, legal exposure, data loss and number of users. Spend the most design effort, the strongest techniques and the earliest execution on the highest scores. Write down what you chose **not** to test.

FMEA (failure mode and effects analysis) is the formal version: list the failure modes, their effects, severity, occurrence and detection.

## 7. Contract testing

**Use when** services or apps talk to each other and end-to-end tests are slow or flaky.

**Procedure**: the consumer records the requests it makes and the responses it relies on (the contract). The provider's build verifies that it still meets every consumer contract. Both sides test independently and quickly.

**Tools**: Pact (consumer-driven), Spring Cloud Contract, schema-based checks against OpenAPI.

**Catches**: renamed fields, changed types, a removed endpoint, a new required field. Contract tests check message shape, not business behaviour.

## 8. Golden master, approval and snapshot testing

**Use when** legacy code has no specification, or the output is large (reports, rendered HTML, generated files).

**Procedure**: capture the current output as the approved "golden" version. Later runs compare against it, and any difference has to be reviewed and approved. Scrub out non-deterministic data first: timestamps, IDs, ordering.

**Tools**: ApprovalTests, Jest or Vitest snapshots, Verify (.NET).

**Risk**: if the golden output was wrong, the test protects the bug. Review the golden output when you approve it.

## 9. Differential and back-to-back testing

**Use when** two implementations should agree: old and new versions, two engines, a reference model and an optimised one, or two browsers.

**Procedure**: feed the same inputs to both and compare the outputs. Any disagreement is a bug in one of them. This works especially well when combined with random or fuzzed inputs.

## 10. Record and replay (traffic replay)

**Use when** real usage is the best source of cases.

**Procedure**: replay synthetic request fixtures against old and new local handlers. Compare responses and final state. Keep all dependencies in memory.

## 11. Fault injection with test doubles

**Use when** a dependency can fail, delay or duplicate an operation. Only simulate the outcome at a local interface. Use a fresh fake per test.

1. Specify the expected outcome, retry bound and durable side effects.
2. Run a successful control. Change one scripted reply to a timeout, unavailable service, malformed response or storage error. Use a virtual clock to model delays.
3. Assert the observable error or recovery, call count and final state. Reset the fake and check the next operation succeeds.

**Example** A fake order store records the order but loses its reply. Retry with the same key. If the contract promises idempotency, expect the original order ID and exactly one saved order. A success status alone could hide duplicates.

## 12. Symbolic and concolic execution

**Use when** you need inputs that reach specific deep branches.

**Procedure**: the tool treats inputs as symbols, collects the path constraints, and uses a solver to find concrete inputs that take each path. Concolic execution mixes concrete and symbolic runs.

**Tools**: KLEE (C), angr (binaries), Pex / IntelliTest (.NET).

## 13. Search-based test generation

**Use when** you want generated unit tests for existing code.

**Procedure**: a search algorithm (for example a genetic algorithm) evolves test inputs that maximise a coverage goal. Review the generated assertions: they encode current behaviour, not correct behaviour.

**Tools**: EvoSuite (Java), Pynguin (Python).

## 14. Visual regression testing

**Use when** layout, styling or rendering matters.

**Procedure**: take screenshots of key states in fixed environments, compare them pixel by pixel (or perceptually) with approved baselines, and review the differences. Stabilise fonts, animations, dates and data first.

**Tools**: Playwright `toHaveScreenshot`, Percy, Chromatic, BackstopJS.

## 15. LLM and AI system evaluation

**Use when** the system under test includes a language model or another non-deterministic AI component.

**Procedure**
1. Build a **golden set**: real questions with the expected facts or behaviour, covering each intent, each tool, and known failures.
2. Grade with **rubrics**: deterministic checks first (format, contains, tool called), then an LLM judge for qualities that cannot be checked deterministically. Calibrate the judge against human labels.
3. Run each case several times, because outputs vary, and track the pass **rate**.
4. Add **adversarial cases** (red-teaming): prompt injection inside documents or tool results, jailbreaks, attempts to leak data, off-topic requests, and the wrong language.
5. Re-run the whole set on every prompt or model change, and compare with the previous run.

## 16. Mutation testing

This evaluates the test suite rather than designing cases. It changes the code slightly and checks whether any test fails. See the `mutation-testing` skill, if it is installed.
