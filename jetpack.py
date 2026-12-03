from tech import Tech


class JetPack(Tech):
    """A jetpack. Concrete subclass of Tech."""

    def activate(self) -> None:
        print("JetPack engines started.")

    def fly(self, speed: int) -> None:
        """Fly at the given speed."""
        print(f"Whoosh! Flying at {speed} km/h.")

    def deactivate(self) -> None:
        print("JetPack engines shut down. Landing safely.")


if __name__ == "__main__":
    jetpack = JetPack()
    jetpack.activate()
    jetpack.fly(120)
    jetpack.deactivate()
