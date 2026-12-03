class Inhabitant:
    """Base class for anything that lives on a planet.

    Holds the attributes (name, age, energy) and methods (eat, grow, move)
    shared by Human, Robot and Alien, so they are written only once.
    """

    MAX_ENERGY = 100

    def __init__(self, name="Inhabitant", age=0, energy=MAX_ENERGY):
        self.name = name
        self.age = age
        # keep energy between 0 and MAX_ENERGY
        self.energy = max(0, min(energy, Inhabitant.MAX_ENERGY))

    def eat(self, amount: int) -> int:
        """Increase energy by amount (capped at MAX_ENERGY). Returns the new energy."""
        self.energy = min(self.energy + amount, Inhabitant.MAX_ENERGY)
        return self.energy

    def grow(self) -> None:
        """Increase age by one year."""
        self.age += 1

    def move(self, distance: int) -> int:
        """Move using one unit of energy per unit of distance.

        Can only move as far as the remaining energy allows.
        Returns the distance actually moved.
        """
        moved = min(distance, self.energy)
        self.energy -= moved
        return moved

    def __repr__(self):
        # developer-facing: looks like the code that would create the object
        return (f"{type(self).__name__}(name={self.name!r}, "
                f"age={self.age!r}, energy={self.energy!r})")

    def __str__(self):
        # user-facing: readable description
        return f"{self.name} (age {self.age}, energy {self.energy})"


if __name__ == "__main__":
    # create an Inhabitant and test the shared methods
    inhabitant = Inhabitant("Test", 10, 50)
    print(repr(inhabitant))
    inhabitant.eat(30)
    inhabitant.move(20)
    inhabitant.grow()
    print(inhabitant)
