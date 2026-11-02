"""Exercises for 6.3 Solve Sales Tax, Commission, and Discount Applications: sales tax
and total cost, tax rates, commission, discounts and sale prices, discount rates, and
mark-ups."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole:,}".replace(",", "{,}") + \
        (f".{part:0{places}d}" if places else "")


def _money(q):
    """Dollars to the cent, for the text outside maths (half up)."""
    cents = int(q * 100 + Fraction(1, 2))
    return f"{cents // 100:,}.{cents % 100:02d}"


def _cents(q):
    return Fraction(int(q * 100 + Fraction(1, 2)), 100)


def sales_tax(rng):
    price = Fraction(rng.randint(500, 30000), 100)
    rate = Fraction(rng.choice([4, 5, 6, 7, 8, 9, 10]), 100) + Fraction(rng.choice([0, 0, 5]),
                                                                       1000)
    tax = _cents(rate * price)
    return Exercise(f"An item costs \\${_money(price)} and the sales tax rate is "
                    f"${_text(rate * 100)}\\%$. What is the sales tax, in dollars?",
                    Number(tax, places=2),
                    hints=["Tax = tax rate × price, rounded to the cent."],
                    solution=f"${_text(rate)} \\cdot {_text(price)} = {_text(rate * price)}$: "
                             f"\\${_money(tax)}.", skill="sales tax")


def total_cost(rng):
    price = Fraction(rng.randint(10, 400))
    rate = Fraction(rng.choice([4, 5, 6, 7, 8, 9]), 100) + Fraction(rng.choice([0, 5]), 1000)
    tax = _cents(rate * price)
    return Exercise(f"A lamp costs \\${price} and the sales tax rate is ${_text(rate * 100)}\\%$. "
                    "What is the total cost, in dollars?", Number(price + tax, places=2,
                    mistakes={_money(tax): "That's the tax: add it to the price."}),
                    hints=["Find the tax, then add it to the price."],
                    solution=f"Tax ${_text(rate)} \\cdot {price} = {_text(tax)}$; total "
                             f"\\${_money(price + tax)}.", skill="sales tax")


def the_tax_rate(rng):
    price = Fraction(rng.randint(2, 40) * 10)
    rate = Fraction(rng.choice([4, 5, 6, 7, 8, 9, 10]), 100) + Fraction(rng.choice([0, 5]), 1000)
    tax = rate * price
    return Exercise(f"The sales tax on a \\${price} purchase is \\${_money(tax)}. What is the "
                    "tax rate?", Number(rate, form="percent"),
                    hints=["Tax rate = tax ÷ price."],
                    solution=f"$\\frac{{{_text(tax)}}}{{{price}}} = {_text(rate)} = "
                             f"{_text(rate * 100)}\\%$", skill="sales tax")


def commission(rng):
    rate = Fraction(rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15]), 100)
    sales = Fraction(rng.randint(10, 400) * 100)
    return Exercise(f"A salesperson earns a ${_text(rate * 100)}\\%$ commission on \\${_money(sales)} "
                    "of sales. How much is the commission, in dollars?",
                    Number(rate * sales, places=2),
                    hints=["Commission = rate × sales."],
                    solution=f"${_text(rate)} \\cdot {_text(sales)} = {_text(rate * sales)}$",
                    skill="commission")


def rate_of_commission(rng):
    rate = Fraction(rng.choice([2, 3, 4, 5, 6, 8, 10, 12]), 100)
    sales = Fraction(rng.randint(10, 300) * 100)
    return Exercise(f"Ravi earned \\${_money(rate * sales)} commission on \\${_money(sales)} of "
                    "sales. What is his rate of commission?", Number(rate, form="percent"),
                    hints=["Rate = commission ÷ sales."],
                    solution=f"$\\frac{{{_text(rate * sales)}}}{{{_text(sales)}}} = {_text(rate)} = "
                             f"{_text(rate * 100)}\\%$", skill="commission")


def sale_price(rng):
    price = Fraction(rng.randint(4, 60) * 5)
    rate = Fraction(rng.choice([10, 15, 20, 25, 30, 40, 50, 60]), 100)
    discount = rate * price
    return Exercise(f"A \\${price} jacket is ${_text(rate * 100)}\\%$ off. What is the sale price, "
                    "in dollars?", Number(price - discount, places=2,
                                          mistakes={_money(discount): "That's the discount: "
                                                                      "subtract it."}),
                    hints=["Find the discount, then subtract it from the price."],
                    solution=f"Discount ${_text(rate)} \\cdot {price} = {_text(discount)}$; sale "
                             f"price \\${_money(price - discount)}.", skill="discounts")


def the_discount(rng):
    price = Fraction(rng.randint(10, 200))
    rate = Fraction(rng.choice([10, 15, 20, 25, 35, 40]), 100)
    return Exercise(f"A \\${price} bicycle is marked ${_text(rate * 100)}\\%$ off. How many "
                    "dollars is the discount?", Number(rate * price, places=2),
                    hints=["Discount = discount rate × original price."],
                    solution=f"${_text(rate)} \\cdot {price} = {_text(rate * price)}$",
                    skill="discounts")


def discount_rate(rng):
    price = Fraction(rng.randint(4, 40) * 5)
    rate = Fraction(rng.choice([10, 20, 25, 30, 40, 50, 75]), 100)
    sale = price - rate * price
    return Exercise(f"A \\${price} game is on sale for \\${_money(sale)}. What is the discount "
                    "rate?", Number(rate, form="percent"),
                    hints=["The discount is the difference; divide it by the original price."],
                    solution=f"$\\frac{{{_text(price - sale)}}}{{{price}}} = {_text(rate)} = "
                             f"{_text(rate * 100)}\\%$", skill="discounts")


def list_price(rng):
    wholesale = Fraction(rng.randint(200, 4000), 100)
    rate = Fraction(rng.choice([20, 25, 40, 50, 60, 65, 80, 100]), 100)
    markup = _cents(rate * wholesale)
    return Exercise(f"A shop buys a toy at \\${_money(wholesale)} and marks it up "
                    f"${_text(rate * 100)}\\%$. What is the list price, in dollars?",
                    Number(wholesale + markup, places=2),
                    hints=["Find the mark-up, then add it to the wholesale price."],
                    solution=f"Mark-up ${_text(rate)} \\cdot {_text(wholesale)} = "
                             f"{_text(rate * wholesale)}$; list price \\${_money(wholesale + markup)}.",
                    skill="mark-up")


def markup_rate(rng):
    wholesale = Fraction(rng.randint(4, 40) * 5)
    rate = Fraction(rng.choice([20, 25, 40, 50, 60, 75, 100]), 100)
    return Exercise(f"A shop buys chairs at \\${wholesale} and sells them for "
                    f"\\${_money(wholesale * (1 + rate))}. What is the mark-up rate?",
                    Number(rate, form="percent"),
                    hints=["The mark-up is the difference; divide it by the wholesale price."],
                    solution=f"$\\frac{{{_text(rate * wholesale)}}}{{{wholesale}}} = "
                             f"{_text(rate * 100)}\\%$", skill="mark-up")
