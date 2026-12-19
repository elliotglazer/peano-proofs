# Large displacement with a normal subgroup at either priority

Use the [project hypotheses](PROJECT.md) with either prioritized prime. Keep
$$
 K=O_{p'}(H),\quad D=H/K,\quad T\in{\rm Syl}_2(H),\quad
 U=T\cap K,\quad Y=N_H(U),\quad \widehat D=Y/U,\quad
 \Sigma=T/U,\quad h=r_2(\Sigma),\quad s=\log_2|\Sigma|.
$$
By [N](Normalizer.md), $Y$ maps onto $D$, the map $\widehat D\longrightarrow D$ has odd $p'$-kernel, and $\Sigma$ identifies with a nontrivial Sylow 2-subgroup of $D$.

Suppose $D$ has a normal subgroup $I$ of order divisible by $p$ contained in every normal subgroup of $D$ of order divisible by $p$. We impose the following three tests.

1. On each binary $\widehat D$-module $V$ with $p'$-kernel, each involution $t\in\Sigma$ and each nontrivial elementary $B\le\Sigma$ satisfy
   $
       d_V(t)>\max(s+h,(p+1)h),\qquad d_V(B)> (c_*+1)r_2(B),
       \quad c_*=\begin{cases}5 & p=3,\\30 & p\ge5.\end{cases}
   \tag{1}
   $
   It suffices to test spaces of dimension at most $\log_2 |H|$.
2. Each nonidentity elementary normal subgroup of $\Sigma$ normalizes a subgroup of $I$ of prime order $\ell\ge5$ and acts nontrivially on it.
3. Each involution in $\Sigma$ normalizes some elementary $p$-subgroup of $I$ of rank at least three.

**Theorem LS.** These hypotheses are impossible. The normalized elementary groups in tests 2 and 3 may depend on the individual operator groups. In particular the conclusion does not require a single odd group normalized by $\Sigma$.

## 1. The first central layer

Put $A=\Omega_1 Z(U)$. For any binary $Y$-module $V$ with $p'$-kernel the direct sum of its simple factors has $p'$-kernel since the extra kernel acts by a 2-group. Also $U$ acts trivially on the sum by normality and fixed vectors. Thus on $V$ itself any element over an involution of $\Sigma$ satisfies (1) by the fixed-space filtration. The same observation gives $C_T(V)\le U$ since $O_{p'}(D)=1$. We always apply this argument to actual subquotients of elementary groups in $H$.

If $C_Y(A)$ has order prime to $p$, (1) gives the bound in [L](Large.md) for $U$ itself since the maximum generator rank in $\Sigma$ is at most $s$, impossible. Thus $C_Y(A)$ maps onto a subgroup containing $I$. In particular it contains a $p$-plane by test 3 and Sylow lifting. Each nonzero vector of $A$ is controlled, meaning its centralizer in $G$ lies in $H$, by containment at its cyclic subgroup of order two. Also $Z=\Omega_1 Z(T)\le A$ since $C_H(O_2(H))\le O_2(H)\le U$. Thus $N_G(T)\le N_G(Z)\le H$ and the escape $X,M,R,C$ of N is available. Set
$$
 W=T/R,\qquad E=\langle Z^X\rangle\le\Omega_1 Z(R).
$$
Here $C_T(E)=R$ by control of $Z$ and normality of $C_X(E)$ in $X$. Also $p\nmid |C_G(E)|$ by control at $Z$ and $Z^x$ for $x\in X\setminus M$ and strong embedding.

**Claim.** $E\le U$.

Suppose otherwise and put $B=EU/U\ne1$, elementary normal in $\Sigma$. Choose the line of order $\ell$ in test 2. In $C_Y(A)/U$ take the preimage of this line, an odd group normalized by $B$. The action on the line is a nontrivial sign. Lift a generator fixed by the positive hyperplane by parity of the fibres. Its difference under a negative member is inverted by that member, fixed by the hyperplane and nontrivial by oddness of $\ell$. Take a power of order $\ell$, which may now lie in the kernel of the map to $D$. We have obtained an element $\hat a\ne1$ of $\widehat D$ on which $B$ acts by this sign. Lift it to $a\in C_Y(A)$ of order $\ell$ by taking a Sylow subgroup over $U$.

Apply [22.4 §§2–5](../T22/Inactive.md) with this $a$ and with $\ell$ in its numerical weight bounds. Here are the lifting details for this use. If $b\in E$, the groups $\langle a^b\rangle$ and $\langle a\rangle$ are Sylow $\ell$-subgroups of $U\langle a\rangle$ and conjugate by $U$. Thus $b$ has a representative in $bU$ normalizing $\langle a\rangle$ with the prescribed sign. This is the representative needed in §§2 and 4 there, with no simultaneous complement required. The group $[U,a]$ is nontrivial by $C_G(U)\le U$. The argument in §3 uses only that $a$ fixes $A$, and the simplicity proof uses control of $Z$. We therefore have the cubic displacement group of that proposition with the lower bound $2m\ge4$, where $m$ is the least positive integer with $2^m\equiv\pm1\bmod\ell$.

[Cubic §§1–6](Cubic.md) now apply. Their prime occurs only through this pairing, $m\ge2$ and $m\mid d$, and their escape rank bound is $r_3(X)\le3$, valid at either priority. This contradiction proves the claim.

## 2. Commuting translates under the full normalizer

We claim $[E,E^y]=1$ for every $y\in Y$. Otherwise two such translates normalize each other in $U$. As in [C2 §§1–3](Coordinates.md), [M1](Module.md) forces reciprocal equality and the simple space $E$ has the coordinates listed there. The uses of $p$ in these sections reduce to control of $A$ and the rank bound at three on $X$. In particular $n<p$ for the number of planes. Indeed $n\le4$ always. At $p=3$ we have $r_3(X)\le1$, excluding the nine-letter action, two five-letter actions and two independent natural or signed factors by the same lift tests as [M2](Module.md).

Write $F$ for the shear product, $\Delta$ for the sum of its first lines, $J=R\cap U$, and $J'=J^y$. By C2 §3 the group $J J'$ is the preimage of $F$ in $U$ on $E$ and on $E^y$, and $J^y=J'\ne J$. In particular $J J'$ is normalized by $T$ and by $y$.

If $J$ is elementary then the calculation of C2 §5 applies, with two axes for one coordinate as well. In the distance on the maximal elementary subgroups of $J J'$ given by the codimension of intersection, every point has a unique opposite. In particular $J,J'$ are opposite. The orbit of $J$ under $N_Y(J J')$ contains $J'$ and is therefore closed under taking opposites, by uniqueness and invariance of the distance. Its size is even. But $T$ fixes $J$ and is Sylow in $N_Y(J J')$, forcing the orbit length odd. This replaces the prime-order argument in C2 §5 and [22.12 §1](../T22/Opposite.md) for arbitrary $y$. For $n>1$ the proof of C2 §4 gives exactly the required elementarity using only the reciprocal equalities, transitivity of $UR/R$, and control.

In the single natural case with $J$ non-elementary, apply 22.12 §§2–4, transporting $E^y$ as the opposite group. The axes of binary dimension $d$ at distinct points now give
$$
                     1\le f\le d\le h
$$
by their embeddings into the opposite copies of $T/U$ and the exclusion of $d=0$ by elementarity of the common intersection. No normalization of an odd group is used there. The torus commutator excludes field action by $U$ and the central module calculation gives $U'=\Delta\le A$ and $U/Z(U)$ elementary of dimension at most $2d+3f\le5h$.

The action on this last quotient has $p'$-kernel in $Y$. Otherwise its kernel and $C_Y(A)$ both project to normal subgroups containing $I$. The intersection of the two kernels then has order divisible by $p$. Indeed take $p$-parts in the product formula for two normal subgroups, observing that the map to $D$ preserves the $p$-parts of both orders and the order of their product. But any order-$p$ element fixing both spaces fixes $Z(U)$ by power layers and then $U$ by central differences, impossible by N. Now (1) contradicts the dimension bound $5h$. This completes the proof that all the translates commute.

## 3. The strict and the equality alternatives

Put $V=\langle E^Y\rangle$. This is elementary in $U\cap R$ since it centralizes $E$, and its centralizer has order prime to $p$ by §1. Write $D_0=UR/R$. Every largest elementary $B\le T$ has the order of $(B\cap R)E$, by M1 and maximality. Thus the maximum orders in $R,T$ coincide.

Some largest elementary subgroup $L$ of $R$ lies outside $U$. Indeed if all are inside $U$, then $J(R)\le J(U)$ by the common maximum order. Equality makes $J(R)$ normal in both $X$ and $Y$, impossible by containment. Otherwise a largest subgroup of $U$ crosses $R$ and gives equality on $E$ by the same replacement. Apply [D §1](FirstLines.md) with $U$ itself and a triple in $Y$ at $p$. The indicated variant of [T §§1–2](Transport.md) gives a contradiction for $n>1$ and requires a noncommuting translate for $n=1$, contrary to §2. This uses just $n<p$, normalization of $U$ and the indicated replacements.

Fix such an $L$ and let
$$
            B=L\cap U,\quad L_c=C_L(V),\quad
            b=r_2(B/L_c),\quad k=r_2(L/B)>0 .
$$
Here $L_c\le B$ by §1. We claim some nontrivial elementary subgroup of $D_0$ has equality on $E$. Otherwise every elementary subgroup of $D_0$ of rank $j$ costs at least $(1+1/c_*)j$ on $E$. We check this inference.

* If any nonidentity elementary subgroup of $W$ has cost less than $(1+1/c_*)j$, then $E$ is simple by M1, control and the odd orbit sum as in C2 §1. At $p=3$ use [G3](ThreeGap.md), showing that some equality must occur on $W$. At $p\ge5$, for $j\le30$ such a cost gives equality. For $j\ge31$ apply [G](Gap.md). Its natural planes give equality in $W$ on the full translations of a single plane, since the Sylow group in the product of line groups is the product of the corresponding shear groups.
* Thus either the bound holds throughout $W$, or we have the coordinates of C2 §1. If a subgroup of $D_0$ violates the bound but has no equality it must have rank greater than $c_*$. This excludes the binary pair actions by dimension, and in the natural cases $D_0$ would contain the full translation group. Indeed it is normal in $W$ and meets the self-centralizing translations nontrivially. The image of $M\cap K$ in $M/C$ is normal and has Sylow 2-subgroup the image of $U$. Its intersection with the normal translation group is therefore the intersection with $D_0$. The independent split tori and transitivity force all translations, as in [D2 §2](DoubleDrop.md). In these cases the split tori are in $M/C$ by the line stabilizer calculation of [Q continuation §3](QuadraticRows.md). This contradicts absence of equality on $D_0$.

Use successive kernels on the labels $E^y$ for $B$ as in [22.8 §1](../T22/OneMore.md). Each induced group belongs to the corresponding $D_0$ as $Y$ normalizes $U$, so its rank drop costs at least $(1+1/c_*)$ times that rank. By replacing $L$ by $L_c V$ we obtain
$$
       (1+1/c_*)b\le d_V(B)\le d_V(L)\le b+k,\qquad
                               d_V(L)\le(c_*+1)k .
$$
This contradicts (1) on the graded action of $LU/U$ of rank $k$. We have proved the claim. Thus we have the coordinates of C2 and $F\le D_0$ by normality and transitivity, since an equality group is a subproduct of full shear groups.

## 4. The first lines

Let $V'=\langle\Delta^Y\rangle$. We show $p\mid |C_Y(V')|$. Suppose otherwise. Apply [D2 §§3–5](DoubleDrop.md) with the labels $y\in Y$, $V_1=V$, the fixed $L$ of §3 and $U$ in place of $U_*$. The separation $E^y\cap V'=\Delta^y$ holds since $Y$ normalizes $U$, by the same iterated differences. Every element of $B$ acts on each label. With $J=C_B(V')$ the two simultaneous kernel drops on the labels give
$$
 \operatorname{codim}_V\{v:[v,J]=0,\ [v,B]\le V'\}\ge b ,
$$
since the final groups are $L_c,J$ as in D2. The displayed subspace contains $V'+C_V(L)$. Thus $b+k\ge d_V(L)\ge b+d_{V'}(L)$, contrary to (1) since $k\le h$. This proves the assertion.

Consequently $C_Y(V')$ projects onto a subgroup containing $I$, so every nonzero element of $V'$ has centralizer in $H$ by test 3. In particular $n=1$, since a pure first line has an escaping centralizer when $n>1$ by C2 §2. We are in the single natural case, and all elements of $E\setminus\Delta$ have centralizers meeting $H$ in order prime to $p$, by their occurrence on a different first line and strong embedding.

Also $E\le Q=O_2(H)$ by [22.13](../T22/Radical.md). To check the changed hypotheses, use the full $Y$ throughout that proof. If $E\nleq Q$, §§1–2 there first make $Q$ elementary. Its kernel in $Y$ is then a 2-group by $C_H(Q)\le Q$, so its graded module in §§3–4 detects $\Sigma$ by §1 here and gives cost greater than $4h$ for a nonidentity elementary projection of rank $c\le h$, stronger than the required $2c$. The torus, uniqueness and common-normalizer arguments there require only that $Y$ normalizes $U,Q$ and contains a $p$-plane. This proves the containment in $Q$.

## 5. Involutions and their own normalized odd groups

Put
$$
    E_0=\{v\in E:[v,U]\le\Delta\},\qquad
    V_0=\langle E_0^Y\rangle,\qquad W_0=V_0/V'.
$$
In standard Sylow coordinates the second entries of $E_0$ form the fixed subfield of the field projection of $U$. Thus $E_0$ contains $\Delta$ and some vector with nonzero second entry, so $C_T(E_0)=R$. Also $[V_0,U]\le V'$ and $V_0\le Q$. The action on $W_0$ has $p'$-kernel in $Y$. Indeed its kernel and $C_Y(V')$ would otherwise have intersection of order divisible by $p$ by the product formula of §2. An element of order $p$ there centralizes $V_0$ by triangularity, contradicting the centralizer test for $E_0\setminus\Delta$. In particular
$$
                   C_T(V_0)\le U\cap R .
\tag{2}
$$

Let $x\in T$ project to an involution $\bar x\in\Sigma$. By test 3 choose an elementary group of rank at least three at $p$ in $I$ normalized by $\bar x$. In $C_Y(V')U/U$ take a Sylow $p$-subgroup $P$ of its preimage, invariant under $\bar x$. This is possible because the number of Sylow choices divides the order of the odd kernel of $\widehat D\to D$. The group $P$ maps isomorphically to the chosen elementary group. Every subgroup of $P$ lifts isomorphically to $C_Y(V')$ by Sylow lifting. If a vector of $V_0$ projects into the fixed space of such a subgroup on $W_0$, each of these lifts fixes it by oddness and pointwise fixation of $V'$.

We record two consequences.

* Every difference $[v,x]$ for $v$ projecting into a single binary $P$-weight summand on $W_0$ is fixed by a nontrivial $p$-subgroup in $H$. Indeed its projection has support on at most that weight and its transform, allowing their Frobenius conjugates. The intersection of their kernels has codimension at most two on $P$, so has positive rank. With $r_p(P)\ge4$ this gives an actual plane.
* There is a subspace $B_x\le W_0$ on which $x-1$ has rank greater than $h$, such that all differences by $x$ from the full preimage of $B_x$ in $V_0$ are fixed by a **single** element of order $p$ in $H$. Indeed take an eigenspace $P_1\le P$ of $\bar x$ of dimension $a\ge2$, possible by the two signs. Split $W_0$ for $P_1$ into the binary spaces grouped by a common kernel hyperplane, with the trivial summand separate. Each is invariant under $\bar x$, since its action on $P_1$ is scalar. For a line $\ell\le P_1$ put $B_\ell=C_{W_0}(\ell)$. The average rank of $x-1$ on these spaces is at least
  $$
       \frac{p^{a-1}-1}{p^a-1}\,d_{W_0}(x)
                 \ \ge\ \frac{d_{W_0}(x)}{p+1}\ >\ h .
  $$
  This follows by adding the ranks on the summands, each nontrivial one counted for exactly the lines in its kernel, and the trivial one for every line. Choose $B_x=B_\ell$ attaining a rank greater than $h$. Its projection differences are fixed by $\ell$ since $\bar x$ normalizes that line. Lift $\ell$ as above.

The second conclusion does not require a common invariant elementary group for two different involutions.

## 6. The endpoint comparison

Take the graph of $X,Y$ with edge group $T$ in $\langle X,Y\rangle$ as in [H §2](Field.md). Some two copies of $V_0$ at $Y$-vertices fail to commute, since otherwise their join is a nonidentity 2-group normalized by $X,Y$, impossible. For a nearest pair $i,j$ both groups lie in the final edge at the opposite end. The transport uses $C_T(E_0)=R$ at each intervening $X$-vertex and (2) at each intervening $Y$-vertex. Here $E_0$ may depend on the incident edge, but its centralizer $R$ in that edge is normal in the vertex group. Write $V_i,V_j$ for the two copies of $V_0$ and $V_i',V_j'$ for the corresponding copies of $V'$.

Suppose $H_i\ne H_j$. The subgroup $V_i^0=V_i\cap U_j$ has codimension at most $h$ in $V_i$. If $x\in V_j\setminus U_i$, then $x$ projects to an involution at $i$, and
$$
                      [V_i^0,x]\le V_j'.
$$
By the second conclusion of §5 at $i$, some member of $V_i^0$ has nonzero difference centralized by an order-$p$ element of $H_i$. Indeed intersecting the full preimage of $B_x$ with $V_i^0$ loses at most $h$ dimensions. This is impossible since the centralizer of a nonzero vector in $V_j'$ lies in $H_j$. Thus $V_j\le U_i$ and by reversal $V_i\le U_j$. Now $[V_i,V_j]\le V_i'\cap V_j'=1$, where the last equality again uses control and strong embedding. This is a contradiction.

Therefore $H_i=H_j$. As in H §3, enlarge a noncommuting pair of generators to the corresponding full copies of $E$, which both lie in the common $Q$. Use one of these copies as the original $E$ after conjugation, and write $B$ for the opposite one. Let $L_t=R\cap Q_t$ over the projective points, $J=\bigcap L_t$, $R^+=\langle L_t:t\rangle$ and $O=\langle B^X\rangle$. The reciprocal full translations, natural axes $L_t/J$ of $R^+/J$, and $[R,O]\le R^+$ follow exactly as in H §3. If $D_0$ contains a field operation the torus commutator there gives $R^+\le U$.

For $D_0$ consisting of the translations alone, we have $E_0=E$, $V_0=V$ and $\Delta=Q'\triangleleft H$ by [P4 §§1–2](Plain.md). In particular $V'=\Delta$. At the original point $\infty$, $V\le Q\cap R=L_\infty$, and hence $[V,L_t]\le J$ for $t\ne\infty$. We bound the opposite images using the common radical calculation of [22.14 §§2–4](../T22/Return.md).

## 7. The opposite image and return

Write $D_t=L_t/J$ for an axis and $N=(L_t\cap U)/J$ for $t\ne\infty$. Put $c=\dim_{\mathbf F_2}D_t/N\le h$, an elementary subgroup rank in $T/U$. Suppose $c>0$, and put $J_0=C_J(R^+)$. We have
$$
             4h< \dim [V/\Delta,L_t]
                    \le \dim (V\cap J)/\Delta \le c+2f .
\tag{3}
$$
Indeed apply (1) to just one $x\in L_t\setminus U$ on $W_0=V/\Delta$. For the last bound, $V\cap J$ centralizes $L_t\cap U$ since the differences lie both in $\Delta$ and in $\Delta_t$ by $L_t'\le\Delta_t$. Thus its image in $J/J_0$ consists of $k$-linear functionals on $D_t$ killing $N$, of binary dimension at most $c$, by the equivariant commutator calculation of 22.12 §4. The other two terms are $\dim J_0/E\le f$ and $\dim E/\Delta=f$.

Consequently $f>h\ge c$, so $N$ spans $D_t$ over $k$. Now $U=(R\cap K)Q$ by the full translations, hence $M\le Y$. In particular the image of $V$ on $D_\infty$ is a $k$-space by the torus action. The balanced commutator $D_\infty\times D_t\to J/E$ of 22.14 §2 vanishes on that image paired with $N$, since $[V,U]\le\Delta$. It therefore vanishes on the pairing with the full $k$-span of $N$, proving $[V,L_t]\le E$. For $x\in L_t\setminus U$ the first conclusion of §5 now gives $[V,x]\le\Delta$, by generating $V$ with the preimages of the individual weight summands on $W_0$ and using the centralizer test for $E\setminus\Delta$. This contradicts (1), proving $c=0$.

We have $R^+\le U$ in both cases, so $R\cap U\triangleleft X$ by $[R,O]\le R^+$ and $X=OT$. The return of [22.14 §5](../T22/Return.md) applies directly, taking a plane in $C_Y(V')$ which centralizes $\Delta$ and whose translates of $E$ commute by §2. Its proof uses only the single-plane translations, normality of $R\cap U$ just proved, containment, and the largest subgroups inside $U$ and $R\cap U$. This gives the final contradiction proving LS.

## Scope and bounds

Tests 1–3 are explicit sufficient conditions, not consequences assumed for an arbitrary layer. None of the operator ranks refers to a quotient of an elementary subgroup in a different simple section. All three tests may be made on tables by bounded searches. For the first, enumerate binary matrices up to the indicated dimension indexed by elements of $\widehat D$, checking the group equations, the order of the kernel and the individual ranks. Determining fixed hyperplanes, summing their ranks, and finding the lifted odd groups require only the same subgroup and linear operations as in [Verification](Verification.md). The only simple-section inputs of the escape argument are the earlier calculations indicated there.
