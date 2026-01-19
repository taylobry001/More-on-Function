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
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def average(a, b):
    """Return the average of a and b."""
    # THIS IS THE FIXED LINE:
    return (a + b) / 2


def seconds_to_minutes(seconds):
    """
    Return minutes as a float.
    Example: 90 seconds -> 1.5 minutes
    """
    return seconds / 60


# ============================================================
# PART B: Positional vs Keyword + Defaults
# ============================================================

def greet(name, punctuation="!"):
    """
    Return a greeting string.
    greet("Ada") -> "Hello, Ada!"
    greet("Ada", "?") -> "Hello, Ada?"
    """
    return f"Hello, {name}{punctuation}"


def percent_of(part, whole, digits=1):
    """
    Return a percentage string rounded to 'digits' decimals.
    percent_of(1, 4) -> "25.0%"
    percent_of(1, 4, digits=0) -> "25%"
    """
    percent = (part / whole) * 100
    if digits == 0:
        return f"{int(round(percent))}%"
    return f"{percent:.{digits}f}%"


# ============================================================
# PART C: Return vs Print (build strings)
# ============================================================

def line_total(quantity, price_each):
    """Return quantity * price_each."""
    return quantity * price_each


def receipt_line(item, quantity, price_each):
    """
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
    Add new_item to the existing list 'items' (mutates it).
    Return None.
    """
    items.append(new_item)
    return None


def add_item_copy(items, new_item):
    """
    Return a NEW list that contains all items plus new_item.
    Do NOT mutate the original list.
    """
    return items + [new_item]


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

print("\n--- Running Tests ---")

# Part A Tests
assert is_even(4) == True
assert is_even(5) == False
assert average(10, 20) == 15.0 # This assertion should now pass
assert seconds_to_minutes(180) == 3.0

# Part B Tests
assert greet("Ada") == "Hello, Ada!"
assert greet("Bob", "?") == "Hello, Bob?"
assert percent_of(1, 4) == "25.0%"
assert percent_of(1, 4, digits=0) == "25%"
assert percent_of(2, 3, digits=3) == "66.667%"

# Part C Tests
assert line_total(2, 1.5) == 3.0
assert receipt_line("Soda", 2, 1.5) == "Soda x2 = $3.00"

# Part D Tests
list_a = [1, 2]
add_item_mutating(list_a, 3)
assert list_a == [1, 2, 3] # Original list *was* changed
assert add_item_mutating(list_a, 4) is None # Function returns None

list_b = [10, 20]
list_c = add_item_copy(list_b, 30)
assert list_b == [10, 20] # Original list was NOT changed
assert list_c == [10, 20, 30] # New list was returned

# Part E Tests
grocery_list = [
    ("Apple", 5, 0.5),
    ("Banana", 2, 0.25),
    ("Steak", 1, 15.0)
]
expected_receipt = """Apple x5 = $2.50
Banana x2 = $0.50
Steak x1 = $15.00
TOTAL = $18.00"""

assert build_receipt(grocery_list) == expected_receipt


print("When all asserts pass: push to GitHub, submit to Canvas. ✅")
print("All functions tested successfully!")
