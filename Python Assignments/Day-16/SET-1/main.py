import csv
from collections import Counter, defaultdict


# Custom exception hierarchy
class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class ReconciliationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass


# Custom context manager for audit log
class AuditLogger:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, "a", encoding="utf-8")
        self.file.write("\n--- Payment Processing Started ---\n")
        return self

    def log(self, message):
        self.file.write(message + "\n")

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.write("--- Payment Processing Finished ---\n")
        self.file.close()
        return False


# Validate one CSV row
def process_payment(row):
    try:
        payment_id = row["payment_id"]
        mode = row["mode"]
        amount_text = row["amount"]

        try:
            amount = float(amount_text)
        except ValueError as error:
            raise InvalidAmountError(
                f"Payment {payment_id}: amount is not numeric"
            ) from error

        if amount <= 0:
            raise InvalidAmountError(
                f"Payment {payment_id}: amount must be positive"
            )

        if mode not in {"UPI", "CARD", "CASH"}:
            raise ValidationError(
                f"Payment {payment_id}: unsupported payment mode"
            )

        return {
            "payment_id": payment_id,
            "amount": amount,
            "mode": mode,
            "status": row["status"]
        }

    except KeyError as error:
        raise ValidationError(
            f"Missing required CSV column: {error}"
        ) from error


# Demonstrate exception order
def demonstrate_exception_hierarchy():
    print("EXCEPTION HIERARCHY")

    try:
        raise InvalidAmountError("Example invalid amount")

    except InvalidAmountError as error:
        print("InvalidAmountError handled:", error)

    except ValidationError as error:
        print("ValidationError handled:", error)

    except ReconciliationError as error:
        print("ReconciliationError handled:", error)

    except PaymentError as error:
        print("General PaymentError handled:", error)


# Read CSV and process rows
def main():
    valid_payments = []
    failures = Counter()
    total_by_mode = defaultdict(float)

    with AuditLogger("audit.log") as audit:
        try:
            with open(
                "payments.csv",
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                for row_number, row in enumerate(reader, start=2):
                    try:
                        payment = process_payment(row)
                        valid_payments.append(payment)

                        if payment["status"] == "SUCCESS":
                            total_by_mode[payment["mode"]] += payment["amount"]

                        audit.log(
                            f"Row {row_number}: "
                            f"{payment['payment_id']} processed"
                        )

                    except InvalidAmountError as error:
                        failures["InvalidAmountError"] += 1
                        audit.log(f"Row {row_number}: ERROR - {error}")
                        print("Invalid amount:", error)

                    except ValidationError as error:
                        failures["ValidationError"] += 1
                        audit.log(f"Row {row_number}: ERROR - {error}")
                        print("Validation error:", error)

                    except ReconciliationError as error:
                        failures["ReconciliationError"] += 1
                        audit.log(f"Row {row_number}: ERROR - {error}")
                        print("Reconciliation error:", error)

        except FileNotFoundError as error:
            print("Input file not found:", error)
            return

    # Comprehension to extract successful payments
    successful_payments = [
        payment for payment in valid_payments
        if payment["status"] == "SUCCESS"
    ]

    print("\nPAYMENT SUMMARY")
    print("Valid payment rows:", len(valid_payments))
    print("Successful payments:", len(successful_payments))
    print("Failed validation counts:", dict(failures))

    print("\nTOTAL AMOUNT PER PAYMENT MODE")
    for mode, amount in total_by_mode.items():
        print(f"{mode}: Rs. {amount:.2f}")

    print("\nFAILURE REPORT")
    failure_report = {
        error_type: count
        for error_type, count in failures.items()
    }
    print(failure_report)


if __name__ == "__main__":
    demonstrate_exception_hierarchy()
    main()