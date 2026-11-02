# Chapter 5 Practice Test: Decimals

Try the test without looking back at the lessons, then check your answers here. Each question names the section it comes from. The Exercises tab has a new test every time: New Numbers changes each question.

**1.** Write *thirteen and seven hundredths* as a decimal. (5.1)

```answer
Number(Fraction("13.07"), form="decimal")
```

**2.** Round $0.7963$ to the nearest thousandth. (5.1)

```answer
Number(Fraction("0.796"), form="decimal")
```

**3.** Add $8.7 + 15.06 + 0.384$. (5.2)

```answer
Number(Fraction("24.144"), form="decimal")
```

**4.** Multiply $(-1.2)(0.35)$. (5.2)

```answer
Number(Fraction("-0.42"), form="decimal")
```

**5.** Divide $0.966 \div 0.42$. (5.2)

```answer
Number(Fraction("2.3"), form="decimal")
```

**6.** Write $\frac{5}{6}$ as a decimal, rounded to the nearest hundredth. (5.3)

```answer
Number(Fraction(5, 6), places=2)
```

**7.** A wheel has diameter $30$ cm. What is its circumference, in cm, with $\pi \approx 3.14$? (5.3)

```answer
Number(Fraction("94.2"), form="decimal")
```

**8.** Solve $\frac{n}{1.5} = -4$. (5.4)

```answer
Solutions([-6], variable="n")
```

**9.** Solve $3x + 2.4 = 9.9$. (5.4)

```answer
Solutions([Fraction("2.5")])
```

**10.** Find the mean of $4.6$, $5.3$, $3.9$ and $6.2$. (5.5)

```answer
Number(Fraction("5"), form="decimal")
```

**11.** A bag holds $4$ red and $6$ white counters. What is the probability of picking red, as a fraction? (5.5)

```answer
Number(Fraction(2, 5), form="simplest")
```

**12.** A cyclist rides $63$ miles in $4.5$ hours. What is the unit rate, in miles per hour? (5.6)

```answer
Number(14)
```

**13.** Simplify $\sqrt{16 + 9} \cdot 3$. (5.7)

```answer
Number(15)
```

**14.** A square has area $75$ square metres. How long is a side, to the nearest tenth of a metre? (5.7)

```answer
Number("sqrt(75)", places=1)
```

## After the Test

Missed a question? Each one names its section: [5.1](lesson:math/prealgebra-2e/5.1), [5.2](lesson:math/prealgebra-2e/5.2), [5.3](lesson:math/prealgebra-2e/5.3), [5.4](lesson:math/prealgebra-2e/5.4), [5.5](lesson:math/prealgebra-2e/5.5), [5.6](lesson:math/prealgebra-2e/5.6), [5.7](lesson:math/prealgebra-2e/5.7). The [chapter review](lesson:math/prealgebra-2e/5-review) has more of each kind.

## Lab

The lab is a number converter to check your work after the test (not during it!). **Run the lab** (F5) and type a fraction, a mixed number or a decimal: it is shown in every form, as a fraction in simplest form, a mixed number, a decimal (with its repeating part) and rounded to each place.

Then change the program:

1. Find `forms_of` in `Form1` and add the number's square root, rounded to the nearest hundredth.
2. Add a second number and show which is greater.

---

Adapted from "Chapter 5: Practice Test" in *Prealgebra 2e* by Lynn Marecek, MaryAnne Anthony-Smith and Andrea Honeycutt Mathis (OpenStax), <https://openstax.org/books/prealgebra-2e/pages/5-practice-test>, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
