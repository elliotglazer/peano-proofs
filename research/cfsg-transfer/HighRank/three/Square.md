# Binary estimates for a square involution

## 1. Displacement and a large inverted element

Let $t$ have order $m=2^a\ge4$ acting on a 3-group $P$ of elementary rank three, with $s=t^{m/2}$ and $[P,s]=P$. Let $V$ be a finite binary module for $P\rtimes\langle t\rangle$. Write $d_V(B)$ for the codimension of $C_V(B)$ and $d_V(b)=d_V(\langle b\rangle)$.

* If $P$ acts nontrivially then $d_V(s)\ge2$.
* If $P$ acts faithfully then $d_V(s)\ge3$ and $d_V(t^i)\ge5$ for $t^i$ of order at least four.
* Under faithfulness there is an $s$-inverted $p\in P$ such that
$$
             \dim[V,p]\ge6,\qquad \dim[[V,s]^p,s]\ge3.             \tag{1}
$$

The first two displacement bounds on $s$ follow from [Inversion, §1](Inversion.md). In the first, displacement one would give image $C_3$ on which the square $s$ induces inversion, impossible. To prove the other bound it suffices to take a power of $t^i$ of order four. On a unipotent block of length $j\le4$ the ranks of the difference and its square are $j-1$ and $\max(0,j-2)$. At least two blocks contribute to the rank of the square since it is at least three. Thus the first rank is at least five.

For (1), $P$ is nonabelian by the parity of the dimension of $P/\Phi(P)$ as in [CyclicActor](CyclicActor.md). Over a finite binary extension splitting $P$, take a constituent with nonabelian image. Such an extension can be obtained by taking a splitting field for the roots of unity of order $|P|$ and splitting by normal abelian weights. To see the latter directly, in any nonabelian image take a noncentral element central modulo the centre. With the centre it generates a normal abelian subgroup acting nonscalarly. On an irreducible module its distinct weight spaces form a transitive system of imprimitivity. The space of one weight is irreducible under its proper stabilizer, since the translates of a proper nonzero invariant subspace would give such a subspace of the entire module. Induction on group order, starting with the one-dimensional abelian case, gives absolute irreducibility by the same weight decomposition after every scalar extension. The original splitting into irreducibles uses odd-order averaging.

For the chosen constituent of dimension $h$, group these weight spaces by the cosets of a maximal subgroup $L$ of $P$ containing one weight stabilizer. This gives three blocks of equal dimension, cycled by each $p\notin L$. Thus $3\mid h$, and every such $p$ moves at least $2h/3$ dimensions. Squaring the coefficients gives another constituent, distinct because some central element of order three in the image acts by a nontrivial scalar. The two kernels are equal, and the two movements are equal.

If $h>3$ the pair suffices. If $h=3$ and there is any other nontrivial constituent counted with multiplicity, take a maximal subgroup containing the kernel on that further constituent. Choose a coset of $\Phi(P)$ outside both maximal subgroups, possible since two hyperplanes cannot cover. Every such coset has an $s$-inverted representative by taking differences $x^{-1}x^s$, since $s$ inverts $P/\Phi(P)$. This also gives the choice outside $L$ when $h>3$. The total displacement is at least five and is even by inverse pairing under $s$.

Only a single pair of degree three with all other constituents trivial remains. Then the original constituent is faithful. Thus $Z(P)$ is cyclic by its scalar action and $L$ is abelian by the three one-dimensional blocks. One has $L^t\ne L$, since a $t$-stable maximal subgroup would give a line quotient on which the square $s$ acts by inversion. The intersection of the two abelian maximal subgroups is central, since together they generate $P$. It has index nine. Thus $\Phi(P)\le Z(P)$, and conversely $Z(P)\le\Phi(P)$ since $s$ centralizes the cyclic centre. Now $P$ has class two, all cubes are central and commutators have exponent three. Cubing is therefore a homomorphism, trivial by $[P,s]=P$ since $s$ fixes its image. It follows that $P$ is nonabelian of exponent three and order $27$, contrary to rank three. This completes the first bound in (1). The paired eigenvalue formula in [Inversion, §1](Inversion.md) gives the second bound.

## 2. A fixed vector which moves

On **any** such module with $P$ acting nontrivially, there exists a nonidentity $s$-inverted $p\in P$ with
$$
                             [C_V(p),s]\ne0 .                        \tag{2}
$$

Here is the reduction to the three-weight argument in [Free](Free.md). Suppose every such fixed space is fixed pointwise by $s$. Let $K$ be the kernel on $V$. It contains no nonidentity inverted element since this would make $s$ trivial on $V$ and hence $P$ trivial. Thus $s$ fixes $K$ by taking differences, and $K\le Z(P)$ by generation. Put $\bar P=P/K$. Inverted elements lift to inverted elements of the same order by taking differences and undoing the power $-2$. This works since all powers in $K$ of an inverted lift are trivial.

If $Z(\bar P)$ contains an inverted three $\bar z$, every inverted three of $\bar P$ belongs to $\langle\bar z\rangle$. Indeed on a nontrivial $\bar z$-eigenspace over $\mathbf F_4$ choose an eigenvector of the given three and multiply that three by a suitable power of $\bar z$ to fix the vector. The product, if nonidentity, lifts to an inverted three and would force $s$ to fix this vector. But $s$ exchanges the nontrivial $\bar z$-eigenspaces. Thus in $P$ too the inverted threes form the two nonidentity elements of one group of order three, since the central kernel is $s$-fixed. This line is $t$-stable and $s$ a square acting by inversion, impossible.

