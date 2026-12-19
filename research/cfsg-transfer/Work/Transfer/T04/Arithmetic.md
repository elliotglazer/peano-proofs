# Comparing the coefficient choices

The following strengthens the coefficient comparisons used in [§8](section.tex) at `e7840896e74c6f10bdbd4f6178fe159bfa8a225e`. In particular one can preserve the **same ordinary labels** when comparing the block and defect conclusions for different primes above $p$. For modular labels this requires care. The example below shows the limitation. Source paths refer to `CFSG/` at AxiomMath/CFSG `a41915e0ff87cecea74bdae2913db9b498a39c90`.

## Simultaneous ordinary extensions without choosing roots

At [T04 §5.4](../T04.md) the central product has index at most two. More generally let $K\triangleleft I$, $I/K=\langle xK\rangle$ cyclic of order $s$, and let $\rho$ on $V$ be an $I$-invariant irreducible $K$-type. Use the common $E=\mathbb Q(\zeta_N)$, $N$ four times a multiple of all group orders in the comparison. By [I.3.25–26](../../../OddOrder/03-characters.tex#L1509-L1616) every ordinary type in both groups is realized and split here. Take $V$ with its prescribed $E$-matrices.

Choose a nonzero solution over $E$ to $T\rho(k)=\rho(xkx^{-1})T$. It is invertible. On $U=E[I]\otimes_{E[K]}V$ put
$$
             A(g\otimes v)=gx\otimes T^{-1}v .
$$
The equation for $T$ gives precisely the balance relation at $gk\otimes v$. The map commutes with $I$ and its first $s$ powers starting at the identity are independent by the distinct cosets on $1\otimes V$. They span $\operatorname{End}_I(U)$ since on restriction $U$ has $s$ copies of $V$, so adjunction gives dimension $s$. Thus this algebra is commutative. Its split matrix decomposition forces exactly $s$ distinct constituents with multiplicity one. Each restricts to exactly one copy of $V$ by adjunction and the total count. Transport any one back along its $K$-intertwiner. This extends the **given matrices** on $V$. In particular the scalar correction to $T$ in [CT-04](../../../Transfer/Characters.md#L339-L351) already exists in $E$.

For all such requests on listed sections, form the restriction matrices from the common ordinary lists and select the intertwiners by linear systems. No successive root choices are necessary. If requests are conjugates, carry one selection by conjugation when the transported answer is wanted. Invariance of a particular extension under an additional stabilizer would require a separate argument. The degree comparison at `GH74/GLS/Stage4/Q3n/MainSplit` 91–126 needs only the multiplicities. The three local blocks in [T04 §§5.2–3](../T04.md) come from a single normalizer orbit, retaining the given action on the four-group.

## What is independent of the prime

Write $A_N=\mathbb Z[\zeta_N]$, $N=p^a m$, $p\nmid m$. Embed the finite residue fields being compared into one finite field by [I.3.5](../../../OddOrder/03-characters.tex#L417-L500), splitting the minimal polynomials of multiplicative generators and $X^m-1$. To respect an already embedded base, take the minimal polynomial over that base and keep its embedding when adjoining a root. The possible reductions of $\zeta_N$ are exactly the primitive $m$-th roots, by
$$
 \Phi_N(X)\bmod p=(\Phi_m(X)\bmod p)^{\varphi(p^a)}
$$
and separability of $X^m-1$. This includes $m=1$. If $L\mid N$ and a single reduction on $A_L$ is prescribed, the primitive $m$-th roots map onto the primitive $L_{p'}$-th roots by raising to $N/L$, where $L_{p'}$ is the prime-to-$p$ part of $L$. Indeed if $c$ generates the group of $m$-th roots then $c^{N/L}$ generates the latter, and units modulo $m$ map onto units modulo $L_{p'}$ by CRT. Choose the root once at the top. All subgroup comparisons then use its restrictions.

For two reductions $\epsilon,\epsilon'$ of $A_N$ in the comparison field, take a unit $u$ modulo $N$ with $\epsilon'(\zeta_N)=\epsilon(\zeta_N)^u$, again by CRT. Thus $\epsilon'=\epsilon\sigma_u$, where $\sigma_u$ is substitution of $\zeta_N^u$. This identity holds on the entire local domain of $\epsilon'$ since $\sigma_u$ carries it isomorphically onto that of $\epsilon$. For **any** subset $B$ of ordinary rows write $e_B[g]$ for its projector coefficient. Directly by finite-order eigenvalues,
$$
 \sigma_u(e_B[g])=e_B[g^u],\qquad
 \sigma_u(\omega_\chi(Y^+))=\omega_\chi((Y^u)^+) .
$$
Here $Y$ is a conjugacy class and $Y^u$ denotes its power image. The second equality uses $C_X(y)=C_X(y^u)$ and division by $\chi(1)$ in characteristic zero. Hence the first identity preserves admissibility of the **whole mask** and the second preserves the least class defect with the very same marked defect subgroup. Moreover powering permutes the local classes and carries $Y\cap C_X(P)$ onto $Y^u\cap C_X(P)$. It thus permutes the tests for Brauer correspondence in [T04 §4](../T04.md) with both ordinary labels fixed.

This applies to `CharacterTheory/Blocks/Defs` 61–97, `CharacterTheory/BrauerThirdMainTheorem/DefectDefinitions` 10–26 and the full conclusion `GH74/GLS/Stage4/Q3n/Leaves` 19–29. In particular separate local proofs of these assertions can be compared at one prime without amalgamating unrelated prescribed residue maps. For coefficients tested at one prime, [III.1.1](../../../RankTwo/01-isolation.tex#L65-L118) gives the finite divisions. A failed division for a nonmember puts its inverse in the maximal ideal, so a proposed expression for the element as a local fraction at a compatible prime upstairs would make a nonunit invertible. This proves contraction even when $p\mid N$.

## Which labels require a fixed reduction

For $X=\mathrm{SL}_2(7)$ take $p=7$ and $N=4|X|=1344$. Compare $\epsilon$ with $\epsilon\sigma_5$. On the natural module a generator of the norm-one torus of order eight has reciprocal primitive eighth roots as eigenvalues. Its lifted Brauer trace changes from $\xi+\xi^{-1}$ to $\xi^5+\xi^{-5}=-(\xi+\xi^{-1})$, since $5^{-1}=5\bmod 8$. These differ, as the square of the first is two.

There is no second absolutely simple label of degree two to which to transfer this change. Indeed the symmetric powers of degrees zero through six are simple. For a nonzero homogeneous polynomial extract the leading coefficient under $Y\mapsto Y+tX$ by interpolation at all seven $t$, obtaining a nonzero multiple of $X^i$ in degree $i$. The opposite translations recover all monomials since the binomial coefficients are nonzero. The seven dimensions are distinct. There are seven $7$-regular classes, the two scalars and one class for each trace other than $\pm2$, by the surjective determinant on the split and nonsplit torus centralizers in $\mathrm{GL}_2(7)$. Independence of the traces of absolutely simple modules on regular classes by [FM-06](../../../Transfer/Fields.md#L178-L190) proves exhaustion. Thus even when the ordinary block tests agree, one cannot keep a prescribed lift of every modular trace by simply permuting the simple labels.

In [§8, the real odd-degree argument](section.tex#L224-L239) only one reduction is used, including on the block idempotent. One also obtains equality of the integer multiplicities. On the orbit basis of least determinant valuation reduce the original representation $W$ and its inverse transpose. Their generic determinant polynomials
$$
      \det\bigl(TI-\sum_{g\in X} X_g W(g)\bigr)
$$
agree before reduction by ordinary self-duality, hence coefficientwise afterwards. List the distinct simple types in the two splitting flags, including their duals. For each simple $S$ choose a group algebra element acting by one on $S$ and zero on all other listed types. Substitution of its coefficients for the $X_g$ gives the exponent of $T-1$ as the **integer** $[\overline W:S]\dim S$ on reduction ([FM-02](../../../Transfer/Fields.md#L75-L98)). Thus dual multiplicities agree even integrally, which suffices for the parity argument. The reduced idempotent acts on the trivial subquotient by its augmentation. Neither a fixed vector in the whole reduction nor a perfect pairing on the chosen lattice is needed.

All these choices can be made on a single finite list. After selecting the conductor, compute ordinary realizations first, then choose lattice bases by comparing determinant ratios in the local ring, then apply I.3.5 once to the resulting finite residue matrices and regular modules. Extension of a split flag retains its simple factors. Comparisons in other characteristics use separate tables. For isolated involutions [III.1.16](../../../RankTwo/01-isolation.tex#L795-L965) gives the odd core and the product equality directly. Its induction at lines 952–965 reselects characters inside each section, without transporting a block through an arbitrary quotient. It applies afresh to the larger automorphism group in `s10:quat`. No completed coefficient ring or further classification hypothesis is involved.
