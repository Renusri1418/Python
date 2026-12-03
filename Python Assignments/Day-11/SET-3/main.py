
# Insurance Premium Bands

from dataclasses import dataclass


# Applicant details
@dataclass
class Applicant:
    name: str
    age: int
    weight: float
    height: float
    smoker: bool
    policy_term: int


# Calculate BMI
def calculate_bmi(weight: float, height: float) -> float:

    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive")

    bmi: float = weight / (height ** 2)

    return bmi


# Classify BMI and calculate loading
def calculate_bmi_loading(bmi: float) -> tuple[str, float]:

    if bmi < 18.5:
        category: str = "Underweight"
        loading: float = 5.0

    elif bmi < 25:
        category = "Normal"
        loading = 0.0

    elif bmi < 30:
        category = "Overweight"
        loading = 10.0

    else:
        category = "Obese"
        loading = 20.0

    return category, loading


# Calculate base premium using match-case guards
def calculate_base_premium(age: int, term: int) -> float:

    match (age, term):

        # Age 18-30
        case (a, 10) if 18 <= a <= 30:
            return 5000.0

        case (a, 20) if 18 <= a <= 30:
            return 7500.0

        case (a, 30) if 18 <= a <= 30:
            return 10000.0

        # Age 31-45
        case (a, 10) if 31 <= a <= 45:
            return 7000.0

        case (a, 20) if 31 <= a <= 45:
            return 9500.0

        case (a, 30) if 31 <= a <= 45:
            return 12500.0

        # Age 46-60
        case (a, 10) if 46 <= a <= 60:
            return 10000.0

        case (a, 20) if 46 <= a <= 60:
            return 14000.0

        case (a, 30) if 46 <= a <= 60:
            return 18000.0

        case _:
            return 0.0


# Calculate final premium
def calculate_final_premium(
    applicant: Applicant
) -> tuple[float, float, str, float, float]:

    bmi: float = calculate_bmi(
        applicant.weight,
        applicant.height
    )

    bmi_category: str
    bmi_loading: float

    bmi_category, bmi_loading = calculate_bmi_loading(bmi)

    # Nested if statements for smoker loading
    if applicant.smoker:
        if bmi_category == "Obese":
            smoker_loading: float = 30.0
        else:
            smoker_loading = 25.0
    else:
        smoker_loading = 0.0

    base_premium: float = calculate_base_premium(
        applicant.age,
        applicant.policy_term
    )

    # Arithmetic and logical operators
    total_loading: float = bmi_loading + smoker_loading

    final_premium: float = base_premium * (
        1 + total_loading / 100
    )

    return (
        bmi,
        base_premium,
        bmi_category,
        total_loading,
        final_premium
    )


# Check applicant eligibility
def is_eligible(applicant: Applicant) -> bool:

    return (
        18 <= applicant.age <= 60
        and applicant.policy_term in (10, 20, 30)
        and applicant.weight > 0
        and applicant.height > 0
    )


# Demonstrate type conversion errors
def demonstrate_conversion() -> None:

    print(f"\n{'TYPE CONVERSION DEMONSTRATION':^65}")
    print(f"{'-' * 65}")

    test_values: list[str] = ["25", "abc", ""]

    for value in test_values:

        try:
            age: int = int(value)

            print(f"Input: {value!r:<10} Converted age: {age}")

        except ValueError as error:

            print(
                f"Input: {value!r:<10} "
                f"Error: {error}"
            )

    print(f"\nThe interpreter raises ValueError for invalid conversions.")


# Main driver program
def main() -> None:

    applicants: list[Applicant] = [

        Applicant("Asha", 25, 55, 1.65, False, 10),
        Applicant("Bala", 32, 85, 1.70, True, 20),
        Applicant("Charan", 40, 95, 1.75, False, 30),
        Applicant("Divya", 28, 48, 1.60, True, 10),
        Applicant("Eshan", 50, 75, 1.72, False, 20),
        Applicant("Farah", 35, 90, 1.65, True, 30),
        Applicant("Gokul", 65, 80, 1.70, False, 10),
        Applicant("Hema", 45, 60, 1.62, False, 20)
    ]

    print(f"\n{'INSURANCE PREMIUM CALCULATOR':^85}")
    print(f"{'=' * 85}")

    print(
        f"{'Name':<12}"
        f"{'Age':<7}"
        f"{'BMI':<10}"
        f"{'BMI Category':<15}"
        f"{'Base Premium':<16}"
        f"{'Loading %':<12}"
        f"{'Final Premium':<15}"
    )

    print(f"{'-' * 85}")

    # Process all eight applicants
    for applicant in applicants:

        if not is_eligible(applicant):
            print(
                f"{applicant.name:<12}"
                f"{applicant.age:<7}"
                f"{'N/A':<10}"
                f"{'Ineligible':<15}"
                f"{'N/A':<16}"
                f"{'N/A':<12}"
                f"{'N/A':<15}"
            )
            continue

        bmi, base, category, loading, final = (
            calculate_final_premium(applicant)
        )

        print(
            f"{applicant.name:<12}"
            f"{applicant.age:<7}"
            f"{bmi:<10.2f}"
            f"{category:<15}"
            f"{base:<16.2f}"
            f"{loading:<12.2f}"
            f"{final:<15.2f}"
        )

    print(f"{'-' * 85}")

    # Batch validation mode: break on first ineligible applicant
    print(f"\n{'BATCH VALIDATION MODE':^55}")

    for applicant in applicants:

        if not is_eligible(applicant):
            print(
                f"Ineligible applicant found: {applicant.name}"
            )
            break

        print(f"{applicant.name} - Valid")

    else:
        print(f"All applicants are valid.")

    # Demonstrate loop-else when all records are valid
    print(f"\n{'VALID BATCH CHECK':^55}")

    valid_batch: list[Applicant] = applicants[:4]

    for applicant in valid_batch:

        if not is_eligible(applicant):
            print(f"Invalid applicant found: {applicant.name}")
            break

    else:
        print(f"All applicants in this batch are valid.")

    # Conversion error demonstration
    demonstrate_conversion()


if __name__ == "__main__":
    main()
