from inhabitant import Inhabitant


class Human(Inhabitant):
    """A human inhabitant. name, age, energy, eat, grow and move come from Inhabitant."""

    def __init__(self, name="Human", age=0, energy=Inhabitant.MAX_ENERGY):
        super().__init__(name, age, energy)

    def __repr__(self):
        return f"Human(name={self.name!r}, age={self.age!r}, energy={self.energy!r})"

    def __str__(self):
        return f"{self.name} the human (age {self.age}, energy {self.energy})"

    def display(self) -> None:
        """Print the current state of the human."""
        print(f"Name: {self.name}\nAge: {self.age}\nEnergy: {self.energy}")


if __name__ == "__main__":
    # create an object of type Human
    human = Human("Ada", 30)

    # display the current state of the object
    print(repr(human))
    print(human)

    # invoke the inherited methods on the object
    human.move(10)
    human.eat(5)
    human.grow()
    human.display()
