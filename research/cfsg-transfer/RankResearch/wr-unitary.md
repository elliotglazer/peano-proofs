# The unitary sign from the centralizer and index

Let $q=p^f$ be odd, $F=\mathbf F_q$, $K=\mathbf F_{q^2}$, $\bar x=x^q$ and $N(x)=x\bar x$. Write $\operatorname{GU}_2(q)$ for the full isometry group of a nonsingular Hermitian plane over $K$, and $D$ for its scalar subgroup of odd order $d\mid q+1$. Let $G$ be finite nonabelian simple with one class of involutions. Suppose for one involution $z$ that
\[
 H=C_G(z)\simeq\operatorname{GU}_2(q)/D,\qquad
 [G:H]=q^2(q^2-q+1).
 \tag{1}
\]
For the wreathed case $q\equiv3\bmod4$. The proof below allows every odd $q\ge3$ and every such $d$. In particular neither $d=(3,q+1)$ nor confinement of odd scalars is an input.

**Theorem.** There is a faithful doubly transitive action of $G$ on $q^3+1$ points. For two of the points $\infty,0$,
\[
 G_\infty=P\rtimes X,\qquad G_{\infty,0}=X,\qquad
 |P|=q^3,\qquad X\ \text{cyclic of order }(q^2-1)/d .
 \tag{2}
\]
Here $P$ is a Sylow $p$-subgroup and is regular off $\infty$. The unique involution of $X$ is $z$, the subgroup $U=C_P(z)$ is central in $P$ of order $q$, and $P/U$ is abelian with $X$ acting freely away from the identity. The action of $H$ on the fixed set of $z$ is the rational projective-line action. The [coordinate proof](wr-coordinates.md) then gives $G\simeq\operatorname{PSU}_3(q)$ and $d=(3,q+1)$.

The proof replaces the character bounds and the defect-zero step of [the semidihedral action argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-action.md). It uses the finite local group results of volume I, the strong-embedding result of volume II, and the [isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) at the proper subgroup specified in Section 3. No smaller wreathed recognition or compatibility of character twists is needed here. As throughout these notes the results cited are mathematical premises with their indicated paper proofs.

## 1. The two plane tori

