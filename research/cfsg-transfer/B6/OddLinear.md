# Odd-field projective linear groups of dimension two

Use [Socle.md](Socle.md) and [Unique.md](Unique.md). Write
$$
   D=J/P,\quad R=C/P,\quad \bar D=D/R,\quad
   N=A_1\times\cdots\times A_m,\quad W=S/P,\quad X=\Omega_1 Z(P).
$$
The kernel on $X$ lies in $R$ by [Solvable.md](Solvable.md), §1. Thus $W$ acts faithfully and some nontrivial elementary group $E\le W$ satisfies
$$
                         d_X(E)\le r(E),                      \tag{41}
$$
where $d_X(E)$ is the binary codimension of the fixed space and $r(E)$ is binary rank.

**Theorem.** No factor $A_i$ is $\mathrm{PSL}_2(q)$ for odd $q$.

The proof gives a direct local exclusion in place of the corresponding cases of [the source odd-classical analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/FamilyOddClassical.lean). Its finite exceptions are replayed in [oddlinear.mjs](oddlinear.mjs).

## 1. The degree and the induced group on one factor

Suppose $A_i=\mathrm{PSL}_2(p^f)$, $p$ odd. The unipotent subgroup is elementary of rank $f$, so $f\le3$ by [B6.md](B6.md), Lemma 2, and $f=1$ when $m=2$ by Socle.md. The value $f=3$ is impossible. Indeed the Sylow $p$-subgroup of the perfect layer in $D$ maps onto this unipotent group. Its Frattini quotient must be exactly that three-space, by the same sectional bound. Its normalizer induces the square scalars there, since the normalizer of the projected Sylow lifts by Sylow conjugacy in the inverse image. The square scalars act irreducibly, since the orbit of any nonzero vector has $(p^3-1)/2>p^2-1$ members. The descending argument in Socle.md, §2, forbids any irreducible three-dimensional Frattini quotient of an odd $p$-group of elementary rank at most two, using the normalizer action throughout that argument. It needs no simplicity hypothesis once the irreducible action is given.

The automorphism group of $A_i$ is the projective semilinear group. Here is the calculation. The Sylow $p$-subgroups correspond to the points of the projective line by their unique fixed points, as their normalizers are the point stabilizers. The automorphism action on this set is faithful because the inner action is faithful. The projective linear group normalizes that inner action and can align any three distinct points. After fixing $\infty,0,1$, an automorphism preserves translations and square scalars by their descriptions inside the point and two-point stabilizers. Thus it is additive and preserves multiplication by all squares. Every element is a sum of two squares by counting the two sets of size $(q+1)/2$ after translation and negation, so it preserves multiplication in general. This proves the assertion.

Let $W_i$ be the automorphisms induced on $A_i$ by members of $W$ preserving that factor. The group $D_i=A_i W_i$ has $W_i$ as Sylow 2-subgroup, since $W\cap N$ contains the full Sylow group in each factor. It has the following property.
$$
 \text{Two proper overgroups of } W_i \text{ in } D_i
                \text{ cannot together generate } D_i.       \tag{42}
$$
Indeed intersect each overgroup with $A_i$. The intersections are proper $W_i$-stable subgroups containing $W_i\cap A_i$, and generate $A_i$ if the overgroups generate $D_i$. In the two-factor case multiply each intersection by its transported copy in the second coordinate using any interchange in $W$. This makes two proper $W$-stable subgroups of $N$ containing $W\cap N$, since the interchange squared stabilizes each factor. The same assertion in the one-factor case needs no transport. Adjoining $W$ gives proper overgroups of $W$ in $\bar D$ generating $\bar D$, contrary to uniqueness.

## 2. Rank bounds

The elementary rank of $\mathrm{PGL}_2(q)$ is at most two by lifting matrices. A projective involution can be represented by a trace-zero matrix with opposite eigenvalues. Two distinct commuting involutions have anticommuting lifts, since commuting lifts would be diagonal in the same eigenbasis and give the same projective involution. The centralizer of the pair injects into the two signs of conjugation since the common matrix centralizer is scalar. Thus $W_i$ has rank at most two for $f=1$, and at most three for $f=2$.