Therefore $Z(\bar P)$ is fixed by $s$. Now [Free, §§4–5](Free.md) applies with $S=V$ and with its $t$ replaced by $s$. The exact inputs at (3) there are this fixed centre, the nontrivial action with central fixed kernel, $P=[P,s]$, and the pointwise fixed spaces assumed here, which are (2) there. They suffice also over $\mathbf F_4$ by scalar extension. In particular the nontrivial central weight used there has kernel in $P$ again central and fixed, by the same difference argument. The three block spaces therefore give the product-one triples in a cyclic 3-group with their cyclic permutation, and the central lifting argument gives rank at most two for $P$. This contradiction proves (2).

## 3. Two strict bounds in an escaping local subgroup

Use the local hypotheses and notation of [Generating, §2](Generating.md) up to (4) there, independently of any hypothesis on $H/O_{3'}(H)$. Thus $T$ is Sylow in $G$ with $N_G(T)\le H$, and inside a 2-local $X_0$ containing $T$ but escaping $H$ take $X$ minimal over $T$ outside $H$, with $R=O_2(X)$, $M=X\cap H$, $C=\operatorname{core}_X(M)$. Suppose $X_0$ contains a three $z$ with **no involutory inverter** in $G$. Then no product of two involutions in $X_0$ has order divisible by three. Indeed such a product is inverted by one involution and has a power of order three, whereas the cyclic Sylow 3-subgroups of $X_0$ from [Primitive, §4](Primitive.md) give a single conjugacy class of subgroups of order three. If $X_0$ was enlarged to a maximal 2-local the argument applies there as well.

On any binary $X/R$-module $V$ with kernel contained in $C/R$, suppose $B\le T/R$ is the image of an elementary subgroup of $T$ and has rank $k>0$. Then
$$
                 d_V(B)>k,\qquad
                 d_V(B)>k+1\quad\text{if } k\ge3 .                  \tag{3}
$$

For the first, an offender gives $X/R=\operatorname{SL}_2(2^n)$ with $n$ odd by [Primitive](Primitive.md) and the first two reductions to (5) of [Generating](Generating.md), including $S_3$ at $n=1$. The last reduction concerning $U$ there is unnecessary here. An involution of $T$ projecting to a nonidentity member of $B$ is conjugate modulo $R$ to the upper unit translation, and a conjugate projects to the opposite unit translation in the same coordinates. Their product projects to order three, impossible.

For the second use the argument of [Hyperplane, §2](Hyperplane.md) with the assumed $d_V(B)\le k+1$. No normality of $B$ is required up to the last two even dimension-three cases. Specifically the solvable case uses the faithful sign bound, the $3'$ cases the estimate $2k$, the higher rows the rank and two-overgroup tests, the sporadics their rank or involution estimates, and the odd dimension-two and dimension-three tests an inner or projective involution forced by the outer rank. Each of those estimates uses only the elementary subgroup. In the remaining even linear dimension-two and even linear or unitary dimension-three cases, the outer 2-rank is at most two by [EvenThree, §§1–4](../../B6/EvenThree.md) and the field action for the linear dimension-two row. Thus $B$ meets the simple socle of $X/C$ nontrivially. Here $R$ is Sylow in $C$ by the core calculation in Primitive, so $T/R$ injects into $X/C$.

Each inner involution in these rows has a conjugate with product of order three. In dimension two or three, lift an inner involution to an involution over the field since the scalar kernel is odd. Its difference from identity has square zero and rank one. In the linear case all such transvections are conjugate by determinant-one changes of basis, using scaling on the spare coordinate or square roots in dimension two. In the unitary case the image of the difference is the isotropic line perpendicular to the fixed plane. In a hyperbolic pair on this line and its opposite the transformation is a translation by a nonzero scalar in the ground field, trivial on their perpendicular. The determinant-one diagonal on the pair of entries $a,a^{-1}$ for $a$ in the ground field scales the parameter by an arbitrary square. Thus in either case one can take the two opposite unit translations on the pair. In the unitary case they preserve the Hermitian matrix with off-diagonal entries one and diagonal zero. They are conjugate by the determinant-one interchange on the pair. The product has order three and remains nonscalar in the projective image. Once again the first member lifts to an actual involution by hypothesis on $B$, and its indicated conjugate lifts by conjugating that very member. This gives the forbidden product in $X_0$ and proves (3).

One useful kernel check is the following. For any $X$-module, if the kernel is not contained in $C$, it is not contained in $M$ by normality. With $T$ it generates $X$ by minimality, so the image is a 2-group. In particular a nontrivial simple binary factor always has kernel contained in $C$. In applications of (3) to a simple factor one must still check that $R$ acts trivially, which holds because the fixed space of the normal 2-group is nonzero and invariant.

## 4. Scope of the estimates

The stronger bound in (3) has an actual lift requirement. An involution present only in a quotient could lift to a group of order four with no involutory lift. This proof never rules out such elements on the ground that they invert a three. Likewise (2) is a statement for $P$ acted on by the specified square, with no faithfulness required on the binary module. It is stronger than requesting some element with a nonzero fixed space. The actions and tests above use finite splitting fields, conjugacies and invariant subgroups of the original tables or their displayed sections.
