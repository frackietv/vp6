# 4.2 Multiply and Divide Fractions

## Learning Objectives

- Simplify fractions.
- Multiply fractions.
- Find reciprocals.
- Divide fractions.

## Be Prepared

**1.** Find the prime factorization of $48$.

```answer
Number(48, form="primes")
```

**2.** Write $\frac{19}{5}$ as a mixed number.

```answer
Number(Fraction(19, 5), form="mixed")
```

If you missed the first, go back to [2.5 Prime Factorization and the Least Common Multiple](lesson:math/prealgebra-2e/2.5); the second, [4.1 Visualize Fractions](lesson:math/prealgebra-2e/4.1).

## Simplifying Fractions

A fraction is in **simplest form** when its numerator and denominator have no common factor but $1$. To simplify, divide out the common factors; prime factorizations show them all:

$$\frac{36}{60} = \frac{2 \cdot 2 \cdot 3 \cdot 3}{2 \cdot 2 \cdot 3 \cdot 5} = \frac{3}{5}$$

This is the equivalent-fractions rule read backwards: $\frac{a \cdot c}{b \cdot c} = \frac{a}{b}$.

**Example 1.** Simplify $\frac{42}{56}$.

*Solution.* Both are multiples of $14$: $\frac{3 \cdot 14}{4 \cdot 14} = \frac{3}{4}$.

**Try it.** Simplify $\frac{45}{75}$.

```answer
Number(Fraction(3, 5), form="simplest")
```

**Try it.** Simplify $-\frac{28}{70}$.

```answer
Number(Fraction(-2, 5), form="simplest")
```

## Multiplying Fractions

Half of a third of a cake is a sixth of it: $\frac{1}{2} \cdot \frac{1}{3} = \frac{1}{6}$. To multiply fractions, multiply the numerators and multiply the denominators:

$$\frac{a}{b} \cdot \frac{c}{d} = \frac{a \cdot c}{b \cdot d}$$

Simplify before multiplying, when you can: it keeps the numbers small. A whole number $n$ is $\frac{n}{1}$. Signs follow the integer rules.

**Example 2.** Multiply $\frac{4}{9} \cdot \frac{15}{8}$.

*Solution.* $\frac{4 \cdot 15}{9 \cdot 8} = \frac{4 \cdot 3 \cdot 5}{3 \cdot 3 \cdot 4 \cdot 2} = \frac{5}{6}$.

**Example 3.** Multiply $-12 \cdot \frac{5}{18}$.

*Solution.* $-\frac{12 \cdot 5}{18} = -\frac{60}{18} = -\frac{10}{3}$.

**Try it.** Multiply $\frac{3}{10} \cdot \frac{5}{6}$.

```answer
Number(Fraction(1, 4), form="simplest")
```

**Try it.** Multiply $-\frac{7}{12} \cdot \left(-\frac{8}{21}\right)$.

```answer
Number(Fraction(2, 9), form="simplest")
```

## Reciprocals

Two numbers whose product is $1$ are **reciprocals**: $\frac{a}{b} \cdot \frac{b}{a} = 1$. The reciprocal of $\frac{3}{7}$ is $\frac{7}{3}$; of $5$, it is $\frac{1}{5}$; of $-\frac{2}{9}$, it is $-\frac{9}{2}$ (the same sign). $0$ has no reciprocal.

**Try it.** What is the reciprocal of $-\frac{4}{11}$?

```answer
Number(Fraction(-11, 4))
```

## Dividing Fractions

How many quarters are there in $3$? Twelve: $3 \div \frac{1}{4} = 12 = 3 \cdot 4$. Dividing by a fraction is multiplying by its reciprocal:

$$\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \cdot \frac{d}{c}$$

**Example 4.** Divide $\frac{5}{6} \div \frac{10}{9}$.

*Solution.* $\frac{5}{6} \cdot \frac{9}{10} = \frac{45}{60} = \frac{3}{4}$.

**Try it.** Divide $\frac{2}{3} \div \frac{8}{15}$.

```answer
Number(Fraction(5, 4), form="simplest", mistakes={"16/45": "Multiply by the reciprocal of the second fraction, not the fraction itself."})
```

**Try it.** Divide $-\frac{9}{10} \div 3$.

```answer
Number(Fraction(-3, 10), form="simplest")
```

## Key Concepts

- **Simplify** by dividing out common factors: $\frac{a \cdot c}{b \cdot c} = \frac{a}{b}$.
- **Multiply:** $\frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd}$.
- **Reciprocals** multiply to $1$.
- **Divide:** multiply by the reciprocal of the divisor.

## Key Terms

**simplest form**: a fraction whose numerator and denominator share no factor but 1. **reciprocal**: the number that multiplies to 1 with a given number.

## Lab

The lab multiplies fractions as areas. A unit square is cut into columns for the first fraction and rows for the second; the overlap of the two shadings is the product. **Run the lab** (F5) and set the two fractions with the sliders: count the overlap's little rectangles (the numerator) and all of them (the denominator).

Then change the program:

1. Find `product_text` in `Form1` and add the product in simplest form.
2. Show division too: how many copies of the second fraction fit in the first?

---

Adapted from "4.2 Multiply and Divide Fractions" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
