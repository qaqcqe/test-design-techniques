# Test design for interacting options and event histories

## 1. Covering, locating and detecting interaction faults

Choose according to the question. A tuple is a partial assignment such as A=0,B=1. Its signature is the set of row IDs containing it. Compare signatures on the same model of feasible assignments. A skipped test provides no observed outcome.

Example: A, B and C are independent Boolean options. The fault model for diagnosis allows zero or one faulty pair of values. A test fails exactly when it contains that pair. All tests check the same contract on clean fixtures. Start with rows 000, 011, 101, 110 in that order.

| Design | Rows | Distinct signatures among 12 pairs | Minimum occurrences | Remaining ambiguity |
|---|---|---:|---:|---|
| Ordinary pairwise | Four starting rows | 4 | 1 | Each failure implicates three pairs. |
| Locating, up to one pair fault | Add 001, 010, 100 | 12 | 1 | All signatures differ, but some are subsets of others. |
| Detecting, up to one pair fault | Also add 111 | 12 | 2 | No pair signature is contained in a different one. |

**Locating arrays.** Enumerate target interactions and group identical signatures. For each collision, seek a feasible row containing one candidate but not the other. Prefer a row splitting many collisions and recompute. Include the empty signature for no fault. In the starting suite a failure only in row 1 fits AB=00, AC=00 and BC=00. In the seven-row design these signatures are {1,5}, {1,6} and {1,7}. Failures in rows 1 and 6 uniquely point to AC=00 under the stated assumptions. For up to d simultaneous faults, compare unions for all allowed fault sets through size d. Unique individual signatures alone do not suffice.

**Detecting arrays.** For each candidate interaction and each allowed competing fault set that excludes it, require at least one row covering the candidate and none of the competitors. In seven rows AB=11 occurs only in row 4, while AC=10 occurs in rows 4 and 6. If rows 4 and 6 fail, both signatures are contained in the failures even though only AC=10 matches exactly. Adding 111 puts AB=11 in row 8 without AC=10. Verify all ordered comparisons. For d=1 the final suite passes 132 distinct ordered pair comparisons plus 12 checks against the empty set.

**Higher-index covering arrays.** If every feasible t-tuple needs λ observations, tally multiplicity per tuple and target deficits max(0, λ−count). At λ=2, seven rows leave three deficits, all repaired by 111. Duplicating the original four rows also achieves index two but preserves the original four signature groups. Report distinct contexts separately from repeats. More observations alone cannot isolate the cause.

With constraints, two interactions may be inseparable in every feasible row. Prove that against the full model before merging them into one ambiguity class. If outcomes depend on timing, multiple faults mask each other, or no signature matches, report the discrepancy. Do not infer a unique root cause.

Sources: [Locating one pairwise interaction](https://dergipark.org.tr/en/pub/jacodesmath/article/259723), [Colbourn, Fault Location and Resolvable Set Systems](https://pages.mtu.edu/~tonchev/Colbourn.pdf), [Algorithmic methods for covering arrays of higher index](https://asu.elsevierpure.com/en/publications/algorithmic-methods-for-covering-arrays-of-higher-index/).

## 2. Legal and forbidden event pairs

Use an event sequence graph when immediate event history determines legality. Example: a wizard begins with Open (O), allows Edit (E) repeatedly, and requires an edit before Save (S). Cancel (C) is legal after O or E. S and C end the session.

**Complete event sequences covering legal pairs.** Filter the 16 possible adjacent pairs against the rules. Here the legal set is OE, OC, EE, ES, EC. Embed each pair in a path from start to finish. O E E S, O C and O E C cover 5/5. Check that save persists the last edit and either cancellation leaves the original record untouched.

**Faulty complete event sequences.** From each reachable live event, append one forbidden next event to an otherwise legal prefix. For live sources O and E and the four events, the complement is OO, OS and EO. Try O O, O S and O E O separately. Check rejection, unchanged record and preserved draft where applicable. Count 3/3 only for that live-source scope. Specify start violations and events after termination separately. If Edit is hidden, distinguish a blocked action from an accepted invalid event. If legality depends on more history, split the event into context-specific nodes before computing a complement.

Source: [Belli, Beyazıt and Memon, event-centric testing](https://www.cs.umd.edu/~atif/pubs/BelliBeyazitMemonMVV2012.pdf).

## 3. Round-trip paths from a transition tree

When state can recur, build a tree from reset. Expand each branch until a terminal state or a state already on that branch appears. Keep the closing edge. Preserve distinct histories reaching the same state on different branches. Declare any depth cap and report truncated branches.

Example: Draft → Review via submit. Review → Draft via return, Review → Review via comment, Review → Published via approve. The tree has three leaves: submit/return, submit/comment, submit/approve. Check that return restores editability, comment preserves pending review, and approve publishes once. Probe the returned Draft by editing again. Report two closed paths and one terminal path. This stopping rule does not cover two consecutive comments or return followed by resubmission. Add those explicitly for history-sensitive rules.

Source: [Transition trees and round-trip paths](https://link.springer.com/article/10.1007/s10009-017-0449-2).

## 4. Data cycle test (DCyT)

Follow one logical entity through the processes that create, consume, change and retire it. List the authoritative value, consuming views, expected propagation point and deletion or retention rule at each stage. Select a path crossing writers and readers instead of resetting the record between operations.

Example contract: create product P7 at 1000 cents, place order O9, update P7 to 1200, place O10, retire P7. At the agreed synchronization point require catalog 1200 before retirement, O9 still 1000, O10 1200, then P7 unavailable for new orders while both invoices retain their historical prices. A read that joins every invoice to the current price fails this sequence even if isolated CRUD tests pass. Track each lifecycle stage × affected reader, and include unchanged historical readers as explicit obligations.

Source: [TMAP Data Cycle Test](https://www.tmap.net/wiki/data-cycle-test-dcyt/).
