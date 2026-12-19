# A maximal singular space with a class member outside

**Theorem.** Under the B8 hypotheses with an extraspecial $\mathrm{GF}(2)$ witness of width $w\ge5$, write $M_x=C_G(x)$, $Q_x=O_2(M_x)$, $\Gamma_x=M_x/Q_x$ and $V_x=Q_x/\langle x\rangle$ as in [Width](Width.md). Let $\mathcal X=x^G$. Suppose $\Gamma_x$ preserves a totally singular $w$-space $W\le V_x$. Then
$$
                             \mathcal X\cap Q_x
                              \ \subseteq\ \pi^{-1}(W) ,                   \tag{1}
$$
where $\pi:Q_x\to V_x$ is the projection. In particular the natural action of $\mathrm{GL}_w(2)$ on its module plus the dual is excluded once there is a second class member in the core.

In fact, **before using** the requirement that $M_x$ realize the maximal elementary 3-rank in a 2-local, a class member in $Q_x$ with vector outside $W$ forces
$$
                              G\simeq PSL_{w+2}(2).                        \tag{2}
$$
The proof assumes simplicity and characteristic two type as in B8 and uses [Mutual](Mutual.md). It does not use a linear representation classification or the classification of permutation groups.

## 1. Recovering a linear group and its dual module

Suppose $y\in\mathcal X\cap Q_x$ has vector $v\notin W$. Use the notation $K=Q_x\cap Q_y$, $X=K/\langle x\rangle$, $k=\log_2|K|$ and $D$ from Mutual §2. Thus $X$ is totally singular, $v\in X$, $k\le w+1$, and $D$ is elementary of rank $2w-k$ with induced action on $X$ consisting of all additions of multiples of $v$ by functionals vanishing at $v$. Moreover
$$
                             [v^\perp,D]\le X                             \tag{3}
$$
by $[C_{Q_x}(y),C_{Q_y}(x)]\le K$.

The group $\Gamma_x$ acts faithfully on $W$. The kernel in the orthogonal stabilizer on this maximal singular space is a 2-group by the filtration $W\le V_x$, with quotient dual to $W$. Since $O_2(\Gamma_x)=1$, the kernel in $\Gamma_x$ is trivial. Also $W\cap X=0$. Otherwise a nonzero vector in that intersection could be moved by adding $v$, contradicting invariance of $W$. Hence $D$ fixes $W\cap v^\perp$ pointwise by (3). With $\ell=(v,-)|_W\ne0$, this gives
$$
          D|_W\le\{I+a\ell:a\in\ker\ell\},\qquad
          w-1\le 2w-k\le w-1 .
$$
We have equality and $D$ acts as this entire group.

The forms $\ell$ so obtained span $W^*$. Indeed their span $L$ is invariant under $\Gamma_x$. If proper, any nonzero $a$ annihilated by $L$ gives a nonidentity $I+a\ell$ acting trivially on $L$ and on $W^*/L$ in the dual action. The kernel of these two actions is a normal 2-subgroup by the same filtration argument. Thus a basis of forms occurs, and the elementary row additions in their dual basis prove $\Gamma_x|_W=\mathrm{GL}(W)$.

We construct an invariant complementary singular space directly. For each nonzero $\ell\in W^*$ consider the singular vectors over $\ell$ under $V_x\to W^*$ by pairing. They form an affine space for $W_0=\ker\ell$, since any two lifts differ by a member of $W$ and the norm difference is $\ell$ of that member. Each fiber has a class vector by transitivity. Its group $D$ just found is the whole kernel on $W_0$ in the stabilizer of $\ell$, and fixes the fiber pointwise since it fixes the initial class vector and $W_0$. Thus the action on this fiber is an affine action of $\mathrm{GL}(W_0)$ with its natural linear part.

