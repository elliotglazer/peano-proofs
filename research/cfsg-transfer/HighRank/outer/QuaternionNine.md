# A fixed-order obstruction at the field of order nine

## 1. The precise branch

Assume [07-tori, opening hypotheses](../quaternion/07-tori.md), $q=r=9$. Fix $i$ and put $H=C_G(i)$, $J=J_i$, $K=K_i$. The field automorphism groups at both factors have order two. The odd image in their product is trivial. The simultaneous determinant signs are realized, the kernel on the two projective groups is $\langle i\rangle$, and $JK$ already gives the two inner groups and this kernel. Thus
$$
        [H:JK]=2,\qquad |H|=|{\rm SL}_2(9)|^2=720^2=518\,400.
$$
By the diagonal four-group of 07-tori one can take an involution $n$ outside $JK$ normalizing both factors. The split four-group and the diagonal four-group serve different purposes here.

Suppose that no two of the twelve root groups at different letters of the *split* four-group commute. In the notation of [11-equal, §1](../quaternion/11-equal.md), take $U$ in $K$ and $X$ in $J$. The first displayed formula and the projection argument there give $O(C_G(U))=U$. Indeed any nontrivial projection at another letter gives an actual full commuting root subgroup. Now
$$
                 C_G(U)=U C_H(U)=U J.
$$
A matrix commuting with every upper unitriangular matrix in degree two is a scalar times an upper unitriangular matrix. Its determinant is square. Hence no element of $H-JK$ is possible in this centralizer and the formula inside $JK$ follows as well.

Write $B=XU$ of order $9^2$. Centralizing also $X$ gives $C_G(B)=B\times\langle i\rangle$. Its unique involution is characteristic, so $N_G(B)\le H$. Since $B$ is Sylow in $H$, strict normalizer growth in a larger 3-subgroup is impossible. It follows that
$$
                             |G|_3=9^2.                         \tag{1}
$$
This part is direct and uses no external recognition result.

## 2. An ordinary fixed statement giving the opposite inequality

Use P. Fong, [A characterization of the finite simple groups, II](https://doi.org/10.1017/S0027763000013696), *Nagoya Mathematical Journal* **39** (1970), 39–79, [opening theorem, p. 39](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9AF20B161678847F485ECD4BB72D4DD7/S0027763000013696a.pdf/div-class-title-a-characterization-of-the-finite-simple-groups-psp-4-q-g-span-class-sub-2-span-q-d-span-class-sub-4-span-span-class-sup-2-span-q-ii-div.pdf#page=1). This second part is by Fong alone. The comparison is exact.

* For condition (*) use $(L_1,L_2,j)=(J,K,i)$ with both field sizes nine. The two copies of $\operatorname{SL}_2(9)$ commute, have common subgroup $\langle i\rangle$ of order two as their intersection, and their product has index two in $C_G(i)$.
* For (**) the element $n$ of §1 is an involutory coset representative normalizing each copy. This is stronger than having an abstract group of simultaneous determinant signs.
* The alternative $G=C_G(i)O(G)$ is impossible by nonabelian simplicity. The two remaining orders printed on p. 39 have 3-parts $9^6$ and $9^{12}$ respectively. Either one contradicts (1). It is unnecessary to match a historical realization of either simple group against the catalogue. Only $9^6\mid |G|$ is imported.

The theorem gives an external fixed-instance proof of the obstruction. In particular the import can be made a closed assertion by first bounding the order of a finite simple group with involution centralizer of size $518\,400$ by Brauer–Fowler. All hypotheses, including isomorphisms to the two fixed $720$-element matrix tables, are finite bounded tests in that assertion. There is no uniform use of Fong's theorem at variable field sizes.

## 3. Scope of the verification

The specific divisibility is also printed in [Fong, §6, (6F), p. 78](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9AF20B161678847F485ECD4BB72D4DD7/S0027763000013696a.pdf/div-class-title-a-characterization-of-the-finite-simple-groups-psp-4-q-g-span-class-sub-2-span-q-d-span-class-sub-4-span-span-class-sup-2-span-q-ii-div.pdf#page=40). Its proof for nine is explicitly an outline. It invokes special classes, eight degree-80 characters and a degree-81 character, an induced-character order formula and a final unprinted integer elimination. Consequently the general theorem and (6F) constitute **one** published input here. The former relies on the latter. The intermediate calculations in (6F) have not been reconstructed in this note. I found no correction in the publisher record consulted. This does not establish that there is no later correction.

The independent route in [15-nine](../quaternion/15-nine.md) targets the implication from §1 to $|G|_3>9^2$ without the published import. In either approach, after this branch is excluded, recognition uses [12-three](../quaternion/12-three.md) and [13-cubic](../quaternion/13-cubic.md).
