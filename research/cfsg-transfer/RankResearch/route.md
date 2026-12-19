# From the Sylow shapes to the last two rank-two families

## Boundary and exact output

This is the proposed proof order for Volume IV, *Wreathed and semidihedral groups*. The results below are targets of the connected chapters. The cited working notes contain the paper arguments, with checks and changes of route identified below. Chapter labels are interface names. A label in this plan is not evidence that its chapter has passed review.

Start with a finite nonabelian simple group \(G\) in either of the last two cases of [the shapes theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/RankTwo/02-shapes.tex). Assume no classification of other simple sections of \(G\). Write \(m\ge4\) for a power of two. The cases are

* W, \(S=(C_m\times C_m)\rtimes\langle t\rangle\), with \(t\) interchanging the factors,
* SD, \(S=\langle x\rangle_{2m}\rtimes\langle y\rangle_2\), with \(x^y=x^{m-1}\).

Let \(z\) be the unique involution in \(Z(S)\). For an involution \(i\) write \(H_i=C_G(i)\), \(O_i=O_{2'}(H_i)\), and \(\pi_i\) for the quotient map. The final input to recognition is **either** the explicit 11-letter group in F10 **or**
\[
 H_z\simeq J_\delta/C_d,\qquad d\mid q-\delta,\quad d\ {\rm odd},\qquad
 [G:H_z]=q^2\Phi,\qquad \Phi=q^2+\delta q+1,                    \tag{1}
\]
where \(J_+=\mathrm{GL}_2(q)\), \(J_-=\mathrm{GU}_2(q)\) is the full isometry group, and \(C_d\) is scalar. The field \(q=p^f\) is odd. F19–21 deduce the exact isomorphism to \(\mathrm{PSL}_3(q)\) or \(\mathrm{PSU}_3(q)\) and then \(d=(3,q-\delta)\). The corresponding order is \(q^3(q^2-1)(q^3-\delta)/d\). F22 supplies the arithmetic catalogue index and the required finite witnesses. No scalar-index theorem is a premise of recognition.

### Sources carried into IV

* [Volume I](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/README.md) supplies finite tables and arithmetic, solvability of odd-order groups, transfer, coprime action, the Sylow and Hall tools, elementary replacement and the ordinary-character and finite-field conventions. All reductions of coefficients at an odd prime use the finite local-ring versions of the trace arguments.
* [Volume II](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R082/research/cfsg-transfer/Embedding/README.md) supplies strong embedding in the unitary action argument, in particular the conclusion about commuting involutions inside a Sylow subgroup. The characteristic-subgroup results there can be reused in F13 only in their stated prime range.
* [Volume III](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R083/research/cfsg-transfer/RankTwo/README.md) supplies the isolated-involution theorem, exclusion of rank one, the individual and simultaneous ordinary projections and their finite coefficient bounds, and **dihedral recognition including the four-group case**, with the automorphism and almost simple overgroup results actually used. See the original [rank-one](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/RankOne.md), [isolated involution](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md), [section averages](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SectionAverages.md), [dihedral structure](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralStructure.md) and [identification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralRecognition.md) notes. Merely knowing a catalogue tag for a dihedral simple section would not supply its involution centralizers, overgroups and field actions.

### Chapter order and writers

| Chapters | Responsibility | Main output |
|---|---|---|
| F1, F8, F16 | b1 | Fusion and quotient, removal of field factors, split covering and the prime-field case |
| F2, F3, F10 | b8 | Projections and extensions, common plane table, SD isometry, order induction and \(q=3\) |
| F4, F11, F18 | b5 | SD degrees and twist, one and two covers and \(q=5\), inverted and trivial cores |
| F5–7 | b7 | W ordinary rows, Fourier and Gram calculation, degrees, even values and twist |
| F9, F15 | b3 | W fixed spaces and inertia, SD transport and remaining prime bounds |
| F12, F17 | b6 | SD distinct fixed groups, propagation at the split defining prime |
| F13–14 | b2 | SD proper subgroup, replacement and rank tools, odd torus primes |
| F19–21 | b4 | Linear and unitary actions and exact recognition |
| F22 | parent | Arithmetic witnesses and closure of the induction |

The chain is F1 → F2 → F3 → (F4 and F5–7 independently) → F8. Both branches use the plane table and extension theorem in F3. W then uses F9 → (1). SD uses F10–18 → (1) or the native \(M_{11}\). F19–21 are independent recognition theorems under (1), hence can be used on a smaller group in F10's induction without a second induction. F22 combines the branches.

## F1–2. Common local and character inputs

### F1. Fusion, quotient and coordinates

Use [fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md), [centralizer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md) and the torus computations in [the model notes](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md) and [the W plane](w-local.md). The structural conclusions `f01:fusion`, `f01:quotient` and `f01:torus` must precede any assertion about the local odd core action.

1. All involutions are conjugate. The noncentral involutions of \(H_z\) form one \(H_z\)-class. Thus ordered pairs of distinct commuting involutions are conjugate. On \(E=\{1,i,j,l\}\), \(l=ij\), the normalizer induces \(S_3\). In W take \(E=\Omega_1(B)\) in the base \(B=C_m^2\). The permutations at \(B\) and the three axes, including their action on the elements of order exceeding two, are needed in F5. The quotient by the central 2-subgroup modulo the odd core has dihedral Sylow subgroup of order \(2m\) and the two specified involution classes.
2. The smaller simple dihedral section and possible four-point quotient give
\[
 H_i/O_i=Y_i\rtimes\Gamma,\quad Y_i=J_\delta/C_k,\quad
 |Y_i|=c q(q^2-1),\quad L_i=\mathrm{SL}_2(q)\triangleleft Y_i,\quad
 Y_i/Z(Y_i)=\mathrm{PGL}_2(q).
\]
Here \(h=\delta q,\ c=(q-\delta)_2,\ k=(q-\delta)/c\), \(Z(Y_i)\) has order \(c\), and \(\Gamma\) is cyclic of odd order acting by field automorphisms. W has \(h\equiv1\bmod4,\ c=m\). SD has \(h\equiv-1\bmod4,\ c=2,\ m=(q+\delta)_2\), so \(Y_i=L_i\rtimes C_2\). Include \(q=3\) without an appeal to perfectness of \(L_i\). The simple-section proof must eliminate the alternating-seven alternative and identify the central lift. No assertion here embeds \(L_i\) in \(H_i\).
3. Put \(K=O_{2'}(C_G(E))\), \(A_i=C_{O_i}(E)=K\cap O_i\), \(e=[O_i:A_i]\), \(r=[G:H_i]\). In SD, \(C_G(E)=E\times K\). In W use \(K B\) and the action of the base. In both shapes \(K/A_i\) maps onto the odd field group with cyclic kernel of order \(k\). The projective torus has order \(q-\delta\). A transposition fixing \(i\) acts by inversion on its odd linear part. These statements need only the torus quotient and coprime lifting. They do not use any agreement among the groups \(A_i\).

### F2. Ordinary selections, odd extensions and counting

Reuse III's projection lemmas, [sections](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md) and [compatibility](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/compatible.md). The required statements have several different strengths.

* `f02:section` preserves each 2-section under the selected projection. For a nonidentity 2-element \(a\) its value on \(au\), \(u\) odd in \(C_G(a)\), agrees with the corresponding local projection of the restriction to \(C_G(a)\). The same rule in \(H_z\) yields equality of projected values when \(a\) powers to \(z\). Odd normal kernels and cyclic odd extensions preserve the required labels with their unique selected extensions, even if their orders have common primes.
* `f02:compatible` transports local idempotents with zero even coefficients and matching reductions at odd elements commuting with both involutions. The general version is used at the six characters in F12. For an odd-order linear \(\lambda\) on \(H_z\), invariance of \(\lambda|_{C_G(E)}\) under \(N_G(E)\) suffices. Induction of the local selected virtual characters supported where the 2-part powers to \(z\) is an isometry. Each conjugate counted over such an element has prescribed involution power. Twisting gives the corresponding isometry and, for nontrivial \(\lambda\), no principal row in its image. The calculation at the principal character should be given explicitly.
* `f02:coset` gives the signed bijection on \(j\)-invariant irreducibles of an odd kernel and irreducibles of its fixed subgroup by restriction of the two extensions to the odd coset. See [W inertia §1](wc-inertia.md) and [SD distinct §2](rep-distinct.md). The sign depends on the extension. This is an ordinary coset calculation.
* `f02:extension` handles odd central extensions of the **full** \(Y_i\). When \(q=9\) the nonsquare diagonal action on the alternating pairing at three is necessary. Splitting for \(\mathrm{SL}_2(9)\) alone would be false. See [SD distinct §4](rep-distinct.md) and [W inertia §3](wc-inertia.md). For \(q\ge7,\ q\ne9\) retain also the odd central splitting of \(\mathrm{SL}_2(q)\) used in F16. At \(q=3\) use separate direct computations.
* `f02:product` evaluates the trace of the square of the normalized involution sum against a virtual character. For the noncentral involutions in \(H_z/O_z\) the local class size is \(n=h(h+1)\) and each involution lifts to \(e\) involutions. Squaring accounts for \(e^2\). There is no factor \(|\Gamma|\) in this count. Products having involution power \(z\) have both factors in \(H_z\). The two labeled classes of the dihedral quotient must not be confused with the single noncentral involution class in \(H_z/O_z\).

## F3–9. Removing the field action and completing W

### F3–4. Common plane characters and SD rows

In the connected text [Chapter 3](../FinalRank/03-table.tex) supplies the full table, selection and field extensions in both shapes. Its noncentral 2-element test is the projected induction argument of `f02:cyclic`, which works for odd index even without cyclicity of the quotient. [Chapter 5](../FinalRank/05-w-table.tex) specializes the W labels to the new axis coordinates. The twisted isometry is `f02:twist`, while the stronger selection at six characters uses `f02:compatible`.

Use [SD local](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md), [degrees](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md), [twist](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md). Supply `f03:table` including signs, field extensions, ordinary values on all classes and the odd support space. The virtual rows
\[
 F_j=A_0-B_0+C_j,\quad F'_j=A_1-B_1+C_j,\quad
 D=A_0+B_1-P,\quad D'=B_0+A_1-P,\quad 1\le j<m
\]
are carried to the same combinations of distinct signed global irreducibles by the F2 isometry. This gives `f04:degrees` with \(\widehat A_0=1\),
\[
 X=\widehat B_0(1),\quad Y_1=\widehat A_1(1)=\frac{X(X-1)}{q^2-X},
 \quad X'=\widehat B_1(1)=X+Y_1-1=-\frac{q^2(X-1)}{X-q^2},
\]
\[
 \widehat C_j(1)=X-1,\quad \widehat P(1)=X'+1,\quad
 r=e^2 h(h-1)(h+1)^2\frac{X(X-1)}{(X-h)^2},\qquad
 X-h\equiv Y_1-1\equiv2m\pmod{4m}.                             \tag{2}
\]
All five absolute nonprincipal degrees exceed one. In particular \(q^2-X\mid q^2(q^2-1)\). Require `f04:even` at every element with involution power \(z\), giving the inflated selected local values. For other involution powers conjugate first. The smaller absolute \(B\)-degree is strictly below \(2q^2\). For its rationality later, the Galois action preserves the virtual families and their unique intersections.

The conclusion `f04:twist` is the nonexistence of a compatible nontrivial odd linear character as in F2. It is used at \(q=5\) in F11 even when \(\Gamma=1\). The only parameters needed in F8 are \(q\ge27\) because a nontrivial odd field factor forces \(f\ge3\). The proof for \(q\ge29\) extends to \(27\) by replacing the upper adjacent square test for \(Y_1=25\) with \(541<576<1084\), the gaps to the next two squares above \(270^2\). A single signed-divisor table from (2) can instead cover all \(q<29\). It must retain \(e\) until the appropriate local calculation.

### F5–7. W rows

Use [W local](w-local.md), [Fourier](w-fourier.md), [Gram](w-gram.md), [degrees](wc-degrees.md), [even columns](wc-even.md) and [twist](wc-twist.md). F1 provides the actual plane conventions `f01:base` and `f01:klein`. In `f05:table` construct the ordinary signed list \(A_i,B_i,P_{ij},C_j\), including the unitary parameter \(q=3\). In `f05:fourier` take the regularized triples \(i+j+l=0\bmod m\), and retain the correction at the three axes. The correction is essential both for integrality and for the degree congruences modulo \(m^2\).

In `f06:gram` force the two possible integral configurations, including \(M=m/2=2\). In `f06:degrees` the class sum and the congruences exclude the reflected alternative. Write \(p_W\) for the position called \(p\) in the notes, to distinguish it from the characteristic. The signed degrees are
\[
\begin{array}{c|rrrrrrr}
 &a_0&b_0&c_j&p_W&a_i\ (i\ne0)&b_i\ (i\ne0)&r_o\\\hline
 1&1&h^3&h^3-1&\Phi-1&\Phi&h\Phi&(h+1)\Phi
\end{array}
 \qquad r=e^2q^2\Phi.                                             \tag{3}
\]
Here \(j\) is odd and \(o\) a free orbit. In particular \(p_W\) is an actual irreducible. For the short route only one part of `f07:even` is needed. On the section with involution power \(z\), \(p_W\) takes the values \(A_0^*+B_0^*\), with stars denoting the inflated selected extensions. The preimage of \(Y\) suffices. No label choice among the conjugate roots on the cyclic torus can affect this assertion.

For `f07:twist` prove the same twist obstruction as in SD. The twisted isometry need not contain the principal row, so the Gram argument must allow that absence. The vector of squared norm eight at \((M,M,0)\) supplies the initial positions. This is the only additional isometry needed in W.

### F8. The common field argument

Use [the field calculation](ws-field.md) including [the interior weights](rep-field-borel.md) for `f08:interior`. Both shapes now have the twist test and one actual irreducible \(\chi\) of degree below \(2q^2\), with
\[
 \chi(ix)=\chi(i),\quad |\chi(i)|\ge q-1,\qquad
 \chi(ju)=\epsilon\bigl(d_*+\delta c k\,[u\in A_j]\bigr)          \tag{4}
\]
for \(x\in O_i,\ u\in K,\ \pi_j(u)\in Y_j\). In W use \(p_W,\epsilon=1,d_*=2\). In SD use the smaller ordinary \(B\)-row and its sign, \(d_*=1\). Do not assert the last equality on a nonidentity field coset.

For \(g=|\Gamma|>1\), \(q=b_0^g\), the difference of two field projections on \(K\) is surjective by the twist obstruction. A prime \(\ell\) with \(\operatorname{ord}_\ell(\delta b_0)=g\) supplies independent torus projections. Use the derived term specified in the field calculation to make the other field projections trivial while preserving these \(\ell\)-parts. Apply the F2 odd-coset argument to the labels forced by (4). Their projective inertia groups have a large torus and no swap. In the split point-stabilizer alternative the interior weights are counted in the same \(\chi\). This exceeds its degree. Thus `f08:field` gives \(\Gamma=1\) without any centralization premise or smaller W or SD group.

### F9. The W odd core

Use [fixed spaces](wc-fixed.md), [inertia](wc-inertia.md) and the [audit](wc-review.md). Put \(a=[A_i:A_i\cap A_j]\mid k\). This is an image size, generally distinct from \(|A_i|\) at this point. The needed conclusion `f09:fixed` is
\[
 p_W(1)-p_W^{O_i}(1)\le(q^2-1)(1-1/a).
\]
Thus \(a=1\) gives \(O_i=1\) by faithfulness, covering \(k=1\) and the parameters \(3,5,7,9\) in W. For \(a>1\), `f09:inertia` obtains the opposite bound from the two sets of required labels, including full inertia via the ordinary extension and local table. In the split Borel alternative use the two additive sums. Equality forces all occurring labels to be linear and invariant. Faithfulness gives \(O_i\le Z(H_i)\) and comparison of labels gives \(|O_i|=a\). Use the full \(Y_i\) odd central splitting and the scalar direct product to obtain `f09:core`, namely (1) with \(d=k/a\). Equation (3) applies with \(e=1\). Neither [W confinement](wo-confinement.md) nor a W two-cover lemma is required.

## F10–12. Starting the SD induction

### F10. The induction statement and \(q=3\)

Use `f10:induction` on the orders of **simple sections of a fixed input** with the same SD Sylow order. Retain the centralizer, odd core and index results along with the identified group. One reduced section of \(U/V\) is represented by preimages between \(V\) and \(U\). The actual calls in F11 and F13 are simple sections of a proper subgroup, hence of order at most half of the current order. No descent on the field parameter or assumption that a smaller group has the same field is justified. Either a list over the section masks with bounded order or the finite progress rule of I supplies the induction. For the terminal scope the model and its isomorphism can both be included in the bounded conclusion. The catalogue witness can be constructed separately after the induction.

Use [the three case](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralThree.md) §§1,2,4–6. Averaging on \(O_z\) gives a regular Sylow summand, forcing \(O_z=1\), so \(|H_z|=48\). The two rows of `f10:three` are
\[
\begin{array}{rrrr}
 X&Y_1&r&|G|\\\hline
 27&-39&117&5616\\
 11&-55&165&7920
\end{array}
\]
The first is already (1) with \(d=1\). In the second use the 55 Sylow three-subgroups of order nine, recover the triangular graph, and hence obtain a faithful action on eleven points. The output identifies the group up to relabeling with the subgroup generated in zero-based notation by
\[
 (1\,9)(3\,10)(4\,6)(7\,8),\qquad
 (0\,3\,2\,7)(1\,4\,5\,8).
\]
An order match alone does not give this identification.

The connected [Chapter 10](../FinalRank/10-three.tex) replaces the enumeration of possible overgroups of the pair stabilizer by a short calculation. Common stabilizers of order eight give graph degree 18. The two nontrivial suborbits, together with the rational adjacency trace, force common-neighbor counts 9 and 4. The neighborhood of a vertex consists of two nine-cliques joined by a matching, so the eleven ten-cliques are the required points. The pointwise stabilizer of \(9,10,6\) is quaternion of order eight and acts regularly on the remaining points. Sharp four-transitivity gives a unique \(s\) exchanging \(6,10\) and fixing \(9,1\). Its action on the quaternion labels is determined up to relabeling by the fixed-point counts of products with two specified affine maps. Multiplying the resulting permutations puts the displayed \(A,B\) in the group, with \((AB^2)^3=s\) and \(AB\) of order eleven. The Sylow count forces \(\langle A,B\rangle=G\). This leaves only the presentation conversion for F22.

### F11. Comparisons and \(q=5\)

Use [model computations](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md), [two-cover argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md) and the normalizer argument of [local §1](sd-local.md). Say \(M\) covers at \(i\) when \(i\in M\) and \(\pi_i(C_M(i))\ge L_i\). If \(E\le M\), the image then equals \(Y_i\) since \(j\) supplies the other coset.

* `f11:model` needs the centralizers in both models, the negative-sign projective degree bound and the extension step for a character supported on odd elements. These can all be proved for the concrete models independently of their recognition.
* `f11:cover` for \(q\ge5\) says that a proper \(M\) covering two letters of \(E\le M\) has \(O_{2'}(M)=1\). Extract the full-Sylow simple quotient of the subgroup generated by 2-elements as in the source. Compare perfect residual orders \(t(t^2-1)=q(q^2-1)\) to prove \(t=q\). The order-48 alternative is excluded separately. The smaller model gives its signed degrees and its even values. The equality of even values uses the actual shared map to \(Y_i\) and F4. The differences supported on even elements compute the needed restriction multiplicities by reciprocity. The remaining small character vanishes by `f11:model`. Faithfulness forces the odd kernel trivial.
* `f11:onecover` in the presence of a nontrivial odd core \(R\) gives \(M=R C_M(i)\) and \(C_R(i)=C_M(i)\cap O_i\) when \(E\le M<G\) covers at \(i\). In particular \(M/R\simeq Y_i\). Use isolated involutions after excluding the other covers. The main applications take \(M=N_G(U)\) for nontrivial odd \(E\)-invariant \(U\).

For `f11:five` use [the five case](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralFiveLocal.md) §§1–4. At \(h=-5\) the signed divisors give \(X=19,35,-125\), \(Y_1=57,-119,105\), and \(r/e^2=285,357,525\). The complementary representation gives the normal lift. At \(b=[A_i:A_i\cap A_j]=3\) one uses two-cover and the twist obstruction itself. At \(b=1\) finish the multiplicity comparison. The output \(O_i=1,\ |H_i|=240,\ X=-125,\ |G|=126000\) gives (1) with \(d=3\). This bypasses the separate finite unitary-five recognition in [the older note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralFive.md).

### F12. Distinct fixed subgroups

Assume \(q\ge7\) from now on. Use [different fixed subgroups](rep-distinct.md) §§1–11. Here \(b=[A_i:A_i\cap A_j]\mid k\) is independent of the ordered pair. `f12:torus` is the proper projective subgroup calculation of §3, to retain for F13–17. `f12:six` uses the general compatible projection at six ordinary characters, following [the six-character argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-six.md) §3 and [the divisor calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-regular.md) §3. Its inputs are the invariant labels already established in F12. There is no assumption of a normal component.

If \(b>1\), the lower bounds and the six-character comparison force \(X=h^3\). Saturation leaves only invariant linear weights in the faithful row, hence \(O_i\le Z(H_i)\). Now \(O_i=A_i\). For \(1\ne u\in A_i\cap A_j\), the proper centralizer \(C_G(u)\) contains \(H_i,H_j\) and has nontrivial odd core, contradicting F11. Thus \(|O_i|=b\mid k\) and \(O_i\) embeds in the cyclic group \(K/A_j\). Split the resulting central extension of the **full** \(Y_i\), also for \(q=9\), to obtain (1) with \(d=k/b\). This is `f12:distinct`. If \(b=1\), \(A=A_i\) is independent of \(i\). Do not use the six-character result in that branch.

## F13–18. The common SD fixed subgroup

This is the substantial local part of the proof. Here \(\Gamma=1,\ q\ge7,\ A_i=A\) for all letters. For a prime \(s\mid |O_i|\), the desired conclusion is
\[
 \pi_i(C_{H_i}(P))\ge L_i\qquad(P\in\operatorname{Syl}_s(O_i)).       \tag{5}
\]
Coverage at \(s\) rules out \(s\mid|A|\). Otherwise a subgroup of that order in \(A\) lies in suitable Sylow groups at \(i\) and \(j\), and its normalizer contradicts F11. Consequently all of (5) together give \(A=1\) directly. If the full normal-component conclusion is wanted separately, [the assembly of the prime-wise results](sd-C.md) §5 proves it by chief factors. Do not intersect the distinct covering centralizers and assume their intersection still covers.

### F13. Local tools

Use [local structure](sd-local.md) §§2–6, distinct from the earlier [character calculation of the same basename](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md), with the adjustments in [torus primes](sd-balanced.md) §2 and [other primes](rep-balanced.md) §§2–3. Provide `f13:proper`, `f13:quadratic`, `f13:replacement`, `f13:terminal`, `f13:multiplier` and `f13:rank`. The proper-subgroup reduction uses F10's induction to exclude a smaller SD simple socle with central involution core in the specified moving-image situation. It retains both the linear and \(A_7\) possibilities. Replacement applies to \(d(S)\), the intersection of abelian subgroups of maximal order, with its precise normality hypotheses. At three keep the separate quadratic test for the double cover. Do not import a general stability assertion at three. The multiplier bound on cross-characteristic actions permits an intervening odd kernel. These lemmas are needed even if the case \(s\nmid |Y|\) is subsumed in F15.

### F14. First the torus primes

Use [the torus-prime proof](sd-balanced.md) for `f14:torus`, namely (5) for \(s\mid k\). This precedes any assumption on \((|A|,k)\). The comparison of invariant subgroups first gives the necessary contribution from the odd quotient. Under failure put \(b_s=|O_i:A|_s\) and \(d_s=\operatorname{rank}(j-1\mid P/\Phi(P))\) for an invariant choice of \(P\). The two divisibilities by \(2m k_s b_s\) and \(4m b_s\) in \(X-h\) and \(X'-h\) give
\[
 s^{d_s}\le b_s<(2q^2+q)/16,\qquad
 d_s\ge (q-1)/(4(1+1/p)).
\]
Keep the sharper small-parameter estimates at three, \(q=7,17,19\), followed by the growth comparison from 29. This proves \((|A|,k)=1\) by (5) and two-cover.

### F15. Transport and the other primes

Use [transport](sd-transport.md) and [the remaining-prime argument](rep-balanced.md). Choose \(T\) complementary to \(A\) in \(K\), and write \(F=ET\). `f15:transport` requires the coprimality just proved. `f15:coverage` handles every \(s\nmid k\) except \(s=p,\delta=1\). In particular it includes \(s\mid q+\delta\), \(s=p,\delta=-1\), and the primes outside the quotient order. In \(A_7\) the argument uses a maximal invariant subgroup where an invariant Sylow subgroup is unavailable. The order comparison `f15:sylow` under failure yields \(s\nmid [G:H_i]\) before any index estimate is invoked. Retain `f15:rank` at \(p\) for later use when the same Sylow conclusion is reached at the split prime and \(f\ge3\).

For \(s\mid q+\delta\), (2) gives \(s^{d_s+1}\le b_s|h+1|_s<(2q^2+q)/8\), contradictory by the cross-characteristic rank bound. For \(s=p\) write \(x=\nu_p(X)\), \(a=\nu_p(X-h)\), \(c_0=\nu_p(b_p)\). One obtains \(2a=2c_0+f+x\), forcing \(x=f,\ a=c_0+f\). Both differences \(X-h,X'-h\) are divisible by \(2mq b_p\). The upper bound \(b_p<(2q+1)/8\) contradicts \(b_p\ge p^{d_p}\ge q\) from the two outer involutions and an odd primitive divisor of \(p^{2f}-1\). Keep the separate prime-field treatment of any defining-characteristic estimate where the primitive divisor does not exist.

For a shorter treatment of \(s\nmid q(q^2-1)\), apply the same order comparison wherever its hypotheses hold, or keep the independent [outside-prime proof](sd-local.md). In the former approach (2) gives \(b_s\mid X-h,X'-h\), whence
\[
 s^{d_s}\le b_s<(2q^2+q)/8,\qquad
 d_s\ge(q-1)/(4(1+1/p))\ge3(q-1)/16 .
\]
Here \(s\ge5\). At \(q=7,9\) we have \(d_s\ge2\) and \(25>171/8\). At \(q=11,13\) the sharper bound gives \(d_s\ge3\), and \(125>351/8\). At \(q=17\), \(5^3>595/8\), and \(5^{3/16}>(18/17)^2\) proves growth thereafter. The full outside-prime proof is available if a subgroup restriction prevents merging these cases.

### F16. Split covering and prime fields

Use [the split covering argument](ws-split.md) for `f16:split`. Assume \(q\equiv3\bmod4,\ O_i\ne1\). If \(E\le M<G,\ B\triangleleft M\) is odd, \(M=B C_M(i),\ \pi_i(C_M(i))=Y_i,\ C_B(i)=O_i\cap C_M(i)\), then \(C_B(j)\le O_j,\ C_B(l)\le O_l\). No Sylow assumption on \(B\) is used. The smaller ordinary \(B\)-row gives \(\dim V-\dim V^{O_i}<(q-1)^2\) simultaneously for the three letters. The same calculation excludes \(q=7\) under this nontriviality hypothesis. Distinguish that exclusion from the final \(O_i=1\) case at seven.

For \(q=p\) use [the chief-factor reduction](wc-sd-module.md) §1 and [the short proof](wc-sd-short.md) §§1–2 for `f16:prime`. Put \(D=H_i^\infty,\ B_0=D\cap O_i\). Coverage outside \(p\) and the central extension test give \(B_0\) a \(p\)-group and \([D,B_0]=B_0\). Every nonprincipal label of \(B_0\) occurring in the faithful rational row has multiplicity at least two by constancy on \(iB_0\), and at least \(p-1\) Galois conjugates. Its degree is below \((p-1)/2\), hence one. There are fewer than \(p\) occurring nonprincipal Galois orbits. The projective special group generated by elements of order \(p\) fixes each orbit, and acts trivially within it by perfectness and the commuting transitive abelian Galois action. Faithfulness gives \(B_0=1\), so \(D\) centralizes \(O_i\). This proves (5) at \(p\) without a bound on \([G:H_i]_p\), a classification of small defining-characteristic modules or a treatment of proper subfield exceptions.

### F17. The split defining prime in extension fields

Use [propagation](rep-propagation.md) §§1–6 for `f17:coverage`. Here \(f>1\) is odd and \(A\) is a \(p\)-group by (5) at all other primes. Transport gives literal uniqueness of \(F\)-invariant Sylow subgroups through \(A\) in the indicated odd groups, since the conjugators in \(K=AT\) normalize any such subgroup. Put \(T_0=T^{p-1}\), of order \((q-1)/(p-1)>1\). Assign the signed root sets at the three letters to the maximal admissible groups \(X\). Retain the nonempty-set argument and the equality of \([X,T_0]\) on groups sharing a sign. The possibilities are the singleton partition, the two uniform triples and the three opposite pairs.

**Pair audit.** A three-cycle alone does not exclude the opposite pairs. The added argument in [propagation §5](rep-propagation.md#5-the-simultaneous-letters) treats them. Under failure \(A\ne1\) by inversion. For each nonsingleton set \(\sigma\) put \(B_\sigma=[X,T_0]\), \(J=\bigcap_\sigma N_G(B_\sigma)\). Choose \(V\) maximal among **all** \(N_G(E)\)-invariant \(p\)-groups through \(A\). For \(M=N_G(V)\), projective torus normalizers and F11 give no roots in \(V\), and transport gives \(V\in\operatorname{Syl}_p(O_{2'}(M))\). Transports of a maximal extension give \(V\le J\), whence \(O_p(J)\le V\). Now \(W=N_{VB_\sigma}(V)>V\). The moving-image alternatives make \(W/V\) cyclic. In the \(A_7\) alternative at three, a Sylow nine has normalizer of order 36 with cyclic Sylow four and cannot admit the image of \(E\). The unique letter in the kernel on \(W/V\) rules out triples. For \(\sigma=\{a^+,b^-\}\) it must be the missing letter \(c\) by the transposition \(a,b\). Thus \(W=V C_W(c)\le V P_c\), and \(P_c\) normalizes the other two \(B_\tau\). Then \(W\le J\) and \(W\cap B_\sigma\le O_p(J)\le V\), contradicting \(W>V\). The choice of \(V\) precedes proving \(V\le J\). This order matters for maximality.

The singleton argument uses \(d(S)\) and re-applies `f16:split` to the last enlarged odd core to prevent any new roots. It gives \([G:H_i]_p=1\) under failure. Apply the valuation and rank argument of F15, now with \(2f\ge6\), to obtain \(q\le b_p<(2q+1)/8\). This proves (5) for the last prime. The pair repair is present in the working note. Its dependencies on transport through \(A\), uniqueness, and both possible proper sections still require the usual connected-chapter review.

### F18. The inverted and trivial cores

By F14–17, \(A=1\). Thus \(j\) inverts the abelian \(O_i\). If \(D_i=H_i^\infty\), then \(D_i\) centralizes \(O_i\). Indeed inversion is central in its automorphism group, and the normal closure of commutators with \(j\) in \(H_i/O_i\) contains \(L_i\), so the quotient by \(C_{H_i}(O_i)\) is solvable. The group \(D_i\) maps onto \(L_i\), contains \(i\) by taking the involution power of a lift, and contains \(T=K\). For the last assertion \(T\) maps into \(L_i\), while \(O_i D_i/D_i\) is odd and inverted by \(j\), which fixes \(T\). This works even with a central kernel in \(D_i\). See [the layer note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md) §§1–2.

**Short confinement argument.** Suppose \(O_i\ne1\). Every subgroup \(1\ne V\le O_i\) is normal in \(H_i=O_i D_i\langle j\rangle\). Thus \(M=N_G(V)\) contains \(H_i\) and is proper. By F11, \(M=R H_i\), \(R=O_{2'}(M)\), \(C_R(i)=O_i\). In the split case F16 gives \(C_R(j)\le O_j,\ C_R(l)\le O_l\). For the nonsplit case project \(C_R(j)\) into \(\mathrm{PGL}_2(q)\) at \(j\). Its odd image is normalized by the full nonsplit torus from \(E T\). If nontrivial, a characteristic elementary abelian subgroup of that image can be obtained from the last nontrivial derived term by taking elements killed by a prime. In defining characteristic its unique rational fixed point is impossible for the nonsplit torus. Otherwise it is cyclic in the centralizer of a nonidentity semisimple member, so its eigenline pair is invariant under the torus. The torus square subgroup has order greater than two and fixes this pair pointwise, identifying it with its own eigenline pair. The odd image is in the torus, hence fixed by the image of \(i\). Lifting fixed points through the odd kernel gives this image already from \(C_R(E)=1\), a contradiction. The proof at \(l\) is identical.

As \(T\) centralizes all three \(O_a\), coprime generation \(R=\langle C_R(a):a\in E^\#\rangle\) gives \([R,T]=1\). Since \(T\) projects noncentrally and \(D_i\) is perfect with simple projective quotient and central kernel, its normal closure in \(D_i\) is \(D_i\). Thus \(i\) centralizes \(R\) and \(M=H_i\). This gives containment \(C_G(u)\le H_i\) for every \(1\ne u\in O_i\) by taking \(V=\langle u\rangle\), bypassing the longer [confinement argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-confine.md).

Use [Sylow coprimeness](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-regular.md) §4 and [the inverted case](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-inverted.md) for `f18:inverted`. The opposite-torus comparison, exclusion of primes outside \(q(q^2-1)\) and the index formula eliminate \(O_i\ne1\). At \(h=-9\) test \(X=-729,71,135\) with \(e=3\), all with positive index valuation at three. In the other sign only \(h=11,-13,19\) need the signed-divisor test \(8e^2\mid X-h,\ e=|h+1|/4\), and none pass.

For `f18:trivial` use [the trivial-core argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-trivial.md). The quotient \(C_G(T)/T\) is \(A_4\) or \(A_5\), using the four-group recognition input. The odd torus calculation leaves \(q=7\) at \(q\ge7\). Here (2) gives \(X=343\) or \(55\). The latter has \(Y_1=-495,\ r=3465\). The two ordinary degrees have full 5-part and vanish at elements with nontrivial 5-part by the trace argument at five. The seven \(C_j\)-values on the indicated odd coset would give squared column norm at least seven against the averaged norm five, impossible. Hence \(X=h^3\) and \(H_i=Y_i=J_\delta/C_k\), giving (1). This completes all local cases.

## F19–22. Recognition and arithmetic

* `f19:linear` uses [the incidence plane](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/LinearPlane.md) under (1) and the one involution class, including \(q=3\). Recover the projective action and the special linear group, and compare orders to determine the scalar divisor.
* `f20:action` uses [the unitary action proof](wr-unitary.md), including the strong embedding input. It gives a faithful doubly transitive action of degree \(q^3+1\), a regular group of order \(q^3\) off its point and a cyclic two-point stabilizer of order \((q^2-1)/d\).
* `f21:unitary` uses [the coordinates](wr-coordinates.md) including \(s=(q+1)/d=2\). Establish generation before comparing orders. This avoids any preliminary scalar or odd-scalar confinement hypothesis and handles the \(q=5\) SD case as well as \(q=3\) in W.
* `f22:catalogue` uses [recognition and index conversion](wr-recognition.md) §§5–6, [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/B3.md) §§2–4 and the fixed-group quotient argument of II. The tag is \(2\), with index \((0,2,p,f)\) or \((1,2,p,f)\). The unitary field has order \(q^2\), but the index records \(f\). In either case a simple nonabelian quotient of the full fixed group by its scalar subgroup identifies with the derived group modulo its center by perfectness and centerlessness of the quotient. All search sizes are bounded by the input table size \(n\), field size at most \(n^2\), plane matrices at most \(n^8\), three-dimensional matrices at most \(n^{18}\) and permutations of the resulting finite tables.

**Presentation computation for \(M_{11}\).** The tag is \(3\), index \(0\). The 11-letter identification is only the first input. For letters \(0,1,2,3\) representing \(a,a^{-1},b,b^{-1}\), use relators `2031312030` and `211121222` with generator images `3498705a162` and `758634921a0`. Evaluate the relators and verify generation in the specified group. One source for the reverse implication is [the fixed proof data](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/m11-proof.json) and the elementary transition proof of [B3 §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/B3.md). Its recorded SHA-256 is `3ccd2cb04c286efbe845762426e4212e87d0ac48d1a41b1ade86b27b8a99d450`. The source records 34,223 events including 8,576 scans, 25,648 rows with 17,728 merges, 7,920 survivors and all 31,680 signed transitions. A transition has to give an actual congruence between the representative followed by the generator and the representative of the endpoint. Use cancellation, inverse paths, cyclic relator scans and concatenation, expanding the finite list in construction order. A proof graph with \(D\) nodes allows \(2^D\) elementary moves per expansion by induction. The arithmetic output includes the literal paths or their proved existence, not a bare assertion that two elements have the same permutation image. These counts concern only the earlier proof data. A shorter certificate in F22 can be used once it gives the same congruence witnesses and generation. This handoff reports the source calculation and has not independently replayed that proof data.

**Shorter weighted certificate for F22.** The [weighted data](../FinalRank/mathieu/cosets.txt) and [independent replay report](../FinalRank/review/m11-by-06.md) reduce the calculation to 720 live rows. For each edge \(i\xrightarrow{c,e}j\) the inductive assertion is \(u_i c\equiv b^e u_j\), using signed integer weights before any reduction modulo eleven. Thus equality of a second edge with target \(k\) and weight \(e'\) yields the merge \(u_k\equiv b^{e-e'}u_j\). In the final table the first relator at row 39 with \(u_{39}=1203\) returns to that row with weight \(6+5=11\). Right cancellation proves \(b^{11}\equiv1\) inside the word congruence. Now the \(720\cdot11\) words \(b^a u_i\), \(0\le a<11\), have all required transitions by applying an edge and reducing the exponent. The replay report records distinct permutation images, the relators and generation. The paper must also give the expansion of each inductively certified congruence into the permitted word moves. No inference from the order of a permutation image to the order of a presented element is needed.

## Remaining checks and superseded routes

1. F1–2 must state the stronger selection and fusion conclusions actually used. In particular the six-character argument requires compatible idempotents and the \(q=9\) odd lifting argument requires the full outer action. For F5–7 the cyclic torus orientation may be chosen consistently. Only the \(p_W\) values are consumed by F8–9.
2. F10 now gives the 11-point permutation identification directly. F22 still needs the arithmetic presentation witnesses. The smaller unitary-five computation, a separate scalar-index proof and descending W model recognition are unnecessary. The proofs in [the older roadmap](lowrank-index.md) through the scalar, defect and action files are replaced by F19–21 once (1) is proved.
3. The formerly open SD common-fixed-subgroup case now has a written proposed route through F13–18. Review particularly the admissible maximal subgroup enlargement, the alternating-seven case at three, the opposite-sign pairs in F17, and the simplified confinement step above. The rank estimates in [the optional module proof](wc-sd-module.md), [the Borel classifications](wr-borel.md) and [the separate inertia route](wc-sd-inertia.md) are independent checks. They introduce no extra premises here.
4. All input statements in this plan are mathematical paper obligations. A connected review must verify the inherited induction scope, the finite coefficient bounds and the exact arithmetic target. The plan records no machine verification.
