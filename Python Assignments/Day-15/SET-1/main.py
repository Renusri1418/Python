from functools import partial, reduce
from typing import Callable, Optional

# Order data
orders = [
    {"id": 101, "amount": 1200, "pincode": "600001",
     "stock": True, "coupon_valid": True, "payment": "UPI"},
    {"id": 102, "amount": 0, "pincode": "600002",
     "stock": True, "coupon_valid": True, "payment": "CARD"},
    {"id": 103, "amount": 2500, "pincode": "600003",
     "stock": False, "coupon_valid": True, "payment": "UPI"},
    {"id": 104, "amount": 800, "pincode": "600004",
     "stock": True, "coupon_valid": False, "payment": "COD"},
    {"id": 105, "amount": 1500, "pincode": "600005",
     "stock": True, "coupon_valid": True, "payment": "CARD"},
    {"id": 106, "amount": 3200, "pincode": "123",
     "stock": True, "coupon_valid": True, "payment": "UPI"},
    {"id": 107, "amount": 950, "pincode": "600007",
     "stock": True, "coupon_valid": True, "payment": "CHEQUE"},
    {"id": 108, "amount": 2100, "pincode": "600008",
     "stock": True, "coupon_valid": True, "payment": "UPI"},
    {"id": 109, "amount": 1750, "pincode": "600009",
     "stock": True, "coupon_valid": False, "payment": "CARD"},
    {"id": 110, "amount": 4000, "pincode": "600010",
     "stock": True, "coupon_valid": True, "payment": "CARD"},
]

# Five small callable validation rules
def valid_amount(order):
    return order["amount"] > 0


def valid_pincode(order):
    return len(order["pincode"]) == 6 and order["pincode"].isdigit()


def stock_available(order):
    return order["stock"]


def coupon_not_expired(order):
    return order["coupon_valid"]


def payment_allowed(order):
    return order["payment"] in {"UPI", "CARD", "COD"}


# Functions to combine validation rules
def and_(*rules):
    def combined(order):
        return all(rule(order) for rule in rules)
    return combined


def or_(*rules):
    def combined(order):
        return any(rule(order) for rule in rules)
    return combined


def negate(rule):
    def negated(order):
        return not rule(order)
    return negated


# Combine all five rules
validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed
)

# Apply filter() to get valid orders
valid_orders = list(filter(validate_order, orders))

print("VALID ORDERS")
for order in valid_orders:
    print(order["id"], order["amount"])

# Demonstrate or_ and negate
high_value_or_cod = or_(
    lambda order: order["amount"] >= 2000,
    lambda order: order["payment"] == "COD"
)

print("\nHigh value OR COD order IDs:")
print([o["id"] for o in filter(high_value_or_cod, orders)])

invalid_amount = negate(valid_amount)
print("\nOrders with invalid amount:")
print([o["id"] for o in filter(invalid_amount, orders)])

# map() to calculate payable amount after 5% tax
payable_values = list(map(
    lambda order: order["amount"] * 1.05,
    valid_orders
))

# reduce() to calculate total payable
total_payable = reduce(
    lambda total, value: total + value,
    payable_values,
    0
)

# reduce() to find highest order value
highest_order = reduce(
    lambda highest, order: max(highest, order["amount"]),
    valid_orders,
    0
)

print("\nPAYMENT SUMMARY")
print(f"Total payable with tax: Rs. {total_payable:.2f}")
print(f"Highest valid order: Rs. {highest_order:.2f}")

# functools.partial for state-specific tax calculators
def calculate_tax(amount, tax_rate):
    return amount + (amount * tax_rate / 100)


tamil_nadu_tax = partial(calculate_tax, tax_rate=5)
karnataka_tax = partial(calculate_tax, tax_rate=8)
kerala_tax = partial(calculate_tax, tax_rate=6)

sample_amount = 1000

print("\nSTATE TAX CALCULATORS")
print("Tamil Nadu:", tamil_nadu_tax(sample_amount))
print("Karnataka:", karnataka_tax(sample_amount))
print("Kerala:", kerala_tax(sample_amount))

# None handling: return an order or None
Order = dict


def find_order_by_id(order_id: int) -> Optional[Order]:
    for order in orders:
        if order["id"] == order_id:
            return order

    return None


print("\nORDER LOOKUP")

# Walrus operator stores the result and checks it
if (found_order := find_order_by_id(105)) is not None:
    print("Order found:", found_order)
else:
    print("Order not found")

if (missing_order := find_order_by_id(999)) is not None:
    print("Order found:", missing_order)
else:
    print("Order 999 not found")


# Before: a silent None return can cause confusing errors
def old_find_order(order_id):
    for order in orders:
        if order["id"] == order_id:
            return order
    return None


# After: explicitly check the result before using it
def display_order(order_id):
    order = find_order_by_id(order_id)

    if order is None:
        print("Cannot display: order does not exist.")
        return

    print("Displaying order:", order["id"])


print("\nBEFORE AND AFTER NONE HANDLING")
display_order(101)
display_order(999)