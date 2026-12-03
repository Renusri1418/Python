
from dataclasses import dataclass


# Applicant details
@dataclass
class Applicant:
    name: str
    age: int
    monthly_income: float
    monthly_emi: float
    credit_score: int
    employment_type: str
    existing_loans: int


# Credit score classification
def get_credit_details(score: int) -> tuple[str, float, str]:

    match score:
        case x if x >= 750:
            return ("Excellent", 8.5, "Premium Loan")

        case x if x >= 700:
            return ("Good", 9.5, "Standard Loan")

        case x if x >= 650:
            return ("Fair", 11.0, "Basic Loan")

        case _:
            return ("Poor", 0.0, "Not Eligible")


# Validate applicant records
def validate_applicant(applicant: Applicant) -> str | None:

    if applicant.age < 0:
        return "Negative age"

    if applicant.age == 0:
        return "Invalid age"

    if applicant.monthly_income <= 0:
        return "Invalid income"

    if applicant.monthly_emi < 0:
        return "Invalid EMI"

    if not 300 <= applicant.credit_score <= 900:
        return "Credit score out of range"

    if applicant.existing_loans < 0:
        return "Invalid loan count"

    return None


# Loan eligibility calculation
def check_eligibility(applicant: Applicant) -> tuple[bool, str, float, str]:

    eligible: bool = True
    reason: str = "Approved"

    age: int = applicant.age
    income: float = applicant.monthly_income
    emi: float = applicant.monthly_emi
    score: int = applicant.credit_score
    employment: str = applicant.employment_type
    loans: int = applicant.existing_loans

    # Rule 1: Age eligibility
    if age < 21 or age > 60:
        eligible = False
        reason = "Age criteria not satisfied"

    # Rule 2: Income-to-EMI ratio
    elif emi / income > 0.40:
        eligible = False
        reason = "EMI exceeds 40% of income"

    # Rule 3: Credit score band
    elif score < 650:
        eligible = False
        reason = "Credit score too low"

    # Rule 4: Employment type
    elif employment.lower() not in ("salaried", "self-employed"):
        eligible = False
        reason = "Employment type not accepted"

    # Rule 5: Existing loan limit
    elif loans > 2:
        eligible = False
        reason = "Existing loan limit exceeded"

    # Rule 6: Final decision
    else:
        if eligible:
            reason = "All eligibility rules satisfied"

    credit_band: str
    interest_rate: float
    loan_product: str

    credit_band, interest_rate, loan_product = get_credit_details(score)

    return eligible, reason, interest_rate, loan_product


# Driver script
def main() -> None:

    applicants: list[Applicant] = [

        Applicant("Asha", 28, 60000, 15000, 780, "Salaried", 1),
        Applicant("Bala", 19, 40000, 10000, 720, "Salaried", 0),
        Applicant("Charan", 30, 0, 5000, 750, "Salaried", 1),
        Applicant("Divya", 35, 80000, 20000, 720, "Salaried", 0),
        Applicant("Eshan", 40, 50000, 15000, 620, "Salaried", 1),
        Applicant("Farah", 25, 45000, 10000, 760, "Intern", 0),
        Applicant("Gokul", 32, 70000, 20000, 800, "Salaried", 4),
        Applicant("Hema", 29, 55000, 12000, 950, "Salaried", 1),
        Applicant("Ishan", 38, 50000, 30000, 740, "Salaried", 1),
        Applicant("Jaya", 45, 100000, 25000, 680, "Self-employed", 2)
    ]

    daily_approval_limit: int = 4
    approved_count: int = 0

    results: list[tuple[str, str, str, float, str]] = []

    print(f"\n{'LOAN ELIGIBILITY ENGINE':^90}")
    print(f"{'=' * 90}")

    for applicant in applicants:

        error: str | None = validate_applicant(applicant)

        # Skip invalid records
        if error is not None:
            results.append(
                (applicant.name, "Invalid", error, 0.0, "N/A")
            )
            continue

        eligible: bool
        reason: str
        interest_rate: float
        loan_product: str

        eligible, reason, interest_rate, loan_product = (
            check_eligibility(applicant)
        )

        if eligible:
            decision: str = "Approved"
            approved_count += 1
        else:
            decision = "Rejected"

        results.append(
            (
                applicant.name,
                decision,
                reason,
                interest_rate,
                loan_product
            )
        )

        # Stop when daily approval limit is reached
        if approved_count >= daily_approval_limit:
            print(f"\nDaily approval limit reached!")
            break

    else:
        print(f"\nAll applicant records processed successfully!")

    # Display decision table
    print(f"\n{'LOAN DECISION TABLE':^90}")
    print(f"{'-' * 90}")

    print(
        f"{'Name':<12}"
        f"{'Decision':<12}"
        f"{'Reason':<35}"
        f"{'Rate':<12}"
        f"{'Product':<20}"
    )

    print(f"{'-' * 90}")

    for name, decision, reason, rate, product in results:

        print(
            f"{name:<12}"
            f"{decision:<12}"
            f"{reason:<35}"
            f"{rate:<12.2f}"
            f"{product:<20}"
        )

    print(f"{'-' * 90}")
    print(f"Total Applicants: {len(applicants)}")
    print(f"Processed Records: {len(results)}")
    print(f"Approved Applications: {approved_count}")
    print(f"Daily Approval Limit: {daily_approval_limit}")


if __name__ == "__main__":
    main()
