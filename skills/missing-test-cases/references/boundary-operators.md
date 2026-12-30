# Selecting test data for boundaries and operators

Read §1 for independent ranges, §2 for a joint threshold and §3 for a compound decision. These are alternative design criteria. Choose by expected fault, keep explicit examples from the spec, and count distinct feasible witnesses after deduplication. Numeric examples use exact integers.

## 1. Four multi-input boundary designs

Example contract: a rectangle accepts integer sides x and y from 1 through 10. Return x times y for valid input. Otherwise reject without persisting. The specification does not prescribe which error wins.

For each side choose V = {1,2,5,9,10}, with nominal value 5, and R = V ∪ {0,11}. For n independent dimensions with distinct points, use the following constructions.

| Design | Construct | Planned rows for n=2 | What the extra rows buy |
|---|---|---:|---|
| Normal boundary value testing | Nominal vector plus one coordinate at a time at each non-nominal point in V. Size 4n+1. | 9 | (10,5) → 50 checks whether the maximum is inclusive. |
| Robust boundary value testing | Use the same one-coordinate rule with R. Size 6n+1. | 13 | (11,5) must reject. Isolate each invalid side. |
| Worst-case boundary value testing | Cartesian product of all V sets. Size 5ⁿ. | 25 | (10,10) → 100 catches a mistaken area cap of 99. Neither single-coordinate design reaches this corner. |
| Robust worst-case boundary value testing | Cartesian product of all R sets. Size 7ⁿ. | 49 | (11,0) must reject even though its product is zero. Of 49 rows, 25 are valid, 20 have one invalid side and 4 have two. |

The existing 2-value and 3-value BVA rules address neighbors at a boundary. This section decides how to combine coordinates. A robust one-coordinate design and a valid-only product cover different risks. For a narrow range, collapse duplicate values before counting. For dependent inputs, model constraints explicitly rather than multiplying nominal sizes. If the budget limits a product to two named factors, report that scope.

Source: [Jorgensen, Software Testing, chapter on boundary value testing](https://user.ceng.metu.edu.tr/~e1451970/SQA/books/___software-testing-a-craftmans-approach-4-edition.pdf#page=110).

## 2. N × 1 and N × N linear domain testing

The example contract accepts nonnegative x,y with x+y ≤ 10. Test the sloped facet separately from both axes. ON points on this closed edge are accepted. Choose OFF neighbors just outside, keeping all other constraints satisfied. For an open edge reverse the expected side for the ON point and choose an accepted OFF neighbor.

- **N × 1**. In N dimensions choose N affinely independent points spanning the boundary hyperplane and one nearby point across it. For N=2 use (2,8), (8,2) and (2,9). A shift to x+y ≤ 11 incorrectly accepts (2,9).
- **N × N**. Add independent OFF probes along the facet. Here add (8,3). A wrong implementation of 5x+6y ≤ 58 passes the three previous tests. It accepts (8,3) because 40+18=58, while the contract rejects 8+3=11. This fourth case exposes a changed slope.

Measure ON and OFF witnesses per facet. Record coordinates, expected side and effective precision. If no representable ON point exists, bracket the boundary and label the approximation. A nonlinear or disconnected domain needs separate regions and additional samples. Four points do not certify an arbitrary curve.

Sources: [University of Delaware, boundary analysis](https://hiper.cis.udel.edu/lp/lib/exe/fetch.php/courses/cisc879/zhu_presentation_part2.pdf#page=6) and [Nonnemaker, domain testing discussion](https://www.lehigh.edu/~jen2/Nonnemaker_dissertation.pdf#page=43).

## 3. Operator-focused predicate design

Fixture: grant a discount if member AND subtotal ≥ 50. Assert the actual eligibility decision. Keep membership and subtotal independent. Test an integer threshold in the currency unit specified by the rule.

**Boolean operator testing (BOR).** For a single AND gate use TT, TF and FT. For an OR gate use FF, TF and FT. The mixed rows expose an AND/OR substitution. The equal row checks the opposite context. In a larger expression set sibling terms so the target result reaches the output (true beside AND, false beside OR). Keep a witness for each internal operator and required input combination. For repeated variables check feasibility before claiming any guarantee.

**Boolean and relational operator testing (BRO).** Replace a relational leaf by the three orderings less, equal and greater. Split them by the specified comparison. Make each ordering observable through its enclosing Boolean operator, then include the alternate Boolean context. For this fixture:

| Member | Subtotal | Expected | Distinguishes |
|---|---:|---|---|
| yes | 49 | deny | ≥ changed to ≠ |
| yes | 50 | grant | ≥ changed to > |
| yes | 51 | grant | ≥ changed to = |
| no | 50 | deny | AND changed to OR |

Record ordering witnesses and gates separately. For this rule the four rows distinguish the specified predicate from all eleven alternatives formed by choosing AND or OR and one of <, ≤, =, ≠, ≥, >. This is a finite fault model. It excludes changed operands, NULL, NaN and arithmetic errors. Add cases separately when applicable.

Source: [UT Dallas, requirements-based predicate testing, BOR and BRO](https://personal.utdallas.edu/~wew021000/SE6367/03-Lecture/08-Requirements-based-Predicate-Testing-two-slides.pdf).
