# 314. Cyclic length and chromatic fixed-point loss in arithmetic

For a prime $p$, a finite $p$-group $G$ and $H\le G$, write $d_H=\ell(G,H)$ for the shortest length of a chain
$$
 H=H_0\trianglelefteq H_1\trianglelefteq\cdots\trianglelefteq H_d=G
$$
with cyclic successive quotients. The empty chain has length zero. The steps need only be normal in the next subgroup.

**Theorem.** Uniformly in $p,G,H$ and $n\ge0$, the least nonnegative integer $r$ for which every finite pointed $G$-complex $Z$ satisfies
$$
 \widetilde K(n+r)_*(Z^H)=0
 \quad\Longrightarrow\quad
 \widetilde K(n)_*(Z^G)=0
 \tag{1}
$$
is $d_H$. Here $K(0)=H\mathbb Q$ and the positive tests are Morava $K$-theories at $p$. In fact a single finite pointed $G$-complex, depending on $p,G,n$, can simultaneously have
$$
 \operatorname{type}(\Sigma^\infty Z^H)=n+d_H
 \qquad\text{for every subgroup }H\le G .
 \tag{2}
$$
Type $h$ means all lower tests vanish and test $h$ is nonzero. Thus (2) supplies all the counterexamples to smaller proposed losses. The convention includes height zero and the trivial group.

For example, a cyclic group of order $p^2$ loses one height from the trivial subgroup. The elementary abelian group of the same order loses two. Both admit a chain with two order-$p$ factors, but only the first group admits a single cyclic step.

The simultaneous assertion also handles nonnormal subgroups, where the lengths need not decrease under inclusion. Let $G$ be the dihedral group of order $16$ with rotation $r$ of order eight and reflection $s$. The cyclic rotation subgroup gives $d_1=2$ since $G$ is noncyclic. But $d_{\langle s\rangle}=3$. Indeed the first strict step must lie in the normalizer $\langle r^4,s\rangle$, so must equal it. This subgroup is not normal in $G$, as conjugating $s$ by $r$ gives $r^2s$. Inserting $\langle r^2,s\rangle$ gives three index-two steps. Thus (2) gives a complex whose underlying type is $n+2$ and whose reflection-fixed type is $n+3$.

This is an **informal proof of PA provability** for the arithmetic version below. It follows the problem and parts of the argument in [*Cyclic Length and Chromatic Fixed-Point Loss*](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build). The changes needed for arithmetic include a finite test for Morava acyclicity, a proof of the nilpotence input, a finite replacement for the profinite group argument and a construction of sharpness witnesses by taking a cone at a finite stage. The argument is subject to mathematical review. There is no machine-checked derivation or practical size estimate for the witnesses.

## The PA sentence

Use group tables, subgroup masks and finite pointed simplicial complexes with vertex permutations. After subdivision, taking a fixed complex is a finite operation. For a finite based complex $Y$, let $V(p,i,Y,b,w)$ be the finite computation check of M.6. The bit $b$ is 0 for vanishing and 1 for nonvanishing. Include the entire successful computation history $w$. In particular a witness for a vanishing answer records the successive basis and attaching-vector comparisons.

The arithmetic conclusions are the conjunction of the following assertions over the indicated valid numerical inputs.

