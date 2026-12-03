
from typing import Protocol, Final
from time import perf_counter
from io import StringIO


# Constant tax rate
TAX_RATE: Final[float] = 0.18


# Printable Protocol
class Printable(Protocol):

    def print_content(self) -> str:
        ...


# Invoice Line Class
class InvoiceLine:

    def __init__(
        self,
        item_name: str,
        quantity: int,
        price: float
    ) -> None:

        self.item_name = item_name
        self.quantity = quantity
        self.price = price

    def amount(self) -> float:
        return self.quantity * self.price

    def __str__(self) -> str:
        return f"{self.item_name:<20}{self.quantity:>8}{self.amount():>15,.2f}"

    def __repr__(self) -> str:
        return (
            f"InvoiceLine({self.item_name!r}, "
            f"{self.quantity}, {self.price})"
        )


# Invoice Class
class Invoice:

    def __init__(
        self,
        invoice_number: str,
        customer_name: str,
        items: list[InvoiceLine]
    ) -> None:

        self.invoice_number = invoice_number
        self.customer_name = customer_name
        self.items = items

    def calculate_subtotal(self) -> float:

        return sum(item.amount() for item in self.items)

    def calculate_tax(self) -> float:

        return self.calculate_subtotal() * TAX_RATE

    def calculate_total(self) -> float:

        return self.calculate_subtotal() + self.calculate_tax()

    def __str__(self) -> str:

        return (
            f"Invoice {self.invoice_number} "
            f"for {self.customer_name}"
        )

    def __repr__(self) -> str:

        return (
            f"Invoice({self.invoice_number!r}, "
            f"{self.customer_name!r}, {len(self.items)} items)"
        )


# Printable implementation 1
class InvoicePrinter:

    def print_content(self) -> str:
        return "Invoice report generated successfully"


# Printable implementation 2
class ReceiptPrinter:

    def print_content(self) -> str:
        return "Payment receipt generated successfully"


# 1. Build invoice using +=
def build_using_plus(items: list[InvoiceLine]) -> str:

    result: str = ""

    for item in items:
        result += str(item) + "\n"

    return result


# 2. Build invoice using join()
def build_using_join(items: list[InvoiceLine]) -> str:

    lines: list[str] = [str(item) for item in items]

    return "\n".join(lines)


# 3. Build invoice using StringIO
def build_using_stringio(items: list[InvoiceLine]) -> str:

    buffer = StringIO()

    for item in items:
        buffer.write(str(item) + "\n")

    return buffer.getvalue()


# 4. Compare execution times
def compare_performance(items: list[InvoiceLine]) -> None:

    methods = [
        ("Using +=", build_using_plus),
        ("Using join()", build_using_join),
        ("Using StringIO", build_using_stringio)
    ]

    print(f"\n{'STRING PERFORMANCE COMPARISON':^60}")
    print(f"{'-' * 60}")

    for name, method in methods:

        start: float = perf_counter()

        method(items)

        end: float = perf_counter()

        elapsed: float = end - start

        print(f"{name:<25}: {elapsed:.6f} seconds")


# 5. Display formatted invoice
def display_invoice(invoice: Invoice) -> None:

    subtotal: float = invoice.calculate_subtotal()
    tax: float = invoice.calculate_tax()
    total: float = invoice.calculate_total()

    template: str = f"""
{'INVOICE':^60}
{'=' * 60}
Invoice Number : {invoice.invoice_number}
Customer       : {invoice.customer_name}
{'-' * 60}
{'Item':<20}{'Quantity':>10}{'Amount':>15}
{'-' * 60}
{build_using_join(invoice.items)}
{'-' * 60}
{'Subtotal':<30} Rs. {subtotal:>12,.2f}
{'Tax (18%)':<30} Rs. {tax:>12,.2f}
{'Grand Total':<30} Rs. {total:>12,.2f}
{'=' * 60}
"""

    print(template)


# Main Program
def main() -> None:

    # Create 1000 line items
    items: list[InvoiceLine] = [

        InvoiceLine(
            f"Product-{i}",
            (i % 5) + 1,
            100.0 + (i % 100)
        )

        for i in range(1, 1001)
    ]

    invoice = Invoice("INV1001", "Asha", items)

    # Performance comparison
    compare_performance(items)

    # Display sample invoice with first five items
    sample_invoice = Invoice(
        "INV1001",
        "Asha",
        items[:5]
    )

    print(f"\n{'SAMPLE INVOICE':^60}")

    display_invoice(sample_invoice)

    # Special methods
    print(f"\nString Representation:")
    print(str(invoice))

    print(f"\nDeveloper Representation:")
    print(repr(invoice))

    print(f"\nInvoice Line Representation:")
    print(repr(items[0]))

    # Protocol demonstration
    print(f"\n{'PRINTABLE PROTOCOL':^60}")

    printers: list[Printable] = [
        InvoicePrinter(),
        ReceiptPrinter()
    ]

    for printer in printers:
        print(printer.print_content())


if __name__ == "__main__":
    main()
