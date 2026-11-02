# 7.2 Commutative and Associative Properties

## Learning Objectives

- Use the commutative and associative properties.
- Evaluate expressions using the commutative and associative properties.
- Simplify expressions using the commutative and associative properties.

## Be Prepared

**1.** Simplify $7y + 2 + y + 13$.

```answer
Expression("8y + 15", form="simplified")
```

**2.** Multiply $\frac{2}{3} \cdot 18$.

```answer
Number(12)
```

**3.** Find the opposite of $-15$.

```answer
Number(15)
```

If you missed the first, go back to [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2); the second, [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the third, [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1).

This lesson follows [7.1 Rational and Irrational Numbers](lesson:math/prealgebra-2e/7.1) on the learning path.

## The Commutative Properties

The order in which two numbers are added or multiplied doesn't change the result:

$$a + b = b + a \qquad a \cdot b = b \cdot a$$

These are the **commutative properties** (to *commute* is to travel, and the numbers swap places). Subtraction and division are not commutative: $9 - 4 \ne 4 - 9$ and $12 \div 3 \ne 3 \div 12$.

## The Associative Properties

How three numbers are *grouped* when they are added or multiplied doesn't change the result:

$$(a + b) + c = a + (b + c) \qquad (a \cdot b) \cdot c = a \cdot (b \cdot c)$$

These are the **associative properties** (the numbers keep their order but *associate* differently). Again, not for subtraction or division: $(20 - 8) - 2 = 10$ but $20 - (8 - 2) = 14$.

**Try it.** Which property does $(4 \cdot 9) \cdot 5 = 4 \cdot (9 \cdot 5)$ show?

```answer
Choice("D", ["commutative property of addition", "commutative property of multiplication", "associative property of addition", "associative property of multiplication"])
```

**Try it.** Which property does $x + 17 = 17 + x$ show?

```answer
Choice("A", ["commutative property of addition", "commutative property of multiplication", "associative property of addition", "associative property of multiplication"])
```

## Evaluating Made Easier

The properties let you reorder and regroup to make the arithmetic easy.

**Example 1.** Evaluate $\frac{5}{8} + \frac{7}{9} + \frac{3}{8}$.

*Solution.* Swap the last two: $\frac{5}{8} + \frac{3}{8} + \frac{7}{9} = 1 + \frac{7}{9} = 1\frac{7}{9}$.

**Example 2.** Evaluate $25 \cdot 37 \cdot 4$.

*Solution.* $25 \cdot 4 = 100$, and $100 \cdot 37 = 3{,}700$.

**Try it.** Evaluate $\frac{3}{7} \cdot 43 \cdot \frac{7}{3}$ (look for a pair that makes $1$).

```answer
Number(43)
```

**Try it.** Evaluate $6.73 + 19 + 3.27$.

```answer
Number(29)
```

## Simplifying Expressions

**Example 3.** Simplify $-24 \cdot 7 \cdot \frac{3}{8}$.

*Solution.* $-24 \cdot \frac{3}{8} = -9$; $-9 \cdot 7 = -63$.

**Example 4.** Simplify $9b + 4 + 3b - 11$.

*Solution.* Reorder: $9b + 3b + 4 - 11 = 12b - 7$.

**Try it.** Simplify $\left(5m + \frac{2}{3}\right) + \frac{1}{3}$.

```answer
Expression("5m + 1", form="simplified")
```

## Key Concepts

- **Commutative:** $a + b = b + a$, $ab = ba$ (order).
- **Associative:** $(a + b) + c = a + (b + c)$, $(ab)c = a(bc)$ (grouping).
- Neither holds for subtraction or division.
- Reorder and regroup to find easy sums (to whole numbers) and products (to $1$, $10$, $100$).

## Key Terms

**commutative property**: changing the order doesn't change the sum or product. **associative property**: changing the grouping doesn't change the sum or product.

## Lab

The lab is a row of number cards to add. **Run the lab** (F5), press **Deal** and drag the cards into another order (drop a card on another to swap them): the running totals under them change, but the final sum never does. Try to order them so every running total is easy, for example by pairing numbers that make tens. Choose **Multiply** for products.

Then change the program:

1. Find `running_totals` in `Form1` and show what happens with subtraction: does the last total change with the order?
2. Add brackets: let a click group two neighbouring cards, worked out first.

---

Adapted from "7.2 Commutative and Associative Properties" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-2-commutative-and-associative-properties>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
