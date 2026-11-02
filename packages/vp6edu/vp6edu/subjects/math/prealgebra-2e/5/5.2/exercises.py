"""Exercises for 5.2 Decimal Operations: adding and subtracting with the points lined
up, multiplying, powers of ten, dividing, and money."""

from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _text(q):
    """A terminating Fraction as a decimal's text, without trailing zeros."""
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    sign = "-" if q < 0 else ""
    return f"{sign}{whole}" + (f".{part:0{places}d}" if places else "")


def _tex(q):
    """The decimal in TeX: thousands with {,}."""
    whole, _, part = _text(abs(q)).partition(".")
    return ("-" if q < 0 else "") + f"{int(whole):,}".replace(",", "{,}") + \
        (f".{part}" if part else "")


def _decimal(rng, places, low=0, high=99):
    digits = rng.randint(1, 10 ** places - 1)
    if digits % 10 == 0:
        digits += 1
    return rng.randint(low, high) + Fraction(digits, 10 ** places)


def _places(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    return places


def add_decimals(rng):
    a, b = _decimal(rng, rng.randint(1, 3)), _decimal(rng, rng.randint(1, 3))
    return Exercise(f"Add: ${_tex(a)} + {_tex(b)}$", Number(a + b, form="decimal"),
                    hints=["Line up the decimal points; fill in zeros so both have the same "
                           "number of places."],
                    solution=f"${_tex(a)} + {_tex(b)} = {_tex(a + b)}$", skill="adding")


def add_three_decimals(rng):
    values = [_decimal(rng, rng.randint(1, 3), 0, 30) for _ in range(3)]
    return Exercise("Add: $" + " + ".join(_tex(v) for v in values) + "$",
                    Number(sum(values), form="decimal"),
                    hints=["Line up all three decimal points."],
                    solution="$" + " + ".join(_tex(v) for v in values) + f" = {_tex(sum(values))}$",
                    skill="adding")


def subtract_from_a_whole_number(rng):
    a = rng.randint(5, 50)
    b = _decimal(rng, 2, 0, a - 1)
    return Exercise(f"Subtract: ${a} - {_tex(b)}$", Number(a - b, form="decimal"),
                    hints=[f"Write ${a}$ as ${a}.00$, then subtract, borrowing as needed."],
                    solution=f"${a}.00 - {_tex(b)} = {_tex(a - b)}$", skill="subtracting")


def subtract_to_a_negative(rng):
    a = _decimal(rng, 1, 0, 9)
    b = a + _decimal(rng, 2, 0, 9)
    return Exercise(f"Subtract: ${_tex(a)} - {_tex(b)}$", Number(a - b, form="decimal"),
                    hints=["The answer is negative: subtract the smaller from the larger, then "
                           "make it negative."],
                    solution=f"${_tex(a)} - {_tex(b)} = {_tex(a - b)}$", skill="subtracting")


def multiply_decimals(rng):
    a, b = _decimal(rng, rng.randint(1, 2), 0, 12), _decimal(rng, rng.randint(1, 2), 0, 9)
    places = _places(a) + _places(b)
    return Exercise(f"Multiply: ${_tex(a)} \\times {_tex(b)}$", Number(a * b, form="decimal",
                    mistakes={_text(a * b * 10): "Count the decimal places again.",
                              _text(a * b / 10): "Count the decimal places again."}),
                    hints=["Multiply as if there were no decimal points.",
                           f"The factors have {places} decimal places in all: so does the "
                           "product."],
                    solution=f"${_tex(a)} \\times {_tex(b)} = {_tex(a * b)}$",
                    skill="multiplying")


def multiply_with_signs(rng):
    a, b = -_decimal(rng, 1, 0, 9), _decimal(rng, 2, 0, 5) * rng.choice([1, -1])
    return Exercise(f"Multiply: $({_tex(a)})({_tex(b)})$", Number(a * b, form="decimal"),
                    hints=["Multiply, count the places, then use the sign rules."],
                    solution=f"$({_tex(a)})({_tex(b)}) = {_tex(a * b)}$", skill="multiplying")


def multiply_by_a_power_of_ten(rng):
    a = _decimal(rng, rng.randint(2, 4), 0, 9)
    n = rng.randint(1, 3)
    return Exercise(f"Multiply: ${_tex(a)} \\times {10 ** n:,}$".replace(",", "{,}"),
                    Number(a * 10 ** n, form="decimal"),
                    hints=[f"Multiplying by ${10 ** n}$ moves the point {n} place"
                           f"{'s' if n > 1 else ''} right."],
                    solution=f"${_tex(a * 10 ** n)}$", skill="powers of ten")


def divide_by_a_power_of_ten(rng):
    a = _decimal(rng, rng.randint(0, 2) + 1, 1, 999)
    n = rng.randint(1, 3)
    return Exercise(f"Divide: ${_tex(a)} \\div {10 ** n:,}$".replace(",", "{,}"),
                    Number(a / 10 ** n, form="decimal"),
                    hints=[f"Dividing by ${10 ** n}$ moves the point {n} place"
                           f"{'s' if n > 1 else ''} left."],
                    solution=f"${_tex(a / 10 ** n)}$", skill="powers of ten")


def divide_by_a_whole_number(rng):
    b = rng.randint(2, 9)
    q = _decimal(rng, 2, 0, 20)
    return Exercise(f"Divide: ${_tex(q * b)} \\div {b}$", Number(q, form="decimal"),
                    hints=["Divide as with whole numbers; the point in the quotient goes "
                           "straight above the point in the dividend."],
                    solution=f"${_tex(q * b)} \\div {b} = {_tex(q)}$", skill="dividing")


def divide_by_a_decimal(rng):
    divisor = Fraction(rng.randint(2, 99), rng.choice([10, 100]))
    if divisor.denominator == 1:
        divisor += Fraction(1, 10)
    quotient = Fraction(rng.randint(2, 300), rng.choice([1, 10]))
    dividend = divisor * quotient
    shift = _places(divisor)
    return Exercise(f"Divide: ${_tex(dividend)} \\div {_tex(divisor)}$",
                    Number(quotient, form="decimal"),
                    hints=[f"Move both decimal points {shift} place{'s' if shift > 1 else ''} "
                           "right, so the divisor is a whole number."],
                    solution=f"${_tex(dividend * 10 ** shift)} \\div {_tex(divisor * 10 ** shift)}"
                             f" = {_tex(quotient)}$", skill="dividing")


def change_from_a_bill(rng):
    count, price = rng.randint(2, 6), Fraction(rng.randint(99, 899), 100)
    cost = count * price
    bill = next(b for b in (5, 10, 20, 50, 100) if b > cost)
    return Exercise(f"Eli buys {count} notebooks at \\${_text(price)} each and pays with a "
                    f"\\${bill} bill. How much change does he get, in dollars?",
                    Number(bill - cost, places=2),
                    hints=["First the cost: multiply.", "Then the change: subtract."],
                    solution=f"${count} \\times {_tex(price)} = {_tex(cost)}$; ${bill} - "
                             f"{_tex(cost)} = {_tex(bill - cost)}$: \\${float(bill - cost):.2f}.",
                    skill="money")


def unit_cost(rng):
    litres, price = rng.randint(20, 60), Fraction(rng.randint(120, 250), 100)
    return Exercise(f"Fuel costs \\${float(price):.2f} a litre. What do {litres} litres cost, "
                    "in dollars?", Number(litres * price, places=2),
                    hints=["Multiply the litres by the price of one."],
                    solution=f"${litres} \\times {float(price):.2f} = {_tex(litres * price)}$: "
                             f"\\${float(litres * price):.2f}.", skill="money")


def share_a_bill(rng):
    people = rng.randint(2, 6)
    each = Fraction(rng.randint(800, 4000), 100)
    return Exercise(f"{people} friends share a restaurant bill of \\${float(people * each):.2f} "
                    "equally. How much does each pay, in dollars?", Number(each, places=2),
                    hints=["Divide the bill by the number of people."],
                    solution=f"${_tex(people * each)} \\div {people} = {_tex(each)}$: "
                             f"\\${float(each):.2f}.", skill="money")
