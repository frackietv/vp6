# 4.6 Add and Subtract Mixed Numbers

## Learning Objectives

- Model adding mixed numbers with a common denominator.
- Add mixed numbers with a common denominator.
- Model subtracting mixed numbers.
- Subtract mixed numbers with a common denominator.
- Add and subtract mixed numbers with different denominators.

## Be Prepared

**1.** Write $\frac{17}{5}$ as a mixed number.

```answer
Number(Fraction(17, 5), form="mixed")
```

**2.** Add $\frac{3}{4} + \frac{5}{6}$.

```answer
Number(Fraction(19, 12), form="simplest")
```

If you missed the first, go back to [4.1 Visualize Fractions](lesson:math/prealgebra-2e/4.1); the second, [4.5 Add and Subtract Fractions with Different Denominators](lesson:math/prealgebra-2e/4.5).

## Adding Mixed Numbers

Add the whole numbers, add the fractions, then put them together. If the fractions add up to one whole or more, carry it to the whole numbers.

**Example 1.** Add $2\frac{3}{8} + 4\frac{1}{8}$.

*Solution.* Wholes $2 + 4 = 6$, fractions $\frac{4}{8} = \frac{1}{2}$: $6\frac{1}{2}$.

**Example 2.** Add $3\frac{4}{5} + 1\frac{3}{5}$.

*Solution.* Wholes $4$, fractions $\frac{7}{5} = 1\frac{2}{5}$: $4 + 1\frac{2}{5} = 5\frac{2}{5}$.

**Try it.** Add $5\frac{5}{9} + 2\frac{7}{9}$.

```answer
Number(Fraction(25, 3), form="mixed")
```

## Subtracting Mixed Numbers

Subtract the fractions and the whole numbers. If the first fraction is smaller than the second, **borrow** a whole: $1 = \frac{c}{c}$ goes into the fraction.

**Example 3.** Subtract $6\frac{1}{4} - 2\frac{3}{4}$.

*Solution.* $\frac{1}{4} < \frac{3}{4}$: borrow. $6\frac{1}{4} = 5 + \frac{4}{4} + \frac{1}{4} = 5\frac{5}{4}$. Then $5\frac{5}{4} - 2\frac{3}{4} = 3\frac{2}{4} = 3\frac{1}{2}$.

Another way, always safe: write both as improper fractions. $\frac{25}{4} - \frac{11}{4} = \frac{14}{4} = 3\frac{1}{2}$.

**Try it.** Subtract $7\frac{2}{7} - 3\frac{5}{7}$.

```answer
Number(Fraction(25, 7), form="mixed", mistakes={"4 3/7": "2/7 is less than 5/7: borrow a whole before subtracting."})
```

## Different Denominators

Rewrite the fraction parts with the LCD first, then add or subtract as before.

**Example 4.** Add $1\frac{2}{3} + 2\frac{3}{4}$.

*Solution.* $1\frac{8}{12} + 2\frac{9}{12} = 3\frac{17}{12} = 4\frac{5}{12}$.

**Example 5.** Subtract $5\frac{1}{6} - 1\frac{1}{2}$.

*Solution.* $5\frac{1}{6} - 1\frac{3}{6}$: borrow, $4\frac{7}{6} - 1\frac{3}{6} = 3\frac{4}{6} = 3\frac{2}{3}$.

**Try it.** Add $3\frac{1}{2} + 4\frac{2}{5}$.

```answer
Number(Fraction(79, 10), form="mixed")
```

**Try it.** Subtract $8\frac{1}{3} - 5\frac{3}{4}$.

```answer
Number(Fraction(31, 12), form="mixed")
```

## Key Concepts

- Add or subtract the whole numbers and the fractions separately, then combine.
- A fraction sum of one or more carries a whole; a fraction too small to subtract from borrows one.
- Or write the mixed numbers as improper fractions and work with those.

## Lab

The lab shows mixed numbers as whole circles and a part of one. **Run the lab** (F5), set the two mixed numbers (same denominator) and choose **Add** or **Subtract**. For a sum, a full set of slices is carried into a whole circle; for a difference, a whole circle is cut into slices when there aren't enough to take away: watch the **Borrow** step.

Then change the program:

1. Find `steps` in `Form1`, which writes the work, and add the improper-fraction way underneath.
2. Let the two mixed numbers have different denominators, rewriting them with the LCD first.

---

Adapted from "4.6 Add and Subtract Mixed Numbers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-6-add-and-subtract-mixed-numbers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
