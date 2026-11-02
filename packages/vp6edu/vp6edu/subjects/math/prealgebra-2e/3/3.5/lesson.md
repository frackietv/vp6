# 3.5 Solve Equations Using Integers; The Division Property of Equality

## Learning Objectives

- Decide whether an integer is a solution of an equation.
- Solve equations with integers, using the addition and subtraction properties of equality.
- Model the division property of equality.
- Solve equations using the division property of equality.
- Translate to an equation and solve.

## Be Prepared

**1.** Evaluate $x + 4$ when $x = -9$.

```answer
Number(-5)
```

**2.** Solve $y - 13 = 28$.

```answer
Solutions([41], variable="y")
```

**3.** Divide $-56 \div 8$.

```answer
Number(-7)
```

If you missed the first, go back to [3.2 Add Integers](lesson:math/prealgebra-2e/3.2); the second, [2.3 Solving Equations Using the Subtraction and Addition Properties of Equality](lesson:math/prealgebra-2e/2.3); the third, [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4).

## Is It a Solution?

As with whole numbers, put the integer in for the variable and see whether both sides come out equal.

**Example 1.** Is $x = -3$ a solution of $4x + 7 = -5$?

*Solution.* $4(-3) + 7 = -12 + 7 = -5$: yes.

**Try it.** Is $n = -6$ a solution of $2n - 5 = -7$?

```answer
Choice("B", ["yes", "no"])
```

## Adding and Subtracting with Integers

The addition and subtraction properties of equality work for every integer.

**Example 2.** Solve $y + 9 = -4$.

*Solution.* Subtract $9$ from both sides: $y = -4 - 9 = -13$. Check: $-13 + 9 = -4$. ✓

**Example 3.** Solve $a - 6 = -15$.

*Solution.* Add $6$ to both sides: $a = -15 + 6 = -9$.

**Try it.** Solve $x + 17 = 5$.

```answer
Solutions([-12])
```

**Try it.** Solve $m - (-8) = -20$.

```answer
Solutions([-28], variable="m")
```

## The Division Property of Equality

Three envelopes, each holding the same number of counters, balance $12$ counters: $3x = 12$. Share the $12$ counters into three equal groups, one for each envelope: each envelope holds $4$. Dividing *both sides* by $3$ keeps the balance.

**The division property of equality:** if $a = b$ and $c \ne 0$, then $\frac{a}{c} = \frac{b}{c}$.

To undo a multiplication, divide both sides by the number the variable is multiplied by.

**Example 4.** Solve $7x = -63$.

*Solution.* Divide both sides by $7$: $x = \frac{-63}{7} = -9$. Check: $7(-9) = -63$. ✓

**Example 5.** Solve $-y = 15$.

*Solution.* $-y$ is $-1 \cdot y$: divide by $-1$, so $y = -15$.

**Try it.** Solve $-6n = 54$.

```answer
Solutions([-9], variable="n", mistakes={"n = 9": "Divide by −6, sign and all."})
```

**Try it.** Solve $-k = -40$.

```answer
Solutions([40], variable="k")
```

## Translating and Solving

**Example 6.** Translate and solve: *the product of $-4$ and $x$ is $36$*.

*Solution.* $-4x = 36$, so $x = -9$.

**Try it.** Translate and solve: *$-11$ more than y is $-2$*.

```answer
Solutions([9], variable="y")
```

**Try it.** A diver goes down at a steady rate for $5$ minutes and ends $70$ feet below the surface. Solve $5x = -70$ to find the change in depth each minute, $x$, in feet.

```answer
Solutions([-14])
```

## Key Concepts

- The addition and subtraction properties of equality work with integers just as with whole numbers.
- **Division property:** dividing both sides by the same number (not $0$) keeps an equation true.
- To solve $ax = b$, divide both sides by $a$, sign included.

## Lab

The lab is a balance for $a \cdot x = b$: $a$ envelopes on the left, each holding $x$ counters, and $b$ counters on the right (red ones when $b$ is negative). **Run the lab** (F5), make an equation with **New Equation** and press **Divide Both Sides**: the counters are shared into one group for each envelope, and each group is what one envelope holds.

Then change the program:

1. Find `cmdDivide_Click` in `Form1` and let the number of envelopes be negative too (draw them red): what happens to the sign of $x$?
2. Make **New Equation** ask the question first and check the answer you type before dividing.

---

Adapted from "3.5 Solve Equations Using Integers; The Division Property of Equality" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-5-solve-equations-using-integers-the-division-property-of-equality>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
