"""Optional Calabi reference realization, not a foundational RDSS law."""
from dataclasses import dataclass
import math


def _logadd(a, b):
    m = max(a, b)
    return m + math.log1p(math.exp(min(a, b) - m))


@dataclass(frozen=True)
class CalabiWarp:
    """Dimension n is complex; returns counts association events, not time."""
    n: int = 18
    returns: int = 0

    def __post_init__(self):
        if type(self.n) is not int or self.n < 2:
            raise ValueError("complex dimension must be an integer >= 2")
        if type(self.returns) is not int or self.returns < 0:
            raise ValueError("returns must be a nonnegative integer")

    @property
    def log_c(self):
        return (self.n + 1) * math.log(2 / 3)

    @property
    def log_a(self):
        x = math.log(1.5) + self.n * self.returns * math.log(4) / (self.n - 1)
        return self.log_c - self.n * math.log(2) + x + math.log(-math.expm1(-x))

    def log_eigenvalues(self, u):
        """(radial complex line, orthogonal complex directions), u=norm(z)^2."""
        if not math.isfinite(u) or u <= 0:
            raise ValueError("punctured chart requires finite u > 0")
        lt = _logadd(self.log_c, self.log_a - self.n * math.log(u)) / self.n
        return self.log_c - (self.n - 1) * lt, lt

    def eigenvalues(self, u):
        return tuple(math.exp(x) for x in self.log_eigenvalues(u))

    def log_det(self, u):
        lr, lt = self.log_eigenvalues(u)
        return lr + (self.n - 1) * lt

    def tangent_norm_squared(self, z, v):
        """Hermitian quadratic form, with orthogonal projection for stability."""
        if len(z) != self.n or len(v) != self.n:
            raise ValueError("dimension mismatch")
        z, v = tuple(map(complex, z)), tuple(map(complex, v))
        if not all(math.isfinite(x.real) and math.isfinite(x.imag) for x in z + v):
            raise ValueError("nonfinite coordinate")
        u = math.fsum(abs(x)**2 for x in z)
        lr, lt = self.eigenvalues(u)
        e = tuple(x / math.sqrt(u) for x in z)
        alpha = sum(x.conjugate() * y for x, y in zip(e, v))
        residual = math.fsum(abs(y - x * alpha)**2 for x, y in zip(e, v))
        return lr * abs(alpha)**2 + lt * residual

    def radial_length(self, r0, r1, panels=1024):
        """Composite Simpson length of fixed-phase radial curve; not general distance."""
        if not (0 < r0 <= r1 and math.isfinite(r1)):
            raise ValueError("require 0 < r0 <= r1 < infinity")
        if type(panels) is not int or panels < 2 or panels % 2:
            raise ValueError("panels must be a positive even integer")
        h = (r1 - r0) / panels
        def f(r):
            return math.exp(self.log_eigenvalues(r*r)[0] / 2)
        return h / 3 * math.fsum(
            (1 if k in (0, panels) else 4 if k % 2 else 2) * f(r0+k*h)
            for k in range(panels+1)
        )

    def consolidate(self):
        """Return a new metric without changing an occurrence address."""
        return CalabiWarp(self.n, self.returns + 1)


CRITICAL_S = (1 + 1j) / 2
CRITICAL_U = 0.5
