"""
O: Open/Closed Principle
Software entities (classes, modules) should be open for extension
but closed for modification.
"""

from abc import ABC, abstractmethod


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


class Invoice:
    def __init__(self, marker: Marker, quantity: int) -> None:
        self.marker = marker
        self.quantity = quantity

    def calculate_total(self) -> int:
        return self.marker.price * self.quantity


# ---------------------------------------------------------------
# BAD: violates OCP
# BadInvoiceDao was already working and tested.
# New requirement ("save to file") forced us to MODIFY this class.
# Every new storage type (cloud, redis, ...) means editing it again,
# which risks breaking existing code.
# ---------------------------------------------------------------
class BadInvoiceDao:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def save_to_db(self) -> None:
        print("Saving invoice to database")

    def save_to_file(self) -> None:  # <- modified an existing class
        print("Saving invoice to file")


# ---------------------------------------------------------------
# GOOD: follows OCP
#   InvoiceDao          -> abstract contract, only defines save()
#   DatabaseInvoiceDao  -> saves to database
#   FileInvoiceDao      -> saves to file
#   CloudInvoiceDao     -> NEW feature = NEW class, nothing old touched
#   InvoiceService      -> depends on the abstraction, never changes
# ---------------------------------------------------------------
class InvoiceDao(ABC):
    @abstractmethod
    def save(self, invoice: Invoice) -> None:
        pass


class DatabaseInvoiceDao(InvoiceDao):
    def save(self, invoice: Invoice) -> None:
        print("Saving invoice to database")


class FileInvoiceDao(InvoiceDao):
    def save(self, invoice: Invoice) -> None:
        print("Saving invoice to file")


class CloudInvoiceDao(InvoiceDao):
    def save(self, invoice: Invoice) -> None:
        print("Saving invoice to cloud")


class InvoiceService:
    def __init__(self, dao: InvoiceDao) -> None:
        self.dao = dao

    def process(self, invoice: Invoice) -> None:
        self.dao.save(invoice)


if __name__ == "__main__":
    marker1 = Marker("marker1", "red", 1996, 2)
    invoice1 = Invoice(marker1, 4)

    print(marker1)
    print(invoice1.calculate_total())

    # BAD usage
    bad_dao = BadInvoiceDao(invoice1)
    bad_dao.save_to_db()
    bad_dao.save_to_file()

    # GOOD usage
    InvoiceService(DatabaseInvoiceDao()).process(invoice1)
    InvoiceService(FileInvoiceDao()).process(invoice1)
    InvoiceService(CloudInvoiceDao()).process(invoice1)

    # Abstract class cannot be instantiated -> TypeError
    # InvoiceDao()
