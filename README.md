# Find missing test cases in pull requests and bug fixes

[Tiếng Việt](README.vi.md) · [Find the skill on skills.sh](https://skills.sh/qaqcqe/test-design-techniques/missing-test-cases) · [Try a Playwright review](#try-a-playwright-review)

Give your AI coding agent a diff, a spec or an existing test suite. It checks 14 categories of commonly missed cases and ties each proposed test to a rule, a concrete input and an expected result.

> Try it on a PR — “Use `missing-test-cases` to review this diff. Show only gaps in the existing tests, highest risk first. For each gap, give me the assertion that would catch the bug.”

[See a checkout example](#what-you-get) · [Inspect the evaluation and its limits](#evaluation) · [Read the skill](skills/missing-test-cases/SKILL.md)

```bash
npx skills add qaqcqe/test-design-techniques --skill missing-test-cases
```

Works with Claude Code, Codex, Cursor, OpenCode, Gemini CLI and [other agents](https://github.com/vercel-labs/skills). Listed on [skills.sh](https://skills.sh/qaqcqe/test-design-techniques).

## Try a retry bug in a minute

Ask your agent to review this case with `missing-test-cases`.

> An order is saved but the first reply times out. The client must retry once with the same key and receive the original order ID. Our test checks only the returned ID. What could still go wrong? Give a concrete input and the smallest missing assertions. Use an in-memory fake.

A duplicate write can return the right ID. A client could also fabricate a successful response. For key `A`, check two attempts with the same key, one stored order and the original ID. Simulate the lost reply after the first save.

Run the [standalone demo](evals/fault-challenge/check.py) from a checkout with Python 3.8+.

```bash
python3 evals/fault-challenge/check.py
```

| Deliberate fault | Original checks | Extended checks |
|---|---|---|
| Excludes the shipping threshold | Caught | Caught |
| Adds a shipping upper limit | Missed | Caught |
| Writes a duplicate order | Missed | Caught |
| Skips retry and guesses the ID | Missed | Caught |

Both sets pass on clean code and an equivalent integer comparison. This small example measures hand-written assertions against four selected faults. It does not measure agent accuracy or predict performance on another project.

## Try a Playwright review

Paste this into your coding agent after installation. No running app or account required.

> Use `missing-test-cases` in review mode. A cart starts with one item at $20. Changing quantity to 2 must update the subtotal immediately and retain both values after saving and reloading. Our Playwright test changes quantity and only checks that the Save button is enabled. Show the two highest-risk gaps, the exact assertions and a bug each would catch. Do not edit files or run a browser.

Look for a **$40 subtotal before reload** and **quantity 2 plus $40 after reload**. A UI can calculate the right price locally while saving the old quantity. An enabled button proves neither result.

For your own PR, replace the example with a diff, the intended behavior and the nearest existing test. [Report a case the skill missed](https://github.com/qaqcqe/test-design-techniques/issues/new) using a synthetic example without secrets or customer data.

## What you get

A verbatim excerpt (3 of 52 cases) of what Claude Sonnet wrote with `missing-test-cases` for a one-function checkout pricing spec ([the spec](evals/discount-rules/prompt.md)):

```markdown
| ID | Title | Technique | Covers | Level | Priority | Input (subtotal, isMember, coupon) | Expected |
|---|---|---|---|---|---|---|---|
| T05 | Zero | BVA | I1, R6, O4 | Unit | P1 | 0.00, false, none | error INVALID_SUBTOTAL |
| T06 | Just above maximum | BVA | I1, R6, O4 | Unit | P1 | 10000.01, false, none | error INVALID_SUBTOTAL |
| T14 | Three decimals, inside range (A1) | EG | I1, A1 | Unit | P1 | 49.995, false, SAVE20 | error INVALID_SUBTOTAL |

## Coverage
Elements: 23 (I1-I3, O1-O5, R1-R7, A1-A8) · Covered: 23 (A7 and A8 through the expected values of T35-T39 and every `total`) · Gaps: none

## Questions and assumptions
- **A1** Is a subtotal with more than two decimals (49.995) invalid, or rounded first? Assumed invalid. If it is rounded first, T14 and T15 change.
```

Every case says **which technique produced it, which rule it covers and how risky it is**. Every gap and every assumption is visible, so you can review the list in a minute instead of guessing what was left out.

## The skills

| Skill | What it does |
|---|---|
| [`missing-test-cases`](skills/missing-test-cases/SKILL.md) | Spec, story, API, UI flow or code → model with IDs → techniques per element → cases → missing-case sweep → coverage count → runnable tests if you asked for code |
| [`test-pyramid`](skills/test-pyramid/SKILL.md) | Puts each case at the right level (unit, integration, contract, E2E), and shows how to choose and stabilise E2E tests |
| [`mutation-testing`](skills/mutation-testing/SKILL.md) | Proves the tests catch bugs: injects small faults and turns surviving mutants into missing cases |

`missing-test-cases` loads its references only when it needs them:

- **[Black-box](skills/missing-test-cases/references/black-box.md)**: equivalence partitioning, boundary value analysis, domain analysis, decision tables, cause-effect graphs, classification trees, pairwise and other combinatorial methods, state transition, use case, syntax, CRUD
- **[White-box](skills/missing-test-cases/references/white-box.md)**: branch, MC/DC, basis path, loop and data-flow coverage
- **[Experience-based](skills/missing-test-cases/references/experience-based.md)**: error guessing, exploratory tours, attacks, SFDIPOT heuristics
- **[Collaboration](skills/missing-test-cases/references/collaboration.md)**: acceptance criteria, ATDD, specification by example, example mapping
- **[Modern](skills/missing-test-cases/references/modern.md)**: metamorphic, property-based, fuzzing, contract, golden master, fault injection, visual regression, LLM evals
- **[Missing-case checklist](skills/missing-test-cases/references/missing-case-checklist.md)**: values, text, collections, files, time, money, state, concurrency, dependencies, security, platform, volume, migration, observability

## Install

**Any agent** (Claude Code, Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot and more):

```bash
npx skills add qaqcqe/test-design-techniques
```

**Claude Code plugin:**

```text
/plugin marketplace add qaqcqe/test-design-techniques
/plugin install test-design@test-design-techniques
```

**Manually:** copy the folders in `skills/` into your agent's skills directory (`~/.claude/skills/`, `~/.agents/skills/` or `.agents/skills/`).

## Use

The skills trigger on their own when you ask for tests. Or ask directly:

```text
Write the test cases for the refund API in docs/refund-spec.md.
What cases are we missing in tests/checkout.test.ts?
Should this checkout flow be covered by E2E or integration tests?
Run mutation testing on src/pricing and tell me which tests are missing.
```

## Evaluation

`evals/` holds three specs (checkout pricing, password reset, file upload API) with graders for the cases agents tend to miss.

Blind A/B run on 2026-12-29: Claude Sonnet, one run per arm, graded by a separate agent that did not know which answer used the skill.

| Spec | Without skill | With skill |
|---|---|---|
| Checkout pricing | 4/4 graders, 53 cases | 4/4 graders, 52 cases |
| Password reset | 2/2 graders, 95 cases | 2/2 graders, 86 cases |
| File upload API | 2/2 graders, 73 cases | 2/2 graders, 70 cases |

On specs that state their numbers explicitly, a strong model already finds the key cases without help. The measured difference was structure: every case traced to a technique and a rule, priorities, a coverage count and explicit assumptions. Harder evals (code-first tasks, vague specs) are next. Run the suite yourself:

```bash
claude plugin eval . --runs 3 --no-publish
```

## Contributing

Issues and pull requests are welcome, especially eval cases where an agent misses a case, with or without the skill.

## Further reading

- ISTQB Certified Tester Foundation Level syllabus v4.0, chapter 4
- ISO/IEC/IEEE 29119-4: test techniques
- Lee Copeland, *A Practitioner's Guide to Software Test Design*
- James Whittaker, *How to Break Software* and *Exploratory Software Testing*
- Ham Vocke, [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- Martin Fowler, [On the Diverse and Fantastical Shapes of Testing](https://martinfowler.com/articles/2021-test-shapes.html)
- Kent C. Dodds, [The Testing Trophy and Testing Classifications](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)

## License

[MIT](LICENSE)
