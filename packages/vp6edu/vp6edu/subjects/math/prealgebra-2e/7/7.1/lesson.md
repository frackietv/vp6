# 7.1 Rational and Irrational Numbers

## Learning Objectives

- Identify rational numbers and irrational numbers.
- Classify the different kinds of real numbers.

## Be Prepared

**1.** Write $\frac{7}{11}$ as a decimal (it repeats: give it to three decimal places).

```answer
Number(Fraction(7, 11), places=3)
```

**2.** Simplify $\sqrt{81}$.

```answer
Number(9)
```

If you missed the first, go back to [5.3 Decimals and Fractions](lesson:math/prealgebra-2e/5.3); the second, [5.7 Simplify and Use Square Roots](lesson:math/prealgebra-2e/5.7).

This lesson follows [6.5 Solve Proportions and their Applications](lesson:math/prealgebra-2e/6.5) on the learning path.

## Rational Numbers

A **rational number** is one that can be written as a ratio of two integers, $\frac{p}{q}$ with $q \ne 0$. Every integer is rational ($-6 = \frac{-6}{1}$), every fraction is, and so is every decimal that ends ($0.35 = \frac{7}{20}$) or repeats ($0.\overline{3} = \frac{1}{3}$).

**Example 1.** Write $-4$, $2.7$ and $0.\overline{6}$ as ratios of integers.

*Solution.* $\frac{-4}{1}$, $\frac{27}{10}$ and $\frac{2}{3}$.

**Try it.** Write $1.25$ as a ratio of integers in simplest form.

```answer
Number(Fraction(5, 4), form="fraction")
```

## Irrational Numbers

Some numbers can't be written as a ratio of integers: their decimals go on for ever *without* repeating. These are the **irrational numbers**. $\pi = 3.14159265\ldots$ is one; so is the square root of every counting number that isn't a perfect square: $\sqrt{2} = 1.41421356\ldots$, $\sqrt{10} = 3.16227766\ldots$

**Example 2.** Which are rational and which irrational: $\sqrt{49}$, $\sqrt{50}$, $0.121212\ldots$, $0.1211211121111\ldots$?

*Solution.* $\sqrt{49} = 7$: rational. $\sqrt{50}$: irrational ($50$ isn't a perfect square). $0.\overline{12}$ repeats: rational. The last never repeats (the ones grow longer): irrational.

**Try it.** Which of these numbers are irrational? Check every one that is.

```answer
Choice(["B", "D"], ["√36", "√37", "0.777...", "π", "-5/8"])
```

## The Real Numbers

The rational and irrational numbers together are the **real numbers**: every point on the number line. They fit inside each other:

- the **counting numbers** $1, 2, 3, \ldots$
- the **whole numbers**: the counting numbers and $0$;
- the **integers**: the whole numbers and their opposites;
- the **rational numbers**: the integers and the fractions;
- the **irrational numbers**, which are real but not rational.

**Example 3.** To which sets does $-3$ belong?

*Solution.* It is an integer, a rational number and a real number; it isn't a whole or counting number.

**Try it.** To which sets does $0$ belong? Check every one.

```answer
Choice(["B", "C", "D", "F"], ["counting numbers", "whole numbers", "integers", "rational numbers", "irrational numbers", "real numbers"])
```

**Try it.** To which sets does $\sqrt{15}$ belong? Check every one.

```answer
Choice(["E", "F"], ["counting numbers", "whole numbers", "integers", "rational numbers", "irrational numbers", "real numbers"])
```

## Key Concepts

- **Rational:** a ratio of integers; its decimal ends or repeats.
- **Irrational:** not a ratio of integers; its decimal never ends or repeats ($\pi$, $\sqrt{2}$).
- Counting ⊂ whole ⊂ integers ⊂ rational ⊂ real; irrational ⊂ real.

## Key Terms

**rational number**: a number that can be written as a ratio of integers. **irrational number**: a number that can't. **real number**: a rational or irrational number.

## Lab

The lab sorts numbers into the sets of real numbers. **Run the lab** (F5) and type a number (a whole number, a negative, a fraction like `3/4`, a decimal, `sqrt(20)` or `pi`): it lights up the nested boxes it belongs to, and places it on a number line. For a square root, it says whether the number under it is a perfect square.

Then change the program:

1. Find `kinds_of` in `Form1` and teach it repeating decimals written like `0.(3)`.
2. Add a list of numbers you have tried, each with its sets.

---

Adapted from "7.1 Rational and Irrational Numbers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-1-rational-and-irrational-numbers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
