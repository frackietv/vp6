# 10.5 Integer Exponents and Scientific Notation

## Learning Objectives

- Use the definition of a negative exponent.
- Simplify expressions with integer exponents.
- Convert from decimal notation to scientific notation.
- Convert scientific notation to decimal form.
- Multiply and divide using scientific notation.

## Be Prepared

**1.** Simplify $\frac{x^3}{x^8}$.

```answer
Expression("1/x^5", form="simplified")
```

**2.** Multiply $0.0042 \times 1{,}000$.

```answer
Number(Fraction("4.2"), form="decimal")
```

If you missed the first, go back to [10.4 Divide Monomials](lesson:math/prealgebra-2e/10.4); the second, [5.2 Decimal Operations](lesson:math/prealgebra-2e/5.2).

## Negative Exponents

The quotient property gives $\frac{x^3}{x^8} = x^{3 - 8} = x^{-5}$, and cancelling gives $\frac{1}{x^5}$. So a negative exponent means a reciprocal:

$$a^{-n} = \frac{1}{a^n} \qquad \frac{1}{a^{-n}} = a^n \qquad (a \ne 0)$$

**Example 1.** Simplify $4^{-2}$ and $\frac{1}{3^{-3}}$.

*Solution.* $\frac{1}{16}$; $3^3 = 27$.

**Try it.** Simplify $2^{-5}$.

```answer
Number(Fraction(1, 32), form="simplest")
```

Watch the base: $-3^{-2} = -\frac{1}{9}$, but $(-3)^{-2} = \frac{1}{9}$; and $5y^{-1} = \frac{5}{y}$, but $(5y)^{-1} = \frac{1}{5y}$.

## Integer Exponents

All the exponent properties work with negative exponents too: $x^{-4} \cdot x^6 = x^2$; $(y^{-2})^3 = y^{-6} = \frac{1}{y^6}$.

**Try it.** Simplify $m^{-7} \cdot m^3$, with a positive exponent.

```answer
Expression("1/m^4", form="simplified")
```

## Scientific Notation

A number is in **scientific notation** when written as $a \times 10^n$ with $1 \le a < 10$ and $n$ an integer. It suits very large and very small numbers: the Sun is about $1.5 \times 10^{11}$ metres away; a bacterium about $2 \times 10^{-6}$ metres long.

**Decimal to scientific notation:** move the decimal point to just after the first nonzero digit; $n$ is how many places it moved, positive if the number is large (point moved left), negative if it is small (point moved right).

**Example 2.** Write $48{,}000{,}000$ and $0.00072$ in scientific notation.

*Solution.* $4.8 \times 10^7$; $7.2 \times 10^{-4}$.

**Try it.** Write $305{,}000$ in scientific notation (type it as `3.05*10^5`).

```answer
Number(305000, form="scientific")
```

**Try it.** Write $0.0000419$ in scientific notation.

```answer
Number(Fraction("0.0000419"), form="scientific")
```

**Scientific notation to decimal:** move the point $n$ places, right for a positive $n$, left for a negative one.

**Try it.** Write $6.2 \times 10^{-3}$ as a decimal.

```answer
Number(Fraction("0.0062"), form="decimal")
```

## Multiplying and Dividing

Multiply (or divide) the decimal parts, and use the exponent properties for the powers of ten; then write the result in scientific notation again if needed.

**Example 3.** Multiply $(3 \times 10^5)(4 \times 10^{-2})$.

*Solution.* $12 \times 10^3 = 1.2 \times 10^4$.

**Try it.** Divide $\frac{9 \times 10^8}{3 \times 10^2}$, in scientific notation.

```answer
Number(3000000, form="scientific")
```

## Key Concepts

- $a^{-n} = \frac{1}{a^n}$; all the exponent properties hold for integer exponents.
- **Scientific notation:** $a \times 10^n$, $1 \le a < 10$.
- Large numbers have positive $n$; small numbers negative $n$.
- To multiply or divide, work on the decimal parts and the powers of ten separately.

## Key Terms

**scientific notation**: a number written as $a \times 10^n$ with $1 \le a < 10$ and $n$ an integer.

## Lab

The lab is a powers-of-ten zoom. **Run the lab** (F5) and drag the slider from $10^{-9}$ to $10^{12}$: the lab writes that power as a decimal, names something about that size (a virus, a grain of sand, a city, the Moon's distance), and shows a number you type in scientific notation. Type a number such as `0.00072` or `48000000` to see it converted, with the places the point moved.

Then change the program:

1. Find `THINGS` in `Form1` and add your own examples of each size.
2. Multiply two numbers typed in scientific notation, and write the product in scientific notation.

---

Adapted from "10.5 Integer Exponents and Scientific Notation" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-5-integer-exponents-and-scientific-notation>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
