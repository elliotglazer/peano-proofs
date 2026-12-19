# A generating normalizer pair for the Held presentation

**Theorem.** The He tag-3 row cannot supply a factor of the primitive socle in [Socle.md](Socle.md).

The [pinned source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/X1HeWrap.lean) combines a module-dimension argument, automorphism analysis and generation results. Here two explicit elements suffice. The [numerical certificate](held-data.json) and [replay](held.mjs) work in a permutation model of degree 8330.

## 1. Model and subgroups

Read the two 2500-digit strings as $50\times50$ matrices over $\mathbb F_7$ in row order. Start at the 50-digit column vector in the root field. Enumerate from it by left multiplication by the two matrices in order, appending unseen vectors at the end. There are 8330 vectors, indexed from zero. Take the two resulting permutations $A,B$. Check both inverse products and all seven [v2 relators](../Shared/catalogue_data/words.json) in the given order. Thus under the simple-table assumption this gives an isomorphic model, by the transition argument in [SporadicRank.md](SporadicRank.md), §2, since the action is nontrivial.

Take $A,B$ as the first two registers and append products in order according to prog as in [BinaryActors.md](BinaryActors.md). Use registers $197,207,226,247$ as generators of $U$. Enumerate $U$ from identity by right multiplication in that order, processing the growing list in order and retaining the first copy of each permutation. The list has 1024 entries. A five-point label is used for lookup, always checking the full permutation on a repeated label. Compute the upper central series as in BinaryActors.md and set $Q=C_U(Z_3(U))$. The sizes are
$$
          |Z_1(U)|=2,\qquad |Z_2(U)|=8,\qquad
          |Z_3(U)|=64,\qquad |Q|=16 .
$$
Write $z=U[5]$ and $t=U[449]$. These are different, $z$ is the nonidentity central element and $t\in Q$.

## 2. The pair

For a binary word $w$ use $g(w)$ for its product in $A,B$ (digits zero and one) from left to right. For a specified target $y$ form
$$
   v=g(w)z g(w)^{-1} y,\qquad u(w,y)=v^{(m-1)/2} g(w),
                  \qquad m=|v|.
$$
For the first word in the data with $y=z$ one gets $m=21$, and for the second with $y=t$ one gets $m=7$. The elements $u(w,y)$ transport $z$ to $y$ by conjugation. This follows also from the product of two involutions identity. Define
$$
                      a=u(w_0,z),\qquad b=u(w_1,t)a .
$$
Conjugation on the enumerated subgroups gives $a\in N(Z_1)$ and $b\in N(Q)$, with $a\notin N(Q)$ and $b\notin N(Z_1)$. These two words were found by first constructing elements centralizing $z$ with the odd-order formula. For transports into $Q$ the last factor $a$ is chosen to make the conjugate of $Q$ equal to $Q$. Only the supplied words and direct conjugations enter the checks.

Apply the deterministic stabilizer computation of BinaryActors.md, §1 to $a,b$ on the base $0,1,3,4,2$. The orbit lengths are $8330,4480,27,2,2$ with six insertions in the implementation. Strip $A$ and $B$ through the final orbit representatives and verify identity residue in both cases. Thus
$$
 \langle a,b\rangle=\langle A,B\rangle,\qquad
 |\langle A,B\rangle|=4030387200=1024\cdot3935925 .
$$
In particular $U$ is Sylow. The centers and centralizers defining $Z_1(U)$ and $Q$ make them characteristic in $U$. Their normalizers are proper and contain $U$, are preserved by every automorphism preserving $U$, and together generate the group. This contradicts (42) of [OddLinear.md](OddLinear.md).

## 3. Input attribution and bounds

The numerical data use the [pinned ATLAS matrices](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Data) of R. A. Wilson et al., the vector and base labels from [He.Data](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/He/Data.lean), and the evaluated pair instruction indices of [SporadicHeInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/K1/SporadicHeInputs.lean), converted to the local arrays. The source repository distributes under [Apache 2.0](../B5/LICENSE). The additional pair of binary words was obtained locally. The checker uses the indicated caps of 8330 orbit points and 1024 members of $U$, 128 stabilizer passes and powers below 100 for the two transports. All identities in the argument have finite arithmetic tests.
