from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from typing import Optional


# 1. Calculate due date and overdue days
def calculate_due_date(invoice_date):
    return invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, current_date):
    difference = (current_date - due_date).days
    return max(0, difference)


invoice_date = date(2026, 10, 1)
current_date = date(2026, 12, 3)

due_date = calculate_due_date(invoice_date)
overdue_days = calculate_overdue_days(due_date, current_date)

print("DUE DATE CALCULATION")
print("Invoice date:", invoice_date)
print("Due date:", due_date)
print("Overdue days:", overdue_days)


# 2. Convert timestamps between time zones
print("\nTIME ZONE CONVERSION")

# A timezone-aware UTC timestamp
utc_time = datetime(
    2026, 10, 14, 12, 0,
    tzinfo=timezone.utc
)

kolkata_time = utc_time.astimezone(
    ZoneInfo("Asia/Kolkata")
)

new_york_time = utc_time.astimezone(
    ZoneInfo("America/New_York")
)

print("UTC:", utc_time)
print("Asia/Kolkata:", kolkata_time)
print("America/New_York:", new_york_time)

# Naive datetime: no timezone information
naive_time = datetime(2026, 10, 14, 12, 0)

# Make it aware by attaching a timezone
aware_time = naive_time.replace(
    tzinfo=ZoneInfo("Asia/Kolkata")
)

print("\nNaive datetime:", naive_time)
print("Aware datetime:", aware_time)


# 3. Find the next working day
def next_working_day(start_date, holidays):
    next_day = start_date + timedelta(days=1)

    while next_day.weekday() >= 5 or next_day in holidays:
        next_day += timedelta(days=1)

    return next_day


holidays = {
    date(2026, 12, 7),
    date(2026, 12, 8)
}

starting_date = date(2026, 12, 4)

print("\nNEXT WORKING DAY")
print("Starting date:", starting_date)
print("Next working day:", next_working_day(
    starting_date, holidays
))


# 4. Invoice lookup with Optional and guard clause
invoices = [
    {
        "id": 201,
        "customer": "Asha",
        "invoice_date": date(2026, 10, 1),
        "amount": 15000
    },
    {
        "id": 202,
        "customer": "Bala",
        "invoice_date": date(2026, 11, 1),
        "amount": 22000
    },
    {
        "id": 203,
        "customer": "Charan",
        "invoice_date": date(2026, 11, 15),
        "amount": 12000
    },
    {
        "id": 204,
        "customer": "Divya",
        "invoice_date": date(2026, 9, 15),
        "amount": 30000
    },
    {
        "id": 205,
        "customer": "Esha",
        "invoice_date": date(2026, 10, 20),
        "amount": 18000
    }
]


def find_invoice(invoice_id: int) -> Optional[dict]:
    for invoice in invoices:
        if invoice["id"] == invoice_id:
            return invoice

    return None


def display_invoice(invoice_id: int):
    invoice = find_invoice(invoice_id)

    # Guard clause: handle missing invoice immediately
    if invoice is None:
        print(f"Invoice {invoice_id} not found.")
        return

    print("Invoice found:", invoice)


print("\nINVOICE LOOKUP")
display_invoice(201)
display_invoice(999)


# 5. Sort overdue invoices by overdue days and amount
def get_overdue_details(invoice):
    due = calculate_due_date(invoice["invoice_date"])
    days = calculate_overdue_days(due, current_date)

    return {
        "id": invoice["id"],
        "customer": invoice["customer"],
        "amount": invoice["amount"],
        "due_date": due,
        "overdue_days": days
    }


overdue_invoices = [
    get_overdue_details(invoice)
    for invoice in invoices
    if calculate_overdue_days(
        calculate_due_date(invoice["invoice_date"]),
        current_date
    ) > 0
]

# Sort by overdue days descending, then amount descending
sorted_overdue = sorted(
    overdue_invoices,
    key=lambda invoice: (
        invoice["overdue_days"],
        invoice["amount"]
    ),
    reverse=True
)

print("\nOVERDUE INVOICE REPORT")

for invoice in sorted_overdue:
    print(
        f"ID: {invoice['id']} | "
        f"Customer: {invoice['customer']} | "
        f"Due: {invoice['due_date']} | "
        f"Overdue: {invoice['overdue_days']} days | "
        f"Amount: Rs. {invoice['amount']}"
    )


# Five timezone and boundary test cases
print("\nBOUNDARY TEST CASES")

# Case 1: Invoice exactly 30 days old
test_due = calculate_due_date(date(2026, 10, 1))
print(
    "Case 1 - Exactly on due date:",
    calculate_overdue_days(test_due, test_due)
)

# Case 2: One day overdue
print(
    "Case 2 - One day overdue:",
    calculate_overdue_days(
        date(2026, 10, 31),
        date(2026, 11, 1)
    )
)

# Case 3: Not yet due
print(
    "Case 3 - Not yet due:",
    calculate_overdue_days(
        date(2026, 12, 10),
        date(2026, 12, 3)
    )
)

# Case 4: Weekend is skipped
print(
    "Case 4 - Weekend skipped:",
    next_working_day(date(2026, 12, 4), set())
)

# Case 5: Holiday is skipped
print(
    "Case 5 - Holiday skipped:",
    next_working_day(
        date(2026, 12, 4),
        {date(2026, 12, 7), date(2026, 12, 8)}
    )
)