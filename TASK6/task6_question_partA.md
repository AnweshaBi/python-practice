## Part A — Set Theory & Exact Bayes (Tuples + Sets)

Consider rolling two fair 6-sided dice.

1. Generate the entire sample space *S* of 36 outcomes as a Python `set` of 2-element tuples `(d1, d2)`.
2. Build two event sets from *S*:
   - **Event *A***: The sum of the two dice is ≥ 8.
   - **Event *B***: At least one die shows a `5`.
3. Look up Python's built-in set operators (union, intersection, difference) and write code to compute:
   - P(A)
   - P(B)
   - P(A ∪ B)
   - P(A | B)
   - P(B | A)
4. Programmatically verify both the **Addition Rule** and **Bayes' Theorem** against your set counts:
   `P(A | B) = (P(B | A) * P(A)) / P(B)`
   *(Remember our float-comparison rule from Task 5!)*
