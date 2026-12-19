# The four-group in the quotient of order 9828

Write $S=\operatorname{PSL}_2(27)$ and $F=\mathbf F_{27}$. This note records the concrete group and binary action calculations needed in [LargeCenter](LargeCenter.md). We include the restriction on arbitrary modules, since a lower bound on the dimension of irreducibles alone would not imply it.

## 1. Involutions and odd tori

We use the action of $S$ on $F\cup\{\infty\}$. A point stabilizer is the additive translations times the square multipliers of order thirteen. Its normal translation group is Sylow at three, and point stabilizers have odd order. The order $27\cdot26\cdot28/2=9828$ has 2-part four. The usual row-reduction argument proves simplicity. The action is faithful and doubly transitive, so any nontrivial normal subgroup is transitive. The quotient is then solvable as an image of a point stabilizer. The whole group is perfect since the positive and negative transvections generate and each is a commutator with a diagonal of determinant one whose entries have different squares from one.

Any involution has a determinant-one lift squaring to $-I$, since a determinant-one involution in dimension two is scalar. Its characteristic polynomial is $X^2+1$, irreducible over $F$. The lifts are conjugate even under the determinant-one group. They are conjugate in the general linear group by rational form, and their centralizer contains the full multiplicative group of the quadratic field with all determinants by the norm. Hence all involutions of $S$ are conjugate.

The centralizer in $S$ of an involution $a$ is dihedral of order $28$. The determinant-one lifts that commute with a lift $i$ of $a$ form the norm-one torus of order $28$ in the quadratic field. Those taking $i$ to $-i$ are the other coset, obtained by multiplying the field involution by a scalar of norm $-1$. Such an element squares to $-I$ and inverts the torus. Passing to the central quotient gives the assertion. In particular a Sylow 2-subgroup $B$ through $a$ can be taken as a four-group $\langle a,b\rangle$, and $b$ inverts the order-seven subgroup $C_7$ of $C_S(a)$. Each involution is also an inverter of a split torus of order thirteen, by conjugating the image of the antidiagonal determinant-one matrix with nonzero entries $1,-1$.

There is an element of order three cycling the involutions of $B$. For instance choose lifts $i,j$ with $i^2=j^2=-I$, $ij=-ji$ using the preceding construction, and set $k=ij$. Then $u=(I+i+j+k)/2$ has determinant one, as multiplying by $(I-i-j-k)/2$ shows using the tracelessness of $i,j,k$. It satisfies $ui=ju$ and $uj=ku$, and $u^3=-I$ by its quadratic equation $u^2-u+I=0$. These identities remain valid in characteristic three.

No order-three element is real. Any normalizer of its line preserves its unique fixed point on the projective line and therefore belongs to an odd-order subgroup.

## 2. A restriction on automorphisms

The automorphisms of $S$ acting on its Sylow 3-subgroups give permutations of the projective line. The translation groups are indexed by the points by uniqueness of their fixed point and the odd point-stabilizer description. After an inner automorphism we may fix $\infty$ and $0$. On translations the resulting automorphism acts by an additive map $l:F\to F$. It normalizes the group of square multipliers, so $l(c x)=\beta(c)l(x)$ for squares $c$ and a multiplicative automorphism $\beta$ on the squares. Since $-1$ is a nonsquare, every nonzero element is a square or the negative of a square. Additivity now gives $l(x)=l(1)\sigma(x)$ for a field automorphism $\sigma$ on $F$. This determines the permutation since translations are regular on the affine points. It determines the automorphism by the faithful action of $S$. Thus the outer automorphisms are induced by a field automorphism of order dividing three and a multiplier considered modulo squares.

In particular, if a group acting on $S$ contains all inner automorphisms and has no real element of order three in any section, its acting 2-subgroups consist of inner automorphisms. Indeed an outer automorphism of 2-power order has trivial field part and gives a nonsquare multiplier modulo the inner automorphisms. Multiplying by inner automorphisms would give the multiplier $-1$, which inverts a translation of order three.

