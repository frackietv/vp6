# 7.3 Distributive Property

## Learning Objectives

- Simplify expressions using the distributive property.
- Evaluate expressions using the distributive property.

## Be Prepared

**1.** Multiply $\frac{3}{5}(15)$.

```answer
Number(9)
```

**2.** Simplify $6 - 2(4 + 1)$.

```answer
Number(-4)
```

**3.** Combine like terms: $9y + 3 + y$.

```answer
Expression("10y + 3", form="simplified")
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4); the third, [2.2 Evaluate, Simplify, and Translate Expressions](lesson:math/prealgebra-2e/2.2).

This lesson follows [7.2 Commutative and Associative Properties](lesson:math/prealgebra-2e/7.2) on the learning path.

## The Distributive Property

Three bags, each with $4$ apples and $2$ oranges, hold $3 \cdot 4 = 12$ apples and $3 \cdot 2 = 6$ oranges: $3(4 + 2) = 3 \cdot 4 + 3 \cdot 2$. Multiplying a sum multiplies each of its terms:

$$a(b + c) = ab + ac \qquad a(b - c) = ab - ac$$

This is the **distributive property**: the factor outside is *distributed* to every term inside. With a variable inside, it is the only way to remove the parentheses: $5(x + 3) = 5x + 15$.

**Example 1.** Simplify $4(2y - 7)$.

*Solution.* $4 \cdot 2y - 4 \cdot 7 = 8y - 28$.

**Example 2.** Simplify $\frac{2}{3}(9n + 6)$.

*Solution.* $\frac{2}{3} \cdot 9n + \frac{2}{3} \cdot 6 = 6n + 4$.

**Try it.** Simplify $6(3x + 5)$.

```answer
Expression("18x + 30", form="expanded", mistakes={"18x + 5": "Distribute to every term: 6 times 5 too."})
```

**Try it.** Simplify $\frac{3}{4}(8a - 12)$.

```answer
Expression("6a - 9", form="expanded")
```

## Negatives and Subtraction

A negative factor changes every sign inside: $-3(2m - 5) = -6m + 15$. A minus sign in front of parentheses is $-1$ times them: $-(x - 4) = -x + 4$.

**Example 3.** Simplify $10 - 2(y + 3)$.

*Solution.* Distribute first (multiplication comes before subtraction): $10 - 2y - 6 = 4 - 2y$.

**Example 4.** Simplify $5(k + 1) - (3k - 2)$.

*Solution.* $5k + 5 - 3k + 2 = 2k + 7$.

**Try it.** Simplify $-4(3p - 2)$.

```answer
Expression("-12p + 8", form="expanded")
```

**Try it.** Simplify $7 - 3(x - 4)$.

```answer
Expression("19 - 3x", form="simplified", mistakes={"4x - 16": "Don't subtract 7 − 3 first: multiplication comes before subtraction."})
```

## Evaluating with the Distributive Property

Evaluating $a(b + c)$ either way gives the same: by the order of operations (parentheses first) or by distributing first.

**Example 5.** Evaluate $3(x + 6)$ when $x = -2$, both ways.

*Solution.* $3(-2 + 6) = 3 \cdot 4 = 12$; or $3x + 18 = -6 + 18 = 12$.

**Try it.** Evaluate $-2(5y - 3)$ when $y = 4$.

```answer
Number(-34)
```

## Key Concepts

- **Distributive property:** $a(b + c) = ab + ac$, $a(b - c) = ab - ac$.
- A negative factor changes the sign of every term inside; $-(a - b) = -a + b$.
- Distribute before you add or subtract.

## Key Terms

**distributive property**: multiplying a sum multiplies each of its terms.

## Lab

The lab draws $a(b + c)$ as a rectangle: $a$ high and $b + c$ long, cut into two rectangles, $a$ by $b$ and $a$ by $c$. **Run the lab** (F5) and set $a$, $b$ and $c$ with the sliders: the whole area $a(b + c)$ and the two parts $ab + ac$ are always equal. Tick **Variable** to make $b$ an $x$, drawn as a long bar whose length you choose.

Then change the program:

1. Find `distributed` in `Form1` and make it handle a third term, $a(b + c + d)$.
2. Let $c$ be negative and draw its rectangle cut away from the first.

---

Adapted from "7.3 Distributive Property" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-3-distributive-property>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
