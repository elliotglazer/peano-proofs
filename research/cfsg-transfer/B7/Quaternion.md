# Three quaternion factors in the residual case at three

Retain **all** the assumptions of [ClauseC.md](ClauseC.md), including failure of the first alternative in the uniqueness condition. In particular $P=E\rtimes\langle y\rangle$ is the Sylow 3-subgroup with elementary base of order 27, $z$ generates its center, $W=O_{3'}(M)$, and $Q$ is a $P$-invariant Sylow 2-subgroup of $W$. Write $D=O_2(M)$, $T=C_Q(y)$ and let $t$ denote the central involution of $T$. We use $[B,c]=\langle b^{-1} b^c:b\in B\rangle$ and $\Phi(B)=B^2[B,B]$ for a 2-group.

**Theorem.** The following hold.

1. $X=[Q,z]=[D,z]$ is either the direct product of three quaternion groups of order eight, or their central product with all three central involutions identified. There are factors $X_1,X_2,X_3$ permuted cyclically by $y$. The group $E$ acts by the three independent rotations of their quaternion axes. Writing $t_i$ for the involution of $X_i$, we have $t=t_1t_2t_3$ and
   $$
       Q=X C_Q(z),\qquad [X,C_Q(z)]=1,\qquad X\cap C_Q(z)=X'=Z(X).
   $$
   The same holds for $D$ in place of $Q$.
2. $[W,z]\le D$, $X\lhd W$, and $W$ acts trivially on $X/Z(X)$. For $R=\langle z^K\rangle\le E$ with $K=N_M(E)/C_M(E)$, one has $[W,R]\le D$ and $[D,R]\lhd M$.
3. Either $t$ is central in $M$, giving $M=C_G(t)$, or the following specific alternative holds. $K\cong S_4$ acts on four weight lines of multiplicity one, $R=E$, and $[D,E]$ has order $2^{11}$. It is the quotient of $Q_8^4$ by the single central relation $t_1t_2t_3t_4=1$. Its four distinct central involutions from the factors form the $M$-orbit of $t=t_4$. In particular $[M:C_M(t)]=4$ in this case.

The assertions use characteristic two type, solvability of $M$, and the local information in clause C. They require no assumption about the classification of simple sections.

## 1. How far the action of the central element reaches

We first handle $B=Q$ or $D$ simultaneously. The results of [ClauseC.md, §§3,6](ClauseC.md) give the following facts. The $P$-action on $B$ is faithful. On $V=B/\Phi(B)$ the subspace $[V,z]$ has dimension six with three pairs of weights
$$
                 \pm\lambda_1,\quad\pm\lambda_2,\quad\pm\lambda_3 .
$$
The $\lambda_i$ are a basis of $E^*$, take value one at $z$, are cycled by $y$, and sum to $\sigma$. The only other possible weights are $0,\pm\sigma$. For $B=D$ the same proof applies since $C_D(y)\le T$ and $z$ acts faithfully on $D$. Until we compare them the two weight bases need not be assumed identical.

Put $U=\Phi(B)$. The map $C_B(y)\to C_V(y)$ is onto since every invariant coset of $U$ has a fixed representative by orbit counting. The image has nontrivial $z$-action, so
$$
                       C_U(y)\le Z(T).
$$
Indeed $C_B(y)$ maps onto the elementary plane $T/Z(T)$ by irreducibility of $z$ there, and $z$ fixes the cyclic center. If $C_U(y)$ mapped to that entire plane the quotient $C_B(y)/C_U(y)$ would have trivial $z$-action.

We claim $z$ centralizes $U$. Otherwise it acts nontrivially on $U/\Phi(U)$ by fixed-coset lifting and generation modulo squares and commutators. A weight nonzero at $z$ then gives a $y$-cycle of three weight spaces since the fixed weights of $y$ vanish at $z$. Summation along the cycle gives a $y$-fixed vector moved by $z$ over $\mathbf F_4$. Extension of scalars preserves kernels and their dimensions. This contradicts the surjection of $C_U(y)$ onto the fixed space over $\mathbf F_2$ and trivial action there.

Write $X_B=[B,z]$. This is normal in $B$ by the product formula for commutators. Every coset of $X_B$ is $z$-invariant, hence has a fixed representative, giving $B=X_B C_B(z)$ and then $X_B=[X_B,z]$ by writing the fixed representative first. The actions of $b,b^z$ on $U$ coincide for every $b\in B$, so $X_B$ centralizes $U$. For $c\in C_B(z)$ the commutators $[c,x]$ with $x\in X_B$ lie in $U$ and commute with $X_B$. Thus $x\mapsto[c,x]$ is a homomorphism into $X_B\cap U$ unchanged by replacing $x$ by $x^z$. It kills $[X_B,z]$, proving $[C_B(z),X_B]=1$.

On the abelian group $X_B/X_B'$ the difference map of $z$ is surjective since $[X_B,z]=X_B$, hence injective. But $X_B\cap U$ is fixed by $z$. It follows that
$$
 X_B'=X_B\cap U=X_B\cap C_B(z)=\Phi(X_B),\qquad
 X_B/X_B'\cong[V,z].
$$
Here squares lie in $U$, and $X_B'$ is central in $X_B$. Commutators square to one since $[a,b]^2=[a^2,b]$ in this group of class at most two. Thus $X_B'$ is elementary abelian. It is central in $B$ too.

## 2. Squares and the shapes of the factors

On the binary six-space $X_B/X_B'$ commutation gives an alternating bilinear map to $X_B'$. Squaring gives a quadratic map to the same space with that polar pairing. Both are well-defined because $X_B'$ is central elementary abelian. Write $V_i$ for the binary plane associated to $\pm\lambda_i$.

Distinct planes commute. Indeed in the extension to $\mathbf F_4$ a nonzero cross pairing would give a weight of $X_B'$ of the form $\pm\lambda_i\pm\lambda_j$ for $i\ne j$. As $z$ acts trivially on $X_B'$ only differences are possible. Cycling by $y$ and negating give two disjoint cycles of three such differences, using independence of the basis. Each contributes a fixed dimension. But $C_{X_B'}(y)\le C_U(y)$ is elementary abelian in the cyclic group $Z(T)$ and has dimension at most one.

Let $t_i$ be the pairing of a basis of $V_i$, allowing the identity for the moment. It is fixed by $E$, since every invertible binary two-by-two matrix has determinant one. The three $t_i$ generate $X_B'$ by the vanishing of the cross pairings. On the three nonzero vectors in $V_i$ the square map is constant by $z$-invariance, and polarization shows this constant is $t_i$.

The subspace of $y$-fixed vectors in the six-space is a plane, projecting isomorphically to each $V_i$. A basis there lifts to elements of $C_{X_B}(y)$ by the same fixed-coset argument. Their commutator is $t_1t_2t_3$. It equals $t$ since $C_{X_B}(y)$ maps onto $T/Z(T)$ by nontrivial $z$-action, and therefore is nonabelian with derived group $\langle t\rangle$. Thus each $t_i$ is nontrivial by cycling. Any relation among the three is either their product, already excluded, or implies equality of two and therefore of all three. They are consequently either independent or equal.

Let $B_i$ be the preimage of $V_i$ in $X_B$ and put $X_i=[B_i,z]$. For lifts $a,b$ of a basis the group $H=\langle a,b\rangle$ has $a^2=b^2=[a,b]=t_i$ and is quaternion of order eight by reducing to the eight words $a^\epsilon b^\delta t_i^\eta$, with exponents zero or one. We have $B_i=H X_B'$ and $B_i'=\langle t_i\rangle$. On $B_i/B_i'$ the difference map of $z$ has image of order four since its fixed subgroup is $X_B'/B_i'$. This follows from the fixed-free action on $V_i$. Hence $X_i$ has order at most eight. It maps onto $V_i$ and contains $t_i$ by commutation, so it is itself quaternion by the preceding presentation. Its center is $\langle t_i\rangle$. The three $X_i$ commute pairwise and generate $X_B$ by their images and commutators. Their only product relations are those among their centers, by projection to the three planes. This also gives $Z(X_B)=X_B'$.

The subgroups $X_i$ are $E$-invariant and cycled by $y$. The action on a given one has kernel $\ker\lambda_i$, since an automorphism of a quaternion group fixing its central quotient has 2-power order by inspection of the possible changes to two generators. Hence the rotations are independent.

Finally $D\le Q$. The image of $[D,z]$ on $[Q/\Phi(Q),z]$ cannot vanish, as $z$ centralizes $\Phi(Q)$ and $[D,z]=[[D,z],z]\ne1$. It is $P$-invariant and the latter space is irreducible under $P$, by the six distinct weights and transitivity of $y$ together with Frobenius. Thus $[D,z]$ maps onto that space. Since the kernel on $[Q,z]$ is $\Phi([Q,z])$, generation modulo the Frattini subgroup proves the claimed equality. In particular the three pairs of weights agree.

## 3. The action on the odd-prime-free kernel

We prove $[W,z]\le D$. This is a restriction on all of $W$, not just its Sylow 2-subgroup. In this section take $B=D$, $U=\Phi(D)$, $V=D/U$ and form the characteristic subspace
$$
              L=C_D(U)U/U\ \cong\ C_D(U)/Z(U)\ \le V.
$$
It contains $[V,z]$ by §1. Commutation on $C_D(U)$ gives a bilinear map on $L$ into the elements of order dividing two in $Z(U)$. In fact commutators belong to $U\cap C_D(U)=Z(U)$ and are central in $C_D(U)$, and squares lie in that same intersection.

The group $W/D$ acts faithfully on $V$. An odd-prime-order element of $M$ acting trivially on $V$ centralizes $D$ by coprime fixed-coset lifting. Characteristic two then excludes that element. Thus the kernel in $M$ is a normal 2-group, exactly $D$ since $D$ acts trivially. Set $J=[W/D,z]$. It is normal in $W/D$ and invariant under $P$. Also $[J,z]=J$. To see this, each coset of $J$ in $W/D$ has order as a set prime to three and is $z$-invariant, giving a fixed representative as before. Because $z$ is trivial on $V/L$, $J$ acts trivially there. The kernel of its action on $L$ is therefore a 2-group of block shears on $V$. This kernel is normal in $W/D$ since $L$ is invariant, and $O_2(W/D)=1$ as $O_2(W)=D$. Thus $J$ acts faithfully on $L$. Moreover it preserves the commutation map there with trivial action on the values. Representatives may be taken in $[W,z]$, which centralizes $U$ since $z$ does.

If $J\ne1$, choose a nontrivial characteristic elementary abelian $r$-subgroup $A$ in the last nonzero term of its derived series. Such a group is obtained by taking the elements killed by a prime in that abelian term. Solvability is used here. We have $r\ge5$ by $O_2(W/D)=1$ and $3\nmid|W|$. Work in a finite splitting field in characteristic two. We use the following observation about the list of $E$-weights
$$
            \mathcal W=\{0,\ \pm\lambda_1,\ \pm\lambda_2,\ \pm\lambda_3,\ \pm\sigma\}.
$$

If $E$ permutes some $A$-weight $\alpha$ in an orbit of size greater than one on $L$, choose a vector of weight $\alpha$ that is an eigenvector also for its stabilizer $E_\alpha$ in $E$. Its $E$-span has weights a whole affine coset of $E_\alpha^\perp$ in $E^*$. Indeed one vector for each coset of $E_\alpha$ is independent by distinct $A$-weights. Extending the stabilizer character to $E$ by bases and dividing the action by this extension gives the regular action of $E/E_\alpha$ on the span. Its characters each occur once by summing the basis with inverse character coefficients.

Every affine line in $\mathcal W$ contains zero. The three points on such a line sum to zero, whereas any three of the four represented directions are independent. Distinct opposite points already force the third to be zero. Hence no affine plane lies in the list, since a plane contains disjoint parallel lines. The orbit in question must have length three and its $E$-weights must be $0,\pm\lambda$ for a single direction.

Suppose $z$ moves $\alpha$. Then $\lambda=\lambda_i$ up to sign since $\sigma(z)=0$. Both weight spaces $\pm\lambda_i$ on $L$ have multiplicity one. They lie in the span just constructed, and their mutual commutation pairing is nonzero by §2, since extension of scalars preserves the nonzero alternating form on $V_i$. But the entire span pairs trivially with itself. Two $A$-weights can pair nontrivially only when inverse, and the orbit of the nontrivial $\alpha$ cannot contain its inverse. An element of order three cannot interchange $\alpha,\alpha^{-1}$. This contradiction proves that $z$ fixes every $A$-weight. Faithfulness on $L$ gives $[A,z]=1$.

Now $A$ preserves $[L,z]=[V,z]$. On this subspace the six $E$-weights omit zero. The same affine-line argument precludes any nontrivial $E$-orbit of $A$-weights. Thus the actions of $A,E$ commute there. Each of the three binary planes is consequently preserved and the action of $A$ on it is trivial, since $r\ge5$ and $|\mathrm{GL}_2(2)|=6$.

Decompose $L=C_L(A)\oplus [L,A]$ by averaging over $A$. Both spaces are invariant under $J$ and $z$, and $[L,z]\le C_L(A)$, so $z$ is trivial on $[L,A]$. Then $J=[J,z]$ acts trivially on $[L,A]$, and so does $A$. This makes $A$ trivial on all of $L$, contradicting faithfulness. We conclude $J=1$.

Thus $[W,z]\le D$. Conjugating $z$ by $w\in W$ gives $dz$ with $d\in D$. This need not by itself give invariance of $X$, but the two subgroups $\langle z^w\rangle,\langle z\rangle$ are Sylows of $D\langle z\rangle$. They are conjugate by $D$, and their generators with the same image modulo $D$ then agree. As $X=[D,z]$ is normal in $D$, it follows that $X\lhd W$.

The image $B_1$ of $W$ acting on $X/Z(X)$ is solvable of order prime to three and is normalized by $P$. Its 2-core has nonzero fixed space by orbit counting and acts trivially by irreducibility under $P$. If $B_1\ne1$ its last nontrivial derived term again gives a nontrivial characteristic elementary abelian $r$-group for $r\ge5$. The affine-line argument on the six weights alone again gives a contradiction. This proves the stated trivial action.

## 4. Consequences for the central involution

The Frattini argument gives $M=W N_M(E)$ by [ClauseC.md, §2](ClauseC.md). Conjugating §3 by $N_M(E)$ gives $[W,R]\le D$. The group $[D,R]$ is generated by the conjugates $[D,z^k]$ for $k\in K$, since these subgroups are $E$-invariant. Each is normal in $W$ by §3. They are permuted by $N_M(E)$, so $[D,R]\lhd M$. Also $R$ centralizes $\Phi(D)$ by §1 and conjugation.

If the projective action of $K$ has image $S_3$, it normalizes the cyclic subgroup induced by $y$ on $E$. Indeed the projective image normalizes that subgroup projectively by [ClauseC.md, §4](ClauseC.md), and order three excludes a nonidentity scalar discrepancy. Consequently $K$ preserves the fixed line $\langle z\rangle$. Then $X=[D,R]$ and $M$ fixes $t$. To check this last assertion, $W$ acts trivially on $X/X'$ and hence on $X'$ by commutation. The normalizer of $E$ permutes the three pairs of weights on $X/X'$ and therefore permutes $t_1,t_2,t_3$ by their square formula. Their product is fixed.

Suppose the projective image is $S_4$. Its normal four-group acts without fixed vectors on $E$ in any subgroup lifting it without scalar, as in [ClauseC.md, §4](ClauseC.md). More explicitly, if $-I\in K$, take the even sign changes in the monomial case or pure double transpositions in the frame case. These lifts belong to $K$ since both scalar choices are available. In either representation the four-group splits $E$ into three distinct nontrivial binary-sign eigendirections over $\mathbf F_3$, permuted transitively by $y$. For the monomial model these are the coordinate directions. For the frame model they are obtained from the three nontrivial characters of the regular action of the four-group on four coordinates, removing the constant direction. Thus $E$ is irreducible under $K$ and $R=E$.

Apply the weight argument of ClauseC.md to $D$. The action of $K$ preserves all its weight multiplicities. If the multiplicity of $\sigma$ differs from one, $K$ permutes the three pairs $\pm\lambda_i$. In this case $\sigma$ is absent, since otherwise the remaining line would be fixed contrary to irreducibility. It follows that $[D,E]=X$. Indeed $D=X C_D(z)$, $E$ fixes $U$ pointwise, and $E$ is trivial on the image of $C_D(z)$ modulo $U$. A difference of an element there with its transform lies in $U$ and is fixed by the acting element, hence is trivial by its odd order. As before $M$ fixes $t$.

It remains to take multiplicity one for $\sigma$. In this case $-I\notin K$ by [ClauseC.md, §4](ClauseC.md) applied to $D$, so $K\cong S_4$. It permutes the four pairs of weight lines transitively as a full projective frame group. Each conjugate $[D,z^k]$ supplies the three factors corresponding to the three directions nonzero on $z^k$. These cover all four triples of directions. The factors agree where the direction agrees. In fact for a binary plane $V_i$ with preimage $D_i$ in $D$, the factor equals $[D_i,E]$. For any conjugate $[D,z^k]$ containing that direction its factor maps onto $V_i$, so $D_i=X_i U$. The group $E$ fixes $U$ and preserves $X_i$, and $[X_i,E]=X_i$ by generation modulo its center. Also $[X_i,U]=1$, giving the equality.

Hence $[D,E]$ is generated by four pairwise commuting quaternion groups, with $y$ cycling the first three and fixing the fourth as a group. Their only relations after mapping the direct product onto $[D,E]$ are central by the four independent binary summands of $D/U$. The fourth central involution is $y$-fixed and belongs to $C_U(y)\le Z(T)$, so $t_4=t=t_1t_2t_3$. If the first three are equal all four are equal, and $M$ fixes $t$. Otherwise the first three are independent and this is the only relation. The product has order $8^4/2=2^{11}$. The action of $W$ fixes each $t_i$ by §3 and its conjugates, and $N_M(E)$ permutes the four transitively. This proves all the alternatives. In every case where $M$ fixes $t$ the equality $M=C_G(t)$ follows from $C_G(t)\le M$ in ClauseC.md.

## 5. Scope and finite bounds

Every group used is a subgroup, a quotient, or its explicitly given linear representation. The averaging and weight computations need only a finite field splitting the relevant odd-order elements, obtained by the finite polynomial searches of [Centralizers.md](Centralizers.md). In particular there are only 27 possible $E$-characters and the orbit argument uses affine subspaces of this three-dimensional space. The construction of the four-factor quotient is finite even at the largest order shown. The conclusions do not show that a group with these restrictions cannot be simple. The uniqueness condition and its exceptional alternatives still need to be derived or bypassed for a general B7 input.
