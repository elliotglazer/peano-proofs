# Polynomial density Hales–Jewett and an explicit binary bound

R43 · 17 December 2026 UTC · [Paper](../../../releases/v1.39.0/density.pdf) · [Source](../../../releases/v1.39.0/density.tex) · [Applications](../../../verification/density.md) · [Research](RESEARCH.md) · [Findings](FINDINGS.md)

This agreement covers the integrated paper in v1.39.0 of the Peano Proofs project. The [publication record](../../../verification/public/README.md) identifies the reading copies, evidence and earlier sources. The [project agreement](../../../PROJECT.md) and [Protocol A, edition 2, amended 16 December](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) govern the review. The requested standard is a paper proof with tracked author verification. The review does not include certification of a formal PA derivation.

## D43-T1. The finite assertion

Let $d,m,K,M\ge1$, let each $D_j$ be a nonempty finite alphabet, and take rational $0<\delta\le1$. All of these are number inputs in one PA sentence. List letters by number, addresses by length and lexicographic order, and a family by its membership bits. Tuples are ordered, with repetitions. Density is normalized counting measure in $\prod_{j=1}^d D_j^{[n]^j}$.

Find $v$ such that for every $n\ge v$ and every family of density at least $\delta$ there are successive nonempty sets $B_1<\cdots<B_m$ with each size at least $K$ and divisible by $M$, total size at most $v$, and one assignment on all tuples touching the complement of the union. Every choice of template letters on the block indices, with this assignment outside, must belong to the family. The fixed exterior includes mixed tuples with an outside entry. Also allow one independent letter per orbit for a supplied permutation group at each length. The output bound can be computed by testing finite dimensions successively and using a fiber to pass to all larger dimensions.

Give explicit positive frequency under the specified size law and the finite recurrence conclusion for rational finite probability spaces. At distinct addresses require commuting measure-preserving maps. No commutation assumption between choices at a single address is needed. Include the prior binary, four-filling and arbitrary quadratic assertions with their actual sampling conventions.

## D43-T2. Polynomial recurrence

For $d,k\ge0$ and rational $\delta$ as above, obtain $H(d,k,\delta)$ before the finite abelian group and its $kd$ coefficients are given. Every set of density at least $\delta$ must contain $x$ and $x+\sum_{j=1}^d h^j g_{ij}$ for all $1\le i\le k$ at one $1\le h\le H$. Zero coefficients, torsion and repeated values are permitted. In integer boxes the side threshold can depend on the polynomials. Allow the distinctness condition for distinct polynomials and the multivariable substitution of §85. The positive lower mean for a stationary law is a separate consequence using finite joint distributions.

## D43-T3. Quantitative binary assertion

There are two probability spaces. In an ordered matrix all $N^2$ bits are independent. In a symmetric matrix use $N(N+1)/2$ independent bits, including the diagonal. For both, take $p=\lceil1/\delta\rceil$, $h=M\lceil K_0/M\rceil$ for integers $K_0,M\ge1$ and $B=2^{40}$. Set

$$
 V(\delta,M,K_0)=R_{514}(2^{64B}+2p+h+20B+100).
$$

Here $R_j(s)$ is the least $N$ such that every coloring of the $j$-subsets of $\{1,\ldots,N\}$ by nonnegative integers strictly below each respective minimum has an $s$-subset on which colors depend only on the minimum. For every $N\ge V$, at density at least $\delta$ require a nonempty $I$ with $K_0\le |I|\le V$, $M\mid |I|$, and both fillings of $I^2$ at fixed exterior. Include existence of the indicated integer in PA, and the two extensions of §90. The arity stays fixed in the totality argument. The estimate concerns the binary square. The higher-degree theorem has a numerical search for a bound, without this fixed-arity estimate.

## D43-T4. Projection complexity

Use the cylinder presentation of a translation-invariant binary law on $\mathbb Z^r$ and fast $L^2$ names with supplied bounds. Prove the uniform upper bound of two jumps relative to the presentation, including the stated invariant kernels under the explicit condition $K(A,D,V)$. Give a computable law on $\mathbb Z$ for which projecting the origin bit at word $(1,1)$ computes $0''$. This is a computability statement in the arithmetical comprehension argument. It imposes no lower bound on the strength of a finite recurrence proof.

## Evidence and limits

The [inventory](../../../verification/density.md) specifies which statements replace earlier ones and how they use the component arguments. All required arguments are to be given in the paper. Prior proposals supply methods and historical attributions. No unpublished assertion, computed instance, or unexamined claim of PA provability can serve as an axiom. The [computations](../../../verification/r43/README.md) test representations and examples. No run expands the Ramsey number. The earlier estimates on sharp counts, phase tests, boundary gaps and fourth moments and the separate cyclic-ring problem retain their own papers and verification scopes.
