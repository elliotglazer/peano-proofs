# Induction in five arithmetic arguments

**Internal research, 19 December 2026.** These studies examine whether the conclusions of the indicated PA arguments admit a single proof using induction for $\Sigma_1$ formulas. An upper bound on the complexity of running an algorithm does not, by itself, give the corresponding upper bound on the induction used to prove it correct.

[Claim and source inventory](INVENTORY.md) · [Findings](FINDINGS.md) · [Original studies and subsequent research](RESEARCH.md) · [Verification standard](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md)

## Statements

**F. Fermat's Last Theorem.** For all positive integers $x,y,z$ and all $m\ge3$, $x^m+y^m\ne z^m$. A fixed proof of all cases in one standard finite box can be described by a generator. The mathematical argument for its success, the standard bound on the box and the uniform reduction of every larger case are all required.

**Z. Odd zeta values and $\pi$.** Uniformly in $k\ge0$ and a nonzero polynomial with integer coefficients in $k+1$ variables, prove nonvanishing at $(\pi,\zeta(3),\ldots,\zeta(2k+1))$ by the explicit finite-precision formulation of [the study](odd-zeta/FEASIBILITY.md). Include normalization of coefficient lists and the dependence on dimension, degree and height. Record any change in the proposed modulus separately.

**G. Prime gaps.** For each $b$ find primes $b<p<q\le p+156$ with no prime strictly between them. The numerical inequality used is the 256-frequency one. A weaker bound or a proof of a different distribution theorem does not suffice.

**V. The truncated Vojta inequality.** With the input conventions and promises of [Theorem 1.1](../../releases/vojta-v1.0.0/vojta.tex#L133-L198), produce a proper closed exceptional set and the prescribed height bound, uniformly in the presentation, base field, positive rational error and degree bound. Use the witnessed contacts, including the prescribed-constant clause in positive dimension. Geometric promises are not extra algorithm inputs.

**P. PL Poincaré.** For every $d\ne4$, each coded simplicial complex with a passing certificate $C_d(K,w)$ has a finite legal trace $M_d(K,r)$ to the boundary of the standard simplex. Dimension is a variable. The [extended project](pl/PROJECT.md) also asks for a certified complex in dimension four with no successful trace.

## Review and publication

The fifth project includes the negative combinatorial assertion in dimension four and retains the original feasibility study for the other dimensions. The brief defines the problems. The proofs and review status are given in the [paper index](README.md). Unrestricted Schanuel is outside this programme. The [research guide](RESEARCH.md) identifies input versions and original mathematical notes. Numerical checks are to be identified as essential or illustrative. When a proof uses a generator for a large finite calculation, the fixed instance and proof of termination and correctness must be given. No external soundness principle is assumed.

A working revision preserves studies, proof sections, source checks and objections. A completed paper receives a full TeX and PDF edition, a final application and computation record, a cumulative research handoff, an author check after the last repair and a fresh version tag. Earlier release claims and tags remain unchanged.
