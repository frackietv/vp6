# 9.1 Use a Problem Solving Strategy

## Learning Objectives

- Approach word problems with a positive attitude.
- Use a problem solving strategy for word problems.
- Solve number problems.

## Be Prepared

**1.** Translate *6 less than twice x* into an algebraic expression.

```answer
Expression("2x - 6")
```

**2.** Solve $\frac{2}{3}x = 24$.

```answer
Solutions([36])
```

**3.** Solve $3x + 8 = 14$.

```answer
Solutions([2])
```

If you missed the first, go back to [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2); the second, [4.7 Solve Equations with Fractions](lesson:math/prealgebra-2e/4.7); the third, [8.3 Solve Equations with Variables and Constants on Both Sides](lesson:math/prealgebra-2e/8.3).

This lesson follows [8.4 Solve Equations with Fraction or Decimal Coefficients](lesson:math/prealgebra-2e/8.4) on the learning path.

## A Positive Attitude

Word problems look hard because the maths is hidden inside sentences. But everyone solves word problems every day: how much to save each week, how long a trip takes. The trick is to work in steps, and the steps are always the same.

## The Strategy

1. **Read** the problem. Make sure every word is understood; draw a picture if it helps.
2. **Identify** what you are looking for.
3. **Name** it: choose a variable for it.
4. **Translate** into an equation: restate the problem in one sentence first if it helps.
5. **Solve** the equation.
6. **Check** the answer in the problem (not just in the equation), and make sure it makes sense.
7. **Answer** the question with a complete sentence.

**Example 1.** Pilar bought a purse on sale for \$18, which is one-half of the original price. What was the original price?

*Solution.* Let $p$ be the original price. $18 = \frac{1}{2}p$, so $p = 36$. Check: half of \$36 is \$18 ✓. The original price was \$36.

**Try it.** Twenty-four of the students in a class, three-fifths of them, came on a trip. How many students are in the class?

```answer
Number(40)
```

## Number Problems

Number problems give clues about numbers and ask for the numbers.

**Example 2.** The sum of seven times a number and eight is thirty-six. Find the number.

*Solution.* $7n + 8 = 36$, so $7n = 28$ and $n = 4$.

**Example 3.** One number is five more than another. Their sum is $43$. Find the numbers.

*Solution.* Let $n$ be the smaller, $n + 5$ the larger. $n + (n + 5) = 43$, so $2n = 38$, $n = 19$: the numbers are $19$ and $24$.

**Try it.** The difference of four times a number and seven is $25$. Find the number.

```answer
Solutions([8], variable="n")
```

**Try it.** One number is $3$ less than twice another. Their sum is $48$. What is the smaller number?

```answer
Number(17)
```

## Consecutive Integers

**Consecutive integers** follow each other: $n$, $n + 1$, $n + 2$, ... Consecutive *even* (or *odd*) integers go up by two: $n$, $n + 2$, $n + 4$, ...

**Example 4.** The sum of two consecutive integers is $-31$. Find them.

*Solution.* $n + (n + 1) = -31$, $2n = -32$, $n = -16$: they are $-16$ and $-15$.

**Try it.** The sum of three consecutive odd integers is $87$. What is the smallest?

```answer
Number(27)
```

## Key Concepts

- **The strategy:** read, identify, name, translate, solve, check, answer.
- Name one unknown with a variable and write the others with it ($n$ and $n + 5$).
- Consecutive integers: $n, n + 1, n + 2$; consecutive even or odd: $n, n + 2, n + 4$.

## Key Terms

**consecutive integers**: integers that follow each other in order.

## Lab

The lab tries guesses at a number problem: *the sum of $k$ consecutive integers is $S$*. **Run the lab** (F5), set $k$ and the sum, and drag the slider for the first integer: the integers and their sum are shown, too small or too big, until the guess is right. Then **Solve** writes the equation, $n + (n + 1) + \ldots = S$, and solves it at once.

Then change the program:

1. Find `consecutive` in `Form1` and add a choice of consecutive *even* or *odd* integers.
2. Count your guesses, and show how many it took to find the answer. Then try $k = 2$ and an even sum: why does **Solve** say there is no answer?

---

Adapted from "9.1 Use a Problem Solving Strategy" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/9-1-use-a-problem-solving-strategy>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
