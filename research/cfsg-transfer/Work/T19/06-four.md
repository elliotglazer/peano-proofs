# The five singular points force a single class

Assume (22) of [the projective-line argument](05-line.md). Thus $H=C=C_G(z)$, $Q=O_2(C)$ is extraspecial of order $32$, $V/Z$ is a singular point of its minus space, $C/Q$ is $A_5$ or $S_5$, and the construction of [the two conjugates](02-pair.md) applies with $s=2$, $E=V$, $P=U=Q$. We show that
$$
                C/Q=A_5,\qquad
          \text{all involutions of }G\text{ are conjugate}.       \tag{24}
$$
We will use the two-class count of [Generation §§7–8](../Generation/Escape.md#8-the-case-of-the-alternating-group) in a different setting. Here the extra class, if it exists, need not have any conjugates in $Q$. Its full centralizer is instead controlled by characteristic two.

## 1. Squares in the subgroup of order 64

Set $R_0=WX$, $T_0=QX=QR_0$, and choose the basis $z,z'=z^c$ of $V$. The normality of $W,X$ in $N=T\cap D$ and $W\cap X=V$ imply that $R_0/V$ is elementary of order sixteen, the direct sum of the two planes $W/V$ and $X/V$. Since $V$ is central in $R_0$, the square on $R_0/V$ has values in $V$ and its polar form is the commutator. On each individual plane every nonzero vector squares to $z$ or respectively $z'$. For the first, the singular vector defining $V/Z$ is the only nonzero singular vector in its perpendicular, using minus type or the five-point model. For the second, conjugate.

Let $a\in Q\setminus W$, $b\in Q^c\setminus X$. On $R_0/V$, choose the same binary plane $K$ for both coordinates so that
$$
     a:(w,x)\mapsto(w+x,x),\qquad
     b:(w,x)\mapsto(w,x+w).
$$
The first identification is the isomorphism in [§2](02-pair.md#2-bounds-for-the-two-modules). For the second the displacement is initially an invertible map $j$ from the first plane to the second. Since $(ab)^3\in R_0$ by (9), the induced action of $ab$ has cube one. It has no nonzero fixed point, as a common value of the two involutions forces both displacements zero. Hence $1+ab+ba=0$ on the quotient. Evaluating on $(w,0)$ gives $j(w)=w$ in the chosen coordinates. In this paragraph and below coordinate formulas are for right conjugation.

Let $q_0$ be the anisotropic form on $K$ and $\beta$ its polar form. In coefficients on $z,z'$ the square is initially
$$
      \big(q_0(w)+f(w,x),\ q_0(x)+g(w,x)\big),
$$
where $f,g$ are bilinear. The action of $a$ fixes $z$ and carries $z'$ to $zz'$. Comparing first coordinates at $(w+x,x)$ gives
$\beta(w,x)+f(x,x)=g(w,x)$. Setting $w=0$ gives $f(x,x)=0$, so $g=\beta$. Interchanging the roles with $b$ gives $f=\beta$. Thus the square formula is
$$
                \big(q_0(w)+\beta(w,x),\
                     q_0(x)+\beta(w,x)\big).             \tag{25}
$$
Outside the zero vector this vanishes precisely for $w,x$ distinct and nonzero. The six such pairs are the nonzero vectors of the two graph planes of the two 3-cycles on $K^\#$. Each cycle is linear since $\mathrm{GL}_2(2)=S_3$. Their inverse images $A_1,A_2$ in $R_0$ are elementary of order sixteen, with intersection $V$. They are the only elementary groups of that order in $R_0$, since a subspace contained in the union of two subspaces lies in one. For $y\in A_i\setminus V$ we have $C_{R_0}(y)=A_i$. Indeed the polar values against $(w',x')$ are
$$
 (\beta(w,w')+\beta(w,x')+\beta(w',x),\
  \beta(x,x')+\beta(w,x')+\beta(w',x)).
$$
The two linear coordinates are independent, since their restrictions to $x'=0$ pair with $w+x,x$ respectively. Thus $y$ also has exactly its four lifts modulo $V$ as conjugates in $R_0$.

By (20) and the normalizer argument there, $XQ/Q$ is the normal four-group of the point stabilizer on the five letters. Hence $T_0/Q$ is Sylow in $A_5$. Every involution of $T_0\setminus R_0$ belongs to $Q$. Indeed its image modulo $R_0$ is represented by $a$, which may be taken to be an involution since the other singular points give lifts in $Q\setminus W$. For $ar$ to square to one, $rV$ must be fixed by $a$, requiring $x=0$ and $r\in W$. It follows that any involution of $C$ projecting to a double transposition is contained in an elementary group of order sixteen in $C$, after conjugating into $T_0$ there.

## 2. No symmetric extension

Suppose $C/Q=S_5$. Let $g\in C$ project to a transposition. On $Q/Z$ its displacement has image a nonsingular line $\langle r\rangle$ with fixed hyperplane $r^\perp$, by the even-weight model. Its square belongs to $Q$ and centralizes the lifts of $r^\perp$, because each such lift is fixed modulo $Z$. Thus $g^2$ projects into $\langle r\rangle$. Replacing $g$ by $gy$ with suitable $y\in Q$ makes $g^2\in Z$, by the displacement formula. On the lifts of $r^\perp$ the displacement of $g$ now gives a linear functional with values in $Z$. The squares of $gy$ for those lifts differ from $g^2$ by this functional plus the restricted square form. The sum is nonconstant since its polar form has rank two. Therefore some lift $f$ of the transposition is an involution.

In fact for any such involution the displacement functional on $r^\perp$ is nonzero on $r$. For $yZ$ outside the hyperplane the commutator $[y,f]$ is a lift of $r$, has square $z$, and is inverted by $f$. Thus the kernel of the functional on the hyperplane is a plane complementary to its polar radical. Its polar form is nondegenerate. Consequently
$$
                   |C_Q(f)|=8,\qquad z\in C_Q(f)' .      \tag{26}
$$

No transposition lift involution belongs to any elementary group $A_*$ of order sixteen **inside $C$**. Otherwise $A_*\cap Q$ has order four by the elementary rank two bounds for $Q$ and $S_5$. It contains $z$, since adjoining $z$ preserves elementary abelianity and the same bounds apply. Conjugate inside $C$ so this intersection is $V$. The image of $A_*$ in $S_5$ is generated by disjoint transpositions, so contains a double transposition. The group is inside $D=C_G(V)$ and the preimage of the normal four of the point stabilizer is $T_0$. An involution $y$ of $A_*$ projecting to a double transposition is therefore in $R_0\setminus V$, with coordinates two distinct nonzero vectors by (25).

But an involution $f$ of $A_*$ projecting to a transposition acts as the same nontrivial involution on both $K$ coordinates. Indeed $D$ normalizes $W$ and $X$ by (4) and $W=Q\cap D$. On $W/V$ the transposition acts nontrivially, as is seen by taking the even-weight hyperplane on the four remaining letters modulo their all-ones vector. Since $[f,a]\in Q\cap D=W$ and $W$ acts trivially on $R_0/V$, this action commutes with the displayed shear of $a$, so is identical on both planes. Its fixed line cannot contain the two different nonzero vectors of $y$. This contradiction proves the assertion.

Transfer to the quotient $T/T_0$ now gives a $G$-conjugate of $f$ in $T_0$. Indeed every two-cycle of $f$ on the cosets of $T$ contributes one to transfer, and the odd number of fixed cosets contribute the images of conjugates in $T$. These cannot all be nontrivial since $G$ is perfect. If a conjugate lies in $T_0\setminus Q$, it is in an elementary group of order sixteen. We verify that this also gives such a subgroup containing $f$ **inside $C$**.

Take $J_f$ Sylow at two in $C_C(f)$ and put $R_f=C_Q(f)$. Its image modulo $R_f$ embeds in $C_{S_5}(\bar f)=C_2\times S_3$ and contains the central factor given by $f$. Thus $J_f$ is generated by $R_f$, the central $f$ and at most one more generator. The commutator subgroup of $J_f$ contains $Z$ by (26), and modulo $Z$ is contained in the displacement of that last generator on the nondegenerate plane $R_f/Z$. A nontrivial two-element action there has displacement a nonsingular line. Indeed if $w$ is moved to $w+r_1$, then their equal squares give $q(r_1)=\beta(w,r_1)=1$. Its full inverse image in $R_f$ is cyclic of order four. Consequently $\Omega_1(J_f')=Z$. Thus $N_G(J_f)\le C$. The 2-group normalizer condition makes $J_f$ Sylow in $C_G(f)$ itself. An elementary group of order sixteen containing $f$ anywhere in $G$ can therefore be conjugated into $J_f$ by an element centralizing $f$. This is impossible by the preceding paragraph on elementary groups in $C$.

Thus the transfer conjugate of $f$ lies in $Q$. All involutions of $Q$ are conjugate in $G$ to $z$, since $C$ fuses the ten noncentral ones by its action on the five singular points and the central displacements in $Q$, and $c$ moves $z$ to a noncentral one. This is again impossible since $z$ lies in $A_1$ of order sixteen. This excludes the symmetric extension.

## 3. The extra involution class

Now $C/Q=A_5$ and $T=T_0$ has order $128$, so $N=R_0$ of order $64$. In this case $W\triangleleft D$ and $X\triangleleft D$ as above, and $N=WX$ is a Sylow subgroup of $D$, so $S=N$. The order of $B=C\cap M$ is $32\cdot12=384$, as its image fixes a point among the five, and $|M|=1152$. The two subgroups $A_1,A_2$ are conjugate in $T$. Indeed $a$ interchanges their graphs by the shear formula and the identity $1+h=h^{-1}$ for either order-three map $h$ of $K$. The action of $D$ on $X/V\simeq T/Q$ has a scalar three-cycle from the point stabilizer modulo $Q$. Such an element of order three preserves $A_1,A_2$ and is transitive on the nonzero elements of each $A_i/V$ by projection onto $X/V$. Together with the $R_0$-conjugacy calculation in §1 this proves that
$$
              (A_1\setminus V)\cup(A_2\setminus V)
$$
is one $M$-orbit of size $24$. Here $M$ preserves $V$ and permutes the two groups since it normalizes $S=R_0$. Every remaining involution in $T$ belongs to $Q$, so it is conjugate to $z$ in $G$ by the preceding argument.

Suppose there are two classes in $G$. For $y\in A_1\setminus V$ the group $C_T(y)$ equals $A_1$, by (25) and the interchange. The same order holds for every conjugate of $y$ in $T$, so $A_1$ is Sylow in $D_y=C_G(y)$. By characteristic two of this full local, $O_2(D_y)=A_1$, since $A_1$ is abelian and contains $O_2(D_y)$. Thus $D_y$ normalizes $A_1$, hence preserves the set of its three involutions conjugate to $z$. These are precisely the nonidentity members of $V$. Therefore $D_y\le M$ and
$$
                       |D_y|=1152/24=48.                  \tag{27}
$$

## 4. The two-class count

We give the count explicitly. It parallels [Generation §8](../Generation/Escape.md#8-the-case-of-the-alternating-group), where a related count takes place in a proper subgroup. Write $a(w)$ for the number of ordered pairs $(d,e)$ with $d$ conjugate to $z$ and $e$ to $y$, such that $w$ is the unique involution in $\langle de\rangle$. The product has even order since two involutions with product of odd order are conjugate by powers of that product. Both factors centralize $w$ by inversion. Counting first by the two classes and then by $w$ gives
$$
                |G|=a(z)|D_y|+a(y)|C| .
$$
For $w=y$, both factors lie in the normal abelian Sylow $A_1$ of $D_y$. The first can be any of the three nonidentity members of $V$ and determines the second by multiplication by $y$. Thus $a(y)=3$.

For $w=z$, the first factor is one of the eleven involutions of $Q$. All other involutions in $C$ belong to the second class by conjugating into $T$ in $C$. There are $120$ of them, since a double transposition has eight involution lifts. Indeed all fifteen double transpositions are conjugate and those three in $T/Q$ account for exactly the 24 involutions of $T\setminus Q$. Each such lift $e$ moves four of the five singular vectors of $Q/Z$. For any of their eight lifts $d$ the square $(de)^2=dd^e$ projects to a nonsingular vector, whence $(de)^4=z$. The two lifts of the fixed point commute with $e$, by conjugating into $T$ and using $e\in R_0$ and $V\le Z(R_0)$. Neither of them nor $z$ gives the required middle involution. This proves $a(z)=960$. Substitution yields
$$
                [G:C]=960\cdot48/1920+3=27.
$$
There are therefore sixteen conjugates of $z$ not commuting with $z$. On that set a stabilizer in $Q$ misses $z$, hence has order at most two, since any subgroup of $Q$ missing $z$ projects injectively to a totally singular subspace. Thus $Q$ is transitive and each stabilizer has order two. The corresponding stabilizer in $C$ maps onto $C/Q$ by transitivity of $Q$, yet fixes the singular point given by the nontrivial element of the $Q$-stabilizer. This contradicts transitivity of $A_5$ on the five points. We have proved (24).

## 5. Arithmetic and remaining use

The square-map comparisons are evaluations on binary planes and on actual lifts, and the orbit and class counts are integer equalities by multiplication after clearing denominators. Transfer here uses the right action on the right cosets, with representatives $r_i$ giving factors $r_i g r_{i^g}^{-1}$ reduced modulo $T_0$. Multiplying them in the abelian quotient gives a homomorphism by cancellation and reindexing. The proof uses only bounded subgroup, coset and map computations as in [§6](01-four.md). Thus (24) is an internal implication. The order bound $|G|\le(1920^2)!$ follows from [Fixed, F4](../../HighRank/transfer/Fixed.md). The [separate Lemma J](../Generation/J3.md) now applies directly: (22) and (24) give all its hypotheses on the same group table and the same centralizer, including conjugacy of all involutions. It supplies the indexed witness at tag 3, zero-based position 7. No recognition inference from the order bound is needed here.