Here is an elementary fixed-point calculation for this affine action, in dimension $m=w-1\ge4$. Write its translation part $f$, so $f(gh)=f(g)+g f(h)$. For $t_{ij}=I+e_{ij}$ an elementary addition, the square relation gives zero $j$ coordinate in $f(t_{ij})$. For $l$ different from $i,j$, choose $k$ different from $i,j,l$. Commutation with $t_{kl}$ gives
$$
                 e_{kl} f(t_{ij})=e_{ij}f(t_{kl}),
$$
so both vanish. Thus $f(t_{ij})=c_{ij}e_i$. For distinct $i,j,k$, the identity $t_{ij}t_{jk}=t_{jk}t_{ik}t_{ij}$ gives $c_{ik}=c_{jk}$. Hence $f(t_{ij})=(t_{ij}-I)b$ where $b_j=c_{ij}$ for any $i\ne j$. Generation by row additions gives a fixed point $b$, unique because the full linear group has no nonzero fixed vectors.

Denote this unique lift fixed by the $\ell$-stabilizer by $s(\ell)$, and put $s(0)=0$. This choice is equivariant. For distinct nonzero $\ell,\mu$, the difference $s(\ell)+s(\mu)+s(\ell+\mu)$ belongs to $W$ and is fixed by the simultaneous stabilizer of both forms. That stabilizer has no nonzero fixed vector in $W$. It contains all additions from the two-dimensional quotient to their common kernel, and the full general linear group on that kernel. This proves additivity. We now have natural dual coordinates
$$
               V_x=W\oplus W^*,\qquad q(a,\ell)=\ell(a)
$$
with $\Gamma_x=\mathrm{GL}(W)$ acting naturally on both factors.

## 2. The class vectors and a family of elementary subgroups

Every nonzero class vector is on one of the two summands. For a mixed vector $(a,\ell)$, §1 gives the full subgroup $I+b\ell$ on $W$, $b\in\ker\ell$, fixing the hyperplane there pointwise. The same argument on $W^*$ says this subgroup must fix $\{\mu:\mu(a)=0\}$ pointwise. This would require every $b\in\ker\ell$ to lie in $\langle a\rangle$, impossible. In particular all nonzero vectors on $S=W^*$ occur, with both lifts in the class, since one does and $\Gamma_x$ is transitive there.

For each $v=(0,\ell)$ the space $X$ above is precisely $S$. It has dimension $w$ and meets $W$ trivially, so is the graph of a map $W^*\to W$ vanishing at $\ell$. Its image lies in $W_0$ by perpendicularity to $v$, and the map $W^*/\langle\ell\rangle\to W_0$ is equivariant for the full $\mathrm{GL}(W_0)$, since the stabilizer of $v$ preserves $X$. There is no such nonzero map from the dual to the natural space in dimension at least three. Indeed the stabilizer of a nonzero functional fixes no nonzero vector by the kernel and addition argument of §1. This proves the assertion. The corresponding statements transport to every class member.

Let $A$ be the full preimage of $S$ in $Q_x$. It is elementary of rank $d=w+1$. All its nonidentity elements belong to the class and $A\le Q_a$ for each $a\in A-\{1\}$ by the intersection just computed. Its normalizer $N$ contains $M_x$ and all the $Q_a$ since they normalize any of their subgroups containing their center. On $A$ each $Q_a$ induces all transvections with center $a$, by the nonsingular commutator pairing and extension of functionals. Hence $N$ induces $\mathrm{GL}(A)$, and
$$
                         C_G(A)=A,\qquad N/A\simeq\mathrm{GL}_d(2).
$$
Indeed the centralizer lies in $M_x$ with trivial action on $S$, so lies in $Q_x$, and $S$ is its own perpendicular. In particular for any $a\in A-\{1\}$ one has $M_a\le N$ by transitivity, and $Q_a$ equals the inverse image in $N$ of the group of all transvections with center $a$ together with identity, by order.

Call the conjugates of $A$ the members of $\mathcal A$. Each class involution lies in exactly one member. To see uniqueness, two members through the same involution can be conjugated to one another by a conjugator fixing that involution, by transitivity in the target normalizer. Its centralizer lies in the original normalizer. Thus different members intersect trivially. For any class member $a$, the summand represented by its unique member of $\mathcal A$ in $V_a$ has the same properties as $S$ at $x$ by transport. In particular the class vectors outside that summand lie in the complementary dual summand.

