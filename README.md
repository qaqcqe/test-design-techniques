# Test Design Techniques: agent skills that find the test cases AI misses

AI coding agents write tests that pass, but they miss cases in predictable ways: only the happy path, one value per range, no boundaries, no invalid inputs, rules tested one at a time, no state history, and nothing about time, concurrency or failures.

This repository is a **Claude Code plugin** and a set of portable **Agent Skills** (`SKILL.md`). Together they give an agent a model-first process and a catalogue of **60 test design techniques**, so its test cases cover what a senior QA engineer would cover.

## What's inside

| Skill | Use it for |
|---|---|
| [`test-case-design`](skills/test-case-design/SKILL.md) | Turning a spec, user story, API, UI flow or code into a complete set of cases: **model → techniques → cases → missing-case sweep → coverage matrix → level** |
| [`test-strategy`](skills/test-strategy/SKILL.md) | Choosing the level for each case: test pyramid, testing trophy, honeycomb, and how to choose and stabilise end-to-end tests |
| [`mutation-testing`](skills/mutation-testing/SKILL.md) | Checking that the suite really detects bugs, and turning surviving mutants into missing cases |

The `test-case-design` skill loads its references only when they are needed:

| Reference | Techniques |
|---|---|
| [black-box.md](skills/test-case-design/references/black-box.md) | Equivalence partitioning, boundary value analysis (2- and 3-value), domain analysis, output partitioning, decision table, cause-effect graphing, classification tree, category-partition, each-choice, base-choice, pairwise, n-wise, orthogonal arrays, state transition (including N-switch), use case, scenario, syntax, CRUD, requirements-based |
| [white-box.md](skills/test-case-design/references/white-box.md) | Statement, branch/decision, condition, condition/decision, MC/DC, multiple-condition, path, basis path (cyclomatic), loop, data-flow, function/call coverage |
| [experience-based.md](skills/test-case-design/references/experience-based.md) | Error guessing, checklist-based, exploratory, session-based test management, exploratory tours, attack-based, SFDIPOT heuristics, defect taxonomies |
| [collaboration.md](skills/test-case-design/references/collaboration.md) | User stories (3 Cs, INVEST), acceptance criteria, ATDD, specification by example, example mapping, Three Amigos |
| [modern.md](skills/test-case-design/references/modern.md) | Metamorphic, property-based, model-based, fuzzing, random/statistical, risk-based, contract, golden master/approval/snapshot, differential, record and replay, fault injection and chaos, symbolic/concolic, search-based generation, visual regression, LLM evals and red-teaming, mutation |
| [missing-case-checklist.md](skills/test-case-design/references/missing-case-checklist.md) | 13 categories of commonly missed cases: values, text, collections, time, money, state, concurrency, dependencies, security, platform, volume, configuration and migration, observability |

## Install

### Claude Code

```text
/plugin marketplace add qaqcqe/test-design-techniques
/plugin install test-design@test-design-techniques
```

Or from a terminal:

```bash
claude plugin marketplace add qaqcqe/test-design-techniques
claude plugin install test-design@test-design-techniques
```

### Codex, Cursor, OpenCode and other agents

Listed on [skills.sh](https://skills.sh/qaqcqe/test-design-techniques). Install with the [skills CLI](https://github.com/vercel-labs/skills), which supports many coding agents:

```bash
npx skills add qaqcqe/test-design-techniques
```

### Manually

Copy the folders in `skills/` into your agent's skills directory, for example `~/.claude/skills/` for Claude Code or `.agents/skills/` in a project.

## Use

The skills trigger on their own when you ask for tests. You can also name them:

```text
Write the test cases for the refund API in docs/refund-spec.md.
What cases are we missing in tests/checkout.test.ts?
Should this checkout flow be covered by E2E or integration tests?
Run mutation testing on src/pricing and tell me which tests are missing.
```

A `test-case-design` answer always contains a test model, a case table (ID, technique, what it covers, level, input, expected result), the missing-case sweep, a coverage matrix with a gap count, and the open questions.

## Evaluation

`evals/` holds three specs (checkout pricing, password reset, file upload API). Each has graders that check for the specific cases agents tend to miss. Run them with and without the plugin:

```bash
claude plugin eval . --runs 2 --no-publish
```

## Contributing

Issues and pull requests are welcome, especially new eval cases that show a missed case, and worked examples for the techniques. Please keep each technique entry in the same shape: **Use when**, **Procedure**, **Example**, **Often missed**.

## Further reading

- ISTQB Certified Tester Foundation Level syllabus v4.0, chapter 4 (test analysis and design)
- ISO/IEC/IEEE 29119-4: test techniques
- Lee Copeland, *A Practitioner's Guide to Software Test Design*
- James Whittaker, *How to Break Software* and *Exploratory Software Testing*
- Ham Vocke, [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- Martin Fowler, [On the Diverse and Fantastical Shapes of Testing](https://martinfowler.com/articles/2021-test-shapes.html)
- Kent C. Dodds, [The Testing Trophy and Testing Classifications](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)

## License

[MIT](LICENSE)
