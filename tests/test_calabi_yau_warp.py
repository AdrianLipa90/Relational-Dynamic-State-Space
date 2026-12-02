import math
import unittest
from rdss.calabi_yau_warp import CalabiWarp, CRITICAL_S, CRITICAL_U


class CalabiWarpTests(unittest.TestCase):
    def test_boundary_and_zero_axis(self):
        self.assertAlmostEqual(abs(CRITICAL_S)**2, CRITICAL_U)
        self.assertEqual(CRITICAL_S/(1-CRITICAL_S), 1j)

    def test_consolidation_and_volume(self):
        for n in (2, 3, 18):
            for N in (0, 1, 4, 16):
                m = CalabiWarp(n, N)
                lr, lt = m.eigenvalues(CRITICAL_U)
                self.assertAlmostEqual(math.log(lr), math.log(4/9)-N*math.log(4), places=11)
                self.assertAlmostEqual(math.log(lt), math.log(2/3)+N*math.log(4)/(n-1), places=11)
                for u in (1e-4, .1, .5, 2., 100.):
                    lr, lt = m.eigenvalues(u)
                    self.assertGreater(lr, 0)
                    self.assertGreater(lt, 0)
                    self.assertAlmostEqual(math.log(lr)+(n-1)*math.log(lt), m.log_c, places=10)

    def test_independent_radial_derivative(self):
        for n in (2, 18):
            m = CalabiWarp(n, 1)
            for u in (.5, 1., 2.):
                c, a = math.exp(m.log_c), math.exp(m.log_a)
                def uy(t):
                    return (c*t**n+a)**(1/n)
                h = u*1e-5
                numerical = (uy(u+h)-uy(u-h))/(2*h)
                lr, _ = m.eigenvalues(u)
                self.assertAlmostEqual(numerical, lr, delta=1e-8)

    def test_tangent_and_phase(self):
        m = CalabiWarp(18, 1)
        z = (CRITICAL_S,) + (0j,)*17
        v = (1j,) + (0j,)*17
        t = (0j, 1+0j) + (0j,)*16
        lr, lt = m.eigenvalues(.5)
        self.assertAlmostEqual(m.tangent_norm_squared(z, v), lr)
        self.assertAlmostEqual(m.tangent_norm_squared(z, t), lt)
        self.assertAlmostEqual(m.tangent_norm_squared(tuple(1j*x for x in z), v), lr)

    def test_fixed_radial_curve(self):
        m = CalabiWarp()
        self.assertLess(m.consolidate().radial_length(.4, 1.), m.radial_length(.4, 1.))
        self.assertEqual(m.returns, 0)
        self.assertEqual(m.consolidate().returns, 1)

    def test_invalid_domain(self):
        for n, N in ((1, 0), (18, -1), (18, 0.5)):
            with self.assertRaises(ValueError):
                CalabiWarp(n, N)
        with self.assertRaises(ValueError):
            CalabiWarp().eigenvalues(0)
