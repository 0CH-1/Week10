import random

from planet import Planet
from human import Human
from robot import Robot
from alien import Alien


class Universe:
    """A universe made up of planets."""

    def __init__(self):
        self.planets = []

    def generate(self, num_planets=3) -> None:
        """Create planets and fill each with a random number of humans and robots
        (and a few aliens), using the single add() method of Planet."""
        for p in range(1, num_planets + 1):
            planet = Planet(f"Planet {p}")
            for i in range(random.randint(1, 5)):
                planet.add(Human(f"Human {i + 1}", random.randint(0, 90)))
            for i in range(random.randint(1, 5)):
                planet.add(Robot(f"Robot {i + 1}", random.randint(0, 20)))
            for i in range(random.randint(0, 3)):
                planet.add(Alien(f"Alien {i + 1}", random.randint(0, 500)))
            self.planets.append(planet)

    def show_populations(self) -> None:
        """For each planet, count each type of inhabitant using isinstance."""
        for planet in self.planets:
            num_humans = 0
            num_robots = 0
            num_aliens = 0
            # extra loop over the planet's single list of inhabitants
            for inhabitant in planet.inhabitants:
                if isinstance(inhabitant, Human):
                    num_humans += 1
                elif isinstance(inhabitant, Robot):
                    num_robots += 1
                elif isinstance(inhabitant, Alien):
                    num_aliens += 1
            print(f"{planet.name}: {num_humans} humans, "
                  f"{num_robots} robots, {num_aliens} aliens")


if __name__ == "__main__":
    universe = Universe()
    universe.generate()
    universe.show_populations()
