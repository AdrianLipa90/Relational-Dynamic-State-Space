"""Exact rational witness for the Polish Monte Carlo candidate; no physical simulation."""
from fractions import Fraction as F
from itertools import product
import json


def survival(hazards):
    q = F(1)
    for p in hazards:
        if not 0 <= p <= 1:
            raise ValueError('conditional probability outside [0,1]')
        q *= 1-p
    return q


def run():
    ncases = 0
    # Count the histories of independent equally weighted three-outcome trials.
    # 0 is Disp; 1 and 2 are illustrative success labels, not pre-existing N/S.
    for n in range(1, 11):
        count = sum(all(x == 0 for x in row) for row in product(range(3), repeat=n))
        assert F(count, 3**n) == survival([F(2,3)]*n) == F(1,3**n)
        ncases += 1
    # Positive but summable hazards: telescoping survival tends to 1/2.
    for n in range(1, 101):
        assert survival([F(1,k*k) for k in range(2,n+2)]) == F(n+2,2*(n+1))
    # Uniform lower bound needs no independence when hazards are conditional.
    checks = 0
    for seq in product((F(1,3), F(1,2), F(2,3)), repeat=6):
        assert survival(seq) <= F(2,3)**6
        checks += 1
    assert survival([F(0)]*10) == 1
    assert survival([F(1)]) == 0
    # The expected stopping index for constant p is 1/p (geometric law).
    result = {'scope':'finite exact arithmetic checks, not proof of physical dynamics',
              'three_label_exhaustive_depths':ncases,
              'summable_hazard_checks':100,'uniform_bound_checks':checks,
              'zero_and_unit_hazard_checks':2,
              'p':'2/3','expected_attempts':'3/2',
              'survival_n10':str(survival([F(2,3)]*10)),
              'all_checks_pass':True}
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    run()
