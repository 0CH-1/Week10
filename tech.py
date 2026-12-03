from abc import ABC, abstractmethod


class Tech(ABC):
    """Abstract base class for alien technology.

    Every concrete subclass (Laser, JetPack) must implement
    activate() and deactivate(), otherwise it cannot be created.
    """

    @abstractmethod
    def activate(self) -> None:
        pass

    @abstractmethod
    def deactivate(self) -> None:
        pass

    def __repr__(self):
        return f"{type(self).__name__}()"

    def __str__(self):
        return type(self).__name__


if __name__ == "__main__":
    # Tech is abstract, so this should fail
    try:
        tech = Tech()
    except TypeError as error:
        print("Tech is abstract:", error)
