# 10.2 Use Multiplication Properties of Exponents

## Learning Objectives

- Simplify expressions with exponents.
- Simplify expressions using the product property for exponents.
- Simplify expressions using the power property for exponents.
- Simplify expressions using the product to a power property.
- Simplify expressions by applying several properties.
- Multiply monomials.

## Be Prepared

**1.** Simplify $(-3)^4$.

```answer
Number(81)
```

**2.** Simplify $\left(\frac{2}{3}\right)^3$.

```answer
Number(Fraction(8, 27), form="simplest")
```

If you missed either, go back to [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4) or [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2).

This lesson follows [10.1 Add and Subtract Polynomials](lesson:math/prealgebra-2e/10.1) on the learning path.

## Exponents

$a^m$ means $m$ factors of $a$. Watch the base: $(-2)^4 = 16$ but $-2^4 = -16$; $(0.5)^2 = 0.25$; $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$.

## The Product Property

$x^3 \cdot x^4$ is three factors of $x$ and four more: seven in all. Multiplying powers of the same base, **add the exponents**:

$$a^m \cdot a^n = a^{m + n}$$

**Example 1.** Simplify $y^5 \cdot y^2$, $2^4 \cdot 2^3$ and $n \cdot n^6$.

*Solution.* $y^7$; $2^7 = 128$; $n^1 \cdot n^6 = n^7$.

**Try it.** Simplify $m^4 \cdot m^9$.

```answer
Expression("m^13", form="simplified", mistakes={"m^36": "Multiplying powers of the same base adds the exponents."})
```

## The Power Property

$(x^3)^4$ is four factors of $x^3$: $3 + 3 + 3 + 3 = 12$ factors of $x$. Raising a power to a power, **multiply the exponents**:

$$(a^m)^n = a^{mn}$$

**Try it.** Simplify $(k^5)^3$.

```answer
Expression("k^15", form="simplified")
```

## The Product to a Power Property

$(3x)^2 = 3x \cdot 3x = 9x^2$: each factor is raised to the power.

$$(ab)^m = a^m b^m$$

**Example 2.** Simplify $(-2y^3)^4$.

*Solution.* $(-2)^4 (y^3)^4 = 16y^{12}$.

**Try it.** Simplify $(5a^2b)^3$.

```answer
Expression("125a^6 b^3", form="simplified")
```

## Several Properties

**Example 3.** Simplify $(x^2)^3 \cdot (2x)^4$.

*Solution.* $x^6 \cdot 16x^4 = 16x^{10}$.

**Try it.** Simplify $(3n^4)^2 \cdot n^5$.

```answer
Expression("9n^13", form="simplified")
```

## Multiplying Monomials

Multiply the coefficients, and use the product property for each variable.

**Example 4.** Multiply $(4x^3y)(-6x^2y^5)$.

*Solution.* $4 \cdot (-6) \cdot x^{3 + 2} y^{1 + 5} = -24x^5y^6$.

**Try it.** Multiply $(-3a^4)(7a^2)$.

```answer
Expression("-21a^6", form="simplified")
```

## Key Concepts

- **Product property:** $a^m \cdot a^n = a^{m + n}$.
- **Power property:** $(a^m)^n = a^{mn}$.
- **Product to a power:** $(ab)^m = a^m b^m$.
- Multiply monomials: coefficients times coefficients, then add the exponents of each variable.

## Lab

The lab writes powers out as factors. **Run the lab** (F5), choose a rule and set the exponents with the sliders: $x^m \cdot x^n$ is drawn as $m$ boxes of $x$ and $n$ more, all counted together; $(x^m)^n$ as $n$ groups of $m$ boxes. The exponent of the answer is the number of boxes.

Then change the program:

1. Find `factors` in `Form1` and add the product to a power, $(2x)^n$: the $2$s and the $x$s in two colours.
2. Count the boxes in a third way, with three powers: $x^a \cdot x^b \cdot x^c$.

---

Adapted from "10.2 Use Multiplication Properties of Exponents" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-2-use-multiplication-properties-of-exponents>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
