# 5.7 Simplify and Use Square Roots

## Learning Objectives

- Simplify expressions with square roots.
- Estimate square roots.
- Approximate square roots.
- Simplify variable expressions with square roots.
- Use square roots in applications.

## Be Prepared

**1.** Simplify $(-9)^2$.

```answer
Number(81)
```

**2.** Simplify $-9^2$.

```answer
Number(-81)
```

**3.** Round $3.846$ to the nearest tenth.

```answer
Number(Fraction("3.8"), form="decimal")
```

If you missed the first two, go back to [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4); the third, [5.1 Decimals](lesson:math/prealgebra-2e/5.1).

This lesson follows [5.6 Ratios and Rate](lesson:math/prealgebra-2e/5.6) on the learning path.

## Square Roots

Squaring a number multiplies it by itself: $7^2 = 49$. Going back, $7$ is a **square root** of $49$. So is $-7$, since $(-7)^2 = 49$ too. The sign $\sqrt{\phantom{x}}$ (the **radical sign**) means the positive one, the **principal square root**: $\sqrt{49} = 7$, and $-\sqrt{49} = -7$.

Numbers such as $1, 4, 9, 16, 25, \ldots, 144$, the squares of whole numbers, are **perfect squares**. A negative number has no square root among the real numbers: no number times itself is negative, so $\sqrt{-16}$ is not a real number.

**Example 1.** Simplify $\sqrt{144}$ and $-\sqrt{81}$.

*Solution.* $12$, since $12^2 = 144$; and $-9$.

**Try it.** Simplify $\sqrt{169}$.

```answer
Number(13)
```

The radical sign groups like parentheses: $\sqrt{9 + 16} = \sqrt{25} = 5$, but $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$.

**Try it.** Simplify $\sqrt{64} + \sqrt{36}$.

```answer
Number(14, mistakes={"10": "Take each root first: √64 + √36 = 8 + 6."})
```

## Estimating Square Roots

The square root of a number that isn't a perfect square lies between two whole numbers: the roots of the perfect squares on either side. $\sqrt{50}$ is between $\sqrt{49} = 7$ and $\sqrt{64} = 8$, and close to $7$.

**Try it.** $\sqrt{90}$ is between two consecutive whole numbers. What is the smaller one?

```answer
Number(9)
```

## Approximating Square Roots

A calculator gives a decimal approximation, rounded: $\sqrt{50} \approx 7.07$ (the $\approx$ means *about equal to*). Without one, try a decimal, square it, and adjust: $7.1^2 = 50.41$ is too much, $7.0^2 = 49$ too little, so $\sqrt{50}$ is between $7.0$ and $7.1$.

**Try it.** Approximate $\sqrt{20}$ to two decimal places.

```answer
Number("sqrt(20)", places=2)
```

## Square Roots of Variables

With variables standing for positive numbers, $\sqrt{x^2} = x$ and $\sqrt{16y^2} = 4y$, since $(4y)^2 = 16y^2$.

**Try it.** Simplify $\sqrt{25n^2}$ (with $n$ positive).

```answer
Expression("5n")
```

## Applications

A square's area is its side squared, so its side is the square root of its area.

**Example 2.** A square garden has area $200$ square feet. How long is each side, to the nearest tenth of a foot?

*Solution.* $\sqrt{200} \approx 14.1$ feet.

An object dropped from $h$ feet takes about $\frac{\sqrt{h}}{4}$ seconds to reach the ground.

**Try it.** About how many seconds does a ball dropped from $144$ feet take to land?

```answer
Number(3)
```

## Key Concepts

- $\sqrt{m}$ is the positive number whose square is $m$; $-\sqrt{m}$ is its opposite.
- The square root of a negative number isn't a real number.
- $\sqrt{m}$ lies between the roots of the perfect squares on either side of $m$.
- The radical sign groups: simplify under it first.

## Key Terms

**square root**: a number whose square is a given number. **principal square root**: the positive square root, $\sqrt{m}$. **perfect square**: the square of a whole number.

## Lab

The lab draws a square of any area. **Run the lab** (F5) and drag the slider for the area: the square's side is $\sqrt{\text{area}}$, drawn on a grid, between the two perfect squares around it (their squares drawn faintly inside and outside it). **Guess** improves an estimate of the root, a step at a time, by averaging the guess with the area divided by the guess: watch how fast it closes in.

Then change the program:

1. Find `better_guess` in `Form1` and count how many steps it takes to get the root right to six decimal places.
2. Make the lab find cube roots too: a cube's edge from its volume.

---

Adapted from "5.7 Simplify and Use Square Roots" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-7-simplify-and-use-square-roots>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
