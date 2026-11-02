# Chapter 7 Practice Test: The Properties of Real Numbers

Try the test without looking back at the lessons, then check your answers here. Each question names the section it comes from. The Exercises tab has a new test every time: New Numbers changes each question.

**1.** Which of these numbers are irrational? Check every one that is. (7.1)

```answer
Choice(["B", "E"], ["√64", "√29", "0.45", "-12", "π"])
```

**2.** Write $3.75$ as a ratio of integers in simplest form. (7.1)

```answer
Number(Fraction(15, 4), form="fraction")
```

**3.** Which property does $(9 + x) + 4 = 9 + (x + 4)$ show? (7.2)

```answer
Choice("C", ["commutative property of addition", "commutative property of multiplication", "associative property of addition", "associative property of multiplication"])
```

**4.** Evaluate $\frac{5}{6} \cdot 47 \cdot \frac{6}{5}$. (7.2)

```answer
Number(47)
```

**5.** Simplify $8(3m - 5)$. (7.3)

```answer
Expression("24m - 40", form="expanded")
```

**6.** Simplify $-(6k + 1)$. (7.3)

```answer
Expression("-6k - 1", form="expanded")
```

**7.** Simplify $9 - 2(3a - 4)$. (7.3)

```answer
Expression("17 - 6a", form="simplified")
```

**8.** What is the additive inverse of $-2.5$? (7.4)

```answer
Number(Fraction("2.5"), form="decimal")
```

**9.** Is $\frac{14}{0}$ zero, or undefined? (7.4)

```answer
Choice("B", ["0", "undefined"])
```

**10.** Convert $8$ quarts to gallons. (7.5)

```answer
Number(2)
```

**11.** Convert $650$ centimetres to metres. (7.5)

```answer
Number(Fraction("6.5"), form="decimal")
```

**12.** Convert $20$°C to Fahrenheit. (7.5)

```answer
Number(68)
```

## After the Test

Missed a question? Each one names its section: [7.1](lesson:math/prealgebra-2e/7.1), [7.2](lesson:math/prealgebra-2e/7.2), [7.3](lesson:math/prealgebra-2e/7.3), [7.4](lesson:math/prealgebra-2e/7.4), [7.5](lesson:math/prealgebra-2e/7.5). The [chapter review](lesson:math/prealgebra-2e/7-review) has more of each kind.

## Lab

The lab checks whether two expressions are equal, to test your simplifying after the test (not during it!). **Run the lab** (F5) and type an expression and your simplified form of it, such as `9 - 2(3a - 4)` and `17 - 6a`: the lab tries both at many values of the variable and says whether they always agree, showing a value where they differ if they don't.

Then change the program:

1. Find `values_differ` in `Form1` and make it try fractions as well as integers.
2. Show a table of both expressions' values for the variable from $-3$ to $3$.

---

Adapted from "Chapter 7: Practice Test" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/7-practice-test>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
