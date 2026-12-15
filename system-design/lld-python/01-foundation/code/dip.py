"""
D: Dependency Inversion Principle

High-level modules should not depend on low-level modules.
Both should depend on abstractions.

Abstractions should not depend on details.
Details should depend on abstractions.
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------
# BAD: violates DIP
#
# MacBook is directly dependent on:
#   1. WiredKeyboard
#   2. WiredMouse
#
# MacBook itself creates objects of these concrete classes.
#
# Now, if we want to replace WiredKeyboard with BluetoothKeyboard
# or WiredMouse with BluetoothMouse, we need to modify MacBook.
#
# This creates tight coupling between classes and violates DIP.
# ---------------------------------------------------------------


class WiredKeyboard:
    def connect(self) -> None:
        print("Wired keyboard connected")


class WiredMouse:
    def connect(self) -> None:
        print("Wired mouse connected")


class BadMacBook:
    def __init__(self) -> None:
        self.keyboard = WiredKeyboard()
        self.mouse = WiredMouse()

    def connect_devices(self) -> None:
        self.keyboard.connect()
        self.mouse.connect()


# ---------------------------------------------------------------
# GOOD: follows DIP
#
# Keyboard  -> Abstract interface for keyboards.
# Mouse     -> Abstract interface for mouse devices.
#
# WiredKeyboard       -> Implements Keyboard.
# BluetoothKeyboard   -> Implements Keyboard.
# WiredMouse          -> Implements Mouse.
# BluetoothMouse      -> Implements Mouse.
#
# MacBook depends on abstractions (Keyboard and Mouse),
# not on concrete implementations.
#
# New device types can be added without modifying MacBook.
#
# InvoiceService-style dependency injection:
# Objects are passed from outside instead of being created
# inside the MacBook class.
# ---------------------------------------------------------------


class Keyboard(ABC):
    @abstractmethod
    def connect(self) -> None:
        pass


class Mouse(ABC):
    @abstractmethod
    def connect(self) -> None:
        pass


# Concrete implementations


class WiredKeyboard(Keyboard):
    def connect(self) -> None:
        print("Wired keyboard connected")


class BluetoothKeyboard(Keyboard):
    def connect(self) -> None:
        print("Bluetooth keyboard connected")


class WiredMouse(Mouse):
    def connect(self) -> None:
        print("Wired mouse connected")


class BluetoothMouse(Mouse):
    def connect(self) -> None:
        print("Bluetooth mouse connected")


# High-level class


class MacBook:
    def __init__(self, keyboard: Keyboard, mouse: Mouse) -> None:
        self.keyboard = keyboard
        self.mouse = mouse

    def connect_devices(self) -> None:
        self.keyboard.connect()
        self.mouse.connect()


# ---------------------------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------------------------

if __name__ == "__main__":
    # BAD usage
    bad_macbook = BadMacBook()
    bad_macbook.connect_devices()

    print("-------------------------")

    # GOOD usage - Wired devices
    wired_keyboard = WiredKeyboard()
    wired_mouse = WiredMouse()

    macbook1 = MacBook(wired_keyboard, wired_mouse)
    macbook1.connect_devices()

    print("-------------------------")

    # GOOD usage - Bluetooth devices
    bluetooth_keyboard = BluetoothKeyboard()
    bluetooth_mouse = BluetoothMouse()

    macbook2 = MacBook(bluetooth_keyboard, bluetooth_mouse)
    macbook2.connect_devices()

    # Abstract classes cannot be instantiated directly.
    # Keyboard()
    # Mouse()
