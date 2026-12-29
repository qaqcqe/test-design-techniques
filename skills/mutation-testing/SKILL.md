---
name: mutation-testing
description: Proves your tests catch bugs. Injects small faults (mutants) into the code and turns every mutant that survives into a missing test case. Use when coverage is high but bugs still escape, when asked to "check test quality", "find weak tests" or "run mutation testing", or when setting up Stryker, PIT, mutmut, cargo-mutants, Gremlins or Infection.
---

# Mutation Testing

Code coverage shows which lines **ran** during the tests. Mutation testing shows whether the tests would **notice** if those lines were wrong.

It does not design cases on its own. It finds the cases that are missing and the assertions that are too weak.

## How it works

1. A tool makes a small change to the code: a **mutant**.
2. It runs the tests against the mutant.
3. If any test fails, the mutant is **killed**. Good.
4. If every test passes, the mutant **survived**. Either a case is missing, or an assertion is too weak.

**Mutation score** = killed ÷ (total − equivalent) × 100%.

### Common mutation operators

| Operator | Original | Mutant | A surviving mutant usually means |
|---|---|---|---|
| Relational boundary | `a > 100` | `a >= 100` | No test at the boundary value 100 |
| Negated condition | `if (ok)` | `if (!ok)` | The branch outcome is never asserted |
| Arithmetic | `a + b` | `a - b` | The result is not checked precisely |
| Logical | `a && b` | `a \|\| b` | Rule combinations are not tested |
| Constant | `return 0` | `return 1` | The return value is ignored |
| Statement removal | `save(x)` | *(removed)* | The side effect is never checked |
| Return value | `return items` | `return []` | Only "no error" is checked, not the content |

## Tools

| Language | Tool | Run it with |
|---|---|---|
| JavaScript / TypeScript | StrykerJS (Jest, Vitest, Mocha) | `npx stryker init`, then `npx stryker run` |
| C# | Stryker.NET | `dotnet stryker` |
| Java / JVM | PIT (pitest) | Maven: `mvn org.pitest:pitest-maven:mutationCoverage`; Gradle plugin: `gradle pitest` |
| Python | mutmut, cosmic-ray | `mutmut run`, then `mutmut results` |
| Go | Gremlins, go-mutesting | `gremlins unleash` |
| Rust | cargo-mutants | `cargo mutants` |
| PHP | Infection | `vendor/bin/infection` |
| Ruby | mutant | `mutant run` |

Check each tool's documentation for the current flags and configuration.

## Procedure

1. **Scope it.** Mutation testing is slow: every mutant reruns tests. Start with the changed files, or the most critical module (pricing, permissions, state machines). Most tools have an incremental or diff mode.
2. **Make sure the suite is green and deterministic.** Flaky tests make mutants look killed or survived at random.
3. **Run the tool** and open the report of surviving mutants.
4. **Triage each survivor**:
   - **Missing case**: design one with the `missing-test-cases` skill. Survivors cluster around boundaries, rule combinations and error paths.
   - **Weak assertion**: the code ran but the result was not checked. Assert the exact value, state or side effect.
   - **Equivalent mutant**: the change does not alter behaviour (for example, a different loop bound that gives the same result). Mark it and move on.
   - **Unimportant code**: logging or debug output. Exclude it in the configuration, and record why.
5. **Add the tests and rerun** until the survivors in the critical code are either killed or explained.
6. **Suggest a threshold** for critical modules (for example, fail the build below a chosen score) and raising it over time. Do not edit CI configuration unless the user asks. 100% is rarely worth its cost.

## Manual mutation (no tool available)

An agent can do a small version by hand for a critical function:

1. Copy the file first (`cp src/pricing.ts /tmp/pricing.ts.orig`). Do not stash, commit or reset: the user may have uncommitted work.
2. Change one thing, using an operator from the table above.
3. Run the relevant tests. Write down whether the mutant was killed or survived.
4. Restore the file from the copy, then run `diff` against the copy to confirm it is identical to before.
5. Repeat for each important decision and boundary, then report the survivors with a proposed test for each.

Never leave a mutant in the code. Never commit while a mutant is applied.

## Reporting

```markdown
| Location | Mutation | Status | Missing case or assertion |
|---|---|---|---|
| pricing.ts:42 | `>= 100` → `> 100` | Survived | Member with subtotal exactly 100.00 gets 10% |
| pricing.ts:57 | removed `audit.log()` | Survived | Excluded: logging only |
Score: killed 38 / (45 total − 2 equivalent) = 88%
```
