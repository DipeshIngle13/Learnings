# LLD (Low Level Design)

1. It mainly focuses on the classes and objects within a system.
2. It lies between the HLD and the code.

`HLD --> LLD --> Code`

## Goals

1. To write clean code
2. Code should be flexible and maintainable
3. Code should be easy to test

## Categories of Design Patterns in LLD

There are three categories in LLD:

1. Creational
2. Structural
3. Behavioural

---

## 1. Creational

It controls the object creation.

Various types of creational patterns are:

- Singleton
- Builder
- Factory
- Abstract Factory
- Object Pool
- Prototype

---

## 2. Structural

It focuses on how different classes/objects are arranged together so that a larger problem can be solved in the most flexible way.

Various patterns are:

- Decorator
- Proxy
- Composite
- Adapter
- Bridge
- Facade
- Flyweight

---

## 3. Behavioural

It focuses on how different objects communicate or interact with each other.

In other words, with the above structural patterns we created the skeleton of the system, but how that skeleton behaves (coordination, responsibility, interaction) is all guided by behavioural patterns.

Various patterns are:

- State
- Strategy
- Observer
- Chain of Responsibility
- Template
- Iterator
- Interpreter
- Command
- Visitor
- Mediator
- Memento
- Null Object

---

## Has-a and Is-a Relationship

### Is-a Relationship

is-a = This is nothing but an inheritance.

```
          Vehicle
         ▲       ▲
      is-a       is-a
        |         |
    2Wheeler   4Wheeler
```

### Has-a Relationship

has-a = shows a link between 2 objects.

- House has rooms
- Library has books
- School has students
- etc..

```
┌─────────────────────────────┐
│ Association                 │
│  ┌───────────────────────┐  │
│  │ Aggregation (1)       │  │
│  │  ┌─────────────────┐  │  │
│  │  │ Composition (2) │  │  │
│  │  └─────────────────┘  │  │
│  └───────────────────────┘  │
└─────────────────────────────┘
```

### Association

Association: General term for has-a relationship.

(Association representation) → `A ──────> B` (has-a)

```
                 Association
                /           \
               /             \
   Weak Relationship     Strong Relationship
     (Aggregation)          (Composition)
```

#### Weak Relationship (Aggregation)

- Existence of one object is not dependent on another.

**Example:** Library has books.

```
Library ◇────── books
```

Here both are independent of each other.
If books are not present, Library can still exist and similarly if Library do not exist, books can still exist alone.

```python
class Library:
    def __init__(self):
        self.books = []  # List of Book objects

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        self.books.remove(book)
```

Books bahar create hoti hain aur Library ko bas reference milta hai, isliye Library delete ho jaye tab bhi books exist karti hain:

```python
book1 = Book("Clean Code")
book2 = Book("Atomic Habits")

library = Library()
library.add_book(book1)
library.add_book(book2)

del library  # books abhi bhi exist karti hain
```

#### Strong Relationship (Composition)

- Existence of one object is dependent on another.

**Example:** House has rooms.

Here rooms existence is depends on House, if house does not exist, room also will not exist.

```
House ◆────── Rooms
```

```python
class House:
    def __init__(self):
        # House khud hi Room objects create aur manage karta hai
        self.rooms = []
        self.rooms.append(Room("Living Room"))
        self.rooms.append(Room("Bedroom"))
```

Rooms House ke andar hi create hote hain, bahar se nahi aate, isliye House na rahe to rooms bhi nahi rahenge.