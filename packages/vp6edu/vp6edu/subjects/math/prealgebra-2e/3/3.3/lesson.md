# 3.3 Subtract Integers

## Learning Objectives

- Model the subtraction of integers with counters.
- Subtract integers by adding the opposite.
- Evaluate expressions that subtract integers.
- Translate word phrases into differences of integers.
- Subtract integers in applications.

## Be Prepared

**1.** Add $-23 + 9$.

```answer
Number(-14)
```

**2.** What is the opposite of $-16$?

```answer
Number(16)
```

If you missed the first, go back to [3.2 Add Integers](lesson:math/prealgebra-2e/3.2); the second, [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1).

## Modelling Subtraction

Subtracting is *taking away*. With counters (light $+1$, dark $-1$):

- $6 - 2$: take two light from six light, leaving four: $4$.
- $-6 - (-2)$: take two dark from six dark, leaving four dark: $-4$.
- $-6 - 2$: there are no light counters to take. Add two neutral pairs (which add nothing: they are $0$), then take the two light ones away. Eight dark are left: $-8$.
- $6 - (-2)$: add two neutral pairs and take the two dark ones: eight light are left, $8$.

## Subtracting by Adding the Opposite

The counters show that taking away a number gives the same as adding its opposite: $-6 - 2 = -6 + (-2)$ and $6 - (-2) = 6 + 2$.

**Subtraction property:** $a - b = a + (-b)$.

So every subtraction of integers can be done as an addition, with the rules of [3.2](lesson:math/prealgebra-2e/3.2).

**Example 1.** Subtract $-15 - 28$.

*Solution.* $-15 + (-28) = -43$.

**Example 2.** Subtract $34 - (-19)$.

*Solution.* $34 + 19 = 53$.

**Example 3.** Subtract $-12 - (-30)$.

*Solution.* $-12 + 30 = 18$.

**Try it.** Subtract $-27 - 16$.

```answer
Number(-43)
```

**Try it.** Subtract $45 - (-38)$.

```answer
Number(83, mistakes={"7": "Subtracting a negative adds its opposite: 45 + 38."})
```

**Try it.** Simplify $8 - 15 - (-4) + (-6)$.

```answer
Number(-9)
```

## Evaluating Expressions

**Example 4.** Evaluate $x - y$ when $x = -5$ and $y = -11$.

*Solution.* $-5 - (-11) = -5 + 11 = 6$.

**Try it.** Evaluate $20 - n$ when $n = -7$.

```answer
Number(27)
```

## Translating and Applications

*The difference of $a$ and $b$* and *$a$ minus $b$* are $a - b$; *$b$ subtracted from $a$* and *$b$ less than $a$* are $a - b$ too.

**Example 5.** Translate and simplify: *$-9$ subtracted from $4$*.

*Solution.* $4 - (-9) = 13$.

The **change** between two values is the later one minus the earlier.

**Example 6.** At 6 a.m. it was $-11$°F; by 3 p.m. it was $14$°F. How much did the temperature rise?

*Solution.* $14 - (-11) = 25$ degrees.

**Try it.** The top of a hill is $320$ feet above sea level; the bottom of a nearby lake is $45$ feet below sea level. How many feet higher is the hilltop?

```answer
Number(365)
```

## Key Concepts

- Subtracting a number is the same as adding its opposite: $a - b = a + (-b)$.
- $a - (-b) = a + b$.
- The **change** from one value to another is *later − earlier*.

## Lab

The lab takes counters away. **Run the lab** (F5), choose the two numbers with the sliders and press **Take Away**. When there aren't enough counters of the colour to take, the lab first adds neutral pairs (they are worth $0$), then takes the counters away. Compare the result with adding the opposite, shown underneath.

Then change the program:

1. Find `take_away` in `Form1` and make the lab say how many neutral pairs it had to add.
2. Make the counters to be taken away blink before they go.

---

Adapted from "3.3 Subtract Integers" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-3-subtract-integers>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
