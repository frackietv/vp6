# 7.4 Properties of Identity, Inverses, and Zero

## Learning Objectives

- Recognize the identity properties of addition and multiplication.
- Use the inverse properties of addition and multiplication.
- Use the properties of zero.
- Simplify expressions using the properties of identities, inverses, and zero.

## Be Prepared

**1.** Find the opposite of $-\frac{3}{7}$.

```answer
Number(Fraction(3, 7))
```

**2.** Find the reciprocal of $\frac{5}{2}$.

```answer
Number(Fraction(2, 5))
```

If you missed the first, go back to [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1); the second, [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

This lesson follows [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3) on the learning path.

## The Identity Properties

Adding $0$ to a number leaves it as it is; so does multiplying it by $1$:

$$a + 0 = a \qquad a \cdot 1 = a$$

$0$ is the **additive identity** and $1$ the **multiplicative identity**: they keep a number's *identity*.

## The Inverse Properties

A number and its **opposite** add up to $0$, the additive identity; a number (not $0$) and its **reciprocal** multiply to $1$, the multiplicative identity:

$$a + (-a) = 0 \qquad a \cdot \frac{1}{a} = 1 \quad (a \ne 0)$$

The opposite is the **additive inverse**; the reciprocal the **multiplicative inverse**.

**Example 1.** Find the additive and multiplicative inverses of $-\frac{4}{9}$.

*Solution.* The additive inverse is $\frac{4}{9}$; the multiplicative inverse $-\frac{9}{4}$.

**Try it.** What is the multiplicative inverse of $0.25$?

```answer
Number(4)
```

**Try it.** What is the additive inverse of $5.8$?

```answer
Number(Fraction("-5.8"), form="decimal")
```

## The Properties of Zero

- Multiplying by zero gives zero: $a \cdot 0 = 0$.
- Zero divided by a number (not zero) is zero: $\frac{0}{a} = 0$.
- **Division by zero is undefined:** $\frac{a}{0}$ has no value, because no number times $0$ makes $a$.

**Try it.** Is $\frac{0}{8}$ zero, or undefined?

```answer
Choice("A", ["0", "undefined"])
```

**Try it.** Is $\frac{8}{0}$ zero, or undefined?

```answer
Choice("B", ["0", "undefined"])
```

## Simplifying with These Properties

**Example 2.** Simplify $-13 + 47 + 13$.

*Solution.* $-13$ and $13$ are inverses: $0 + 47 = 47$.

**Example 3.** Simplify $\frac{5}{6} \cdot 29 \cdot \frac{6}{5}$.

*Solution.* $\frac{5}{6} \cdot \frac{6}{5} = 1$; $1 \cdot 29 = 29$.

**Example 4.** Simplify $\frac{0}{n + 4}$, where $n \ne -4$.

*Solution.* Zero over a number that isn't zero: $0$.

**Try it.** Simplify $8.2 + (-3) + (-8.2)$.

```answer
Number(-3)
```

**Try it.** Simplify $\frac{3}{11}(11x)$.

```answer
Expression("3x")
```

## Key Concepts

- **Identity:** $a + 0 = a$; $a \cdot 1 = a$.
- **Inverse:** $a + (-a) = 0$; $a \cdot \frac{1}{a} = 1$ for $a \ne 0$.
- **Zero:** $a \cdot 0 = 0$; $\frac{0}{a} = 0$ for $a \ne 0$; $\frac{a}{0}$ is undefined.

## Key Terms

**additive identity**: 0. **multiplicative identity**: 1. **additive inverse**: the opposite. **multiplicative inverse**: the reciprocal.

## Lab

The lab finds a number's inverses. **Run the lab** (F5) and type a number: its opposite is drawn on the number line, mirrored in $0$, and its reciprocal beside it; the sum with the opposite and the product with the reciprocal are worked out, $0$ and $1$ every time. Type $0$ and see why it has no reciprocal.

Then change the program:

1. Find `inverses` in `Form1` and show what dividing by the number does to $12$, and why it fails for $0$.
2. Draw the reciprocal of every number from $-4$ to $4$ in steps of $\frac{1}{2}$: what happens near $0$?

---

Adapted from "7.4 Properties of Identity, Inverses, and Zero" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-4-properties-of-identity-inverses-and-zero>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