Choose $0\ne\theta\in K$ with $\bar\theta=-\theta$ by subtracting the conjugate of an element outside $F$. We can use the plane form
\[
       J_0=\theta\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
For any nonsingular Hermitian form there is a vector of nonzero length. If all lengths vanished, the length of $u+a v$ for $a=1,\theta$ would force both parts of every pairing to vanish. Scale the vector to length one by norm surjectivity and continue on the nonsingular perpendicular complement. This gives an orthonormal basis and proves equivalence of the plane forms, using [I, c03:finite](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/03-characters.tex).

An isometry $g$ satisfies $\bar g^{\mathsf T}J_0g=J_0$, while $g^{\mathsf T}J_0g=(\det g)J_0$. Thus $\bar g=(\det g)^{-1}g$, and division by any nonzero entry leaves a rational matrix. Precisely the matrices
\[
          c A,\qquad A\in\operatorname{GL}_2(F),\qquad
          c\in K^\times,\quad N(c)\det A=1
 \tag{3}
\]
occur. Passing to $A$ projectively gives a surjection $H\to\operatorname{PGL}_2(F)$. Its kernel $Z$ is the norm-one scalar group modulo $D$, cyclic of order $s=(q+1)/d$. This is the whole center since a central projectivity commutes with the translation groups at every point and hence fixes each of their unique fixed points. In particular $z$ is the image of $-I$. The determinant-one subgroup of the full plane group is exactly $\operatorname{SL}_2(F)$ by the bar identity. It embeds in $H$ since $D$ is odd. Denote the image by $L$. The determinant on the full group is onto the norm-one scalars by using an orthonormal basis. On $D$ it is squaring. Thus $H/L$ is cyclic of order $s$.

The isotropic lines of the plane are the rational projective points, since the ratio of the two coordinates of an isotropic vector is in $F$ when the second coordinate is nonzero. At the line of the first basis vector take the translations $U$ represented by upper unitriangular matrices $u_b$ for $b\in F$. Let $X$ be the image of the diagonal group in the coordinates of (3). Its members are represented by
\[
            \operatorname{diag}(r,\bar r^{-1}),\qquad r\in K^\times .
\]
It is cyclic of order $(q-1)s$, contains $Z$ and acts on $U$ by all multipliers $N(r)$ in left conjugation. It is the full inverse image of the subgroup fixing both end lines pointwise in the projective group. Counting rational ordered bases and dividing by $q-1$ gives
\[
 \begin{split}
 |H|&=q(q^2-1)s,\qquad |G|=q^3(q^3+1)(q^2-1)/d,\\
 N_H(U)&=UX,\qquad C_H(U)=UZ .
 \end{split}
 \tag{4}
\]
Indeed a nonidentity translation has a unique fixed point and a rational projectivity fixing it is affine. Among these affine maps precisely the translations commute with $U$. In particular $U$ is Sylow at $p$ in $H$, and any nontrivial $p$-subgroup of $H$ has a unique common fixed point on this line.

The matrix
\[
                j=\begin{pmatrix}0&\theta\\\theta^{-1}&0\end{pmatrix}
 \tag{5}
\]
gives a noncentral involution interchanging the end lines. It normalizes $X$ and acts there by $r\mapsto\bar r^{-1}$ modulo $D$. Thus $C_X(j)=Z$, since $N(r)\in F^\times\cap D=1$ for a fixed coset. The same holds for any interchanger in $H$ because two interchangers differ by a member of $X$. In particular $j$ inverts the odd-order subgroup of $X$ supported on primes dividing $q-1$, represented by members of $F^\times$.

Each involution of $H$ has a unique involution lift under the quotient by $D$, since squaring on $D$ is bijective. The noncentral ones have two different eigenvalues $1,-1$, and their eigenlines are orthogonal and nonsingular. Consequently they have no fixed point on the rational projective line. Choosing an orthonormal eigenbasis proves that they form one $H$-class. A centralizer preserves the unique lift, so for the four-group $E=\langle z,j\rangle$ its centralizer $T=C_G(E)=C_H(j)$ is the full diagonal norm-one group in that eigenbasis, modulo $D$. In particular
\[
             |T|=(q+1)^2/d,\qquad T/Z\simeq C_{q+1}.
 \tag{6}
\]
The latter group fixes the two eigenlines individually on the projective line over $K$. It is the full rational subgroup fixing them individually. Indeed a nonidentity generator has two conjugate eigenlines and the matrices fixing these lines individually have eigenvalues $a,\bar a$, modulo rational scalars, giving order $(q^2-1)/(q-1)$.

For each $i\in E^\#$ write $H_i=C_G(i)$ and $Z_i=Z(H_i)$. All the preceding statements apply there by involution conjugacy. In particular $T=C_{H_i}(i')$ for either other member $i'$ of $E^\#$, and $T$ is abelian. A swap of orthonormal eigenvectors in $H_i$ interchanges the other two involutions and fixes $i$. These swaps induce the full symmetric group on $E^\#$ with kernel $T$ in $N_G(E)$.

## 2. An exclusion at the defining prime

No nonidentity $p$-subgroup of $G$ is normalized by $E$. Indeed for such a subgroup $R$ each $C_R(i)$ for $i\in E^\#$ is an $E$-invariant $p$-subgroup in $H_i$. If nontrivial it determines a unique fixed point in the rational line of $H_i$, so the other involutions of $E$ must fix that point. They are noncentral in $H_i$ and have no such fixed point. Hence all three centralizers are trivial, forcing $R=1$ by coprime generation [I, c02:hyperplanes](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/02-solvable.tex). In particular
\[
   p\nmid |A|\qquad\text{for every odd-order subgroup }A
       \text{ normalized by }E.
 \tag{7}
\]
The Sylow $p$-subgroups of $A$ form a set of odd size on which $E$ acts, so there is a fixed Sylow subgroup.

Two consequences will be useful.

* If $y\in X$ has odd prime order dividing $q-1$, then $p\nmid |C_G(y)|$. In $H$, the projective image of $y$ is a nonidentity rational diagonal element of odd order. Its centralizer fixes the two end lines individually since an interchange would invert that image. Thus $C_H(y)=X$. In a Sylow $2$-subgroup of $C_G(y)$ containing $z$, a central involution commutes with $z$, so it belongs to $X$ and is $z$. The Sylow subgroup therefore lies in $X$, and is cyclic. It is central in its normalizer since its automorphism group has order a power of two and the normalizer modulo the centralizer has odd order. Burnside transfer [I, c02:burnside] gives a characteristic normal odd complement, characteristic by uniqueness. The involution $j$ inverts $y$ by (5), so this complement is $E$-stable. Apply (7).
* For distinct commuting involutions $i,i'$ one has
\[
                            L_i\cap Z_{i'}=1 ,
 \tag{8}
\]
where $L_i$ denotes the determinant-one subgroup in the chosen plane realization at $i$. To prove it use $E=\langle i,i'\rangle$, which we may do since all such four-groups are conjugate by Section 1. A member $x$ of the intersection belongs to $T$. The swap in $H_i$ inverts $x$ by interchanging the entries of a diagonal determinant-one lift. The swap in $H_{i'}$ fixes $x$ since it is central there. Their product induces a three-cycle, so its cube lies in the abelian $T$ and centralizes $x$. As the product inverts $x$, this gives $x^2=1$. The only involution in $L_i$ is $i$ by determinant one in odd characteristic, and the only involution in $Z_{i'}$ is $i'$. This proves (8).

## 3. Centralizers of scalars

We claim
\[
      C_G(c)=H\quad (c\in Z^\#),\qquad
      N_G(A)\le H\quad (1\ne A\le Z).
 \tag{9}
\]
For $c$ of even order the first assertion follows by taking its involution power. For $c$ of odd order set $C=C_G(c)$, a proper subgroup by simplicity and containing $H$.

Suppose a conjugate of $z$ in $C$ distinct from $z$ commutes with $z$. This conjugate lies in the unique noncentral involution class of $H$. By (1) the index of $H$ in $G$ is odd. Thus every involution in $C$ is $C$-conjugate into $H$ and so to $z$. Its full $G$-centralizer lies in $C$ by conjugating $H$. If $C$ and $g C g^{-1}$ share an involution, write it as $h z h^{-1}=g k z k^{-1} g^{-1}$ with $h,k\in C$. Then $h^{-1}g k\in H$, giving $g\in C$. This makes $C$ strongly embedded.

Here we use the completed strong-embedding argument of volume II, [e01:reduction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/01-reduction.tex) with the three assertions proved there in later chapters, and [e02:borel](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/02-models.tex). In a finite nonabelian simple group with a strongly embedded subgroup all involutions in a Sylow $2$-subgroup commute. Our specific $H$ contradicts this in both residues.

* If $4\mid q+1$, in orthonormal coordinates choose $a$ of order four in the norm-one group. Let $t$ swap the coordinates and take $x=\operatorname{diag}(a,1)$. The subgroup generated by $x,t$ lies in the product of two diagonal cyclic groups of order four extended by the swap. The two involutions $t,x^{-1}t x$ have product of order four, still of order four modulo the odd $D$.
* If $4\mid q-1$, choose $x$ generating the Sylow $2$-subgroup of $X$, of order $2(q-1)_2$ with $(q-1)_2$ the $2$-part of $q-1$. By (5) the group $\langle x,j\rangle$ is a $2$-group and $j(x^{-1}j x)=x^{q+1}$ has order $(q-1)_2\ge4$.

We are left with $z$ isolated in $C$. The [isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) applied **in $C$** gives $z O\in Z(C/O)$ for $O=O_{2'}(C)$, the largest normal odd-order subgroup. Consequently $C=O H$. Indeed every $C$-conjugate of $z$ belongs to $O\langle z\rangle$ and is conjugate to $z$ by a member of $O$ by Sylow conjugacy there. As $E\le H$, (7) gives $p\nmid |O|$.

For each $i\in E^\#$ consider $C_O(i)$ in $H_i$. It is normalized by $T$ and its projective image $J$ in $\operatorname{PGL}_2(F)$ has odd order prime to $p$. We show that $J$ lies in the image of $T$. This is automatic if $J=1$. Otherwise every nonidentity member of $J$ has two distinct eigenlines over $K$, since a repeated eigenvalue would give a scalar or a projective element of order $p$. On the union of the fixed points of these nonidentity elements take one representative per $J$-orbit, with stabilizer orders $a_1,\ldots,a_l$. Count pairs of a point and a nonidentity stabilizing element to obtain
\[
       \sum_{k=1}^l (1-1/a_k)=2-2/|J|.
\]
There are exactly two terms, since each term is at least $2/3$ and less than one, and the right side is strictly between one and two. As each $a_k\le |J|$, both equal $|J|$. Hence $J$ fixes two points individually. The image of $T$ normalizes $J$, so it preserves the unordered pair and its squares fix both points. The cyclic image of order $q+1$ has a nontrivial square even for $q=3$. This square has exactly the eigenlines of the torus as its fixed pair. By (6) the pointwise stabilizer of those lines among rational projectivities is precisely the image of $T$. Thus $C_O(i)\le T$, since $Z_i\le T$ as well.

The odd group $O$ is solvable by [I, c11:odd](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/11-conclusion.tex). Coprime generation by the three $C_O(i)$ now gives $O\le T\le H$, proving $C=H$. Finally a normalizer of any nontrivial subgroup of $Z$ normalizes the common centralizer $H$ in (9). It then fixes the unique central involution $z$ of $H$, so belongs to $H$. In particular, no two distinct elements of $Z$ are $G$-conjugate.

## 4. Recovering a full Sylow subgroup

Put $M=C_G(U)$. By (4), $M\cap H=UZ$. For each prime $r\mid s$ let $Z_r$ be the Sylow $r$-subgroup of $Z$. It is Sylow in $M$, since otherwise its normalizer in a larger $r$-subgroup would be larger by normalizer growth, whereas
\[
        N_M(Z_r)\le M\cap H=UZ
\]
by (9) and $p\nmid s$. Consequently $Z$ is a Hall subgroup of $M$.

For each $r\mid s$ apply [I, c02:transfer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/02-solvable.tex) with the subgroup $Z$ of $M$ and the primary target $Z_r$. There is no fusion in $Z$ by (9). The transfer restricts on $Z_r$ to the $[M:Z]$ power, an automorphism, and kills the other primary factors. The product of these transfers therefore has a kernel $B$ with
\[
            M=B\rtimes Z,\qquad (|B|,s)=1 .
\]
Here $B$ has odd order and contains the central subgroup $U$ of $M$. Also $C_B(z)=U$. If $z$ stabilizes a coset in $B/U$ it fixes a representative, by odd cardinality. It thus acts without nonidentity fixed points on $B/U$. For such an automorphism $\alpha$ of order dividing two, $v\mapsto v^{-1}\alpha(v)$ is injective by the fixed-point condition, hence onto, and $\alpha$ inverts its values. Inversion being an automorphism, $B/U$ is abelian. Now $B'\le U\le Z(B)$, so $B$ is nilpotent. Its unique Sylow $p$-subgroup $P$ is also the unique Sylow $p$-subgroup of $M$. It contains $U$, satisfies $C_P(z)=U$ and is normalized by $X$, which normalizes $M$.

We have
\[
                            N_G(U)=M X .
 \tag{10}
\]
Indeed any element normalizing $U$ normalizes $M$. After multiplying by a member of $M$ it normalizes $Z_2$ by Sylow conjugacy in $M$, so centralizes $z$. It then belongs to $N_H(U)=UX$. This proves (10). By (4) the $p$-part of $|G|$ is $q^3$. Normalizer growth within a Sylow $p$-subgroup containing $U$ shows that $|N_G(U)|_p>q$. Since $X$ is a $p'$-group, $P>U$.

No nonidentity member of $X$ fixes an element in $P\setminus U$ by conjugation. It suffices to check prime-order members. Those in $Z$ have centralizer $H$ by (9), with $P\cap H=U$. All others have odd prime order dividing $q-1$, since $X/Z$ has order $q-1$ and the unique involution is in $Z$. Apply Section 2. The same freeness holds on $(P/U)^\#$ by fixed-point lifting [I, c02:fixed], or by taking a prime-order member and observing its orbits on a fixed coset of size $q$.

Write $|P/U|=p^b$, where $0<b\le 2f$. Freeness gives
\[
           (q^2-1)/d\mid p^b-1 .
\]
If $b<2f$, the common divisor of $p^b-1$ and $p^{2f}-1$ is $p^{(b,2f)}-1\le q-1$ by the Euclidean algorithm. But $d$ is odd and divides $q+1$, so $(q^2-1)/d=(q-1)s>q-1$. Therefore $b=2f$ and $P$ is Sylow in $G$.

## 5. The action and the rational line

Use left conjugation on the Sylow $p$-subgroups, with $\infty=P$ and $0=jPj^{-1}$. Their intersection is normalized by $z$ and by $j$, which interchanges them. Section 2 forces trivial intersection, so they are distinct. A $p$-element normalizing a Sylow $p$-subgroup belongs to it, since together they generate a $p$-group. Hence the $P$-orbit of $0$ has $q^3$ members. On the other hand $P X\le N_G(P)$ and (4) bounds the number of Sylow subgroups by $q^3+1$. Both bounds are attained. Thus $G_\infty=PX$, $P$ is regular on the other points, and the action is doubly transitive. It is faithful by simplicity. The group $X$ fixes $0$ by (5) and has the full order of the two-point stabilizer.

Writing finite points as $g0$ with $g\in P$, the fixed set $\Delta$ of $z$ consists of $\infty$ and the $q$ points $u0$ with $u\in U$. Since $H\cap PX=UX$, the $H$-orbit of $\infty$ has size $q+1$, hence fills $\Delta$. Its stabilizer $UX$ identifies it with the rational projective line in Section 1. The second end line corresponds to $0$ by (5). This proves (2) with all the asserted local identifications.
