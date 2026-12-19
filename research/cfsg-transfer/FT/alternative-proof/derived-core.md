# The derived group and the elementary Hall core for types III and IV

This note supplies the conclusions of the [second derived subgroup theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L457-L464) and the [elementary chief kernel theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L332-L350), given the local inputs below. It replaces the passage through general proper coherent families, including the coherence extension over nilpotent layers in [MathComp PF11, lines 207–276](https://github.com/math-comp/odd-order/blob/8237e74c6f22ecde1f6b0f07350d0d30d0e03169/theories/PFsection11.v#L207-L276).

## 1. Inputs

Use the hypotheses of [the three-character calculation](three-characters.md), with \(p=|B|\) prime, \(e=|A|\), \(K=M'\), and the opposite-side hypotheses in [Coherence, §1](../coherence/README.md). In particular let \(\tau\) be the prescribed packet extension. The application is to **either type III or type IV** with an arbitrary witnessed configuration for \(M\). Only one further list of local properties of \(M\) is needed. Put
\[
  P=\operatorname{hallCore}(M),\quad K=P\rtimes U,\quad
  C=C_U(P),\quad F=P\times C,\quad u=|U:C|.
\]
Here \(P\) is a nilpotent normal Hall subgroup of \(M\), \(U\ne1\) is nilpotent and normalized by \(A\), \(B\le P\), \(K'\le F\), and \(u>1\). In particular the quotient \(U/C\) is abelian. We allow \(U\) to be nonabelian.

These properties follow directly from the [witness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean#L37-L60) and the [local types](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean#L133-L187). Indeed the [Hall core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/NormalSylowHallCore.lean#L17-L41) is the direct product of the normal Sylows. A type III or IV configuration has nontrivial inner complement, and its order \(|K:P|\) is independent of the witness. The Fitting subgroup equals \(P C_M(P)\) and lies in \(K\) by the witness. This is \(P\times C\) since an element \(xv\) of \(K\), \(x\in P,v\in U\), centralizing \(P\) induces cancelling automorphisms of coprime orders from \(x,v\). If \(U=C\), then \(K=P\times U\) would be a nilpotent normal Hall subgroup of \(M\), hence contained in \(P\), a contradiction.

The action of \(A\) on \(U^\#\) is free since \(C_K(a)=B\le P\) for \(1\ne a\in A\). It remains free on \((U/C)^\#\) by coprime lifting, so \(u\ge2e+1\) and \(u\equiv1\bmod e\).

## 2. Constructing the required local character of degree \(u\)

For each prime \(r\) of \(P\) take its Sylow subgroup \(P_r\), and set
\[
                  V_r=P_r/(P_r'P_r^r).
\]
The action of \(U/C\) on the collection of \(V_r\) is faithful. Indeed, if \(v\in U\) acts trivially on \(V_r\), coprime fixed-point lifting gives \(P_r=C_{P_r}(v)P_r'P_r^r\). A proper subgroup of a finite \(r\)-group lies in a subgroup of index \(r\), which contains \(P_r'P_r^r\), so \(v\) centralizes \(P_r\). Thus at least one \(V_r\) has nontrivial action.

Split the commuting actions of \(U/C\) over a finite extension in characteristic \(r\). The operators are semisimple since \(r\nmid u\). Each nontrivial weight has a free \(A\)-orbit, since an invariant weight for \(1\ne a\in A\) would kill \([U/C,a]=U/C\). In the sum of the spaces of an orbit, the dimension of the \(A\)-fixed space is the multiplicity of one weight. Indeed a fixed vector has a freely chosen component in one space and the translates of that component in all the others. The fixed dimension is unchanged under scalar extension, by row reduction. On the other hand the fixed space of \(A\) on \(V_r\) is the image of \(B\cap P_r\) by coprime lifting. Hence only \(r=p\) can have a nontrivial action, and its moving space
\[
                        V=[V_p,U]
\]
has exactly one orbit of \(e\) weight lines of multiplicity one. This makes \(V\) irreducible for \(U\rtimes A\), since even after extension a submodule must be a sum of whole weight lines. It is faithful for \(U/C\). Averaging over \(U/C\) splits \(V_p=V\oplus C_{V_p}(U)\), with no nonzero \(A\)-fixed vector on the second summand. The image of \(B\) is therefore the fixed line in \(V\).

Choose an \(A\)-fixed functional on \(V\) nonzero on this line by averaging any such functional over \(A\). Extend by zero on the complementary summand, exponentiate by a primitive \(p\)-th root, and inflate to a linear character \(\lambda\) of \(P\) trivial on all other Sylows. The stabilizer of \(\lambda\) in \(U\) is \(C\). Indeed its image in \(U/C\) is \(A\)-invariant and normal in the abelian quotient, so it fixes the whole span of the translates of the functional. This is the dual of \(V\) by irreducibility, and that action is faithful. Write \(\lambda|_B=b_j\), \(j\ne0\).

Extend \(\lambda\) trivially across \(C\rtimes A\) and induce to \(M\) from \(F\rtimes A\). The resulting \(\psi\) is irreducible of degree \(u\). In fact its restriction to \(K\) is the induction from \(F\) of \(\lambda\times1_C\), irreducible by the stabilizer calculation. The unique returning coset for \(ba\in BA^\#\) in the induction to \(M\) is the identity coset, by freeness on \(U/C\), so \(\psi(ba)=b_j(b)\). This is precisely the signed character needed in [the local congruence](three-characters.md), with \(D=u\). To see uniqueness, a different signed irreducible with the same values would have the same difference upon twisting by a generator of the dual of \(A\). Their difference would be invariant under twisting. Two distinct signed units cannot give such a difference on a twisting cycle of length \(e\ge3\). The argument proves (4) of that note for the function \(Y\) used below directly as well.

## 3. Too many linear characters would give the forbidden coefficient

Let \(\rho=\operatorname{Ind}_K^M1\), \(\mu=\operatorname{Ind}_K^M(\psi|_K)\), and \(Y=\tau(\mu-u\rho)\). Choose one representative of each \(A\)-orbit of nonprincipal linear characters of \(K\), and let \(\zeta_l\) denote their respective inductions to \(M\). The \(\zeta_l\) are irreducibles **of \(M\)**. By contrast, all signed units \(\chi_l\) below are signed irreducibles **of \(G\)**. Put
\[
  m=(|K:K'|-1)/e,\qquad H_l=\tau(\zeta_l-\rho),\qquad
  l^* \text{ the index of }\bar\zeta_l .
\]
The fixed-free action on the nonprincipal linear characters proves that \(m\) is the number of indices. The indices form distinct dual pairs. Direct calculation by isometry gives
\[
 \begin{aligned}
 [H_l,H_b]&=e+[l=b],& [H_l,1]&=-1,\\
 [Y,H_l]&=eu,& \|Y-uH_l\|^2&=e+u^2.                           \tag{1}
 \end{aligned}
\]

Suppose \(K'<F\). The action of \(A\) on \((F/K')^\#\) is free by coprime lifting and \(C_K(a)=B\le K'\). Consequently
\[
         |F:K'|\ge2e+1,\qquad
         m\ge2u+(u-1)/e\ge2u+2.                                 \tag{2}
\]

We first orient the linear characters. Each \(H_l-H_{l^*}\) is an anti-invariant integral vector of squared norm two, supported in the irreducible basis on one dual pair outside the array, by (5) of [the three-character calculation](three-characters.md). Different dual pairs of indices give disjoint pairs of irreducibles by (1). For \(b\notin\{l,l^*\}\), \(H_l-H_b\) has squared norm 2 and inner products \(1,-1\) with the two respective dual differences. It has exactly one signed unit on each pair. Its signed unit on the pair of \(l\) is independent of \(b\), since any difference \(H_b-H_c\) with both indices outside the pair of \(l\) is supported on their own pairs. Call that unit \(\chi_l\). Conjugation gives \(\chi_{l^*}=\bar\chi_l\), and there are at least two pairs by (2). Subtracting differences via any third index when the first two are dual shows
\[
         H_l=\chi_l-\Xi,\qquad
         \bar\Xi=\Xi,\quad [\Xi,1]=1,\quad [\Xi,\chi_l]=t
\]
with a common integer \(t\), since \(\|H_l\|^2=e+1\) for every \(l\). Thus
\[
                1+m t^2\le\|\Xi\|^2=e+2t .
\]
The lower bound (2) forces \(t=0\).

The value \(x=[Y,\chi_l]\) is independent of \(l\) by (1). It is a multiple of \(e\) by (4) of [the three-character calculation](three-characters.md), since the \(\chi_l\) are outside the array. Project \(Y-uH_l\) on all \(m\) units \(\chi_b\). Its coefficients there are \(x-u[l=b]\). Therefore
\[
                 m x^2-2u x\le e .
\]
For \(x\ne0\) the left side is at least \(e(me-2u)>e\) by (2). Thus \(x=0\), giving
\[
                  [\tau(\mu-u\zeta_l),\chi_l]=-u .                 \tag{3}
\]
This contradicts the [strict coefficient bound](../Noncoherence.md).

One may also close the argument directly using just the three-character theorem. Set \(\Psi=Y+u\Xi\). Equations (1) and \(x=t=0\) give \([Y,\Xi]=-eu\), \(\|\Psi\|^2=e\), and \([\Psi,\chi_l]=0\) for all \(l\). Mapping \((\zeta_l,\bar\zeta_l,\mu)\) to \((\chi_l,\bar\chi_l,\Psi)\) gives an additive isometry. Its agreement on the degree-zero kernel follows from cancellation of the common \(\Xi\) in the two generators \(\zeta_l-\bar\zeta_l,\mu-u\zeta_l\). The free-partner contradiction is now [§4 there](three-characters.md). The nonfree-partner contradiction is [Coherence, §4](../coherence/README.md), which uses only the resulting two supported vectors \(\chi_l-\bar\chi_l\) and \(C_j-u\chi_l\).

This proves \(M''=K'=F\). Projecting to \(U\) gives \(C=U'\).

## 4. Removing the Frattini subgroup

The equality \(K'=F\) implies \(P=[P,U]\). Indeed \(K'\) is the product of \(P'[P,U]\) with \(U'\), so \(P=P'[P,U]\), and the nilpotent quotient \(P/[P,U]\) is perfect. Thus \(V_r=[V_r,U]\) for all \(r\). Section 2 now leaves only \(r=p\), and \(V_p=V\) of dimension \(e\).

Write \(J=P'P^p\). We know \(B\cap J=1\) since \(B\) maps onto a line in \(V\). Suppose \(J\ne1\) and consider the nonzero elementary abelian section
\[
                    Z=J/([J,P]J^p).
\]
It is nonzero since \([J,P]<J\) by nilpotence and a nontrivial abelian \(p\)-group has a nonzero quotient of exponent \(p\). It has no nonzero \(A\)-fixed vector by coprime lifting, so all \(U/C\)-weights on it must be trivial by the free-orbit calculation in §2. On the other hand \(Z\) is generated by the two equivariant maps
\[
                    V\longrightarrow Z,\quad
                    V\wedge V\longrightarrow Z
\]
given by \(p\)-th power and commutation. Indeed modulo \([J,P]J^p\) the image of \(J\) is central of exponent \(p\), and the class-two power formula loses its commutator term because \(p\) is odd. Both maps are therefore well defined and linear. The weights on \(V\) are nontrivial and a single odd orbit. No weight is the inverse of another, since an element taking a nontrivial odd-order weight to its inverse would have even order on that orbit. Hence neither \(V\) nor its exterior square contains the trivial weight, a contradiction.

We conclude that \(P\) is elementary abelian of order \(p^e\), with \(C_P(U)=1\). As \(P=V\) is irreducible under \(U\rtimes A\), every proper \(M\)-invariant subgroup of \(P\) is trivial. Together with \(C=U'\) and \(U/C\ne1\) this gives all the conclusions claimed.

## 5. Scope and finite reasoning

The proof applies to both III and IV before deciding whether IV survives. It establishes no cyclicity of \(U\), and it does not require it. It also proves no general index bound for arbitrary coherent families. In type V the inner group \(U\) is trivial, so §2 has no moving module and the statement of this note does not apply.

The argument treats one finite list of modules, one fixed orbit of weights, and the \(m\le |K|\) linear orbits. A common finite splitting extension for the action of \(U/C\) on an \(r\)-section can be taken of degree at most \(u\), since \(r\) is a unit modulo \(u\) and some positive power with exponent at most \(u\) is 1 there. All fixed dimensions can be checked by linear equations. The \(e\) weight spaces are permuted cyclically and the sum over translates is explicit. The orientation in §3 chooses an index outside each pair and one signed coordinate of its difference. Norms and coefficient checks use at most \(|G|\) integral coordinates per vector. Quotients, commutators and powers in §4 concern subgroups of the original table, and the nonzero last commutator used in the nilpotence argument is found within \(|P|\) steps because each strict step lowers order. Existence of each checked prefix of these finite lists with its arithmetic traces is an existential-induction invariant in \(I\Sigma_1\). This application needs the ordinary character, finite-field, coprime-lifting, packet and compatible-partner results separately, as specified in §1.
