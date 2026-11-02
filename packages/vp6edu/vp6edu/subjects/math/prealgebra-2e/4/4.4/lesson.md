# 4.4 Add and Subtract Fractions with Common Denominators

## Learning Objectives

- Model adding and subtracting fractions with a common denominator.
- Add fractions with a common denominator.
- Subtract fractions with a common denominator.

## Be Prepared

**1.** Simplify $\frac{18}{24}$.

```answer
Number(Fraction(3, 4), form="simplest")
```

**2.** Add $-9 + 4$.

```answer
Number(-5)
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [3.2 Add Integers](lesson:math/prealgebra-2e/3.2).

This lesson follows [4.3 Multiply and Divide Mixed Numbers and Complex Fractions](lesson:math/prealgebra-2e/4.3) on the learning path.

## A Model

Cut a circle into $8$ equal slices. $\frac{3}{8}$ of it and $\frac{2}{8}$ more is $5$ slices: $\frac{5}{8}$. The slices are all the same size, so they can be counted together: the numerators add, and the denominator (the size of a slice) stays.

## Adding Fractions with a Common Denominator

$$\frac{a}{c} + \frac{b}{c} = \frac{a + b}{c}$$

Add the numerators, keep the common denominator, then simplify.

**Example 1.** Add $\frac{5}{12} + \frac{1}{12}$.

*Solution.* $\frac{6}{12} = \frac{1}{2}$.

**Example 2.** Add $\frac{3x}{7} + \frac{2x}{7}$.

*Solution.* $\frac{5x}{7}$: like terms over the same denominator.

**Try it.** Add $\frac{7}{15} + \frac{4}{15}$.

```answer
Number(Fraction(11, 15), form="simplest", mistakes={"11/30": "Keep the denominator: the slices don't change size."})
```

**Try it.** Add $-\frac{5}{9} + \left(-\frac{7}{9}\right)$.

```answer
Number(Fraction(-4, 3), form="simplest")
```

## Subtracting Fractions with a Common Denominator

$$\frac{a}{c} - \frac{b}{c} = \frac{a - b}{c}$$

**Example 3.** Subtract $\frac{9}{10} - \frac{3}{10}$.

*Solution.* $\frac{6}{10} = \frac{3}{5}$.

**Example 4.** Subtract $\frac{2}{11} - \frac{9}{11}$.

*Solution.* $\frac{2 - 9}{11} = -\frac{7}{11}$.

**Try it.** Subtract $\frac{13}{16} - \frac{5}{16}$.

```answer
Number(Fraction(1, 2), form="simplest")
```

**Try it.** Simplify $\frac{4}{13} - \frac{10}{13} + \frac{3}{13}$.

```answer
Number(Fraction(-3, 13), form="simplest")
```

## Key Concepts

- With a **common denominator**, add or subtract the numerators and keep the denominator.
- Simplify the result.

## Key Terms

**common denominator**: the same denominator in two or more fractions.

## Lab

The lab adds slices of a circle. **Run the lab** (F5), pick a denominator and the two numerators, and choose **Add** or **Subtract**: the first fraction's slices are drawn, then the second's are added (or taken away). When the sum is more than one whole, a second circle starts.

Then change the program:

1. Find `result` in `Form1` and show the answer in simplest form beside it.
2. Draw fraction bars instead of circles, and compare: which shows the sum more clearly?

---

Adapted from "4.4 Add and Subtract Fractions with Common Denominators" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-4-add-and-subtract-fractions-with-common-denominators>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
