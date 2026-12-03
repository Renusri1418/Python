
from dataclasses import dataclass
from typing import Protocol, NamedTuple


# 1. Customer Class
class Customer:

    def __init__(self, name: str, email: str, phone: str) -> None:
        self.name = name.strip()
        self.email = email.strip().lower()
        self.phone = phone

    def __eq__(self, other: object) -> bool:

        if not isinstance(other, Customer):
            return NotImplemented

        return self.email == other.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __repr__(self) -> str:
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __str__(self) -> str:
        return f"{self.name} ({self.email})"

    @classmethod
    def from_csv_line(cls, line: str) -> "Customer":

        name, email, phone = line.split(",")

        return cls(name, email, phone)

    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email


# 2. Frozen Dataclass
@dataclass(frozen=True)
class CustomerRecord:
    name: str
    email: str


# 3. NamedTuple
class CustomerTuple(NamedTuple):
    name: str
    email: str


# 4. Notifier Protocol
class Notifier(Protocol):

    def send(self, message: str) -> None:
        ...


class EmailNotifier:

    def send(self, message: str) -> None:
        print(f"Email notification: {message}")


class SmsNotifier:

    def send(self, message: str) -> None:
        print(f"SMS notification: {message}")


# 5. String Handling
def clean_customer_data(name: str, phone: str) -> None:

    cleaned_name: str = " ".join(name.strip().split())

    masked_phone: str = "*" * (len(phone) - 4) + phone[-4:]

    print(f"Original Name: {name}")
    print(f"Cleaned Name: {cleaned_name}")

    parts: list[str] = cleaned_name.split()

    print(f"First Name: {parts[0]}")
    print(f"Last Name: {parts[-1]}")
    print(f"Masked Phone: {masked_phone}")

    original: str = "hello"
    modified: str = original.upper()

    print(f"Original String: {original}")
    print(f"Modified String: {modified}")
    print(f"Original ID: {id(original)}")
    print(f"Modified ID: {id(modified)}")

    # Demonstrate string interning
    first: str = "python"
    second: str = "python"

    print(f"First ID: {id(first)}")
    print(f"Second ID: {id(second)}")
    print(f"Same object: {first is second}")


# 6. Main Program
def main() -> None:

    customers: list[Customer] = [

        Customer("Asha", "ASHA@gmail.com", "9876543210"),
        Customer("Bala", "bala@gmail.com", "9876543211"),
        Customer("Asha Sharma", "asha@gmail.com", "9876543212"),
        Customer("Charan", "charan@gmail.com", "9876543213")
    ]

    # Remove duplicates using set
    unique_customers: set[Customer] = set(customers)

    print(f"\n{'CUSTOMER MASTER REPORT':^60}")
    print(f"{'-' * 60}")

    for customer in unique_customers:
        print(customer)

    print(f"\nOriginal Customers: {len(customers)}")
    print(f"Unique Customers: {len(unique_customers)}")

    # Demonstrate repr
    print(f"\nCustomer Representation:")
    print(repr(customers[0]))

    # Frozen dataclass
    record = CustomerRecord("Asha", "asha@gmail.com")

    print(f"\nFrozen Dataclass: {record}")

    try:
        record.name = "Changed"
    except AttributeError as error:
        print(f"Modification Error: {error}")

    # NamedTuple
    tuple_record = CustomerTuple("Bala", "bala@gmail.com")

    print(f"\nNamedTuple: {tuple_record}")

    # String cleaning
    print(f"\n{'STRING HANDLING':^60}")
    clean_customer_data("  Asha   Sharma  ", "9876543210")

    # Protocol demonstration
    print(f"\n{'NOTIFICATION SYSTEM':^60}")

    notifiers: list[Notifier] = [
        EmailNotifier(),
        SmsNotifier()
    ]

    for notifier in notifiers:
        notifier.send("Welcome to our customer management system")

    # Class method
    new_customer = Customer.from_csv_line(
        "Divya,divya@gmail.com,9876543214"
    )

    print(f"\nCreated using classmethod: {new_customer}")

    # Static method
    print(
        f"Email Valid: "
        f"{Customer.validate_email('divya@gmail.com')}"
    )


if __name__ == "__main__":
    main()
