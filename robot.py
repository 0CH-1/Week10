from inhabitant import Inhabitant


class Robot(Inhabitant):
    """A robot inhabitant. name, age, energy, eat, grow and move come from Inhabitant."""

    # class attribute: shared by every robot
    laws = ("1. A robot may not injure a human being.\n"
            "2. A robot must obey orders given by humans.\n"
            "3. A robot must protect its own existence.")

    def __init__(self, name="Robot", age=0, energy=Inhabitant.MAX_ENERGY):
        super().__init__(name, age, energy)

    @classmethod
    def the_laws(cls) -> str:
        """Return the laws all robots follow (no object needed)."""
        return cls.laws

    def __repr__(self):
        return f"Robot(name={self.name!r}, age={self.age!r}, energy={self.energy!r})"

    def __str__(self):
        return f"{self.name} the robot (age {self.age}, energy {self.energy})"

    def display(self) -> None:
        """Print the current state of the robot."""
        print(f"Name: {self.name}\nAge: {self.age}\nEnergy: {self.energy}")


if __name__ == "__main__":
    # create an object of type Robot
    robot = Robot("R2", 5)

    # display the current state of the object
    print(repr(robot))
    print(robot)

    # invoke the inherited methods on the object
    robot.move(30)
    robot.grow()
    robot.display()

    # class method: called on the class, not an object
    print(Robot.the_laws())
