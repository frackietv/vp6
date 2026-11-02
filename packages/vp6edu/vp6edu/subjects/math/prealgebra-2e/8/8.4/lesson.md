# 8.4 Solve Equations with Fraction or Decimal Coefficients

## Learning Objectives

- Solve equations with fraction coefficients.
- Solve equations with decimal coefficients.

## Be Prepared

**1.** Multiply $12 \cdot \frac{5}{6}$.

```answer
Number(10)
```

**2.** Find the LCD of $\frac{1}{4}$ and $\frac{2}{3}$.

```answer
Number(12)
```

**3.** Multiply $3.75 \times 100$.

```answer
Number(375)
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [4.5 Add and Subtract Fractions with Different Denominators](lesson:math/prealgebra-2e/4.5); the third, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

## Clearing Fractions

Fractions make every step harder. Multiply **both sides** of the equation by the LCD of all the fractions in it: every term is multiplied, every denominator divides out, and what is left is an equation with integer coefficients, solved by the general strategy of [8.3](lesson:math/prealgebra-2e/8.3).

**Example 1.** Solve $\frac{1}{4}x + \frac{1}{2} = \frac{5}{8}$.

*Solution.* The LCD of $4$, $2$ and $8$ is $8$. Multiply every term by $8$: $2x + 4 = 5$. Then $2x = 1$, so $x = \frac{1}{2}$.

**Example 2.** Solve $\frac{y}{3} - 2 = \frac{y}{5} + 4$.

*Solution.* LCD $15$: $5y - 30 = 3y + 60$. Then $2y = 90$, $y = 45$.

Every term must be multiplied, the ones without fractions too: forgetting to multiply the $2$ and the $4$ in Example 2 is the most common slip.

**Try it.** Solve $\frac{2}{3}n - \frac{1}{6} = \frac{1}{2}$.

```answer
Solutions([1], variable="n")
```

**Try it.** Solve $\frac{x}{4} + 3 = \frac{x}{6} + 5$.

```answer
Solutions([24], mistakes={"x = 2": "Multiply every term by the LCD, 12, including 3 and 5."})
```

With parentheses, distribute first or multiply by the LCD first: $\frac{1}{3}(6a + 9) = 7$ becomes $2a + 3 = 7$, so $a = 2$.

**Try it.** Solve $\frac{1}{2}(4m - 6) = m + 5$.

```answer
Solutions([8], variable="m")
```

## Clearing Decimals

A decimal is a fraction with denominator $10$, $100$ or $1{,}000$: multiply both sides by the power of ten that makes every coefficient an integer (one zero for each decimal place in the term with the most).

**Example 3.** Solve $0.25k + 1.5 = 0.1k + 3$.

*Solution.* Multiply by $100$: $25k + 150 = 10k + 300$. Then $15k = 150$, $k = 10$.

**Try it.** Solve $0.4p - 1.2 = 0.1p + 0.3$.

```answer
Solutions([5], variable="p")
```

**Try it.** Solve $0.05d + 0.1(d + 4) = 2.5$.

```answer
Solutions([14], variable="d")
```

## Key Concepts

- To clear fractions, multiply both sides (every term) by the LCD.
- To clear decimals, multiply both sides by the power of ten that makes every coefficient whole.
- Then solve with the general strategy.

## Lab

The lab clears an equation's fractions. **Run the lab** (F5) and type an equation such as `x/4 + 3 = x/6 + 5`: the lab finds the denominators and their LCD, multiplies every term by it (showing each term's product), and solves the integer equation that is left, step by step. It reads decimals too, as the fractions they are ($0.25 = \frac{1}{4}$), so its LCD can be smaller than the power of ten you would use.

Then change the program:

1. Find `cleared` in `Form1` and let it show what happens without the LCD, multiplying by the product of the denominators instead. Is the answer the same?
2. Show the check: the solution put back into the original equation, with fractions.

---

Adapted from "8.4 Solve Equations with Fraction or Decimal Coefficients" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/8-4-solve-equations-with-fraction-or-decimal-coefficients>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