## 3. Commuting members and a constant-rank calculation

Call two distinct members $A,B$ of $\mathcal A$ adjacent if some nonidentity elements in them commute. Write $A_0=A\cap N_G(B)$ and $B_0=B\cap N_G(A)$. Both are nontrivial by uniqueness of a member through a class point. They centralize each other since their commutator is in $A\cap B=1$. Conversely every nonidentity $b\in B_0$ fixes exactly $A_0$ on $A$, since an element centralizing $b$ normalizes $B$. The assertion with roles reversed holds too.

Use additive notation on the vector space $A$ and write $d_b$ for the action of $b$ on $A$ minus the identity. Thus $d_b$ maps $A/A_0$ into $A_0$ and is injective on this quotient for every nonidentity $b\in B_0$. Since all products $d_b d_{b'}$ vanish, the image $\mathcal D$ of $B_0$ under this correspondence is a binary subspace of $\operatorname{Hom}(A/A_0,A_0)$. Evaluation at any nonzero quotient vector is injective on $\mathcal D$, so $\dim B_0\le\dim A_0$ and likewise in reverse. Let $s$ be this common dimension. In particular
$$
     \dim\mathcal D=s,\qquad
     \text{every nonzero map in }\mathcal D\text{ has rank }r=d-s,\qquad
     \mathcal D u=A_0\ \text{for every }0\ne u\in A/A_0.                  \tag{4}
$$

We prove $r=1$. Suppose $r\ge2$ and fix $1\ne b\in B_0$. Put $U=d_b A$. We need some centralizers lifting to $N=N_G(A)$ and do not assume the extension of $\mathrm{GL}(A)$ by $A$ splits. Let $P=C_{\mathrm{GL}(A)}(I+d_b)$. For $g\in P$ choose a lift $c\in N$. Write
$$
                  cbc^{-1}=a b,\qquad a\in A .
$$
Since the left side is an involution, $a\in A_0$. Changing $c$ by an element of $A$ adds to $a$ an arbitrary member of $U$. Thus $\delta(g)=a+U$ is a well-defined function to $A_0/U$, satisfying
$$
                      \delta(gh)=\delta(g)+g\delta(h).
$$
Its zero set is exactly the members admitting a lift centralizing $b$. Such a lift normalizes $B$ by uniqueness and hence preserves $B_0$, so its action on $A$ preserves $\mathcal D$ by conjugation.

Choose splittings $A_0=U\oplus T$, $A=A_0\oplus J$, identifying $J$ with $U$ by $d_b$. The subgroup adding an arbitrary map $T\to U$ to the identity lies in $P$, as does the copy of $\mathrm{GL}(U)$ acting simultaneously on $U,J$ and fixing $T$. Both groups act trivially on $A_0/U$. The restriction of $\delta$ to the first is therefore additive and invariant under conjugation by the second. It vanishes because the span of the differences of this action is all of $\operatorname{Hom}(T,U)$. Indeed elementary row additions with $r\ge2$ give each elementary entry as such a difference. All these additions from $T$ to $U$ consequently preserve $\mathcal D$.

If $T\ne0$, take a rank-one map $T\to U$ and extend it by zero to an endomorphism $h$ of $A$. Conjugating $f\in\mathcal D$ by $I+h$ and subtracting $f$ gives $hf\in\mathcal D$, since $f$ vanishes on $A_0$. Some such $hf$ is nonzero by the evaluation assertion in (4), but it has rank one. Hence $T=0$ and $s=r$. Then $\delta$ is zero everywhere and the simultaneous $\mathrm{GL}(U)$ preserves $\mathcal D$. Identifying this space with a subspace of $\operatorname{End}(U)$ using $J\simeq U$, it is invariant under ordinary conjugation by $\mathrm{GL}(U)$. Here $r=d/2\ge3$. For any transvection $t$ the difference $t f t^{-1}-f$ has rank at most two by writing it as the sum of two terms each using a rank-one difference. Thus it is zero by (4). An endomorphism commuting with all elementary row additions is scalar, as is seen by commuting with the individual matrix units. This contradicts $\dim\mathcal D=r\ge3$. The claim follows.

## 4. The geometry of the family

For an adjacent pair $A,B$ the subgroups $A_0,B_0$ are now hyperplanes. Write $\ell\in A^*$ for the nonzero form vanishing on $A_0$. For $0\ne a\in A_0$ let $b_a$ be the unique member of $B_0$ inducing $I+a\ell$ on $A$, as provided by (4). Thus $b_a\in Q_a$ by §2. Mutual gives $a\in Q_{b_a}$, so the transvection on $B$ induced by $a$ has center $b_a$ and fixed hyperplane $B_0$. In particular the two assignments by transvection centers are inverse.

For any $t\in A-A_0$ the member $B^t$ differs from $B$ and has the same hyperplane at $A$. It is independent of the choice of $t$ since $A_0$ normalizes $B$. Moreover $b_a^t=a b_a$. For each $u\in B-B_0$ one has $a^u=a b_a$ by the inverse assignment. Thus $A^u=B^t$ by uniqueness. The triple of members $A,B,B^t$ is symmetric in its points and determined by any two of them, since $t$ interchanges the last two and $u$ interchanges the first and last. This prescription is invariant under conjugation.

There are exactly two neighbors for this hyperplane. Indeed if $B'$ is any neighbor with the same hyperplane, take its corresponding $b'_a$. Both $b_a,b'_a$ are in $Q_a$ and induce the same transformation on $A$, so their product lies in $A$ by $C_G(A)=A$. Neither belongs to $A$. Thus their vectors on $V_a$ both lie in the complementary dual summand from §2. Their sum lies in the summand represented by $A$, forcing equality of the two vectors. Hence $b'_a=b_a$ or $a b_a$ and $B'$ is $B$ or $B^t$. If at least one neighbor exists, every hyperplane occurs by $\mathrm{GL}(A)$.

Two distinct neighbors of $A$ are adjacent. For distinct hyperplanes choose a nonzero $a$ in their intersection. The two corresponding class members belong to $Q_a$ with vectors in one totally singular summand, hence commute. For equal hyperplanes the two neighbors are in the triple just described. Therefore each connected component of the adjacency graph is a clique. Each has odd size, either one or $1+2(2^d-1)=2^{d+1}-1$. The components of the commuting graph on $\mathcal X$ are precisely the unions of the nonidentity parts of the members in these cliques, since each member is abelian. Their sizes are odd too.

For clarity we give the connectedness argument. Let $H$ stabilize such a component $\Delta$ of the commuting graph. Each class involution in $H$ lies in $\Delta$ by a fixed point on this odd set. If $g\notin H$ and $R$ is a nontrivial Sylow 2-subgroup of $H\cap H^g$, choose $R$-fixed class points $a,b$ in $\Delta,\Delta^g$. Put $D=O_2(N_G(R))$. Since $D\langle a\rangle$ lies in a Sylow 2-subgroup with central class involution by Width §1, the points $a^t$ for $t\in D$ lie in the same component as $a$. Likewise for $b$. Thus $D\le H\cap H^g$ and $D=R$. Characteristic two type gives $a\in C_G(R)\le R$, a contradiction. Hence a proper $H$ would be strongly embedded. All its involutions would be conjugate to a fixed involution in $H^g$, since each such product has odd order. An even order gives a central involution in both subgroups, as each contains the centralizer of any involution in it by strong embedding. But $H$ contains $M_a$ for $a\in\Delta$, hence a lift of a nonzero mixed singular vector at $a$, an involution outside $\mathcal X$ by §2. This excludes proper $H$. Transitivity on $\mathcal X$ therefore gives connectedness.

There is more than one member of $\mathcal A$ by simplicity. We have proved that $\mathcal A$ has $2^{d+1}-1$ members, each pair determining a unique conjugation-invariant triple.

## 5. Coordinates from the triples

Fix $A$ and label the two members over each nonzero $\ell\in A^*$ by $(\ell,0),(\ell,1)$ in either order. Conjugation by $a\in A$ changes their last bit by $\ell(a)$. For different nonzero $\ell,\mu$ the third point of the triple on $(\ell,i),(\mu,j)$ has form
$$
                        (\ell+\mu,i+j+f(\ell,\mu)).
$$
Indeed $\ker\ell\cap\ker\mu$ fixes the first two and therefore the third, whose label form must lie in their span. A repeated label form would give the triple through $A$ by §4, which is excluded by the distinct forms. The last-bit formula follows by translating the first two bits independently by $A$. The function $f$ is symmetric and takes the same value on all pairs of different nonzero members of the plane $\langle\ell,\mu\rangle$ by the triple rule. Extend it by zero on equal and zero inputs.

Changing the labeling at each form by a bit $t(\ell)$, with $t(0)=0$, changes $f$ by $t(\ell)+t(\mu)+t(\ell+\mu)$. Thus the function
$$
 D(\ell,\mu,\nu)=f(\ell,\mu)+f(\ell+\mu,\nu)
                         +f(\mu,\nu)+f(\ell,\mu+\nu)
$$
does not depend on the labeling, and is invariant under the whole linear group on the forms by the action of $N$. It vanishes on dependent triples. In fact the restriction of $f$ to a plane can be made zero by changing just one label there. It is constant on independent triples. On four independent forms the identity
$$
 D(b,c,e)+D(a+b,c,e)+D(a,b+c,e)+D(a,b,c+e)+D(a,b,c)=0
$$
by cancellation gives five copies of this constant, hence zero. Thus $D=0$ everywhere.

The law $(\ell,i)+(\mu,j)=(\ell+\mu,i+j+f(\ell,\mu))$ on $A^*\times\mathbf F_2$ is consequently associative, commutative and of exponent two with zero $(0,0)$. Label $A$ by $(0,1)$. The members of $\mathcal A$ are the nonzero vectors of this $(d+1)$-dimensional binary space and the third point on every pair is their sum, including the pairs with equal form or with $A$. All conjugations preserve the triples and therefore extend to linear maps by fixing zero. The action is faithful by simplicity and transitivity. Its order is
$$
                  (2^{d+1}-1)2^d |\mathrm{GL}_d(2)|
                        =|\mathrm{GL}_{d+1}(2)|
$$
by the point stabilizer and the same count in the full linear group. Over the binary field the general and special linear groups agree and have trivial center. This proves (2).

## 6. Comparing the 3-ranks

In the above action $\Gamma_x\simeq\mathrm{GL}_w(2)$ and $Q_x$ is a 2-group. Thus $M_x$ has 3-rank $\lfloor w/2\rfloor$. Indeed an elementary abelian 3-subgroup of a faithful binary linear group needs two dimensions per independent character by Width §1, and independent two-dimensional rotations attain the bound. They lift through the kernel by taking a Sylow 3-subgroup in their inverse image.

In $\mathrm{GL}_{w+2}(2)$ take the group of additions from the quotient by a two-space to that two-space. This is a nontrivial elementary 2-group normalized by the block diagonal $\mathrm{GL}_2(2)\times\mathrm{GL}_w(2)$, so its normalizer is a 2-local of 3-rank at least $1+\lfloor w/2\rfloor$. This contradicts the hypothesis that $M_x$ realizes $e_3$. It proves (1). In the natural module plus dual action any nonzero class vector is outside at least one of the two invariant maximal singular spaces, so a second class member in the core excludes that action.

The proof uses finite vector spaces of dimensions at most $w+2$, subgroup tables, paths of length bounded by the size of the conjugacy class, and matrices on the given spaces. It treats a class vector outside the invariant space. The case where all class vectors lie inside that space requires a further argument. The [checks](linear_checks.py) cover the translation-part calculation, the triple law and the small binary linear reference geometry.


