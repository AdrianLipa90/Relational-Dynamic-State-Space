# RDSS Calabi–Yau warp: Kepler–Collatz reference realization

Status: conditional mathematical reference realization (layer 5), not a new
foundational law, physical binding, or identification of the existing
relational potential V_R with a Kähler potential. The choice n=18 pairs 36
real coordinates into 18 complex ones; this is not yet an AUX typing theorem.
Occurrence addresses are external immutable labels, not chart coordinates.

## Critical boundary and phase bridge

The two stipulated lines Re(s)=1/2 and Im(s)=|i|^{-2}/2 intersect at
s*=(1+i)/2, u*=|s*|²=1/2. Their exchange-fixed locus is Re(s)=Im(s).
The existing Zero Axis Möbius map Ω(s)=s/(1-s) gives Ω(s*)=i.
The radial model alone does not distinguish this diagonal or provide a phase
locking law. A reference embedding is z*=(s*,0,...,0).

## Monge–Ampère derivation

For u=z†z>0, choose K_N=F_N(u), and set y=F'_N.
The Hermitian eigenvalues are y (n-1 complex directions) and y+u y'
(one complex radial line). Thus det g=y^(n-1)(y+u y')=C>0.
Equivalently (u^n y^n)'=n C u^(n-1), giving

    y=(C+A_N/u^n)^(1/n),
    lambda_r=C/y^(n-1).
    K_N(u)=integral from 1/2 to u of y(t) dt.
    Phi_N=K_N-ln((1+u)/(3/2)).

The reference FS normalization gives radial 4/9, transverse 2/3 at u*=1/2.
For N association/consistency events, impose the Kepler–Collatz length factor
q^N=(|i|²/2)^N=2^-N at that point, and preserve the reference volume density there.
Then

    C=(2/3)^(n+1)
    lambda_r(u*)=(4/9)*4^-N
    lambda_t(u*)=(2/3)*4^(N/(n-1))
    A_N=C*2^-n*((3/2)*4^(n*N/(n-1))-1).

In invariant tangent notation g_N=y(I-P_z)+(C/y^(n-1))P_z, where
P_z=zz†/u. Hence det g_N=C, Ric(g_N)=-∂∂bar ln C=0 on the punctured chart.
The corresponding real volume density is proportional to det g_N, not its
square. The entire complex radial line (including J-radial) contracts; it
is not possible to infer selective real-only contraction from this ansatz.

N=0 matches FS at u*, not globally. Volume is preserved between family
members on the punctured chart, not relative to FS at every u.
For fixed positive u, A_N grows strictly; radial line lengths decrease.
For fixed-phase radial curves the length is integral sqrt(lambda_r(r²)) dr.
The global geodesic between arbitrary room addresses requires a specified
embedding and path optimization. Local factors are not global distance factors.

## Resolution at zero

Set a=A_N^(1/n)>0. As u→0,
F_N=a ln u + C u^n/(n² a^(n-1)) + O(u^(2n)).
Use quotient chart w=(z1)^n, xi_j=z_(j+1)/z1. Then
u=|w|^(2/n)(1+||xi||²). Removing the pluriharmonic logarithm on w≠0 yields

    Ktilde=a ln(1+||xi||²)
      + C |w|²(1+||xi||²)^n/(n² a^(n-1)) + O(|w|^4).

The metric extends positively across w=0 on the total canonical bundle
O(-n) over CP^(n-1), resolving C^n/Z_n, not C^n itself. The zero section has
a times FS. The dimension is 2(n-1)+2 real; at n=18 this is 36.
The resulting Calabi metric is complete and asymptotically locally Euclidean
(up to constant scaling); Ricci-flatness is not full flatness. The canonical
bundle has trivial canonical class, unlike CP^(n-1). The construction is
noncompact. Changing N changes the Kähler class on the zero section.
N→infinity is a degenerate limit, not an additional regular metric.

## Hyperbolic FS bridge (separate reference realization)

For ||z||<1, the Hilbert lift (1,z,z^⊗2,...) has squared norm
1/(1-||z||²). The projective FS pullback has potential -ln(1-||z||²).
This is a distinct negatively curved model. No isometry between this
hyperbolic geometry and the Ricci-flat Calabi metric is asserted.

## Open binding

The radial symmetry, volume normalization and association-to-length map
are supplied realization choices. A map from typed RDSS V_R and occurrence
holonomy to A_N, edge-local rather than global metric updates, physical
units (including inverse FS conventions), phase selection and PNAML runtime
integration are not established by this construction. No physical warp-drive
or extraordinary physical phenomenon is implied. No foundational claims
or existing Zero Axis implementation are modified.

## References

- E. Calabi, Métriques kählériennes et fibrés holomorphes, Annales scientifiques
  de l'École Normale Supérieure 12 (1979), 269–294.
- Existing RDSS: [architecture](ARCHITECTURE.md), [relational potential](RELATIONAL_POTENTIAL.md),
  [orbital-fractal Hilbert–Moiré](GENERAL_ORBITAL_FRACTAL_HILBERT_MOIRE_ALGEBRA.md).
- Implementation: [calabi_yau_warp.py](../src/rdss/calabi_yau_warp.py).
- Tests: [test_calabi_yau_warp.py](../tests/test_calabi_yau_warp.py).
