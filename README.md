# Vector

A small, dependency-free Python library for two-dimensional vector operations.

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -v
python vector.py
```

```python
from vector import Vector

a = Vector(3, 4)
b = Vector(1, -2)
print(a + b)       # Vector(x=4, y=2)
print(a * 2)       # Vector(x=6, y=8)
print(a.length())  # 5.0
```

## Project files

- `vector.py`: core vector arithmetic
- `test_vector.py`: unit tests
- `assets/banner.svg`: project mark
- `CHANGELOG.md`: release notes

## Notes

The notation is deliberately simple. A vector can describe both direction and magnitude, but sometimes it describes a route.
