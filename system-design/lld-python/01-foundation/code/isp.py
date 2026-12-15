"""
I: Interface Segregation Principle

Interfaces should be such that clients should not be forced
to implement unnecessary functions they do not need.

A class should not be forced to depend on methods
that it does not use.
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------
# BAD: violates ISP
#
# RestaurantEmployee contains three methods:
#   1. wash_dishes()
#   2. serve_customers()
#   3. cook_food()
#
# But a Waiter does not need to wash dishes or cook food.
# Still, Waiter is forced to implement all three methods
# because it inherits RestaurantEmployee.
#
# This violates Interface Segregation Principle.
# ---------------------------------------------------------------


class RestaurantEmployee(ABC):
    @abstractmethod
    def wash_dishes(self) -> None:
        pass

    @abstractmethod
    def serve_customers(self) -> None:
        pass

    @abstractmethod
    def cook_food(self) -> None:
        pass


class Waiter(RestaurantEmployee):
    def wash_dishes(self) -> None:
        # Not my job
        pass

    def serve_customers(self) -> None:
        print("Serving customers")

    def cook_food(self) -> None:
        # Not my job
        pass


# ---------------------------------------------------------------
# GOOD: follows ISP
#
# Instead of creating one large interface, we create
# smaller and specific interfaces.
#
# WaiterInterface -> Only waiter-related responsibilities.
# ChefInterface   -> Only chef-related responsibilities.
#
# Waiter does not need to implement Chef methods.
# Chef does not need to implement Waiter methods.
#
# New employee types can implement only the interfaces
# they actually need.
# ---------------------------------------------------------------


class WaiterInterface(ABC):
    @abstractmethod
    def serve_customers(self) -> None:
        pass

    @abstractmethod
    def take_order(self) -> None:
        pass


class Waiter(WaiterInterface):
    def serve_customers(self) -> None:
        print("Serving the customer")

    def take_order(self) -> None:
        print("Taking orders")


class ChefInterface(ABC):
    @abstractmethod
    def cook_food(self) -> None:
        pass

    @abstractmethod
    def decide_menu(self) -> None:
        pass


class Chef(ChefInterface):
    def cook_food(self) -> None:
        print("Cooking food")

    def decide_menu(self) -> None:
        print("Deciding the menu")


# ---------------------------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------------------------

if __name__ == "__main__":
    # BAD usage
    bad_waiter = Waiter(RestaurantEmployee) if False else None

    # GOOD usage
    waiter = Waiter()
    waiter.serve_customers()
    waiter.take_order()

    chef = Chef()
    chef.cook_food()
    chef.decide_menu()

    # Abstract classes cannot be instantiated directly.
    # WaiterInterface()
    # ChefInterface()
