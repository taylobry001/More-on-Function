```python
"""
POC_U1B2 - Unit 01 - Functions - Block 02
Pair Programming Lab: Function Builder Pack
Names: ______________________  ______________________  (______________________)
"""

print("\n=== POC_U1B2 PAIR LAB: Function Builder Pack ===\n")


# ============================================================
# PART A: Warm-up (return values, not prints)
# ============================================================

def is_even(n):
    """TODO: Return True if n is even, otherwise False."""
    return n % 2 == 0


def average(a, b):
    """TODO: Return the average of a and b."""
    return (a + b) / 2


def seconds_to_minutes(seconds):
    """
    TODO:
    Return minutes as a float.
    Example: 90 seconds -> 1.5 minutes
    """
    return seconds / 60


# ============================================================
# PART B: Positional vs Keyword + Defaults
# ============================================================

def greet(name, punctuation="!"):
    """
    TODO:
    Return a greeting string.
    greet("Ada") -> "Hello, Ada!"
    greet("Ada", "?") -> "Hello, Ada?"
    """
    return f"Hello, {name}{punctuation}"


def percent_of(part, whole, digits=1):
    """
    TODO:
    Return a percentage string rounded to 'digits' decimals.
    percent_of(1, 4) -> "25.0%"
    percent_of(1, 4, digits=0) -> "25%"
    """
    percent = (part / whole) * 100
    if digits == 0:
        return f"{round(percent)}%"
    return f"{round(percent, digits):.{digits}f}%"


# ============================================================
# PART C: Return vs Print (build strings)
# ============================================================

def line_total(quantity, price_each):
    """TODO: Return quantity * price_each."""
    return quantity * price_each


def receipt_line(item, quantity, price_each):
    """
    TODO:
    Return a formatted receipt line string.
    Example: receipt_line("Soda", 2, 1.5) -> "Soda x2 = $3.00"
    """
    total = line_total(quantity, price_each)
    return f"{item} x{quantity} = ${total:.2f}"


# ============================================================
# PART D: Scope + Side Effects (mutating vs non-mutating)
# ============================================================

def add_item_mutating(items, new_item):
    """
    TODO:
    Add new_item to the existing list 'items' (mutates it).
    Return None.
    """
    items.append(new_item)
    return None


def add_item_copy(items, new_item):
    """
    TODO:
    Return a NEW list that contains all items plus new_item.
    Do NOT mutate the original list.
    """
    new_list = items.copy()
    new_list.append(new_item)
    return new_list


# ============================================================
# PART E: Mini-Challenge (combine your functions)
# ============================================================

def build_receipt(items):
    """
    items is a list of tuples: (name, quantity, price_each)
    """
    lines = []
    total = 0
    for name, qty, price in items:
        lines.append(receipt_line(name, qty, price))
        total += line_total(qty, price)
    lines.append(f"TOTAL = ${total:.2f}")
    return "\n".join(lines)


# ============================================================
# TESTS
# ============================================================

print("When all asserts pass: push to GitHub, submit to Canvas. ✅")
```
