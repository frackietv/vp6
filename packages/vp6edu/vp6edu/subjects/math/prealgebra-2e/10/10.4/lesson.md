# 10.4 Divide Monomials

## Learning Objectives

- Simplify expressions using the quotient property for exponents.
- Simplify expressions with zero exponents.
- Simplify expressions using the quotient to a power property.
- Simplify expressions by applying several properties.
- Divide monomials.

## Be Prepared

**1.** Simplify $\frac{24}{36}$.

```answer
Number(Fraction(2, 3), form="simplest")
```

**2.** Simplify $(2m^3)^4$.

```answer
Expression("16m^12", form="simplified")
```

If you missed the first, go back to [4.2 Multiply and Divide Fractions](lesson:math/prealgebra-2e/4.2); the second, [10.2 Use Multiplication Properties of Exponents](lesson:math/prealgebra-2e/10.2).

This lesson follows [10.3 Multiply Polynomials](lesson:math/prealgebra-2e/10.3) on the learning path.

## The Quotient Property

$\frac{x^7}{x^3}$ is seven factors of $x$ over three: three pairs cancel, four factors are left. Dividing powers of the same base, **subtract the exponents**:

$$\frac{a^m}{a^n} = a^{m - n} \;\; (m > n) \qquad \frac{a^m}{a^n} = \frac{1}{a^{n - m}} \;\; (n > m)$$

(with $a \ne 0$).

**Example 1.** Simplify $\frac{y^{10}}{y^4}$ and $\frac{n^2}{n^9}$.

*Solution.* $y^6$; $\frac{1}{n^7}$.

**Try it.** Simplify $\frac{k^{12}}{k^5}$.

```answer
Expression("k^7", form="simplified")
```

**Try it.** Simplify $\frac{b^3}{b^8}$.

```answer
Expression("1/b^5", form="simplified")
```

## Zero Exponents

$\frac{a^5}{a^5}$ is $1$, and by the quotient property it is $a^0$. So for any $a \ne 0$:

$$a^0 = 1$$

Watch the base: $(7x)^0 = 1$, but $7x^0 = 7 \cdot 1 = 7$.

**Try it.** Simplify $-5y^0$.

```answer
Number(-5)
```

## The Quotient to a Power Property

$$\left(\frac{a}{b}\right)^m = \frac{a^m}{b^m}$$

**Try it.** Simplify $\left(\frac{x}{3}\right)^4$.

```answer
Expression("x^4/81", form="simplified")
```

## Dividing Monomials

Divide the coefficients (simplify them as a fraction), and use the quotient property for each variable.

**Example 2.** Divide $\frac{36x^7y^3}{12x^2y}$.

*Solution.* $\frac{36}{12} x^{7 - 2} y^{3 - 1} = 3x^5y^2$.

**Example 3.** Divide $\frac{-8a^3b^5}{20a^6b^2}$.

*Solution.* $-\frac{2}{5} \cdot \frac{b^3}{a^3} = -\frac{2b^3}{5a^3}$.

**Try it.** Divide $\frac{42m^9}{-7m^4}$.

```answer
Expression("-6m^5", form="simplified")
```

**Try it.** Divide $\frac{15p^2q^6}{25p^5q^2}$.

```answer
Expression("3q^4/(5p^3)", form="simplified")
```

## Key Concepts

- **Quotient property:** $\frac{a^m}{a^n} = a^{m - n}$, or $\frac{1}{a^{n - m}}$ when $n$ is the larger.
- **Zero exponent:** $a^0 = 1$ for $a \ne 0$.
- **Quotient to a power:** $\left(\frac{a}{b}\right)^m = \frac{a^m}{b^m}$.
- To divide monomials, simplify the coefficients and subtract the exponents of each variable.

## Lab

The lab divides monomials by cancelling factors. **Run the lab** (F5) and set the two monomials with the sliders: every factor of both is written out (the coefficient's primes and each letter), and matching factors on top and bottom are crossed out in pairs. What is left is the quotient.

Then change the program:

1. Find `cancel` in `Form1` and make it cancel one pair at a time, with a Timer, so you can watch.
2. Show the answer the quick way too: the exponents subtracted.

---

Adapted from "10.4 Divide Monomials" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-4-divide-monomials>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
