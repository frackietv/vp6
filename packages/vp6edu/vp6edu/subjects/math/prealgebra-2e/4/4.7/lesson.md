# 4.7 Solve Equations with Fractions

## Learning Objectives

- Decide whether a fraction is a solution of an equation.
- Solve equations with fractions using the addition, subtraction and division properties of equality.
- Solve equations using the multiplication property of equality.
- Translate sentences to equations and solve.

## Be Prepared

**1.** Evaluate $x + \frac{1}{3}$ when $x = -\frac{3}{4}$.

```answer
Number(Fraction(-5, 12), form="simplest")
```

**2.** Solve $-6y = 42$.

```answer
Solutions([-7], variable="y")
```

**3.** What is the reciprocal of $\frac{5}{8}$?

```answer
Number(Fraction(8, 5))
```

If you missed the first, go back to [4.5 Add and Subtract Fractions with Different Denominators](lesson:math/prealgebra-2e/4.5); the second, [3.5 Solve Equations Using Integers; The Division Property of Equality](lesson:math/prealgebra-2e/3.5); the third, [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

This lesson follows [4.6 Add and Subtract Mixed Numbers](lesson:math/prealgebra-2e/4.6) on the learning path.

## Is It a Solution?

**Example 1.** Is $x = \frac{2}{3}$ a solution of $x - \frac{1}{6} = \frac{1}{2}$?

*Solution.* $\frac{2}{3} - \frac{1}{6} = \frac{4}{6} - \frac{1}{6} = \frac{3}{6} = \frac{1}{2}$: yes.

**Try it.** Is $y = \frac{3}{4}$ a solution of $y + \frac{1}{2} = \frac{3}{2}$?

```answer
Choice("B", ["yes", "no"])
```

## Adding and Subtracting to Solve

The addition and subtraction properties work with fractions too: undo the addition or subtraction, using the LCD.

**Example 2.** Solve $n + \frac{3}{8} = \frac{5}{6}$.

*Solution.* Subtract $\frac{3}{8}$: $n = \frac{20}{24} - \frac{9}{24} = \frac{11}{24}$.

**Try it.** Solve $a - \frac{2}{5} = \frac{1}{3}$.

```answer
Solutions([Fraction(11, 15)], variable="a")
```

## The Multiplication Property of Equality

**The multiplication property of equality:** if $a = b$, then $ac = bc$. Multiplying both sides by the same number keeps an equation true.

To undo a division, multiply: $\frac{x}{4} = 7$ gives $x = 28$. To undo multiplying by a fraction, multiply both sides by its **reciprocal**:

**Example 3.** Solve $\frac{2}{3}x = 18$.

*Solution.* Multiply both sides by $\frac{3}{2}$: $x = 18 \cdot \frac{3}{2} = 27$. Check: $\frac{2}{3} \cdot 27 = 18$. ✓

**Example 4.** Solve $-\frac{5}{6}y = \frac{10}{9}$.

*Solution.* Multiply by $-\frac{6}{5}$: $y = \frac{10}{9} \cdot \left(-\frac{6}{5}\right) = -\frac{4}{3}$.

**Try it.** Solve $\frac{m}{-5} = 12$.

```answer
Solutions([-60], variable="m")
```

**Try it.** Solve $\frac{3}{4}x = -\frac{9}{10}$.

```answer
Solutions([Fraction(-6, 5)], mistakes={"x = -27/40": "Multiply by the reciprocal of 3/4, not by 3/4 itself."})
```

## Translating and Solving

**Example 5.** Translate and solve: *two-fifths of a number is 14*.

*Solution.* $\frac{2}{5}n = 14$, so $n = 14 \cdot \frac{5}{2} = 35$.

**Try it.** Translate and solve: *the quotient of p and 6 is −8*.

```answer
Solutions([-48], variable="p")
```

**Try it.** Three-quarters of the students in a club, $24$ of them, came to a meeting. How many students are in the club?

```answer
Number(32)
```

## Key Concepts

- The addition and subtraction properties work with fractions: use the LCD.
- **Multiplication property:** multiply both sides by the same number.
- To solve $\frac{a}{b}x = c$, multiply both sides by $\frac{b}{a}$.

## Lab

The lab solves equations with fractions step by step. **Run the lab** (F5), choose the kind of equation and press **New Equation**, then press **Step**: each step says what is done to both sides and why, until the variable stands alone. The last step checks the solution.

Then change the program:

1. Find `solve_steps` in `Form1` and add the kind $\frac{x}{a} + b = c$, which takes two steps.
2. Before each step, ask which operation to do, and say whether the choice was right.

---

Adapted from "4.7 Solve Equations with Fractions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-7-solve-equations-with-fractions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
