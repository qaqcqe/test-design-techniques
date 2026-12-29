# Collaboration-based techniques

The ISTQB Foundation syllabus v4.0 gives these their own section. They find missing cases **before** any code exists, by making the people who know the domain give examples.

When you work as an agent, the "collaborators" are the user and the spec. Use these techniques to ask sharper questions and to turn the answers into cases.

---

## 1. Collaborative user story writing

A story has three parts (Ron Jeffries' **3 Cs**): the **Card** (a short statement), the **Conversation** (the discussion that clarifies it), and the **Confirmation** (acceptance criteria). Check it with **INVEST** (Bill Wake): Independent, Negotiable, Valuable, Estimable, Small, Testable.

A story that cannot be tested is not ready. Ask what would show that it is done.

## 2. Acceptance criteria

Two common forms:

- **Rule-oriented**: a list of rules or a verification checklist. Example: "Coupon applies only when the subtotal is ≥ 50.00."
- **Scenario-oriented**: Given / When / Then.

```gherkin
Given a subtotal of 49.99
When the customer applies coupon SAVE20
Then no discount is applied
And the message "SAVE20 needs a subtotal of at least 50.00" is shown
```

Every rule should have at least one positive and one negative example. A criterion without numbers ("fast", "large", "valid") is a question to ask, not something you can test.

## 3. Acceptance test-driven development (ATDD)

**Procedure**
1. Before implementation, the business, development and testing perspectives review the story together.
2. Write the tests first, in the domain's language: positive cases, then negative cases, then non-functional ones.
3. Each test maps to an acceptance criterion. Automate them where possible; they become the definition of done.

## 4. Specification by example

Express requirements as concrete examples, usually in tables, and use the same examples as automated tests (Gojko Adzic). Key examples cover each rule, each boundary, and each counter-example.

```gherkin
Scenario Outline: discount selection
  Given member is <member> and coupon is <coupon> and subtotal is <subtotal>
  Then the discount is <discount>
  Examples:
    | member | coupon | subtotal | discount |
    | no     | none   | 120.00   | 0.00     |
    | yes    | none   | 99.99    | 0.00     |
    | yes    | none   | 100.00   | 10.00    |
    | yes    | SAVE20 | 100.00   | 20.00    |
    | no     | SAVE20 | 49.99    | 0.00     |
```

## 5. Example mapping

A 25-minute structured conversation (Matt Wynne) using four colours of cards:

- **Yellow**: the story
- **Blue**: each rule
- **Green**: examples that illustrate each rule
- **Red**: questions nobody can answer yet

Many red cards mean the story is not ready. A rule with no green cards has no tests. A rule with too many green cards should be split.

As an agent, produce the same map in text and return the red cards to the user as questions.

## 6. Three Amigos

A short review in which business, development and testing look at a story before work starts. Each perspective asks its own questions: *What problem does this solve?* *How will we build it?* *What could go wrong?*

The output is acceptance criteria, examples, and a list of open questions.