Each projective linear involution inverts cyclic subgroups of both orders $q-1,q+1$ in $\mathrm{PGL}_2(q)$, hence corresponding subgroups of orders $(q-1)/2,(q+1)/2$ inside $A_i$. For the split torus take anti-diagonal matrices and for the nonsplit torus use maps $z\mapsto a z^q$ on the quadratic extension. Both families give both determinant square classes by varying the entries or the norm of $a$. This suffices since trace-zero matrices of equal determinant up to squares are projectively conjugate by the degree-two characteristic polynomial. Similarly an involution conjugate to $z\mapsto-z$ on the projective line inverts the translations. This involution is inner exactly when $-1$ is square.

For any odd-order subgroup inverted as above, lift a generator $u$ of order $k$ to an odd-order element $v$ in $D$. If the involution is induced by $e\in W$ then $v^{-1}v^e$ is inverted by $e$ and maps to $u^{-2}$. Its order on $X$ is divisible by $k$ since the kernel lies in $R$. Taking a power gives an element of order $k$ on $X$ inverted by $e$. This also works with any nonzero translation of order $p$. The bound of [LinearProduction.md](LinearProduction.md), §1 gives
$$
                        k<2^{d_X(e)+1}.                     \tag{43}
$$
An inverse pair of eigencharacters can also give a stronger bound. For $k=5,7,13$ respectively the ranks are at least $2,3,6$, from the Frobenius orbits of a primitive character together with its inverse, of sizes $4,6,12$.

If $m=2$, then $R=1$. A simultaneous pair of involutions in the two factors of the automorphism group inverts the direct product of the two odd-order cyclic tori of order $k$, where $k$ is the odd one of $(q\pm1)/2$. The action is faithful. In this situation $k^2<2^{d_X(e)+2}$. Indeed use the orbit calculation of LinearProduction.md, §1, with joint characters as in [PairedProduction.md](PairedProduction.md), §1. For every prime power exactly dividing $k$ at its prime, at least two orbit groups must have that prime power in their order, by restricting to the elementary plane at that prime. Thus $k^2$ divides the product over primes of their **two largest** prime-power contributions in the numbers $2^a\pm1$ of that calculation. The same bound by powers of 2 applies, allowing the first **two** positive signs for each $v_2(a)$ to cost their full ratios. Each further such sign has the common divisor $2^{2^{v_2(a)}}+1$ already present twice. The total ratio is then strictly below four by the same finite product formula.

An involution $e$ exchanging factors inverts an element of order $p$, namely $u^{-1}u^e$ for a nonzero translation $u$ in the first factor. Any elementary group containing an exchange has rank at most three, since its coordinate-preserving part embeds in one projection by commutation with the exchange.

## 3. Restricting the field sizes

For $m=1$, first suppose $E$ contains a projective linear involution. Using the odd one of $(q\pm1)/2$ in (43), prime $q$ must be at most 15 and square $q$ at most 31. The square 25 is excluded by the rank-six bound for 13. If every nonidentity member of $E$ is outside $\mathrm{PGL}_2(q)$, its rank is one and $q=p^2$. A projective field involution is projectively conjugate to Frobenius. Indeed write it as $a\tau$ with $\tau$ Frobenius and $a\tau(a)=cI$. Applying $\tau$ gives $c\in\mathbb F_p$. Rescale $a$ by a scalar of norm $c^{-1}$. The resulting semilinear involution has a basis of fixed vectors. To see this, take a nonzero scalar $b$ with $\tau(b)=-b$. The sum and difference of a vector with its transform, dividing the difference by $b$, are both fixed, and their field span contains the original vector. In that basis an additive translation by $b$ is inverted. Thus $p<4$ by (43), leaving only $q=9$ among the squares.

For $m=2$ we have $q=p$. If $p\ge17$, exchanges are excluded by (43), and $k\ge9$. An elementary image in a single coordinate has rank at most two, so is excluded by (43). If both projections are nontrivial, some element has both nonidentity entries, by the two-subgroup union argument. The resulting bound $k^2<2^{4+2}$ is impossible for $k\ge9$.

