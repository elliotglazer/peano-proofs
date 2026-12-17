# Goldbach arithmetic, analytic and source audit

17 December 2026. Protocol A tracked author verification for the numerical reduction in v1.28.0. This directory is part of the [Goldbach research collection](../../PROJECT.md). It covers the [assembled TeX](../../../../releases/v1.28.0/goldbach-isigma1.tex) and [PDF](../../../../releases/v1.28.0/goldbach-isigma1.pdf), including the arithmetic appendix, with the following identities.

| Object | SHA-256 |
|---|---|
| Fifth text | `e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524` |
| Fifth PDF reviewed with this text | `1d748a6732c85547a55144f19dfd990a701c0067b8558e01282d98a6db295b88` |
| [Appendix A](pra.tex) | `07a076991ebaa7102dcdd6b2d8e95db5cc2c9b0d77d808a10a3c0a6e0ef3ed05` |
| [Fourth text](../../v4/goldbach-isigma1.tex) | `2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc` |

## Objects and claims

Use natural numbers throughout. A prime is at least two, with no divisor strictly between one and itself. Let $R(n)$ count ordered prime triples of sum $n$ with repetitions allowed, and let $l(n)$ be least with $2^{l(n)}\ge n$, extended by $l(0)=0$. Write $C(n)$ for the conjunction of the three guarded conclusions in Appendix A.

1. Every odd $n>5$ has a representation.
2. For odd $n\ge2^{28}$ one has $6R(n)l(n)^3>n^2$.
3. For odd $n\ge2^{26}$ one has $100R(n)l(n)^3>n^2$.

The proof target is a single $I\Sigma_1$ reduction for arbitrary $n$. Failure of any clause yields $d\ge1$ and an accepted numerical record $w$ with polynomial $\Phi_d$ and $d^2\le12n$. The positive witness version is essential. Hence excluding all records, or just all cyclotomic records, implies the stated conclusions. The finite prime cover of odd inputs through $2^{26}-1$ is unconditional. The intermediate analytic arguments take place in $\mathsf{WKL}_0$, and first-order conservation is proved externally. All integers controlling lengths, conductors, precision, height and powers are allowed to vary in the indicated ranges.

First-order $\mathsf{PRA}$ uses a symbol with defining equations for each standard primitive recursive definition, and quantifier-free induction with parameters. We prove at the metalevel that fixed primitive recursive functions $h,d_0,w_0$ exist for which this theory proves $d_0(n),w_0(n)\le h(n)$ and $C(n)$ or the stated witness assertion at $d_0(n),w_0(n)$ for all $n$. The construction is by proof and compactness. A practical witness-search bound, a universal evaluation function on arbitrary primitive recursive definitions, and a cutoff in the heights of zeros are outside this claim.

## Dependencies and limits

All numerical implications are argued directly. The separate proposed proof in the [ERH source](erh.md) is needed only to deduce the unconditional theorems in these systems by this route. This record keeps that discharge conditional. The exact sources compared and the scope of the older Lean work are in [the Palomar comparison](palomar.md). The analytic and logical claims, including elementary steps and changes in numerical bounds, are checked in [the application record](APPLICATIONS.md). Computations, negative controls and reproduction are in [the computation guide](COMPUTATIONS.md). The [reader's guide](README.md) records findings and earlier work. All claims are at paper-proof level. This directory contains the source, notes and supplemental checks for distribution in `research/goldbach-isigma1/extras/protocol-grid/`. The [local manifest](files.sha256) fixes the versions.