A perfect central extension $L$ of $S$ with odd kernel may be treated in the same way on its 2-subgroups. Its automorphisms act faithfully on $S$ by perfection, and preimages of 2-subgroups have a unique Sylow 2-subgroup by centrality of the odd kernel. An involution of the lift of $B$ has binary rank at least six on every module affording nontrivial action of $L$. Here and below binary rank of $a$ means the rank of $a-1$. To see this, lift an element $x$ generating an inverted torus of order thirteen. If $a$ is the given involution, $x^{-1}x^a$ is inverted by $a$ and still maps to a generator. The kernel of a nontrivial representation of $L$ is central as in [Binary, §3](Binary.md). Thus the represented odd-order element has order divisible by thirteen. At least one eigenvalue has order divisible by thirteen, and its squaring orbit has length at least twelve because $2^6=-1\bmod 13$ and $2^4\ne1\bmod 13$. Inversion produces at least six distinct pairs, costing six in rank.

**Extension of the fixed-space theorem.** In [Binary](Binary.md) one can allow the additional nonabelian simple section $S$ provided order-three elements remain nonreal in all sections. Indeed §2 above gives the required inner actions. In §4 of that proof use the full four-group as $Z_i$ and the cycling element from §1 as multiplier when the selected factor is $S$. The same construction then gives (3) there. On $C_V(C_A(L_*))$ the factor acts nontrivially by the odd-element argument. The rank bound just proved gives codimension at least six for its four-group, exceeding $2\log_2(4)=4$. This replaces the Suzuki bound in §5 there. The proof also works if one has only a list of the possible *composition factors* of the ambient group, since the factors of the socle of the characteristic quotient in [Binary, §4](Binary.md) are composition factors. One can also include those factors directly by refining the indicated normal series.

## 3. Two conjugates of a subgroup of order seven

Two conjugates of $C_7$ generate $S$. Here are explicit choices. Let $t$ be the trace of a determinant-one matrix of order seven from the nonsplit torus, and choose $d\in F^\times$ of order thirteen. Since $d$ is a square choose $c\in F^\times$ with $c^2=(d-1)^2/d$. Set
$$
           X=\begin{pmatrix}0&-c^{-1}\\c&t\end{pmatrix},
           \qquad u=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
Then $X$ has order seven by its characteristic polynomial, and $\operatorname{tr}(X^{-1}X^u)=2+c^2=d+d^{-1}$. Thus the subgroup generated by the images of $X,X^u$ has order divisible by both seven and thirteen.

To see that any such subgroup $Y$ is all of $S$, write $|Y|=7\cdot13\cdot2^i3^j$ with $0\le i\le2$, $0\le j\le3$. The normalizer of a thirteen in $S$ has order 26 by its two fixed points. The number of Sylow 13-subgroups of $Y$ therefore has the form $7\cdot2^k3^j$, $0\le k\le2$. Modulo thirteen this requires $2^k3^j\equiv2$. Since the possible $3^j$ are $1,3,9,1$, this gives $k=1$ and $j=0$ or $3$. At $j=0$ a Sylow seven is normal, as the only divisor of 52 congruent to one modulo seven is one. But its normalizer in $S$ has order 28. Indeed a normalizer preserves or interchanges the two eigenlines over the quadratic field and hence normalizes the nonsplit torus, giving just the two cosets of §1. This excludes $j=0$. For $j=3$ the index is at most two, so simplicity gives $Y=S$.

## 4. No quadratic action of the four-group

**Lemma.** On a binary $S$-module $V$ with $[V,B,B]=0$, the group $S$ acts trivially.

It suffices to check a nontrivial simple factor. The action condition passes to factors, and if all factors are trivial the image is a 2-group, hence trivial by perfection. Suppose $V$ is nontrivial simple and let $d$ be the common rank of $a,b,ab$ from §1. Take $x$ of order seven centralized by $a$ and inverted by $b$. By quadratic action $b$ fixes $[V,a]$ pointwise, while $x$ preserves this space. Inversion implies that $x$ too fixes $[V,a]$ pointwise. Write $V=W\oplus U$ with $W=C_V(x)$ and $U=[V,x]$ by coprimeness. Both summands are stable under $a,b$. Now $a$ is trivial on $U$ since $[U,a]\le U\cap W$. The ranks on $U$ of $b,ab$ are both $\dim U/2$, by the exchange of mutually inverse eigenvalues. On $W$ we have
$$
           d\le \operatorname{rank}_W(b-1)+\operatorname{rank}_W(ab-1)
             =2d-\dim U .
