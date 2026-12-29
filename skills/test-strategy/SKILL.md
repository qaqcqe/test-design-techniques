---
name: test-strategy
description: Decide at which level each test belongs (unit, integration, contract, end-to-end, manual) and how many of each, using the test pyramid, testing trophy and honeycomb. Use when planning a test strategy, choosing between unit, integration and E2E tests, writing or reviewing end-to-end tests, fixing a slow or flaky test suite, or when asked "should this be an E2E test?", "how many E2E tests do we need?" or "what is the test pyramid?".
---

# Test Strategy: levels, shapes and end-to-end tests

The `test-case-design` skill decides **which cases** to test. This skill decides **where** each case runs. The rule that matters most:

> **Test each behaviour at the lowest level that can catch its bug.**

A boundary in a pure function belongs in a unit test. "The payment provider's webhook updates the order" belongs in an integration or contract test. "A customer can buy something" belongs in an end-to-end test.

## Test levels

| Level | Scope | Speed | Catches | Misses |
|---|---|---|---|---|
| Static | Types, lint, schema checks | Instant | Typos, type errors, unsafe patterns | Wrong behaviour |
| Unit | One function or class, no I/O | Milliseconds | Logic, boundaries, rule combinations | Wiring, real dependencies |
| Component | One module with its in-process collaborators | Milliseconds | Module behaviour behind its interface | Real network and database |
| Integration | Real database, queue, filesystem or framework | Seconds | Queries, serialisation, configuration, transactions | Other services' behaviour |
| Contract | The shape of messages between services | Seconds | Breaking API changes | Business flows |
| End-to-end (system) | The deployed system through its UI or public API | Minutes | Wiring across every boundary, real user journeys | Cheap diagnosis: a failure says that something broke, not where |
| Acceptance / exploratory | People, against the real product | Hours | Usability, wrong requirements, surprises | Regressions at scale |

## Shapes

- **Test pyramid** (Mike Cohn; *The Practical Test Pyramid* by Ham Vocke on martinfowler.com): many unit tests, fewer integration tests, very few end-to-end tests. Lower tests are faster, cheaper and more precise.
- **Testing trophy** (Kent C. Dodds): static analysis at the base, then a **large integration layer**, some unit tests, and a few E2E tests. It suits front-end and JavaScript applications, where integration tests give the most confidence per unit of cost.
- **Honeycomb** (Spotify, for microservices): mostly integration tests of each service through its API, with few implementation-detail tests and few cross-service E2E tests.
- **Ice-cream cone** (anti-pattern): mostly manual and E2E tests with few unit tests. It is slow, flaky and expensive to diagnose.

The shapes disagree mainly about what "unit" and "integration" mean. Martin Fowler's conclusion in *On the Diverse and Fantastical Shapes of Testing* (2021): what matters is fast, reliable tests that fail for the right reasons. The shape matters less. Choose with the table below.

## Choosing the level for a case

| The case checks… | Level |
|---|---|
| A calculation, validation, boundary or rule combination | Unit |
| A state machine's transitions | Unit, plus one integration test per persisted transition |
| A database query, migration, transaction or index | Integration with a real database (containers), not mocks |
| Serialisation and API request or response shape | Integration or contract |
| Two services agreeing on a message | Contract |
| A dependency failing (timeout, 5xx, malformed response) | Integration with a fake or fault-injecting proxy |
| A full user journey that earns money or that users must never lose | End-to-end |
| Layout, visual appearance | Visual regression or component screenshot test |
| Usability, "does this make sense?" | Exploratory or acceptance testing by a person |

## End-to-end tests

### What E2E tests are for
- A handful of **critical journeys**: sign up, log in, the core action, payment, and data the user must never lose.
- Wiring that only exists in a deployed system: routing, authentication, configuration, CDN, real third-party sandboxes.
- A smoke test after every deployment.

### How to choose E2E cases
1. List the journeys and rank them by risk: `likelihood × impact`, where impact is revenue, data loss, legal exposure or number of users.
2. For the top journeys, cover the main flow and the one or two most damaging failure flows (payment declined, session expired in the middle of checkout).
3. Push every other variant (boundaries, rule combinations, error messages) **down** to unit or integration tests.

### How to keep E2E tests reliable
- **Data**: each test creates its own data through an API or seed script, and never depends on another test's data or on order.
- **Waiting**: wait for conditions (an element visible, a response received), never for fixed sleeps.
- **Selectors**: use roles, labels and test IDs, not CSS paths or text that changes.
- **Isolation**: tests can run in parallel; each starts from a clean session.
- **Flakiness**: quarantine a flaky test immediately, find the root cause (usually timing, shared data or environment), then fix it. Never hide it with retries alone.
- **Diagnosis**: keep a trace, screenshot, video and logs for every failure.
- **Budget**: the whole E2E suite should finish quickly enough to run on every merge. If it doesn't, push cases down a level.

## Red flags

| Symptom | Likely cause | Fix |
|---|---|---|
| The suite takes too long to run on every change | Too many E2E tests | Move variants down to unit or integration tests |
| Tests fail randomly | Timing, shared data, an unstable environment | Isolate the data, wait for conditions, quarantine and fix |
| Every refactor breaks many tests | Tests check implementation details | Test through public interfaces |
| All tests pass but production breaks | Mocks hide real behaviour | Add integration or contract tests with real dependencies |
| High coverage, bugs still escape | Weak assertions | Run mutation testing (see the `mutation-testing` skill) |
