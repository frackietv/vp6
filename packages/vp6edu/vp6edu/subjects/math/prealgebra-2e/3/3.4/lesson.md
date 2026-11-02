# 3.4 Multiply and Divide Integers

## Learning Objectives

- Multiply integers.
- Divide integers.
- Simplify expressions with integers, the order of operations included.
- Evaluate variable expressions with integers.
- Translate word phrases into expressions with integers.

## Be Prepared

**1.** Add $-18 + (-7)$.

```answer
Number(-25)
```

**2.** Subtract $5 - 12$.

```answer
Number(-7)
```

If you missed the first, go back to [3.2 Add Integers](lesson:math/prealgebra-2e/3.2); the second, [3.3 Subtract Integers](lesson:math/prealgebra-2e/3.3).

## Multiplying Integers

Multiplication is repeated addition: $3 \cdot (-4)$ is three groups of $-4$, $-4 + (-4) + (-4) = -12$. And $-3 \cdot 4$ is the *opposite* of three groups of $4$: $-12$ too. The opposite of three groups of $-4$, $-3 \cdot (-4)$, is $12$.

The pattern:

| Signs | Product | Example |
|---|---|---|
| same signs | positive | $(-3)(-4) = 12$, $3 \cdot 4 = 12$ |
| different signs | negative | $(-3)(4) = -12$, $3(-4) = -12$ |

Multiplying by $-1$ gives the opposite: $-1 \cdot a = -a$.

**Example 1.** Multiply $-9 \cdot 7$ and $(-8)(-6)$.

*Solution.* Different signs: $-63$. Same signs: $48$.

**Try it.** Multiply $(-12)(-5)$.

```answer
Number(60)
```

**Try it.** Multiply $11(-9)$.

```answer
Number(-99)
```

## Dividing Integers

Division undoes multiplication, so its signs follow the same rule: same signs give a positive quotient, different signs a negative one. $-42 \div 6 = -7$ because $6 \cdot (-7) = -42$.

**Example 2.** Divide $-96 \div (-8)$ and $72 \div (-9)$.

*Solution.* Same signs: $12$. Different signs: $-8$.

**Try it.** Divide $-135 \div 15$.

```answer
Number(-9)
```

## Powers and the Order of Operations

Watch the parentheses with exponents: $(-3)^2 = (-3)(-3) = 9$, but $-3^2 = -(3 \cdot 3) = -9$: the exponent belongs to $3$ alone. A negative number to an even power is positive; to an odd power, negative: $(-2)^3 = -8$.

**Example 3.** Simplify $(-5)^2$ and $-5^2$.

*Solution.* $(-5)^2 = 25$; $-5^2 = -25$.

**Example 4.** Simplify $8(-3) \div (-6) - 2^2$.

*Solution.* Exponents: $8(-3) \div (-6) - 4$. Left to right: $-24 \div (-6) - 4 = 4 - 4 = 0$.

**Try it.** Simplify $-4^2$.

```answer
Number(-16, mistakes={"16": "Without parentheses the exponent belongs to 4 alone: −(4²)."})
```

**Try it.** Simplify $12 - 3(-5) + (-2)^3$.

```answer
Number(19)
```

## Evaluating and Translating

**Example 5.** Evaluate $2x^2 - 3x + 1$ when $x = -2$.

*Solution.* $2(-2)^2 - 3(-2) + 1 = 2 \cdot 4 + 6 + 1 = 15$.

**Try it.** Evaluate $5y - y^2$ when $y = -3$.

```answer
Number(-24)
```

*The product of $-7$ and $4$* is $-7 \cdot 4 = -28$; *the quotient of $-60$ and $-5$* is $\frac{-60}{-5} = 12$.

**Try it.** Translate and simplify: *the quotient of 54 and −9, increased by 10*.

```answer
Number(4)
```

## Key Concepts

- Multiplying or dividing: **same signs** give a positive result, **different signs** a negative one.
- $-1 \cdot a = -a$.
- $(-a)^2$ is positive; $-a^2$ is the opposite of $a^2$.

## Lab

The lab shows a product as hops on a number line: $a \cdot b$ is $|a|$ hops of $b$ each, from $0$, and when $a$ is negative the hops are turned round to face the other way. **Run the lab** (F5), set $a$ and $b$ with the sliders and see where the hops end. Try all four sign patterns.

Then change the program:

1. Find `draw_hops` in `Form1` and show division: starting from $a \cdot b$, hop back to $0$ in steps of $b$, counting them.
2. Show each hop's running total under its arrow.

---

Adapted from "3.4 Multiply and Divide Integers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-4-multiply-and-divide-integers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
