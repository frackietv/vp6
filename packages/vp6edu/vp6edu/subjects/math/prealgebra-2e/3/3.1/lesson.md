# 3.1 Introduction to Integers

## Learning Objectives

- Locate positive and negative numbers on the number line.
- Order positive and negative numbers.
- Find opposites.
- Simplify expressions with absolute value.
- Translate word phrases into expressions with integers.

## Be Prepared

**1.** Which is true?

```answer
Choice("A", ["8 < 13", "8 > 13", "13 < 8"])
```

**2.** Evaluate $x + 6$ when $x = 9$.

```answer
Number(15)
```

If you missed the first, go back to [2.1 Use the Language of Algebra](lesson:math/prealgebra-2e/2.1); the second, [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2).

This lesson follows [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5) on the learning path.

## Negative Numbers on the Number Line

The number line goes on to the left of $0$. The numbers there are **negative**: $-1, -2, -3, \ldots$, read *negative one, negative two...* The numbers to the right of $0$ are **positive**; $0$ itself is neither. Temperatures below zero, depths below sea level and debts are measured with negative numbers.

The whole numbers and their negatives, $\ldots, -3, -2, -1, 0, 1, 2, 3, \ldots$, are the **integers**.

**Example 1.** Plot $-4$ and $3$ on a number line.

*Solution.* $-4$ is four units left of $0$; $3$ is three units right.

## Ordering Integers

On the number line, a number further right is greater. So $-2 > -7$ (it is to the right), and every positive number is greater than every negative number.

**Example 2.** Fill in $<$ or $>$: $-9 \; \square \; -4$.

*Solution.* $-9$ is to the left of $-4$: $-9 < -4$.

**Try it.** Which is true?

```answer
Choice("B", ["-6 > -2", "-6 < -2", "-6 = -2"])
```

## Opposites

Two numbers the same distance from $0$ on opposite sides are **opposites**: $5$ and $-5$. The minus sign in front of a number or a variable means *the opposite of*: $-a$ is the opposite of $a$. So $-(-8) = 8$: the opposite of negative eight is eight.

**Example 3.** Find $-(-12)$ and $-x$ when $x = -3$.

*Solution.* $-(-12) = 12$. When $x = -3$, $-x = -(-3) = 3$.

**Try it.** Simplify $-(-27)$.

```answer
Number(27)
```

## Absolute Value

A number's **absolute value** is its distance from $0$, written $|a|$. Distances aren't negative, so $|-7| = 7$, $|7| = 7$ and $|0| = 0$. Absolute value bars group like parentheses: simplify inside them first.

**Example 4.** Simplify $|-15| - |6|$ and $-|-4|$.

*Solution.* $|-15| - |6| = 15 - 6 = 9$. $-|-4| = -(4) = -4$: the minus sign outside stays.

**Try it.** Simplify $|9 - 2| + |-11|$.

```answer
Number(18)
```

**Try it.** Simplify $-|-13|$.

```answer
Number(-13, mistakes={"13": "The bars make 13; the minus sign outside them makes it negative."})
```

## Words for Integers

*Negative*, *below*, *loss*, *debt*, *down* and *decrease* often mean a negative number; *above*, *gain*, *up* and *deposit* a positive one.

**Example 5.** Write as an integer: a temperature $8$ degrees below zero; a gain of $15$ yards.

*Solution.* $-8$ degrees; $15$ yards.

**Try it.** A submarine is $250$ feet below the surface. Write its position as an integer.

```answer
Number(-250)
```

## Key Concepts

- The **integers** are the whole numbers and their opposites.
- On the number line, the number further right is greater.
- $-a$ is the **opposite** of $a$; $-(-a) = a$.
- $|a|$, the **absolute value**, is the distance from $0$: never negative.

## Key Terms

**negative number**: a number less than 0. **integer**: a whole number or its opposite. **opposite**: the number the same distance from 0 on the other side. **absolute value**: a number's distance from 0.

## Lab

The lab is a number line with two points you can drag, $a$ and $b$. **Run the lab** (F5) and drag them: the lab compares them with $<$, $>$ or $=$, and shows each one's opposite (a hollow point the same distance from $0$ on the other side) and its absolute value (the distance to $0$, drawn as a bar).

Then change the program:

1. Find `compare` in `Form1` and add the *distance between* $a$ and $b$, $|a - b|$.
2. Add a third point and put the three in order from least to greatest.

---

Adapted from "3.1 Introduction to Integers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-1-introduction-to-integers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
