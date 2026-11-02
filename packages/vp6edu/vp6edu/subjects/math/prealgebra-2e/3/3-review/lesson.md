# Chapter 3 Review: Integers

This review goes over the chapter a section at a time, then mixes them in problems. Each part links back to its lesson: if a Try It goes wrong, read that lesson again before going on. The Exercises tab has a mixture from every section.

## 3.1 Introduction to Integers

Ordering, opposites and absolute value: [3.1 Introduction to Integers](lesson:math/prealgebra-2e/3.1).

**1.** Which is true?

```answer
Choice("A", ["-14 < -9", "-14 > -9", "-14 = -9"])
```

**2.** Simplify $-(-33)$.

```answer
Number(33)
```

**3.** Simplify $|-21| - |-8|$.

```answer
Number(13)
```

## 3.2 Add Integers

Same signs and different signs: [3.2 Add Integers](lesson:math/prealgebra-2e/3.2).

**4.** Add $-46 + (-27)$.

```answer
Number(-73)
```

**5.** Add $-58 + 39$.

```answer
Number(-19)
```

## 3.3 Subtract Integers

Adding the opposite: [3.3 Subtract Integers](lesson:math/prealgebra-2e/3.3).

**6.** Subtract $-22 - 35$.

```answer
Number(-57)
```

**7.** Subtract $16 - (-29)$.

```answer
Number(45)
```

## 3.4 Multiply and Divide Integers

Signs of products and quotients, powers and the order of operations: [3.4 Multiply and Divide Integers](lesson:math/prealgebra-2e/3.4).

**8.** Multiply $(-7)(-13)$.

```answer
Number(91)
```

**9.** Divide $108 \div (-12)$.

```answer
Number(-9)
```

**10.** Simplify $(-6)^2 - 6^2$.

```answer
Number(0)
```

## 3.5 Solve Equations Using Integers; The Division Property of Equality

Solving with integers and dividing both sides: [3.5 Solve Equations Using Integers; The Division Property of Equality](lesson:math/prealgebra-2e/3.5).

**11.** Solve $x + 25 = -9$.

```answer
Solutions([-34])
```

**12.** Solve $-8y = -96$.

```answer
Solutions([12], variable="y")
```

## Mixed Problems

**Example.** At midnight it was $-12$°F. It warmed $3$ degrees an hour for $6$ hours. What was the temperature then?

*Solution.* The change is $6 \cdot 3 = 18$ degrees; $-12 + 18 = 6$°F.

**13.** Evaluate $x^2 - 4x$ when $x = -5$.

```answer
Number(45)
```

**14.** A submarine at $-180$ feet rises $15$ feet a minute. Solve $-180 + 15m = 0$ for the number of minutes $m$ until it reaches the surface.

```answer
Solutions([12], variable="m")
```

## Lab

The lab is a game, Integer Sprint: one minute of sums, differences, products and quotients of integers, with your best score kept from game to game. **Run the lab** (F5), press **Start**, and type each answer (negative ones with a minus sign), then Enter.

Then change the program:

1. Find `new_question` in `Form1`. Add absolute-value questions, such as $|-7| - |3|$.
2. Show the sign rule that was needed after each wrong answer.

---

Adapted from "Chapter 3: Review Exercises" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/3-review-exercises>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
