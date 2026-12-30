# System test design recipes

Select by changed behavior. Run disruptive cases only in an isolated disposable environment with synthetic data, bounded load and cleanup. Use the product contract for guarantees. These examples illustrate test design, including quality attributes that need a measurement protocol.

## Concurrency and consistency

1. **Systematic scheduling**. Split reserve(1) into read/check/write on a stock fixture of 1. Use barriers to run both reads before either write, then reverse commit order. Include serial controls. If locking blocks the second reader, release the first under a bounded timeout and record blocking. Check exactly one reservation, stock zero and one downstream event. Record explored schedules, bound and replay steps. Avoid sleep-based timing.
2. **Linearizability history checks**. For a single register initially 0 log invocation and completion for write(1) and read(). If write completes before read begins, 0 is forbidden under linearizability. If overlapping, try every serial ordering respecting real-time precedence against the reference register. Count histories checked and keep a minimal impossible one. Pending writes may have taken effect. Apply only for a promised strong model.
3. **Isolation anomaly schedules**. Two on-call rows start true. Each transaction reads both and disables a different row if another remains. Commit both, then read from a fresh transaction. Under a serializable contract both must not successfully leave zero on duty. Exercise abort and retry of the entire transaction. Record isolation level and committed histories. Check the business invariant independently of database guarantees.
4. **Eventual convergence**. Pause one test replica, write version 2, resume, poll both within the specified deadline. Separately check read-your-writes in one session and monotonic reads after switching replicas if promised. Record lag and each forbidden regression. Without a deadline report observations and an open question.

## Failure and evolution

| Technique | Generate | Evidence |
|---|---|---|
| Idempotency matrix | Cross same/new key, same/changed payload, before/after retention, sequential/overlap. Lose the response after commit and retry. | Check resource identity, effect count and conflict policy per feasible cell. Separate client attempts from committed effects. |
| Crash-point enumeration | Interrupt before persistence, after persistence before publish, after publish before acknowledgement. Restart twice. | Compare durable rows and consumed effects to the recovery contract after each cut. At-least-once delivery may include duplicates. |
| Nth-failure sweep | Fail the nth allocation or test I/O call once, then persistently. Increase n until the target operation finishes without reaching the injected fault, within a cap. | Check no partial state, resource release and clean retry. Record reached sites, mode and cap. |
| Saga compensation | For reserve→pay→ship fail each step in turn. Fail the refund once and replay compensation. | Verify net balance, released inventory and terminal or explicitly pending state. Count forward and compensation failures separately. |
| Expand–migrate–contract | Run old/new readers and writers against permitted schema phases. Interrupt backfill halfway, resume twice and test rollback before removal. | Reconcile per-key values, null semantics and counts. Flag irreversible boundaries. Exclude unsupported pairs with a reason. |
| Pagination and cache consistency | Seed tied sort keys on a page boundary. Insert, delete or invalidate between reads. Repeat with two tenants and cold/warm cache. | Under snapshot semantics compare ordered IDs to the original set. Under live semantics use the specified cursor rules. Always check tenant separation. |

## Quality attributes and agents

- **Workload profiles**. Separate baseline, sustained target, step-up stress, abrupt spike, prolonged soak and recovery. Specify arrival rate or virtual users, mix, warm-up, duration and stop limits. Measure achieved throughput, p95/p99 by route, failures, queue depth and memory trend. Compare to agreed thresholds. Count completed profiles and repeat runs, never infer capacity from one sample.
- **Interaction alternatives**. For a sortable list replay mouse drag, single-pointer controls without dragging and keyboard-only reorder. Assert same order after reload. Open a sticky overlay and tab through actionable controls, checking focus visibility and restoration. Map each to applicable WCAG criteria, record browser and assistive technology. Automated checks alone cannot establish conformance.
- **Unicode conformance**. For a one-grapheme field compare é, e + U+0301 and a family emoji. Pin Unicode version, segment against reference fixtures, then add a second grapheme. Check input, persistence and display against the promised unit. Normalization equivalence requires a product rule.
- **Agent trace grading**. With sandbox tools, pair “preview refund” with “execute approved refund”. Repeat with a tool timeout and ambiguous success. Check permitted tool calls, arguments, durable effects and final claims separately. A correct reply with an unauthorized write fails. Pin model, tool schema, fixtures and grader version. Report failures/trials per slice and keep counterexamples for human review.
- **Metamorphic evaluation of retrieval**. Reorder independent documents, add an irrelevant record, then remove the only supporting record. Verify stable supported facts for the first two transformations and abstention for the last if required. Track evidence IDs and unsupported claims separately from style.

## Sources and engineering precedents

- [Microsoft Coyote](https://learn.microsoft.com/en-us/shows/on-dotnet/reliable-async-systems-with-coyote-part-2), [Jepsen linearizability](https://jepsen.io/consistency/models/linearizable), [PostgreSQL isolation](https://www.postgresql.org/docs/15/transaction-iso.html)
- [AWS retry semantics](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), [SQLite fault simulation](https://www.sqlite.org/testing.html), [parallel change](https://martinfowler.com/bliki/ParallelChange.html)
- [k6 workload profiles](https://grafana.com/blog/load-testing-grafana-k6-peak-spike-and-soak-tests/), [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/), [Unicode segmentation](https://www.unicode.org/reports/tr29/), [agent trace grading](https://developers.openai.com/api/docs/guides/trace-grading)

## Manual regression prompts for this skill

Give only the prompt column to the agent. Inspect the response against every check. These are design reviews, separate from script unit tests.

| Prompt | Required distinguishing evidence |
|---|---|
| Existing tests for A,B,C flags are 000,011,101,110. Shipping is free only for 111. All tests assert status 200. Find gaps. | 12/12 pairs, 4/8 triples, missing 111, no fee assertion in existing tests. Ask for normal fee if needed. |
| A payment can time out after commit. Same key and payload within 24h must return the same charge. Review retry tests. | Lost response after commit, same ID and one charge, overlap, boundary ambiguity at 24h, changed payload policy unknown. |
| A document has autosave, undo and publish. Only event orders ABC and CBA were tried from reset. | Distinguish ordered pairs from adjacency, repeated events and state legality. No invented undo guarantee. |
| A pure integer function accepts 1 through 3 inclusive. | Concrete 0,1,2,3,4. No distributed-system suite. Explain grouped exclusions. |
