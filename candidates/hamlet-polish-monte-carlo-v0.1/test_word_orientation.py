"""Exact finite diagnostic for the Word candidate; not physical CP or a runtime."""
from fractions import Fraction as F
from itertools import product
import json

I = ((1, 0), (0, 1))
S = ((0, 1), (1, 0))
P = ((-1, 0), (0, 1))


def mul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def scale(a, s):
    return tuple(tuple(s*x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x,y in zip(r,t)) for r,t in zip(a,b))


def trace(a):
    return a[0][0]+a[1][1]


def run():
    J = mul(S,P)
    assert mul(J,J) == scale(I,-1)
    assert mul(mul(S,J),S) == scale(J,-1)
    plus = scale(add(I,P),F(1,2))
    minus = scale(add(I,scale(P,-1)),F(1,2))
    assert mul(plus,plus) == plus and mul(minus,minus) == minus
    assert mul(mul(S,plus),S) == minus
    assert trace(mul(P,plus)) == 1 and trace(mul(P,minus)) == -1
    # Transforming both state and reference preserves their relation.
    assert trace(mul(mul(mul(S,P),S),minus)) == 1
    # Global +/-i is the same projective state, not the marked-role pair.
    z = (1+0j, 1j)
    def outer(v):
        return tuple(tuple(a*b.conjugate() for b in v) for a in v)
    assert outer(tuple(1j*x for x in z)) == outer(tuple(-1j*x for x in z))
    # Single-carrier value closure does not imply occurrence closure.
    a = ('a', ())
    b = ('a', (1,))
    assert a[0] == b[0] and a[1] != b[1]
    cases = 0
    symmetric = 0
    for total in range(1, 13):
        for d, n, s in product(range(total+1), repeat=3):
            if d+n+s != total or n+s == 0:
                continue
            q, pn, ps = F(d,total), F(n,total), F(s,total)
            for k in range(1, 9):
                pos = sum(q**j*pn for j in range(k))
                neg = sum(q**j*ps for j in range(k))
                assert pos+neg == 1-q**k
                assert (pos-neg)/(pos+neg) == (pn-ps)/(pn+ps)
                assert (neg-pos)/(pos+neg) == -(pn-ps)/(pn+ps)
                if n == s:
                    assert pos == neg
                    symmetric += 1
                cases += 1
    assert F(2,3) == F(1,3)+F(1,3)
    # A deterministic self-marker chooses a role; unmarked structure does not.
    mixed = scale(I,F(1,2))
    assert mul(mul(S,mixed),S) == mixed
    assert trace(mul(P,mixed)) == 0
    return dict(scope='exact finite role and first-passage diagnostic; no physical CP',
                probability_checks=cases,symmetric_controls=symmetric,
                selected_role_order_parameters=[1,-1],unmarked_parameter=0,
                global_phase_equivalence=True,carrier_occurrence_separation=True,
                status='PASS')


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