The order formula excludes $q=3$ by nonsimplicity. The value $q=5$ gives $A_5=\mathrm{SL}_2(4)$, already treated. For the identification, the 60-element group has one involution class with centralizer of order four (the split torus normalizer), hence fifteen involutions each in a unique Sylow four. Its action on the five Sylow groups is faithful by simplicity, giving $A_5$. The projective action over the field of four gives the other identification.

For $p=13$, an inner involution inverts the translations, giving rank at least six, while an outer involution inverts the cyclic group of order seven, giving rank at least three. Exchanges give rank at least six as well. Hence (41) cannot hold. Indeed even in the paired case a surviving subgroup must intersect the product of inner factors trivially, so has rank at most two since the two projective outer quotients have order two.

## 4. Explicit overgroups

Property (42) excludes the five rows below. Each string lists the images of the letters in alphabetical order, starting at A. The letters are the field elements $0,1,\ldots,q-1$ followed by $\infty$. For 9 the integer $a+3b$ denotes $a+bi$ with $i^2=-1$ over $\mathbb F_3$. The last column gives the orders of $\langle W_i,u\rangle,\langle W_i,v\rangle,\langle W_i,u,v\rangle$. To verify the entries, start with the identity string and repeatedly close under right multiplication by the indicated generators, by indexing the left string by the letters of the right string. This is also the calculation in [oddlinear.mjs](oddlinear.mjs).

| $D_i$ | Generators of $W_i$ | $u$ | $v$ | Orders |
| --- | --- | --- | --- | --- |
| $\mathrm{PSL}_2(7)$ | BHEFDCAG, DEHABGFC | EDGFCHAB | BFEAGDHC | 24, 24, 168 |
| $\mathrm{PSL}_2(9)$ | AGDBHECIFJ, JCBDHIGEFA | GBCAHIJFED | EGBCJFDHAI | 24, 24, 360 |
| $\mathrm{PSL}_2(9)$ extended by field | AGDBHECIFJ, JCBDHIGEFA, ABCGHIDEFJ | GBCAHIJFED | EGBCJFDHAI | 48, 48, 720 |
| $\mathrm{PSL}_2(11)$ | LKFHICJDEGBA, KLDCJHIFGEAB | GIJDKEFHCLAB | BHJKEAFGIDLC | 60, 60, 660 |
| $\mathrm{PGL}_2(11)$ | KAEGFIHJCDLB, AKJIHGFEDCBL | GDLEBAFIKCHJ | JEALFBHKDCGI | 24, 24, 1320 |

Membership may be tested by the fractional linear formulas, using square determinant for the inner subgroup. The orders of the listed $W_i$ are $8,8,16,4,8$ respectively, the full 2-parts. These calculations exclude 11 entirely. They force the projective linear extension for 7, and leave only extensions involving the diagonal outer class or its product with field for 9.

## 5. The seven-letter field

Here $D_i=\mathrm{PGL}_2(7)$. An inner involution on $X$ has displacement rank at least two, even when there are two factors and the outer automorphisms on the two coordinates are coupled. To see this choose a dihedral Sylow 16 with rotation $r$ and inner reflection $a$. The inner Sylow eight has central involution $z=r^4$ and is generated by $a,b=a^r$, with $b^r=za$. These relations are checked in oddlinear.mjs. A lift of $r$ in the stabilizer of the factor gives the indicated conjugations even in the coupled case.

If the inner involutions acted as transvections, write $a=1+v\lambda$, $b=1+w\mu$ on $X$. Since $ab$ has order four, exactly one of $\lambda(w),\mu(v)$ is one. Both zero give commutation, both one give order three by the two-shear description. If $\lambda(w)=1$, then $z=1+v\mu$ and $za=1+v(\lambda+\mu)$. The ordered cross coefficients for $b,za$ are reversed from those for $a,b$, impossible under conjugation by $r$. The case $\mu(v)=1$ gives the same reversal with $z=1+w\lambda$ and $za=1+(v+w)\lambda$. This proves the rank bound. An outer involution on a coordinate inverts a translation of order seven, so has rank at least three.

