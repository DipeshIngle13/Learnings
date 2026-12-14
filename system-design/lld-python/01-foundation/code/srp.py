"""
S: Single Responsibility Principle
A class should have only one reason to change.
"""


class Marker:
    def __init__(self, name: str, color: str, year: int, price: int) -> None:
        self.name = name
        self.color = color
        self.year = year
        self.price = price

    def __repr__(self) -> str:
        return (
            f"Marker(name={self.name!r}, color={self.color!r}, "
            f"year={self.year}, price={self.price})"
        )


# ---------------------------------------------------------------
# BAD: violates SRP
# BadInvoice has 3 reasons to change:
#   1. calculate_total -> business logic (tax, discount rules)
#   2. print_invoice   -> presentation (print format)
#   3. save_to_db      -> persistence (database change)
# ---------------------------------------------------------------
class BadInvoice:
    def __init__(self, marker: Marker, quantity: int) -> None:
        self.marker = marker
        self.quantity = quantity

    def calculate_total(self) -> int:
        return self.marker.price * self.quantity

    def print_invoice(self) -> None:
        print("Printing invoice...")

    def save_to_db(self) -> None:
        print("Saving to database...")


# ---------------------------------------------------------------
# GOOD: each class has one responsibility
#   Marker         -> holds product data
#   Invoice        -> holds invoice data + calculates total
#   InvoicePrinter -> prints the invoice
#   InvoiceDao     -> saves the invoice to the database
# ---------------------------------------------------------------
class Invoice:
    def __init__(self, marker: Marker, quantity: int) -> None:
        self.marker = marker
        self.quantity = quantity

    def calculate_total(self) -> int:
        return self.marker.price * self.quantity


class InvoicePrinter:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def print_invoice(self) -> None:
        print("----- Invoice -----")
        print("Marker:", self.invoice.marker.name)
        print("Color:", self.invoice.marker.color)
        print("Year:", self.invoice.marker.year)
        print("Price:", self.invoice.marker.price)
        print("Quantity:", self.invoice.quantity)
        print("Total:", self.invoice.calculate_total())


class InvoiceDao:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def save_to_db(self) -> None:
        print("Invoice saved to database")


if __name__ == "__main__":
    marker1 = Marker("marker1", "red", 1996, 2)
    marker2 = Marker("marker2", "red", 1996, 6)

    invoice1 = Invoice(marker1, 4)
    invoice2 = Invoice(marker2, 2)

    print(marker1)
    print(invoice1.calculate_total())
    print(invoice2.calculate_total())

    InvoicePrinter(invoice1).print_invoice()
    InvoicePrinter(invoice2).print_invoice()

    InvoiceDao(invoice1).save_to_db()
    InvoiceDao(invoice2).save_to_db()
