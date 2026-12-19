# Confinement of the wreathed odd core from a normal component

## 1. Statement and inputs

Let $G$ be nonabelian simple with wreathed Sylow 2-subgroup $S=C_m\wr C_2$, $m\ge4$. Use [the local plane model](w-local.md), [fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) and the global W degree and index calculation. Write
$$
 B=C_m^2,\quad E=\Omega_1(B)=\langle z,y\rangle,\quad v=zy,\quad
 z\in Z(S),\qquad I=\{z,y,v\}.
$$
Here $B$ is the base. For $i\in I$ put $H_i=C_G(i)$, $O_i=O_{2'}(H_i)$, $\pi_i:H_i\to H_i/O_i$. All involutions are conjugate, and $N_G(E)$ induces the full permutation group on $I$. Take $q=p^f$ odd, $\delta=\pm1$, $h=\delta q\equiv1\bmod4$, $m=(q-\delta)_2$ and $k=(q-\delta)/m$. The case $k=1$ was settled in [the small torus argument](wo-small.md). Thus $k>1$ and $q\ge11$ here.

The local hypotheses used in this note are the following.

* The field factor has been removed. Thus $H_i/O_i=Y_i=J_i/C_k$ with $J_i$ the full linear plane group for $\delta=1$ and the full unitary isometry group for $\delta=-1$. The kernel $C_k$ comprises the odd scalars. Put $L_i=\operatorname{SL}_2(q)$, identified with the determinant-one subgroup of $J_i$ and its image in $Y_i$.
* The **component condition** is
$$
                      L_i\le\pi_i(C_{H_i}(O_i)).
\tag{C}
$$
By conjugacy it suffices at one involution.
* We use the **two-cover assertion**. A proper subgroup $X<G$ containing $E$ with $O_{2'}(X)\ne1$ cannot have $\pi_i(C_X(i))\ge L_i$ at two distinct $i\in I$. Both applications below even have $B\le X$.

Under these local inputs we prove, for $e=[O_z:C_{O_z}(E)]$,
$$
                           (e,[G:H_z])=1 .
\tag{1}
$$
Consequently the W index formula $[G:H_z]=e^2h^2(h^2+h+1)$ gives
$$
 O_z\le Z(H_z),\quad O_z\cong C_a,\quad a\mid k,\quad
 H_z\cong O_z\times Y_z\cong J_z/C_{k/a},\qquad
 C_G(b)\le H_z\quad(b\in O_z^\#).
\tag{2}
$$
The proof adapts [semidihedral confinement](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-confine.md) to the wreathed base. We work only with centralizers of characteristic primary subgroups of the inverted part. The common centralizer of two commuting root groups treats the defining prime both when it divides $e$ and when it does not. The proof of (1) does not require the index formula.

## 2. A direct product over each determinant-one subgroup

The determinant modulo its odd part gives $Y_i/L_i\cong C_m$, since squaring permutes the odd scalars. In $H_i$ take the last derived subgroup $D_i$ of
$$
                     C_{H_i}(O_i)\cap\pi_i^{-1}(L_i).
$$
It is normal in $H_i$ and perfect. It maps onto the perfect group $L_i$ by (C), and its kernel is central of odd order. This kernel is trivial by [the central-kernel argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md#1-the-lift-and-its-possible-central-kernel), whose first part uses just a perfect central extension of $\operatorname{SL}_2(q)$. For clarity, at odd primes other than $p$, cyclic Sylow subgroups downstairs lift to abelian groups, and transfer removes any central kernel at those primes. At $p$, transfer into the abelianization of the lifted translation group puts the kernel in its commutator group. The central commutator pairing on $\mathbf F_q$ is alternating and invariant under simultaneous multiplication by squares. A nonzero scalar component would force $(q-1)/2\mid 1+p^j$ for $0<j<f$ by expanding in the basis $x^{p^r}y^{p^s}$. This is impossible for $q>9$ since $1+q/p<(q-1)/2$. In particular
$$
           D_i\cong\operatorname{SL}_2(q),\quad
           \pi_i^{-1}(L_i)=O_i\times D_i.
\tag{3}
$$
Its central involution is $i$, the unique involution in $iO_i$.

Let $A_i=C_{O_i}(E)$ and $K=O_{2'}(C_G(E))$. The image of $C_G(E)$ in $Y_i$ is the full diagonal torus $U_i$ of order $m^2 k$. Indeed the image is the centralizer of a noncentral involution of $Y_i$ by the plane calculation and lifting over an odd kernel. For the lift, correct a preimage in $H_i$ by an element of $O_i$ to send the chosen second involution back to itself, using Sylow conjugacy over its order-two subgroup. In particular $B$ injects as the full Sylow subgroup of $U_i$. The preimage of the odd part of $U_i$ in $C_G(E)$ is $K$, with kernel $A_i$.

The group $C_{D_i}(E)$ maps isomorphically onto the cyclic torus $U_i\cap L_i$ of order $mk$. Surjectivity follows from (3) since $E$ normalizes $D_i$. Write
$$
               C_{D_i}(E)=M_i\times T_i,\qquad
                      |M_i|=m,\quad |T_i|=k .
$$
Both factors are normal in $C_G(E)$ by characteristicity. Thus $M_i$ lies in $B$ and centralizes $K$ by coprime orders and normality. The $M_i$ have distinct involutions $i$, so two of them have trivial intersection and generate $B$. We obtain
$$
 C_G(E)=B\times K,\qquad
 K=A_i\times T_i,\qquad M_i=B\cap D_i,\qquad H_i=O_i D_i B .
\tag{4}
$$
Here $T_i$ maps bijectively onto the odd part of $U_i$ and centralizes $A_i$ by (3). The final equality follows since $B$ maps onto $Y_i/L_i$.

The pairwise intersections $A_i\cap A_j$ for $i\ne j$ are trivial. A nonidentity member would have proper centralizer containing $B,D_i,D_j$ with nontrivial central odd subgroup, contrary to the two-cover assertion. Thus $A_i$ embeds in $K/A_j\cong C_k$. In particular
$$
                  |A_i|=a\mid k,\qquad K\ \text{abelian}.
\tag{5}
$$
The equality of the orders uses the normalizer of $E$. The local constructions are equivariant under this normalizer.

There is $w_i\in D_i$ with $w_i^2=i$ that interchanges the other two involutions, fixes $A_i$ elementwise and inverts $T_i$. Indeed lift the determinant-one swap of the two diagonal lines, represented in an eigenbasis by the signed swap of square $-I$. In the unitary case use an orthonormal eigenbasis, since the two eigenlines of the involution are perpendicular and nondegenerate. Conjugation by another involution in $E$ inverts the swap downstairs and so in $D_i$ by (3). These identities give the interchange upstairs. By (4), $B$ is now characteristic in $C_G(E)$ and hence normalized by each $w_i$.

For $i\ne j$ one has $A_i\cap T_j=1$. In fact $w_i w_j$ acts by inversion on the intersection, while its cube belongs to the abelian group $C_G(E)$ and centralizes $K$. Therefore the projections
$$
           A_i\longrightarrow A_j\text{ along }T_j,\qquad
           T_i\longrightarrow T_j\text{ along }A_j
\tag{6}
$$
are isomorphisms. Also $M_i T_i$ projects to the full projective diagonal torus at $j\ne i$. For $T_i$ this follows from (6), since the scalar kernel in $Y_j$ is a 2-group. For $M_i$ the projection is injective because its involution $i$ is distinct from the involution $j$ of the cyclic scalar center of $Y_j$. The projective torus has order $mk$.

## 3. The part fixed by the four-group

We show that
$$
                C_G(b)\le H_z\qquad (1\ne b\in A_z).
\tag{7}
$$
Let $X=C_G(b)$ and $R=O_{2'}(X)$. We have $B,K,D_z\le X$, and $z$ is isolated in $X$ in the sense that no distinct commuting involution is $X$-conjugate to $z$. To see this, suppose that $i=z^g\ne z$ commutes with $z$, where $g\in X$. We may conjugate $i$ to $y$ in $C_X(z)$. In fact $D_zB$ maps onto $Y_z$, where all noncentral involutions are conjugate by diagonalization. Two lifts in $C_X(z)$ over the same involution are conjugate by its odd kernel in this subgroup. Now $X$ contains $D_y$ by conjugacy from $D_z$ and intrinsic definition of the lifts. This contradicts the two-cover assertion applied to $X$, since $\langle b\rangle$ is central there.

By [the isolated involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) and conjugacy of the lifts of $zR$ in $\langle z\rangle R$ we have
$$
                         X=R C_X(z).
\tag{8}
$$
The group $C_R(z)$ lies in $O_z$, since it is odd and normal in $C_X(z)$ which maps onto $Y_z$, and $O_{2'}(Y_z)=1$. For $i=y,v$ the image of $b$ in $Y_i$ is nonidentity in the odd diagonal torus by (5). Its centralizer is $U_i$, so
$$
                           C_R(i)\le O_iT_i .
$$
It follows that $T_i$ centralizes $C_R(i)$. Also $b$ centralizes $C_R(i)$ and has nontrivial image in $K/T_i$ by (6). Thus the action of $K$ on $C_R(i)$ has image of order less than $a\le k$. In particular a nonidentity subgroup of $T_z$ centralizes $C_R(i)$. The kernels in $T_z$ for $i=y,v$ agree, since $w_z$ interchanges the two groups and inverts $T_z$. The same kernel centralizes $C_R(z)$ by (3).

We use repeatedly the elementary fact that a four-group on an odd group generates that group by the three fixed subgroups of its involutions. This is the hyperplane generation lemma of the first book, Chapter 2. One may prove it directly by choosing an invariant Sylow subgroup at every prime by odd size, then using the four sign projections on each Frattini quotient and fixed-coset lifting by odd size. In particular the kernel just found centralizes $R$. Its normal closure in $D_z$ is all of $D_z$, since its image in the simple projective quotient is nontrivial and $D_z$ is perfect. As $D_z$ normalizes $R$, we have $[R,D_z]=1$. This gives (7) by (8).

For $1\ne c\in A_y$ choose $b\in A_z$ projecting to $c$ along $T_y$ in (6). Then
$$
                 C_{O_y}(c)=C_{O_y}(b)\le H_z\cap O_y=A_y.
$$
Thus by symmetry every $c\in A_i^\#$ has centralizer $A_i$ in $O_i$. When $a>1$, $N_{O_z}(A_z)=A_z$. Indeed if $u$ belongs to this normalizer, $u^{-1}u^y$ centralizes $A_z$ because $y$ fixes $A_z$ pointwise. This commutator belongs to $A_z$ and is inverted by $y$, hence trivial. It follows that $u\in A_z$.

For $\ell\mid a$ the Sylow $\ell$-subgroup of $A_z$ is already Sylow in $O_z$. Its normalizer preserves its centralizer $A_z$, and the normalizer condition rules out a larger $\ell$-subgroup. Cyclic Sylow transfer gives a normal $\ell$-complement in $O_z$, since the normalizer lies in $A_z$ and centralizes this Sylow subgroup. Intersecting these complements gives
$$
           O_z=F_z\rtimes A_z,\qquad |F_z|=e,\qquad (e,a)=1.
\tag{9}
$$
In detail, the separate quotient maps onto the cyclic Sylow subgroups give a product map that is an isomorphism on $A_z$ by coprimeness and the index-power formula for transfer. The kernel $F_z$ is characteristic as the set of elements of order prime to $a$. Use $F_z=O_z$ if $a=1$.

The involution $y$ acts fixed-point-freely on $F_z$, which is therefore abelian and inverted by $y$. Indeed $u\mapsto u^{-1}u^y$ is injective and hence surjective, with image inverted by $y$. Further $A_z$ acts freely on $F_z^\#$ by the centralizer formula. The action of $B$ on $F_z$ factors through $B/M_z\cong C_m$ by (3) and (4), with $yM_z$ its unique involution. Thus $B/M_z$ acts freely on $F_z^\#$ as well. Since $B$ centralizes $A_z$ and $m,a$ are coprime, the product $A_z\times(B/M_z)$ acts freely on $F_z^\#$. This also gives $am\mid e-1$ if $e>1$.

## 4. Odd radicals at a primary subgroup

Assume $e>1$, fix $\ell\mid e$, and write $P_i$ for the Sylow $\ell$-subgroup of $F_i$, where the latter are defined by symmetry. Put
$$
             X_z=C_G(P_z),\qquad R_z=O_{2'}(X_z).
$$
All choices are equivariant under $N_G(E)$. We claim that
$$
  C_{X_z}(z)=F_z\times D_z,\quad X_z=R_zD_z,\quad
             C_{R_z}(z)=F_z,\quad C_{R_z}(E)=1 .
\tag{10}
$$
For the first equality apply the free action in §3 to (3) and (4). The resulting centralizer has unique involution $z$. Hence $z$ is isolated in $X_z$, and (8) holds with $X_z,R_z$. The normal odd subgroup $C_{R_z}(z)$ of $F_z\times D_z$ is contained in $F_z$. Conversely the image of $F_z$ in $X_z/R_z$ is normal by the factorization and is odd, hence trivial. This proves (10). In particular $P_z$ lies in the center of $R_z$. The groups $X_z,R_z$ are normalized by $H_z$, since $P_z$ is characteristic in $O_z$.

For each odd prime $r$ let $Q_z$ be the unique $E$-invariant Sylow $r$-subgroup of $R_z$. Existence follows from odd size of the Sylow set. The transporter between two such subgroups in $R_z$ is an $E$-invariant coset of odd size and contains an $E$-fixed element, necessarily one by (10). Every $E$-invariant $r$-subgroup of $R_z$ lies in $Q_z$. Indeed choose such a subgroup maximal among those containing the given one. If it is not Sylow, the quotient of its normalizer by it has order divisible by $r$ by the normalizer condition. An invariant Sylow subgroup in that quotient then lifts to a larger invariant $r$-subgroup.

In fact $D_z$ normalizes $Q_z$. The $z$-invariant Sylow $r$-subgroups of $R_z$ are permuted transitively by $C_{R_z}(z)=F_z$ by the same transporter argument. On that Sylow set $D_z$ centralizes the transitive abelian permutation group induced by $F_z$. Its permutation centralizer is abelian, since every commuting permutation agrees with some member of the transitive group at one point, hence everywhere. Perfectness makes the action of $D_z$ trivial. Also $B,K,w_z$ normalize $Q_z$ by uniqueness.

For $i=y,v$ we have
$$
                   C_{Q_z}(i)=(F_i\cap Q_z)\times U_{i,z}.
\tag{11}
$$
Here $U_{i,z}=1$ unless $\delta=1$ and $r=p$. A nontrivial $U_{i,z}$ is one of the two full root groups in $D_i$ belonging to the eigenlines of the split diagonal torus at $i$.

We give details of (11). Since $C_{Q_z}(E)=1$, the involution $z$ inverts the abelian group $C_{Q_z}(i)$. Its image in $Y_i$ lies in $L_i$ by oddness and is normalized by $M_zT_z$. If there is an odd nonidentity semisimple member, its eigenlines are distinct and the abelian image lies in the torus fixing the two lines separately. That pair is preserved by $M_z$ because all nonscalar members of this torus have the same eigenline pair. Since $z$ is a square in $M_z$, it preserves each line separately and centralizes the image. This contradicts inversion.

A nontrivial remaining image consists of unipotent elements with a common unique rational fixed point in the projective $\operatorname{SL}_2(q)$ coordinates. Indeed the centralizer of a nonidentity unipotent in $L_i$ consists of signed translations with that same fixed line. By (6) and the projective-torus calculation after it, $M_zT_z$ projects onto the full projective diagonal torus at $i$. The rational fixed point thus requires the split sign $\delta=1$, and $r=p$. The unipotent parameter group is invariant under every multiplier in $\mathbf F_q^\times$, so is the full additive group.

By (3) a member of $C_{Q_z}(i)$ is a product of an element in $O_i$ and the unique lift of its image in $D_i$. Its $O_i$ factor belongs to $F_i$, since $z$ inverts the member and acts trivially on $O_i/F_i$. To isolate the translation factor observe that $M_i\le B$ normalizes $C_{Q_z}(i)$ and centralizes $O_i$. On the translation group it supplies multipliers of order $m/2\ge2$, by taking squares of the diagonal determinant-one parameters. Commuting the lifts with one such nontrivial multiplier gives all translations, because the difference of that multiplier and one is invertible. This proves (11), including the direct product claim. Conjugation by $w_z$ interchanges the two groups $U_{y,z},U_{v,z}$. If roots occur they occur for all ordered pairs by equivariance, and $U_{i,j},U_{i,l}$ are opposite whenever $\{i,j,l\}=I$, by the swap $w_i$.

## 5. A common centralizer calculation

Keep the choice of $\ell\mid e$ and of $r$ in §4. Suppose roots occur and
$$
                   Q_z\cap Q_y=1.
\tag{12}
$$
Write $U=U_{z,y}\le D_z\cap Q_y$ and $U'=U_{y,z}\le D_y\cap Q_z$. Each normalizes the other's Sylow group by §4, so $[U,U']$ lies in the trivial intersection (12). Let $J=C_G(UU')$. We prove
$$
                              [P_z,P_y]=1.
\tag{13}
$$
The group $J$ contains $P_z$ since $D_z$ centralizes it and $Q_z\le C_G(P_z)$. Likewise it contains $P_y$. Also $B,K,w_v$ normalize $J$, the swap interchanging the two roots.

The centralizer of $U$ in $H_z$ is the full preimage of the scalar group times the translations in $Y_z$. This follows from (3) and the two-by-two calculation that a matrix commuting with a nonidentity upper translation has equal diagonal entries and zero lower off-diagonal entry. Commutation in the quotient gives actual commutation with the determinant-one translations, since $D_z$ maps injectively there. Thus
$$
                   C_{H_z}(U)=O_z Z_z U,
$$
where $Z_z\le B$ projects to the scalar 2-group of order $m$. This centralizer has cyclic Sylow 2-subgroup $Z_z$ and unique involution $z$, since $z$ is central in $H_z$. A Sylow 2-subgroup of $C_G(U)$ containing $z$ has a central involution. This belongs to $C_{H_z}(U)$ and hence equals $z$. Thus the Sylow subgroup lies in $C_{H_z}(U)$ and is cyclic.

If $|J|$ were even, an $E$-invariant Sylow 2-subgroup of $J$ would exist by odd size of the Sylow set. It is cyclic by the preceding calculation. Its unique involution centralizes $E$, so belongs to $I$ by (4). But $y,v$ invert $U$ and $z$ inverts $U'$, a contradiction. Therefore $J$ is odd.

We have $C_J(E)=1$. Indeed its members lie in $K$, where the kernels on $U,U'$ are respectively $A_z,A_y$ by the faithful action of the corresponding odd torus on translations. Their intersection is trivial by (5). Thus $C_J(v)$ is abelian and inverted by $z$. Its image in $Y_v$ is normalized by the projective diagonal torus and the swap $w_v$. A nonidentity semisimple member is impossible by the square argument in §4, since $z$ belongs to $M_z$ which normalizes $J$ and centralizes $v$. A nonidentity unipotent member would have to fix one of the two torus lines, impossible since the swap preserves neither. Hence $C_J(v)\le O_v$, and inversion puts it in $F_v$.

Every member of $P_v$ centralizes $U_{z,v}$, since this root lies in $Q_v\le X_v$. A member of $P_v$ centralizing $U$ as well would centralize $D_z$, generated by those two opposite roots by elementary row operations. This would force it to be fixed by $z$, which inverts $F_v$. Thus $C_J(v)\cap P_v=1$, and $\ell\nmid |C_J(v)|$ since $P_v$ is the Sylow $\ell$-subgroup of $F_v$.

By the transporter argument of §4 applied to the odd group $J$ with $C_J(E)=1$, its unique $E$-invariant Sylow $\ell$-subgroup contains $P_z,P_y$. It is inverted by $v$ and abelian because it contains no nonidentity $v$-fixed member. This proves (13). The prime $\ell$ here is the prime specifying $X_z$, regardless of the prime $r$ of $Q_z$.

## 6. The Sylow subgroup at the original prime

Take $r=\ell$. We show
$$
                            Q_z=P_z .
\tag{14}
$$
We have $P_z\le Z(Q_z)$ and $C_{Q_z}(z)=P_z$ by (10). Each $z$-fixed coset modulo $P_z$ has a fixed member by odd size. Thus $Q_z/P_z$ is abelian and inverted by $z$, and $Q_z'\le P_z$.

Define
$$
            W_y=C_{P_y}(P_z)=F_y\cap Q_z=C_{P_y}(P_v).
\tag{15}
$$
For the middle description, $C_{P_y}(P_z)$ lies in $X_z$ and is inverted by $z$, which is central modulo $R_z$. Thus this odd subgroup lies in $R_z$. It is $E$-invariant, so lies in $Q_z$ by §4. The reverse containment uses $Q_z\le C_G(P_z)$ and $r=\ell$. For the last equality conjugate by $w_y$, which centralizes $F_y$ and interchanges $P_z,P_v$. Define $W_z,W_v$ in the same way by permuting the letters. Each $W_i$ centralizes every $P_j$. Thus the product $W=W_z W_y W_v$ is an odd group and is normalized by $B$, since $B$ preserves each $P_i$.

If no roots occur, generation by the three fixed groups in (11) and (15) gives $Q_z=P_z W_y W_v$. Hence $[Q_z,z]=W_y W_v$ is normalized by $D_z$. The remaining $W_z$ is centralized by $D_z$. If roots occur, $U_{z,y}$ centralizes $W_z,W_y$ since it belongs to both $D_z$ and $Q_y$. Further
$$
                       [U_{z,y},W_v]\le P_y\cap Q_z=W_y .
$$
Indeed both factors lie in $Q_y$ whose derived subgroup lies in $P_y$, while $W_v\le Q_z$ and $D_z$ normalizes $Q_z$. Thus $U_{z,y}$ normalizes $W$, as does $U_{z,v}$ by symmetry. These opposite roots generate $D_z$. In either case $D_z$ normalizes $W$, and the same holds for $D_y$. If $W\ne1$ its proper normalizer has nontrivial normal odd subgroup and contains $B,D_z,D_y$, contrary to the two-cover assertion. We conclude $W=1$.

If roots occurred, then $Q_z\cap Q_y=1$. Indeed this intersection is $E$-invariant. At $z$ and at $y$ the fixed groups of the intersection are trivial by $W=1$, (11) and $D_i\cap O_i=1$. At $v$ they lie in the intersection of two opposite roots, also trivial. Generation by the fixed groups proves the claim. But §5 now yields $[P_z,P_y]=1$, contradicting $W_y=1$ and $P_y\ne1$. There are no roots, so $Q_z=P_z$. This proves (14) for every choice of $\ell\mid e$.

## 7. Other primes and the index

Still fix $\ell\mid e$. We show $R_z=F_z$ in (10), first considering a prime $r\mid e$, possibly different from $\ell$. Let $P_{z,r}$ be the Sylow $r$-subgroup of $F_z$. It lies in $Q_z$ by §4 and equals $C_{Q_z}(z)$ by (10). Suppose $Q_z>P_{z,r}$. Then $N_{Q_z}(P_{z,r})>P_{z,r}$. For $u$ in this normalizer,
$$
                                 u^{-1}u^z
$$
centralizes $P_{z,r}$ because $z$ centralizes it and $u$ normalizes it. This element is inverted by $z$ and so lies in the odd core of $C_G(P_{z,r})$ by (10) at the prime $r$. The subgroup generated by these commutators is an $E$-invariant $r$-subgroup of that odd core, since $E$ preserves the normalizer and centralizes $z$. By (14) at $r$ it lies in $P_{z,r}$. This is impossible, since at least one commutator is nonidentity and inverted by $z$. Thus $Q_z=P_{z,r}$.

Next let $r\nmid e$ and suppose $Q_z\ne1$. It has no $z$-fixed member other than one by (10). Formula (11) and generation by the fixed groups force both roots to occur, as $F_i$ has order prime to $r$ and $w_z$ interchanges the two groups. Again $Q_z\cap Q_y=1$ by the fixed groups. At $z,y$ one fixed group is already trivial, and at $v$ the roots are opposite. The conclusion (13) contradicts $W_y=1$ of (15), which concerned the original prime $\ell$. This excludes the remaining primes. We have proved
$$
          R_z=F_z,\qquad C_G(P_z)=F_z\times D_z
                  \quad\text{for every }\ell\mid e .
\tag{16}
$$
In particular this centralizer has unique involution $z$.

Let $T$ be Sylow at $\ell$ in $H_z$. It contains $P_z$ by normality. Hence $C_G(T)$ has unique involution $z$, since it contains $z$ and lies in (16). Therefore $N_G(T)\le H_z$, and $T$ is already Sylow in $G$ by the normalizer condition in any larger $\ell$-subgroup. This proves (1).

Finally the global index formula forces $e=1$, so $O_z=A_z$ is cyclic and is centralized by $D_z,B$ by (3) and (4). Formula (7) gives confinement for all its nonidentity members. The subgroup $D_zB$ maps onto $Y_z$ and has its order by $D_z\cap B=M_z$, hence meets $O_z$ trivially. Thus $H_z=O_z\times D_zB$. The plane group $J_z$ is the direct product of its odd scalars with the preimage of the determinant 2-part, by squaring on the odd scalars. This identifies $H_z$ with $J_z/C_{k/a}$ as in (2).

The proof uses the two-cover assertion only for centralizers of common fixed elements in §2 and the normalizer of $W$ in §6. In particular, (16) requires no uniqueness hypothesis about centralizers of individual inverted elements. The remaining upstream issues are the field quotient, (C), the smaller-group hypotheses of two-cover and the character calculation of the index. The exact divisor $k/a$ of (2) requires a separate argument.