For an elementary image supported on just one coordinate, (41) now forces an inner four. Its three fixed spaces coincide since they all have codimension at least two. Another inner four obtained by conjugation by $r$ shares the central involution, so all those involutions fix the same space and have displacement in that space. They would commute, impossible since the two fours generate the inner dihedral eight.

### Two copies at seven

An exchange $e$ has displacement rank at least six. Use independent translation groups of order seven, choosing the second by transport under $e$. Over $\mathbb F_8$ their joint eigencharacters have labels $(a,b)$ modulo 7. Multiplication by $2$ in either coordinate separately is induced by the inner torus there. Also the stabilizer of the first factor contains an automorphism acting by a nonsquare on the first translation group and preserving the second translation group as a set. Indeed take an outer action on the first factor and adjust independently by inner elements on both coordinates to preserve these two Sylow subgroups. Its multiplier on the first is nonsquare by its projective determinant.

If any character has both entries nonzero its orbit under the independent square multipliers has size nine. A second disjoint such orbit occurs by the nonsquare multiplier. On each set of nine at most three labels can be fixed by interchange. Thus at least twelve labels are moved, giving rank at least six. If all characters are supported on the axes, all six nonzero first-axis labels occur by faithfulness and the multipliers, and $e$ interchanges them with the other axis, again giving rank six. This excludes exchanges in $E$.

Suppose $E$ projects nontrivially in both coordinates and contains an element $t$ supported on the first only. Then $C_X(t)$ is faithful for the second inner factor as in PairedProduction.md, §2. The rank-two lower bound for its inner involutions still holds on $C_X(t)$. Indeed one can adjust a lift inducing $r$ on the second by an inner element in the first factor so that it centralizes $t$, since all involutions in a given projective determinant class are conjugate by the inner group. For the last assertion the projective centralizer contains an outer element, by the two torus descriptions. In particular the adjusted lift also gives the two-four argument on $C_X(t)$.

If $r(E)\le2$, the one supported $t$ forces $C_X(E)=C_X(t)$ by (41). Then every member of $E$ centralizes the action of the second simple group on this faithful space, so must act trivially on the second factor by conjugation, a contradiction. If $r(E)\ge3$, both coordinate kernels are nontrivial since the projections have rank at most two. Taking $t$ in either kernel and a nonidentity element in the other gives rank at least four, using the preceding fixed-space argument and the inverted order-seven group for any outer involution. Thus $r(E)=4$ and $E$ is the full product of two fours. Neither can contain an outer involution since taking it for $t$ would already give rank at least three before adding the opposite rank of at least two.

For the product of two inner fours, choose $1\ne t$ in the first. The entire second four has fixed codimension **strictly greater** than two on $C_X(t)$ by the two-four argument at the start of §5, applied on that space using the adjusted lift. This contradicts (41), since $d_X(t)\ge2$.

Finally if neither coordinate occurs alone, $E$ is the graph of an isomorphism of two subgroups of rank at most two. Any outer projection gives displacement rank at least three by the inverted order-seven subgroup, impossible. For inner projections, an element nontrivial in both coordinates inverts two independent order-three groups. Hence it has rank at least two by the orbit argument of PairedProduction.md, §1. Thus $E$ is a diagonal four and every nonidentity element has fixed space $C_X(E)$ of codimension two. Conjugate by an element of the first inner Sylow eight inducing a nontrivial automorphism of its projected four. The new diagonal four shares the member with first entry the central involution $z$, so has the same fixed space. Together they generate the pure first $z$, by multiplying a member by its indicated conjugate. Therefore the common fixed space equals $C_X(z)$ by the rank bound and (41). The member with first entry $z$ now gives a pure nontrivial action on the second coordinate fixing $C_X(z)$ pointwise, contradicting faithfulness there.

## 6. The nine-element field

