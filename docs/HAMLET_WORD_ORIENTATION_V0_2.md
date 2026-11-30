# The Word — first self-reference and orientation v0.2

Research direction: Adrian Lipa, 2026-11-30. Candidate extension of
[Polish Monte Carlo](HAMLET_POLISH_MONTE_CARLO_V0_1.md),
[First Law](FIRST_LAW_EXISTENCE_CHAIN.md) and
[carrier/occurrence separation](CARRIER_OCCURRENCE_SEPARATION.md).
"Ja Jestem" is the author's Word / first thought. "Second Hamlet" is a proposed
mnemonic for the role-selection question, not a new foundational law.

## Persistence does not itself select orientation

In a constant-hazard retry model let d,u,v be the probabilities of dispersion
and two illustrative marked success outcomes, d+u+v=1, u+v>0. These outcomes
are a proposed refinement of success, not pre-existing durable N/S roles.
The probabilities of first success of either kind by trial n are
u sum_{j=0}^{n-1} d^j and v sum_{j=0}^{n-1} d^j. Conditional on success by n,
the signed imbalance is (u-v)/(u+v), independently of n. The infinite-time
conditional distribution has the same imbalance. Uniform d=u=v=1/3 gives
p(Struct)=2/3 but zero orientation bias. Retry alone cannot explain a preferred
orientation.

## Self-reference, carrier, occurrence, and pointing

A singleton carrier can support a relation r:a->a with distinct occurrence
addresses. Value closure alone neither proves occurrence closure nor semantic
self-identification. A proposed Word object consists of the existing typed
persistent relation plus a distinguished role (a pointing). It is a
candidate representation of the author's first self-reference; a semantics
binding that identifies the role as SELF remains necessary.

For the source convention e_-,e_+, take S=[[0,1],[1,0]], P=diag(-1,1),
J=SP, J^2=-I, SJS=-J. The rank-one projectors Pi_+=(I+P)/2 and
Pi_-=(I-P)/2 are exchanged by S. With fixed role reference P, m(rho)=tr(P rho)
takes +1/-1 on Pi_+/Pi_-, and zero on I/2. Simultaneously conjugating both
rho and P leaves m unchanged. Thus the mark is relational and does not
establish an absolute coordinate direction.

No equivariant deterministic selector exists from a swap-fixed input into
the two-role free swap orbit: equivariance would require its output to be
fixed by S, but neither role is fixed. A marked state or additional
selection dynamics is required. Symmetric stochastic selection can produce
individual marked outcomes with zero ensemble imbalance. The first
persistent relation need not already be marked in this sense.

## Complex orientation and physical CP

The canonical J sign changes under conjugation by S, but J and -J are
equivalent complex structures under this basis change. Global multiplication
of a complex state by +i or -i gives the same projective ray and density
operator. An observable role distinction must survive its declared
equivalence relation. The candidate m is odd under role exchange with the
reference held fixed, not established to be physical CP odd. CP requires
independently defined physical charge conjugation and spatial parity,
their action on observables and dynamics, and a nonzero invariant
CP-odd prediction. A biased persistence law is not such a prediction.
Do not identify the source operator P (role polarity) with physical parity.

## Validation

Exact rational diagnostic: candidates/hamlet-polish-monte-carlo-v0.1/test_word_orientation.py
and word_orientation_receipt.json. Checks include the algebra and projectors,
reference covariance, global-phase equivalence, distinct occurrence
addresses, 3536 finite probability cases (288 symmetric controls included),
and the unmarked mixed-state control. No native operator admission, no new
runtime, no physical experiment. The previous 841 exact retry checks were
also rerun. The physical and semantic bridges are still open.
