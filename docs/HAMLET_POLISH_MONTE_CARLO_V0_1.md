# Polish Monte Carlo — First Hamlet retry candidate v0.1

Research direction and terminology: Adrian Lipa, 2026-11-30.
Base: d116bc0b60ebadc65d13b0306427857e75ec0f5c.
Parent: [First Law of Existence](FIRST_LAW_EXISTENCE_CHAIN.md).
Status: conditional mathematical extension; no new foundational law.

## Hamlet is compelled by the exclusion of non-being

Author's formulation: "Hamlet jest wymuszony przez brak niebytu. Byt jest wymuszony przez pytanie." ("Hamlet is compelled by the absence of non-being. Being is compelled by the question.")
The occurrence of a question entails that at least an occurrence exists. This does not by itself derive a dynamical retry process. In the existing RDSS chain, absolute nothingness is excluded by L1, and primitive indistinction I0 retains existence potential PE. Disp returns to I0, not to nothingness; Struct supplies the minimal persistent non-trivial relation R.

The proposed extension, nicknamed "Polskie Monte Carlo" (Polish Monte Carlo), is to repeat the persistence question after dispersion. The first success terminates this particular search; it does not assert that all subsequent relations are permanent. The attempt index is a mathematical counting parameter, not a pre-existing physical clock or a retained history of dispersed distinctions.

## Conditional first-passage theorem

Let T be the first successful persistence trial, with T=infinity when none succeeds. Assume a process can make another trial on every finite survival history. For k>=1 with P(T>=k)>0 define the conditional hazard p_k=P(T=k | T>=k). Then

    P(T>n) = product_{k=1}^n (1-p_k)
    P(T<=n) = 1 - product_{k=1}^n (1-p_k).

Proof: P(T>k)=P(T>=k)(1-p_k) by conditional probability; iterate. If survival becomes zero, all later survival probabilities are zero. Independence is not needed for this conditional formulation.

If p_k>=epsilon>0 on the surviving histories, survival is at most (1-epsilon)^n and P(T<infinity)=1. More generally divergence of sum p_k suffices by 1-p<=exp(-p). When no p_k equals 1, the infinite product vanishes exactly when the sum diverges: for a convergent sum, eventually p_k<=1/2 and -log(1-p_k)<=2p_k, so the log product is finite.

For constant p>0, the geometric first-passage law has P(T=n)=(1-p)^(n-1)p and E[T]=1/p, by the tail-sum identity.

## The author's 1:2 realization

For a proposed uniform three-label trial with one dispersion label and two success labels:

    P(Disp)=1/3; P(Struct)=2/3.
    P(T>n)=3^(-n); P(T<=n)=1-3^(-n); E[T]=3/2.

The two success labels are a hypothetical weighting refinement, not a derivation of the later N,S role orbit before R. The 1:2 probability is a model choice; the reported attribution to Bohm has not been verified and is not used as authority. The original binary persistence partition and its conditional Hartley ln2 remain unchanged; the downstream durable role count and J=SP, J^2=-I are not premises for the trial weighting.

## Necessary distinctions and negative controls

- L1 is not a probabilistic assertion about whether existence occurs.
- Positive hazard alone does not imply eventual structure: p_k=1/(k+1)^2 gives survival (n+2)/(2(n+1)), tending to 1/2.
- If the retry process is absent, or all conditional hazards vanish, L1 and Disp -> I0 do not force a first persistent distinction.
- Almost-sure first passage is not logical necessity or a deterministic finite-time bound. All-dispersion paths can have measure zero without being impossible in the path space.
- Complement symmetry of a normalized binary distribution would instead require 1/2,1/2; the 1:2 weighting breaks that distributional symmetry by assumption. No physical CP action or CP-odd observable is derived.

## The Word / first thought

Author's proposed semantic identification: "Ja Jestem" ("I Am") as the Word, the first enduring self-reference. The first-passage result supplies a conditional route to persistent R, not a theorem that every persistent relation is self-referential or that the selected state is CP-violating. The self-reference map and the physical C/P representation are separate derivation gates. Keep A=i as the author's complex-potential chart interpretation distinct from the canonical downstream construction of J. No canonical causal order is replaced.

## Reproduction

See ../candidates/hamlet-polish-monte-carlo-v0.1/test_hamlet_retry.py and receipt.json. Exact rational tests, no random seed, no physical simulation, no new runtime. The infinite limit is proven analytically above, not inferred from finite trials.
