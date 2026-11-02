# 10.6 Introduction to Factoring Polynomials

## Learning Objectives

- Find the greatest common factor of two or more expressions.
- Factor the greatest common factor from a polynomial.

## Be Prepared

**1.** Find the prime factorization of $56$.

```answer
Number(56, form="primes")
```

**2.** Multiply $-3(6a + 11)$.

```answer
Expression("-18a - 33", form="expanded")
```

If you missed the first, go back to [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5); the second, [7.3 Distributive Property](lesson:math/prealgebra-2e/7.3).

This lesson follows [10.5 Integer Exponents and Scientific Notation](lesson:math/prealgebra-2e/10.5) on the learning path.

## The Greatest Common Factor

The **greatest common factor** (GCF) of two or more expressions is the largest expression that is a factor of all of them. To find it:

1. Factor each coefficient into primes, and write each variable with exponents as repeated factors.
2. List the factors that all of them have in common.
3. Multiply the common factors.

**Example 1.** Find the GCF of $24$ and $36$.

*Solution.* $24 = 2 \cdot 2 \cdot 2 \cdot 3$, $36 = 2 \cdot 2 \cdot 3 \cdot 3$. Common: $2 \cdot 2 \cdot 3 = 12$.

**Example 2.** Find the GCF of $18x^3y$ and $12x^2y^4$.

*Solution.* The numbers' GCF is $6$; the smaller powers of each letter are $x^2$ and $y$: GCF $6x^2y$.

**Try it.** Find the GCF of $30$ and $42$.

```answer
Number(6)
```

**Try it.** Find the GCF of $15a^4$ and $25a^2$.

```answer
Expression("5a^2", form="simplified")
```

## Factoring Out the GCF

**Factoring** is multiplying undone: writing a sum as a product. The distributive property read backwards, $ab + ac = a(b + c)$, takes the GCF out of every term.

1. Find the GCF of all the terms.
2. Write each term as the GCF times something.
3. Write the GCF outside parentheses, and the rest inside.

**Example 3.** Factor $8y + 20$.

*Solution.* The GCF is $4$: $4 \cdot 2y + 4 \cdot 5 = 4(2y + 5)$. Check by multiplying back: $8y + 20$. ✓

**Example 4.** Factor $9x^3 - 6x^2 + 15x$.

*Solution.* GCF $3x$: $3x(3x^2 - 2x + 5)$.

**Example 5.** Factor $-4n^2 + 12n$, with a negative leading coefficient factored out.

*Solution.* GCF $-4n$: $-4n(n - 3)$.

**Try it.** Factor $6m + 18$.

```answer
Expression("6(m + 3)", form="factored", mistakes={"3(2m + 6)": "That isn't the greatest common factor: 2 can still come out of 2m + 6."})
```

**Try it.** Factor $10a^3 - 15a^2$.

```answer
Expression("5a^2(2a - 3)", form="factored")
```

## Key Concepts

- The **GCF** of terms: the common prime factors and the smallest power of each common variable, multiplied.
- **Factoring out the GCF:** $ab + ac = a(b + c)$.
- Check a factoring by multiplying it back.

## Key Terms

**greatest common factor (GCF)**: the largest expression that is a factor of all the given ones. **factoring**: writing a sum as a product.

## Lab

The lab factors out the GCF. **Run the lab** (F5) and type a polynomial such as `9x^3 - 6x^2 + 15x`: each term is written out as its prime factors and its letters, the factors common to *every* term are highlighted, and the GCF and the factored polynomial follow, with the check by multiplying back.

Then change the program:

1. Find `gcf_of` in `Form1` and make it take a negative GCF out when the first term is negative.
2. Show the box (area model) of the factored form: the GCF down the side, the terms inside across.

---

Adapted from "10.6 Introduction to Factoring Polynomials" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/10-6-introduction-to-factoring-polynomials>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
