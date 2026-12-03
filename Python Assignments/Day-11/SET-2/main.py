
# Utility Billing Calculator

# Electricity slab rates
RATE_1: float = 2.00
RATE_2: float = 3.50
RATE_3: float = 5.00
RATE_4: float = 7.00

LATE_SURCHARGE: float = 0.05
ONLINE_REBATE: float = 0.02


# Calculate electricity charges
def calculate_energy_charge(units: float) -> float:

    if units < 0:
        raise ValueError("Units cannot be negative")

    if units <= 100:
        charge: float = units * RATE_1

    elif units <= 200:
        charge = (100 * RATE_1) + ((units - 100) * RATE_2)

    elif units <= 400:
        charge = (100 * RATE_1) + (100 * RATE_2) + ((units - 200) * RATE_3)

    else:
        charge = (
            (100 * RATE_1)
            + (100 * RATE_2)
            + (200 * RATE_3)
            + ((units - 400) * RATE_4)
        )

    return charge


# Get fixed charge using match-case
def get_fixed_charge(category: str) -> float:

    match category.lower():

        case "domestic":
            return 50.00

        case "commercial":
            return 150.00

        case "industrial":
            return 300.00

        case _:
            raise ValueError("Invalid consumer category")


# Calculate final bill
def calculate_bill(
    units: float,
    category: str,
    late_payment: bool,
    online_payment: bool
) -> tuple[float, float, float, float]:

    energy_charge: float = calculate_energy_charge(units)

    fixed_charge: float = get_fixed_charge(category)

    subtotal: float = energy_charge + fixed_charge

    # Operator precedence: multiplication is evaluated before addition.
    surcharge: float = subtotal * LATE_SURCHARGE if late_payment else 0.0

    # Rebate is calculated on the subtotal, before adding surcharge.
    rebate: float = subtotal * ONLINE_REBATE if online_payment else 0.0

    # Final bill = subtotal + surcharge - rebate.
    total: float = subtotal + surcharge - rebate

    return energy_charge, fixed_charge, surcharge, rebate, total


# Print formatted electricity bill
def print_bill(
    units: float,
    category: str,
    late_payment: bool,
    online_payment: bool
) -> None:

    energy, fixed, surcharge, rebate, total = calculate_bill(
        units, category, late_payment, online_payment
    )

    print(f"\n{'ELECTRICITY BILL':^50}")
    print(f"{'=' * 50}")
    print(f"{'Consumer Category':<25}: {category.title()}")
    print(f"{'Units Consumed':<25}: {units:.2f}")
    print(f"{'-' * 50}")
    print(f"{'Energy Charge':<25}: Rs. {energy:>10,.2f}")
    print(f"{'Fixed Charge':<25}: Rs. {fixed:>10,.2f}")
    print(f"{'Late Surcharge':<25}: Rs. {surcharge:>10,.2f}")
    print(f"{'Online Rebate':<25}: Rs. {rebate:>10,.2f}")
    print(f"{'-' * 50}")
    print(f"{'TOTAL BILL':<25}: Rs. {total:>10,.2f}")
    print(f"{'=' * 50}")


# Generate 12-month consumption statement
def monthly_statement() -> None:

    consumption: list[float] = [
        80, 120, 150, 180, 220, 250,
        300, 350, 400, 420, 450, 500
    ]

    print(f"\n{'12-MONTH CONSUMPTION STATEMENT':^45}")
    print(f"{'-' * 45}")
    print(f"{'Month':<15}{'Units':>15}{'Energy Charge':>15}")
    print(f"{'-' * 45}")

    for month, units in enumerate(consumption, start=1):

        charge: float = calculate_energy_charge(units)

        print(f"{month:<15}{units:>15.2f}{charge:>15.2f}")

    print(f"{'-' * 45}")


# Accept readings until user enters q
def accept_readings() -> None:

    print(f"\n{'ELECTRICITY READING ENTRY':^45}")
    print(f"{'-' * 45}")

    while True:

        reading: str = input(
            "Enter electricity units (or q to quit): "
        ).strip()

        if reading.lower() == "q":
            print(f"Reading entry completed.")
            break

        try:
            units: float = float(reading)

            if units < 0:
                print(f"Error: Reading cannot be negative.")
                continue

            if units == float("inf") or units != units:
                print(f"Error: Enter a valid finite reading.")
                continue

            print(f"Valid reading received: {units:.2f} units")

        except ValueError:
            print(f"Error: Please enter a valid numeric reading.")


# Main driver program
def main() -> None:

    print(f"\n{'UTILITY BILLING CALCULATOR':^50}")
    print(f"{'=' * 50}")

    # Generate monthly statement
    monthly_statement()

    # Interactive reading entry
    accept_readings()

    # Generate sample bill
    print_bill(
        units=250,
        category="domestic",
        late_payment=True,
        online_payment=True
    )

    # Demonstrate all consumer categories
    print(f"\n{'CONSUMER CATEGORY SUMMARY':^50}")

    for category in ["domestic", "commercial", "industrial"]:

        fixed: float = get_fixed_charge(category)

        print(f"{category.title():<20} Fixed Charge: Rs. {fixed:.2f}")


if __name__ == "__main__":
    main()
