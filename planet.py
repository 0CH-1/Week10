from inhabitant import Inhabitant


class Planet:
    """A planet holding a single list of inhabitants (humans, robots, aliens...)."""

    def __init__(self, name="Planet"):
        self.name = name
        self.inhabitants = []

    def add(self, inhabitant: Inhabitant) -> None:
        """Add an inhabitant to the planet."""
        self.inhabitants.append(inhabitant)

    def remove(self, inhabitant: Inhabitant) -> None:
        """Remove an inhabitant from the planet (if it is there)."""
        if inhabitant in self.inhabitants:
            self.inhabitants.remove(inhabitant)

    def __repr__(self):
        return f"Planet(name={self.name!r}, inhabitants={self.inhabitants!r})"

    def __str__(self):
        return f"{self.name} ({len(self.inhabitants)} inhabitants)"


if __name__ == "__main__":
    from human import Human
    from robot import Robot

    planet = Planet("Earth")
    human = Human("Ada")
    robot = Robot("R2")
    planet.add(human)
    planet.add(robot)
    print(repr(planet))

    planet.remove(robot)
    print(planet)
