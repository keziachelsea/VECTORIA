"""Pure-NumPy implementations of the eight required vector operations.

No Streamlit code lives here, so every function can be unit-tested on its own.
"""
from __future__ import annotations

import numpy as np

EPS = 1e-12

ADD = "Vector Addition"
SUB = "Vector Subtraction"
SCALAR = "Scalar Multiplication"
DOT = "Dot Product"
CROSS = "Cross Product"
MAG = "Vector Magnitude"
ANGLE = "Angle Between Two Vectors"
PROJ = "Vector Projection"
OPERATIONS = [ADD, SUB, SCALAR, DOT, CROSS, MAG, ANGLE, PROJ]


class VectorError(ValueError):
    """Raised when an operation is mathematically undefined for the input."""


def as_vector(v) -> np.ndarray:
    arr = np.asarray(v, dtype=float).ravel()
    if arr.size not in (2, 3):
        raise VectorError("Vectors must have 2 or 3 components.")
    if not np.all(np.isfinite(arr)):
        raise VectorError("Vector components must be finite numbers.")
    return arr


def _pair(a, b, name: str):
    a, b = as_vector(a), as_vector(b)
    if a.size != b.size:
        raise VectorError(
            f"{name} requires both vectors to have the same dimension "
            f"(got {a.size}D and {b.size}D)."
        )
    return a, b


def add(a, b):
    a, b = _pair(a, b, "Vector addition")
    return a + b


def subtract(a, b):
    a, b = _pair(a, b, "Vector subtraction")
    return a - b


def scalar_multiply(a, k):
    a = as_vector(a)
    k = float(k)
    if not np.isfinite(k):
        raise VectorError("The scalar must be a finite number.")
    return k * a


def dot(a, b) -> float:
    a, b = _pair(a, b, "The dot product")
    return float(np.dot(a, b))


def cross(a, b):
    a, b = as_vector(a), as_vector(b)
    if a.size != 3 or b.size != 3:
        raise VectorError("The cross product is only defined for three-dimensional vectors.")
    return np.array([
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ])


def magnitude(a) -> float:
    a = as_vector(a)
    return float(np.sqrt(np.sum(a ** 2)))


def unit_vector(a):
    n = magnitude(a)
    if n < EPS:
        raise VectorError("The zero vector has no direction, so it has no unit vector.")
    return as_vector(a) / n


def angle_between(a, b) -> dict:
    """Return cos(theta) (raw and clamped to [-1, 1]) and theta in radians/degrees."""
    a, b = _pair(a, b, "The angle calculation")
    na, nb = magnitude(a), magnitude(b)
    if na < EPS or nb < EPS:
        raise VectorError("The angle is undefined when either vector is the zero vector.")
    raw = float(np.dot(a, b) / (na * nb))
    c = float(np.clip(raw, -1.0, 1.0))
    # arctan2(|A x B|, A.B) equals arccos(cos) but stays accurate for nearly parallel vectors
    a3, b3 = np.append(a, 0.0)[:3], np.append(b, 0.0)[:3]
    rad = float(np.arctan2(np.linalg.norm(np.cross(a3, b3)), np.dot(a, b)))
    return {"cos_raw": raw, "cos": c, "radians": rad, "degrees": float(np.degrees(rad))}


def projection(a, b) -> dict:
    """Project A onto B. Returns coefficient, projection and perpendicular component."""
    a, b = _pair(a, b, "Vector projection")
    bb = float(np.dot(b, b))
    if bb < EPS:
        raise VectorError("Cannot project onto the zero vector (division by |B|² = 0).")
    coef = float(np.dot(a, b) / bb)
    proj = coef * b
    return {"coefficient": coef, "b_squared": bb, "projection": proj, "perpendicular": a - proj}
