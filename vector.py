"""Minimal two-dimensional vector arithmetic."""
from dataclasses import dataclass
from math import hypot
from numbers import Real


@dataclass(frozen=True)
class Vector:
    x: float
    y: float

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, Real):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__

    def length(self):
        return hypot(self.x, self.y)


if __name__ == "__main__":
    v = Vector(3, 4)
    print("Vector:", v)
    print("Magnitude:", v.length())
