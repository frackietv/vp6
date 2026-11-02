# 2.3 Solving Equations Using the Subtraction and Addition Properties of Equality

## Learning Objectives

- Decide whether a number is a solution of an equation.
- Model the subtraction property of equality.
- Solve equations with the subtraction and addition properties of equality.
- Translate word phrases into algebraic equations.
- Translate to an equation and solve.

## Be Prepared

**1.** Evaluate $x + 9$ when $x = 14$.

```answer
Number(23)
```

**2.** Evaluate $5y - 3$ when $y = 8$.

```answer
Number(37)
```

**3.** Translate *the sum of 6 and n* into an expression.

```answer
Expression("6 + n")
```

If you missed any, go back to [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2).

## Is It a Solution?

A **solution** of an equation is a value of the variable that makes it true. To check a number, put it in for the variable on both sides and simplify: if the two sides come out equal, it is a solution.

**Example 1.** Is $x = 7$ a solution of $3x - 4 = 17$?

*Solution.* $3 \cdot 7 - 4 = 21 - 4 = 17$, and $17 = 17$: yes.

**Example 2.** Is $y = 5$ a solution of $2y + 6 = 18$?

*Solution.* $2 \cdot 5 + 6 = 16$, and $16 \ne 18$: no.

**Try it.** Is $n = 9$ a solution of $4n - 11 = 25$?

```answer
Choice("A", ["yes", "no"])
```

## A Balance

Think of an equation as a balance: the two sides weigh the same. If an envelope holding $x$ counters and $3$ more counters on the left balance $8$ counters on the right, then $x + 3 = 8$. Take $3$ counters off *each* side and it still balances: the envelope alone balances $5$, so $x = 5$.

Whatever is done to one side must be done to the other, or the balance tips.

## The Subtraction and Addition Properties

**The subtraction property of equality:** if $a = b$, then $a - c = b - c$. Subtracting the same number from both sides keeps an equation true.

**The addition property of equality:** if $a = b$, then $a + c = b + c$.

To **solve** an equation, use them to get the variable by itself: undo an addition by subtracting, a subtraction by adding. Then check the solution in the original equation.

**Example 3.** Solve $x + 14 = 32$.

*Solution.* $14$ is added to $x$: subtract $14$ from both sides. $x + 14 - 14 = 32 - 14$, so $x = 18$. Check: $18 + 14 = 32$. ✓

**Example 4.** Solve $y - 27 = 45$.

*Solution.* $27$ is subtracted from $y$: add $27$ to both sides. $y = 45 + 27 = 72$. Check: $72 - 27 = 45$. ✓

**Try it.** Solve $n + 38 = 91$.

```answer
Solutions([53], variable="n")
```

**Try it.** Solve $m - 19 = 64$.

```answer
Solutions([83], variable="m", mistakes={"m = 45": "19 is taken away from m: add 19 to both sides, don't subtract."})
```

Simplify each side first when it can be simplified.

**Example 5.** Solve $a + 6 - 2 = 15$.

*Solution.* $a + 4 = 15$, so $a = 11$.

## Translating Sentences into Equations

*Is*, *is equal to*, *gives* and *the result is* all become $=$.

**Example 6.** Translate and solve: *the sum of x and 17 is 40*.

*Solution.* $x + 17 = 40$, so $x = 23$.

**Try it.** Translate and solve: *y decreased by 12 is 30*.

```answer
Solutions([42], variable="y")
```

## Solving Problems with Equations

A problem in words is solved in steps: name what you're asked for with a letter, translate the words into an equation, solve it, check it, and answer in a sentence.

**Example 7.** After spending \$28, Diego has \$45 left. How much did he have before?

*Solution.* Let $d$ be what he had. $d - 28 = 45$, so $d = 73$. He had \$73.

**Try it.** A shelf holds $36$ books after Lin adds $14$ more. How many books were on it before?

```answer
Number(22)
```

## Key Concepts

- A **solution** makes an equation true: check by putting it in.
- **Subtraction property:** subtract the same number from both sides. **Addition property:** add the same number to both sides.
- Undo the operation done to the variable, then check.
- *Is* translates to $=$.

## Key Terms

**solution**: a value of the variable that makes an equation true. **solve**: find the solutions of an equation.

## Lab

The lab is a balance. The left pan holds an envelope (with $x$ counters hidden in it) and some counters, the right pan more counters: the equation is written under it. **Run the lab** (F5) and use **Take 1 from each side** and **Add 1 to each side** until the envelope is alone: then you have solved the equation. Take from one side only and the balance tips. **New Equation** makes another.

Then change the program:

1. Find `take_from_both` in `Form1` and add a button that takes away as many counters as the left pan has in one go.
2. Let the right pan hold an envelope too, with *more* counters than the left one's: what does the equation become?

---

Adapted from "2.3 Solving Equations Using the Subtraction and Addition Properties of Equality" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/2-3-solving-equations-using-the-subtraction-and-addition-properties-of-equality>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