1. For every $p,i,Y$ some $b\in\{0,1\}$ and $w$ pass $V$. Any two accepting histories give the same bit.
2. For every $p,G,H,n,Z$ there are no $w,w'$ passing
   $V(p,n+d_H,Z^H,0,w)$ and $V(p,n,Z^G,1,w')$.
3. For every $p,G,n$ there are $Z$ and a single list of successful checks, for all $H\le G$ and $0\le i\le n+d_H$, with bit one exactly at $i=n+d_H$ for that $H$.

Here $d_H$ is computed by bounded search as in M.1. With the trace included, $V$ is primitive recursive. A universal exclusion and the uniqueness assertion can be combined with the two totality claims in a single $\Pi^0_2$ sentence. The exercise of writing down a verifier by itself would leave both the existence and the exclusion assertions to prove.

The tests have the usual meaning by M.3–M.6. M.1 also relates (1) to the genuine finite-spectrum formulation with geometric fixed points $\Phi^H$. A finite representation suspension changes degrees at each subgroup and preserves vanishing. Clearing a denominator prime to $p$ and taking the cone of the complementary multiple of a witnessed idempotent preserves the support of the retract at all subgroups. Thus the conversion works for (2) as well. G.12 gives the corresponding criterion for inclusions of the vanishing ideals for arbitrary finite groups.

## Proof and reading order

The four parts below constitute the proof. References such as G.4 are sections, while (G4) is an equation. Two uses of $Q_h$ are local to different parts. In M, L and H it is the field quotient of (M2). In T, C and G it is the finite localization of the sphere in (T1).

| Part | What is proved |
| --- | --- |
| [I. Finite tests and cyclic groups](314/tests.md) | M.1–M.6 give the coding, the stable comparisons, the coefficient calculation and the terminating test. M.7 proves (1) at $r=d_H$. L.1–L.4 construct finite complexes with the required cyclic and elementary abelian failures. |
| [II. Smash nilpotence and finite tensor ideals](314/nilpotence.md) | D.1 sets the conventions. B proves the Bott and configuration comparisons. D.2–D.10 prove smash nilpotence for a finite-source map killed by complex cobordism. H passes to fields, generates finite tensor ideals by finite derivations, and constructs maps with prescribed behavior on the fields. |
| [III. Finite layers and characters](314/layers.md) | T constructs the layers, proves the finite-probe norm equivalence and gives the torsion descent. C proves the character implication (R) and rank subtraction (A) by finite group calculations. |
| [IV. Sharpness by finite witnesses](314/gluing.md) | G.1–G.6 turn (R) into the higher-height obstruction. G.7–G.10 lift maps across one subgroup class at a time. G.11 constructs the witnesses and proves (2). G.12 treats general finite groups. |

The shared foundations are [the ordinary stable calculus and coefficient calculation in §§2, 3 and 5 of the Smith–Toda proof](308-smith-toda.md) and [the elementary Hurewicz comparison in §1 of the Curtis proof](316-curtis.md). Only the ordinary, single-prime and integral constructions there enter. In particular no assertion about existence of Smith–Toda complexes, the Curtis image, large primes, or the Kervaire cutoff is needed.

### How the bounds meet

**Upper bound.** In the cyclic step, a power of an Euler class kills the cohomology of the fixed complex over *every* finite lens stage. Its exponent comes from the number of proper orbit cells. If the next lower test on the fixed complex were nonzero, the coefficient reduction would give (M10) over a discrete valuation ring. M.7 exhibits a single truncation that violates it. Successive cyclic steps give assertion 2. Nesting in (M6) also proves (1) for every larger loss.

**Sharpness.** At height $l$ the full Burnside mark of a finite $p$-group $A$ can survive rationally in the layer cochains only if $\ell(A,1)\le l$. In C the size of a family of finite group tests is determined before choosing an extension maximizing a sum of character counts. The congruences force a long cyclic quotient. Shrinking its action and remembering one more cyclic factor consumes one of at most $l$ steps. The proof allows nonsplit cyclic extensions.

To test height $k>0$, append $(C_{p^r})^k$ with $r=1+l\log_p|A|$. Rank subtraction gives nonoccurrence of the product when $l<k+\ell(A,1)$. The two traces in (G7)–(G8) give a single nonzero integer killing the weak unit on all finite probes. T.7 removes this integer. G.3 then applies nilpotence to one map of **finite ordinary spectra**. The resulting map uses the fiber of a coevaluation in place of a periodic self-map. Finite fracture yields (G11).

Suppose $m<n+\ell(G,H)$. In G.11 the induction on $m$ first takes a finite smash of witnesses from lower heights. The obstruction just proved permits a map on this smash with geometric value the localization unit at $H$ and zero at $G$ when $n\le m$. The comparison square (G19) requires equality only after taking a suitable positive power of the earlier map. Its prescribed geometric values survive taking that power. The finite-stage cone therefore vanishes at $(H,m)$ and survives at $(G,n)$. When $m<n$, inflation of an ordinary object of type $m+1$ suffices.

For each proper $H$ take this witness at $m=n+d_H-1$, smash the answers together and include the inflation of a type-$n$ object. Homology at $(G,n)$ is still nonzero by the field product. Assertion 2 then forces nonvanishing at each $(H,n+d_H)$. The separate factors and nesting give all the lower vanishings. This is assertion 3.

## Uniformity and passage to PA

Work in $\mathsf{ACA}_0$. The cell labels, simplices, finite maps and homotopies in these calculations have number codes. The existence of a stable comparison from a finite cell object to a presented cellular union is witnessed on a finite part. The comparison may use later stages, and there is no assumption that a failed search for one particular comparison ever halts. M.6 searches jointly for the next vector and its witness. The field basis and exact sequences guarantee a successful search at each cell. The resulting invariant proves assertion 1.

The following points specify the induction and comprehension used when an index in this proof is itself an input.

* In B and D the sequence of spaces, bars, cones, Thom objects and maps is given by uniform constructions on labels. The induction on a degree or a filtration stage concerns finite chains and their witnessed comparisons. D.10 first descends on the James index by testing sphere representatives on a given telescope. It then descends on the unit stage with the assertion that **some** positive power has a witnessed null after unit insertion. H.1 has a similar descent from a finite cutoff fixed by the source and target cell bounds. A derivation of (H1) is a finite list of cone, tensor and retract operations.
* In T.1–T.3 use indices of programs relative to fixed arithmetic tables. Checking totality on labels and compatibility on finite tuples is arithmetic. Equality of classes uses an index for a path with given endpoints. There is no assumption that the programs can decide their own extensional equality. The group-order induction proves the norm assertion on finite probes. One arithmetic enlargement selects all the particular lifts for integration, including the connecting cylinders. A second selects the comparison paths for their fixed identities. Each enlargement works for all heights and groups together. Later integrations compose with these maps.
* In C, occurrence is a predicate on the restrictions of a specified integral mark. It asks whether for every exponent **some** finite restriction survives. Failure gives one exponent before the quantifier over restrictions. The square of a map which vanishes on every finite piece is zero in the instances used here, by the telescope argument in T.5. This yields actual zero before applying integration. C.2 is bounded maximization with this arithmetic predicate. C.4–C.7 then use finite tables, including finite truncations of the logarithm.
* In G.4 the coefficient families are programs on finite stages. The calculation of (G6) uses a finite list of monomials with a unique coefficient table at sufficiently large finite lens cutoffs on each probe. In (G10) the integer is independent of the finite piece of the classifying space. Its Euler exponent may depend on that piece. In (G18) a power and a single later coefficient piece are fixed **before** testing all finite Borel restrictions. The subgroup induction uses this arithmetic predicate, turning the weak vanishing into actual vanishing locally by squaring. The induction in G.11 asserts existence of a finite representative with specified geometric tests. Its step uses auxiliary cochains, while the assertion being iterated quantifies only over numbers.

Consequently the induction formulas do not quantify over arbitrary sets of diagrams, all elements of an inverse limit, or arbitrary subcategories. The final tests in assertions 1–3 contain only number quantifiers.

To conclude, every model of PA admits the expansion whose sets are those definable over the model with number parameters. Substituting definitions for the finitely many set parameters of an arithmetical formula verifies the comprehension axiom and the required induction there. Thus a PA countermodel to the displayed arithmetic conclusions would give an $\mathsf{ACA}_0$ countermodel, contradicting the proof. This is [arithmetical conservativity of $\mathsf{ACA}_0$ over PA](https://assets.cambridge.org/97805218/84396/excerpt/9780521884396_excerpt.pdf#page=8). It gives the single uniform PA assertion, with no fixed prime, order or height external to the sentence.
