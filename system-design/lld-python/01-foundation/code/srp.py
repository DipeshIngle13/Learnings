## S: Single Responsibility Principle:- A class should have one reason to change.

# BAD: violates SRP
# class Marker:
#     def __init__(self, name: str, color: str, year: int, price: int) -> None:
#         self.name = name
#         self.color = color
#         self.year = year
#         self.price = price


# class Invoice:
#     def __init__(self, marker: Marker, quantity: int) -> None:
#         self.marker = marker
#         self.quantity = quantity

#     # Calculate Total
#     def calculate_total(self):
#         return self.marker.price * self.quantity

#     def print_invoice(self):
#         pass

#     def save_to_db(self):
#         pass


# marker1 = Marker(name="marker", color="red", year=1996, price=2)
# marker2 = Marker(name="marker", color="red", year=1996, price=6)

# invoice1 = Invoice(marker=marker1, quantity=2)
# invoice2 = Invoice(marker=marker2, quantity=2)

# print(invoice1.calculate_total())
# print(invoice2.calculate_total())
# ------------------------------------------------------------

# GOOD


class Marker:
    def __init__(self, name: str, color: str, year: int, price: int) -> None:
        self.name = name
        self.color = color
        self.year = year
        self.price = price

    def __repr__(self) -> str:
        return f"Marker(name={self.name!r}, color={self.color!r}, year={self.year}, price={self.price})"


class Invoice:
    def __init__(self, marker: Marker, quantity: int) -> None:
        self.marker = marker
        self.quantity = quantity

    def calculate_total(self):
        return self.marker.price * self.quantity


class InvoicePrinter:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def print_invoice(self):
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

    def save_to_db(self):
        print("Invoice saved to database")


marker1 = Marker("marker11111", "red", 1996, 2)
marker2 = Marker("marker22222", "red", 1996, 6)

invoice1 = Invoice(marker1, 4)
invoice2 = Invoice(marker2, 2)

printer1 = InvoicePrinter(invoice1)
printer2 = InvoicePrinter(invoice2)

print(invoice1.calculate_total())
print(invoice2.calculate_total())
print(invoice1.marker.name)


printer1.print_invoice()
printer2.print_invoice()

dao1 = InvoiceDao(invoice1)
dao2 = InvoiceDao(invoice2)

dao1.save_to_db()
dao2.save_to_db()
