"""
L: Liskov Substitution Principle

If Class B is a subtype of Class A, then we should be able to
replace object of A with B without breaking the behaviour of the program.

Subclass should extend the capability of parent class,
not narrow it down.
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------
# BAD: violates LSP
#
# Bike requires every child class to implement turn_on_engine().
# MotorCycle has an engine, so it works correctly.
# Bicycle does not have an engine, so it throws an exception.
#
# When we replace MotorCycle with Bicycle, the program breaks.
# This violates Liskov Substitution Principle.
# ---------------------------------------------------------------


class Bike(ABC):
    @abstractmethod
    def turn_on_engine(self) -> None:
        pass

    @abstractmethod
    def accelerate(self) -> None:
        pass


class MotorCycle(Bike):
    def __init__(self) -> None:
        self.is_engine_on: bool = False
        self.speed: int = 0

    def turn_on_engine(self) -> None:
        self.is_engine_on = True

    def accelerate(self) -> None:
        self.speed += 10


class Bicycle(Bike):
    def __init__(self) -> None:
        self.is_engine_on: bool = False
        self.speed: int = 0

    def turn_on_engine(self) -> None:
        raise Exception("There is no engine!")

    def accelerate(self) -> None:
        self.speed += 5


def start_bike(bike: Bike) -> None:
    bike.turn_on_engine()
    bike.accelerate()


# ---------------------------------------------------------------
# GOOD: follows LSP
#
# Bike             -> Only defines accelerate().
# MotorBike        -> Can turn on engine and accelerate.
# Bicycle          -> Can only accelerate.
# EngineBike       -> Additional abstraction for bikes with engines.
#
# Now Bicycle is not forced to implement turn_on_engine().
# We can replace one Bike object with another without breaking
# the expected behaviour of the common Bike interface.
# ---------------------------------------------------------------


class Bike(ABC):
    @abstractmethod
    def accelerate(self) -> None:
        pass


class MotorBike(Bike):
    def __init__(self) -> None:
        self.speed: int = 0
        self.is_engine_on: bool = False

    def turn_on_engine(self) -> None:
        self.is_engine_on = True

    def accelerate(self) -> None:
        self.speed += 10


class Bicycle(Bike):
    def __init__(self) -> None:
        self.speed: int = 0

    def accelerate(self) -> None:
        self.speed += 5


class EngineBike(Bike):
    @abstractmethod
    def turn_on_engine(self) -> None:
        pass


# ---------------------------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------------------------

if __name__ == "__main__":
    # BAD usage
    motorcycle = MotorCycle()
    start_bike(motorcycle)

    bicycle = Bicycle()

    # This will raise an exception because Bicycle has no engine.
    # start_bike(bicycle)

    # GOOD usage
    motor_bike = MotorBike()
    bicycle = Bicycle()

    # Both objects can be used as Bike.
    bikes: list[Bike] = [motor_bike, bicycle]

    for bike in bikes:
        bike.accelerate()

    print("MotorBike Speed:", motor_bike.speed)
    print("Bicycle Speed:", bicycle.speed)

    motor_bike.turn_on_engine()
    print("MotorBike Engine ON:", motor_bike.is_engine_on)

    # Abstract class cannot be instantiated directly.
    # Bike()
    # EngineBike()