Only a single factor occurs, with $\bar D$ inside $\mathrm{P\Gamma L}_2(9)$. In the quotient by $N$ let $d$ denote the nonsquare determinant class and $f$ the field class. This is a four, and $df$ contains no involution by the rescaling proof in §3. In the Sylow group use diagonal multiplication by a primitive element of $\mathbb F_9^\times$, the Weyl interchange and Frobenius. Its intersection with $N$ is dihedral of order eight. The two inner fours are interchanged by either the diagonal generator or its product with Frobenius, directly from their actions on the diagonal group of order eight. This is also checked in oddlinear.mjs. Thus the surviving groups from §4 all interchange these two fours. An $E$ contained in $N$ is impossible by the two-four argument of §5, now using the inverted cyclic subgroup of order five for the rank-two bound. All these calculations use $W$ identified with its image in $\bar D$ over the odd kernel.

Let $L=D^{(\infty)}$ and $R=Z(L)$ as in Socle.md. The order is $|N|=360$. The cyclic Sylow argument there removes every odd prime from $R$ except possibly three. For the preimage $P_3$ of the unipotent nine in $L$, transfer to $P_3/P_3'$ shows $R\le P_3'$, since the index is prime to three. This commutator subgroup is generated by a single commutator of lifts of a basis, central of order at most three, by the class-two identities. Thus $R$ is trivial or cyclic of order three. In the latter case both $d$ and $f$ invert $R$. Indeed on the unipotent plane the diagonal generator has determinant the norm of a primitive element, namely $-1$, and Frobenius also has determinant $-1$. The commutator of the basis transforms by the determinant, and $N$ acts trivially on $R$.

If $R$ acts nontrivially on $X$, put $Y=[X,R]$. This is a faithful module for $L$. Any kernel projects to a normal subgroup of $N$, and a surjective kernel would give $L$ as its product with $R$, impossible by perfectness. The remaining kernel lies in $R$ and is trivial. Also $\dim Y\ge6$. Over a splitting field the two nontrivial eigenvalues of $R$ occur with equal multiplicity by Frobenius. Within either eigenspace a lift of one basis vector of $P_3/R$ has its eigenvalues permuted in triples by a lift of the other, since their commutator generates $R$. Thus each multiplicity is a positive multiple of three.

Any outer involution in $E$ interchanges the two eigenspaces. Its rank on $Y$ is half the dimension, at least three. Hence (41) forces equality, $r(E)=3$ and every member of $E$ fixes $C_Y(e)$ pointwise for such an involution $e$. But $C_Y(e)$ spans $Y$ under $R$, since over a splitting field it is the graph of the interchange isomorphism and the two eigenvalues are distinct. A nontrivial inner involution in $E$ would then fix $Y$ pointwise by centralizing $R$, a contradiction. Such an inner member exists since the outer quotient has order four.

Finally suppose $R$ acts trivially on $X$. This action factors faithfully through $\bar D$. The presence of an outer involution, together with §4, forces $\bar D$ to contain the diagonal extension. Its scalar torus is transitive on the eight nonidentity characters of the unipotent nine, by the nondegenerate trace pairing of the field or by the regular scalar action on the nonzero linear functionals. All eight occur by faithfulness. The inner involution acting by $-1$ on the plane interchanges four pairs, so has rank at least four. Any nonidentity element of order three has rank at least six from these same characters. Any element of order five has rank at least four by its Frobenius orbit, and an element of order four has rank at least that of its square. These cover $N-\{1\}$ by the unipotent and two cyclic torus orders. Thus (41) forbids inner involutions in $E$. As the outer class $df$ contains none, the remaining elementary image has rank one. Its generator has displacement rank at most one, yet its commutator with some member of $N$ is nonidentity in $N$ by the faithful automorphism action. That commutator has rank at most two as a product of two conjugates, a final contradiction.

The calculations all use odd-order characters over bounded splitting fields, finite cosets and subgroup tests. The explicit overgroups in §4 require closure of groups of order at most 1320, and the full automorphism check at nine uses at most 1440 permutations. The large-field argument needs no uniform search over field sizes.
