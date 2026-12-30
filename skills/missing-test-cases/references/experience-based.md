# Experience-based techniques

These techniques use knowledge of how software usually fails. They find what the systematic techniques missed, so run them **after** the specification-based pass, not instead of it.

---

## 1. Error guessing

**Use when** you know, or can find out, where similar systems fail.

**Procedure**: list likely faults (a fault attack), then design one case per fault. Sources: past bugs in this repository (commit history, existing regression tests), bug reports or tickets the user provides, and [missing-case-checklist.md](missing-case-checklist.md).

**Example**: "Discount is applied twice when the user goes back and resubmits." → submit the checkout, press back, submit again, and expect exactly one charge with exactly one discount.

## 2. Checklist-based testing

**Use when** the same kinds of risk come back in every feature.

**Procedure**: keep a short, versioned checklist of high-level conditions to verify. Each item should be a question that can be answered yes or no ("Is every error message translated?"). Review the list after every escaped bug and retire items that never find anything.

Start from [missing-case-checklist.md](missing-case-checklist.md).

## 3. Exploratory testing

**Use when** the spec is thin, the feature is new, or you need fast feedback on risk.

**Procedure**: learning, test design and execution happen together. Write a **charter**: *Explore <target> with <resources> to discover <information>*. Keep notes, follow surprises, and turn each finding into either a scripted case or a bug.

**Example charter**: *Explore the coupon field with long, unicode and pasted inputs to discover validation and display problems.*

## 4. Session-based test management (SBTM)

**Use when** exploratory testing needs to be planned, measured and reported (James and Jon Bach).

**Procedure**: time-boxed sessions of 60–120 minutes, one charter each. Record the time split between test, bug investigation and setup. Finish with a debrief: what was covered, what was found, what is left, and what should come next.

## 5. Exploratory tours

**Use when** you need ideas for where to go during exploration (James Whittaker, *Exploratory Software Testing*).

| Tour | What you do |
|---|---|
| Guidebook | Follow the user manual or help text exactly and check that it is true |
| Money | Exercise the features that sell the product or earn the money |
| Landmark | Jump between key features in different orders |
| Intellectual | Ask the hardest questions the product could be asked |
| FedEx | Follow one piece of data through every screen, report and export |
| Garbage collector | Visit every screen and menu systematically, briefly |
| Back alley | Use the least-used features |
| All-nighter | Leave the app running, open long sessions, let tokens expire |
| Saboteur | Return a simulated resource error from an in-memory fake and inspect recovery |
| Antisocial | Enter the opposite of what is expected, cancel at every step |
| Obsessive-compulsive | Repeat the same action many times, very fast |

## 6. Attack-based testing

**Use when** you want to break the product deliberately (James Whittaker, *How to Break Software*).

- **Input attacks**: force every error message to appear; use default values; overflow input buffers; try combinations of inputs that interact.
- **Output attacks**: force invalid outputs; force an output to change, or to overflow the screen.
- **Data attacks**: fill data stores to their limits; create inconsistent data; damage stored data.
- **Computation attacks**: force calculations to overflow, divide by zero, or combine incompatible operands.

## 7. Heuristic test models: SFDIPOT

**Use when** you need to see the whole product before choosing what to test (James Bach, Heuristic Test Strategy Model). Ask one question per letter:

| Letter | Product element | Question |
|---|---|---|
| S | Structure | What is it made of: code, files, services, hardware? |
| F | Function | What does it do, including error handling and hidden functions? |
| D | Data | What does it process: inputs, outputs, stored data, big and small, valid and invalid? |
| I | Interfaces | How does it connect: UI, API, import and export, other systems? |
| P | Platform | What does it depend on: OS, browser, device, external services? |
| O | Operations | How will it really be used: by whom, how often, in what environment? |
| T | Time | What happens with timing: concurrency, timeouts, dates, sequences, speed? |

## 8. Defect-taxonomy-based testing

**Use when** you have a record of past defects.

**Procedure**: classify past defects into a taxonomy (for example: calculation, boundary, state, concurrency, integration, UI, configuration, data migration). Weight new test design toward the categories that produced the most, or the most expensive, defects.