$$
Indeed $a=b(ab)$. Thus $\dim U\le d\le \dim W/2$, the last inequality because $(a-1)^2=0$. It follows that $\dim V\ge3\dim U$. But §3 gives a pair of conjugate sevens generating $S$, so $C_V(S)=0$ gives $\dim V\le2\dim U$, impossible.

An immediate consequence is useful for normal 2-subgroups. Let $N$ have a normal Sylow-kernel subgroup $U$ of 2-power order with $C_N(U)\le U$. Suppose $N/U$ has a normal odd subgroup $K_0$ with quotient $S$, and take $T\in\operatorname{Syl}_2(N)$. Every abelian normal subgroup of $T$ that maps nontrivially to $T/U$ forces a nonzero quadratic action on $U/\Phi(U)$ by its own image. To apply the lemma to a whole four-group one needs the image to be all of $T/U$ and a nontrivial $S$-section of that module on which $K_0$ is trivial. The latter is not automatic for an odd normal kernel. We give the necessary additional argument below.

## 5. The odd kernel can be removed by a minimal choice

In fact the lemma of §4 and the rank bound of §2 hold for *every faithful* binary module of an extension $Y$ of $S$ by an odd normal subgroup $K_0$. The four-group is now a Sylow 2-subgroup of $Y$.

For the rank bound take any involution $a$ and an inverted split torus of its image in $S$. Lift a generator to $x$ and use $x^{-1}x^a$. This element is odd since the inverse image of the torus has odd order, and is inverted by $a$. The same eigenvalue count gives rank at least six.

For the quadratic bound choose $Y_0\le Y$ minimal among subgroups mapping onto $S$. Conjugate it to include the particular Sylow four-group $B$. This is possible since the kernel is odd. Every subgroup of $Y_0$ mapping onto $S$ is $Y_0$, so $Y_0$ is perfect by considering its derived group. The normalizer of $B$ in $Y_0$ maps onto the normalizer in $S$ by Sylow conjugacy in the inverse image of a four-group. Hence the three involutions have equal ranks in every module for $Y_0$. Choose a nontrivial simple factor of the faithful module restricted to $Y_0$. One exists by perfection and the unitriangular argument in §4.

For $a,b$ as in §1 choose a lift of the element of order seven centralizing $a$ in $Y_0$. Such a lift $y$ exists by the same Sylow argument for the subgroup $\langle a\rangle$, since its normalizer is its centralizer. Set $x=y^{-1}y^b$. Then $x$ is odd, centralizes $a$, is inverted by $b$ and maps to a generator of the nominated seven. A suitable conjugate $x^g$ in $Y_0$ gives, together with $x$, a subgroup mapping onto $S$ by §3. Hence $\langle x,x^g\rangle=Y_0$. The proof in §4 now works verbatim for this nontrivial simple factor. Only oddness of $x$ was needed in the splitting and eigenvalue arguments. This proves the assertion without assuming a complement to $K_0$ or a constituent on which $K_0$ acts trivially.

Return to $N,U,T$ at the end of §4. The action of $N/U$ on $U/\Phi(U)$ is faithful. In fact $O_2(N/U)=1$ since $K_0$ is odd and the quotient is nonabelian simple. The kernel in $N$ of the Frattini action acts on $U$ through a 2-group and has centralizer kernel contained in $U$, so is precisely $U$. If an abelian subgroup $A$ normal in $T$ surjects to $T/U$, then $[U,A,A]=1$ since $[U,A]\le A$. This contradicts the quadratic bound. In particular **every characteristic abelian subgroup of $T$ is contained in $U$**, as the element of order three cycling the nonzero elements of $T/U$ lifts to its normalizer by Sylow conjugacy. The same conclusion applies to an abelian normal subgroup preserved by the full normalizer of $T$ in $N$.

One useful qualification is that only the full four-group is excluded from acting quadratically. An individual involution always acts quadratically in characteristic two. The use of the cycling element in this deduction is essential.
