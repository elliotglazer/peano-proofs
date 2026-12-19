# Odd subgroups at an inner four in a local normalizer

## 1. A one-point criterion

Let $X$ be a finite group with $O(X)=O_{2'}(X)=1$ and $r_2(X)\le3$. Suppose
$$
        R=T\rtimes\langle v\rangle,\qquad
        T=C_m\times C_m,\qquad m=2^a\ge4,\qquad
        v^2=1,\quad t^v=t^{-1}\quad(t\in T)
$$
is a subgroup of $X$. Write $E=\Omega_1(T)$ and assume $R$ is Sylow at two in $C_X(E)$. For $h\in E^\#$ let $Y$ be any $R$-invariant subgroup of $O(C_X(h))$. We prove $[E,O(C_X(h))]=1$. In particular, for any odd prime $p$ we have
$$
                 p\nmid |C_Y(E)|\quad\Longrightarrow\quad
                 p\nmid |Y|.                                  \tag{1}
$$
The only catalogue input required is on a nonabelian simple normal subgroup of $X$ if $O_2(X)=1$. We allow the nonexceptional almost simple test of [Toral](../balance/Toral.md), with its indicated sporadic inputs. The eleven exceptional and half rows are proved here. In particular (1) does not assume nilpotence of every odd core of an involution centralizer.

### The case with a normal 2-subgroup

Let $P=O_2(X)\ne1$ and $B=O(C_X(h))$. Since $C_P(h)$ is a normal 2-subgroup of $C_X(h)$, it is centralized by $B$. We claim $[P,B]=1$.

Here is the fixed-point argument. For $b\in B$ put $L=C_P(b)$, an $h$-invariant subgroup containing $C_P(h)$. If $L<P$, take an $h$-fixed nonidentity coset in $N_P(L)/L$ by normalizer growth and parity. For a representative $u$ write $u^h=u l$ with $l\in L$. Then $u^b u^{-1}$ is fixed by $h$ since $b$ fixes $l$ and commutes with $h$. It belongs to $L$. Therefore iterating $b$ gives $(u^b u^{-1})^{|b|}=1$, impossible unless $u\in L$. This proves the claim.

Now $C_P(R)\ne1$ by the action of a 2-group on the odd-sized set of nonidentity elements of $P$. Any involution centralizing $R$ belongs to $R$, since adjoining it gives a 2-subgroup of $C_X(E)$ containing $R$. It belongs to $Z(R)=E$. Hence $P\cap E\ne1$. If $h\notin P$, the other nonidentity point of this intersection and $h$ generate $E$ and both centralize $B$. If $h\in P$, we have
$$
                  B\le C_X(P)\le C_X(h).
$$
Thus $B\le O(C_X(P))\le O(X)=1$, using normality of $C_X(P)$ in $X$. This proves (1) in both cases, without any information on sections.

### Reduction to almost simple groups

Otherwise $O_2(X)=O(X)=1$. Every minimal nontrivial normal subgroup of $X$ is a product of isomorphic nonabelian simple groups. Indeed it is characteristically simple. Take a minimal nontrivial normal subgroup inside it, and multiply its distinct automorphism conjugates successively, retaining a factor whenever it is not contained in the preceding product. Each retained factor centralizes that product and intersects it trivially by minimality. Their full product is characteristic, hence the whole group. Minimality now makes each retained factor simple. An abelian simple type would give a normal 2-group or a normal odd group in $X$.

Every nonabelian simple group is even by Part I and contains a four by [Part II, Chapter 1](../../Embedding/01-reduction.tex). Two such direct factors would give rank at least four. Thus a minimal normal subgroup $J$ of $X$ is simple nonabelian. Its centralizer intersects it trivially and, if nontrivial, would contain a second such minimal normal subgroup, again giving rank at least four. Hence
$$
                             J\le X\le\operatorname{Aut}(J).
$$
For classical, alternating and sporadic indices use [the almost simple criterion](../balance/Toral.md). Notice $E\le T^2=[R,R]$ and each point of $E$ has a square root in $T$. These facts matter for the application of the criterion.

## 2. Exceptional indices in the almost simple case

Suppose first the defining prime is two. For triality at two and the Tits group, [Polygon, §3](Polygon.md) and [Radical, §5](Radical.md) give $O(C_X(h))=1$ for every involution of $X$. In the other rows the image of $R$ in the outer group is abelian by [Crossing, §§1–4](Crossing.md), so $h$ is inner. The same conclusion on the odd core follows from Radical §5. If the group is half $G_2$ at an odd prime, [OddRee](OddRee.md) gives this conclusion for every involution as well.

It remains to consider the seven ordinary rows at odd primes. We show $h$ is inner-diagonal in the sense of [OddFour](OddFour.md). Where there is no step permutation, this is immediate from the cyclic exponent homomorphism in [OddCoordinates, §2](OddCoordinates.md). For split $E_6$ both the diagram and the field homomorphisms have abelian targets. In each case $h\in [R,R]$ has trivial labels.

For clarity the two possible multiple-edge reversals cause no exception. In $G_2,F_4$ take the stabilizer of an ordered opposed pair in $\operatorname{Aut}(J)$. It surjects onto the outer group by transitivity of $J$. Its subgroup preserving the labels acts on every signed simple parameter by a scalar and a common field power. The kernel of the common exponent in this subgroup is normal also in the full pair stabilizer. In fact a relabeling takes each signed parameter to the relabeled one by a semilinear map. To see this, it transports the multiplication subgroup from the torus to the corresponding multiplication subgroup. These subgroups contain all squares and generate the full field algebras by the scalar argument of OddCoordinates §2. Conjugating a semilinear map between the two fields therefore preserves the common exponent on the label-preserving subgroup, as field powers commute. The quotient by the indicated kernel is consequently a central cyclic group extended by a quotient of order at most two, hence abelian. The commutator subgroup of the outer group consists of images of label-preserving operations of exponent zero. These are inner-diagonal by the same coordinate argument. This proves the required assertion about $h$, regardless of whether reversal actually occurs.

For such an inner-diagonal involution the **entire** $B=O(C_X(h))$ is cyclic. By [OddFour, §2, (17)](OddFour.md), in a single geometric frame every member acts by conjugation by a torus element trivial on the same surviving roots. All simple-root values except possibly the one in (15) are one. The remaining value determines the conjugation, since the common kernel of the simple characters is the geometric center. It is well-defined on $B$ by uniqueness of the geometric inner action lifting that automorphism, proved by interpolation in [OddCoordinates, §3](OddCoordinates.md). Thus $B$ embeds in the units of a common finite extension field. This includes the cases where $B$ is trivial.

Because $R\le C_X(h)$, conjugation by $R$ preserves $B$. Its automorphism group is abelian, so $[R,R]$ centralizes $B$. In particular $C_Y(E)=Y$. This completes the exceptional proof of (1).

## 3. The use before lifting

Assume the setting of [Quaternion](../lifting/Quaternion.md) in $G$ with the catalogue hypothesis on proper sections. Choose an inner four $E$. Use [04-planes, §§1–2](../quaternion/04-planes.md) for $r_2(G)=3$ and for a Sylow 2-subgroup $R$ of $D=C_G(E)$ of the shape above. Let $S$ be an $R$-invariant Sylow $p$-subgroup of $D$ at any odd prime. Here is an existence proof for this choice, using only the stated quaternion data.

We first prove that $D$ has a normal odd subgroup with 2-group quotient. Use the projective coordinates at any point $h\in E^\#$.

Let $D_0$ be the kernel of the field labels of $D$ at this point. Then $D/D_0$ is odd and $R\le D_0$. Projectively the linear subgroup lies in a product of two torus normalizers. Intersect that projective image with the product of the two preserving tori. This intersection is abelian, normal and of 2-power index. The preimage of its odd part in $D_0/C_{O_h}(E)$ has central kernel of order at most two. The odd complement to that kernel is characteristic by the central Sylow transfer theorem. Its preimage $K$ in $D_0$ is a normal odd subgroup and $D_0/K$ is a 2-group. Hence $K=O(D_0)$ is normal in $D$. In $D/K$ the group $RK/K\cong R$ is a normal Sylow 2-subgroup. Its elementary four $E K/K$ is central in $D/K$, since $E$ is central in $D$. Automorphisms of $R$ acting trivially on $E$ form a 2-group. In fact $T$ is characteristic, being generated by the elements of order greater than two. In the restriction to $T$, the kernel on $\Omega_1(T)$ is a 2-group by reduction of two-by-two matrices modulo two and successive doubling. The further kernel on $T$ acts by $v\mapsto vt$ with $t\in T$. Consequently the action of $D/K$ on $RK/K$ is by inner automorphisms, since the image of $RK/K$ already has odd index. Thus
$$
           D/K=(RK/K)\, C_{D/K}(RK/K).
$$
The latter centralizer has central Sylow 2-subgroup $Z(RK/K)$, so has a characteristic normal odd complement by transfer. Its preimage gives a normal odd subgroup of $D$ with 2-group quotient. Now a Sylow $p$-subgroup of this odd subgroup invariant under $R$ exists by the odd Sylow count and is Sylow in $D$.

Let $U\ge S$ be an $R$-invariant $p$-subgroup. Put $N=N_G(U)$, $X=N/O(N)$, and use bars for images in $X$. Assume $U\ne1$, so $N<G$ by simplicity of the ambient group. Each nonabelian simple section of $X$ is allowed by the given catalogue hypothesis. Odd kernels lift 2-subgroups isomorphically by Sylow, so $r_2(X)\le3$. We have $\bar R\in{\rm Syl}_2(C_X(\bar E))$. In fact a coset fixed by $E$ has a representative fixed by $E$ by parity of the odd fiber, and $R$ is Sylow at two already in $D$. Thus $C_X(\bar E)$ is the image of $N\cap D$ and has order prime to $p$, because $S\le U\le O(N)$.

For each $h\in E^\#$, the image
$$
                 Y_h=\overline{N\cap O_h}
$$
is a normal odd subgroup of $C_X(\bar h)$ by the same lifting of fixed representatives. Apply (1) to get
$$
              p\nmid |Y_h|,\qquad
           \text{every }p\text{-element of }N\cap O_h S
                              \text{ belongs to }O(N).            \tag{2}
$$
For the second assertion, $S\le U\le N$ gives $N\cap O_h S=(N\cap O_h)S$. There is no requirement that $p$ avoid either field group or either side.

One can instead take $S$ Sylow in a specified $R$-invariant odd subgroup $D_1\le D$ containing $C_{O_h}(E)$ for every $h$, provided $C_U(E)\cap D_1$ contains $S$ as above. Indeed $C_{Y_h}(\bar E)$ lifts in $N\cap O_h$ by parity and its preimage lies in $D_1$. The group $U\cap D_1$ is a normal $p$-subgroup of $N\cap D_1$ containing $S$. Thus $C_{Y_h}(\bar E)$ has order prime to $p$, as required. This last version makes no assertion that $C_X(\bar E)$ is itself of order prime to $p$.

## 4. Scope and bounds

The minimal normals and centralizers in §1 are bounded subgroup tests, and the only simple test concerns an actual proper section of $G$. The Sylow and normal-complement arguments use the finite results of Part I. The exceptional arguments in §2 inherit the primitive recursive bounds on fields, root words, conjugations and interpolation from the linked files. In §3 all conjugation and image choices occur in the original group table or subquotients. The remaining input for the sporadic branch of the almost simple criterion is the ordinary finite association of the exact selected index with the data in [the two tests T1](../balance/Toral.md).

## 5. The local test after the sign transfer, without a catalogue premise

The following version is sufficient for the actual application. Use the notation of §1 and suppose in addition that
$$
               [X:R]_2\le 2,\qquad
               \psi:X\longrightarrow C_2,\quad
               \psi(x)\ne 1\quad(x\in R\setminus T) .         \tag{3}
$$
Here $\psi$ is a homomorphism, and $[X:R]_2$ denotes the 2-part of the index. We prove
$$
                 [E,O(C_X(h))]=1 \qquad (h\in E^\#)           \tag{4}
$$
using only Parts I–IV. In particular the criterion (1) and the deduction (2) in this situation have **no** hypothesis on the catalogue entries of proper simple sections. The letter $T$ here is the abelian subgroup called $B$ in [RotationTransfer](../lifting/RotationTransfer.md).

The proof in §1 when $O_2(X)\ne1$ is already unconditional. Otherwise the reduction there gives $J\le X\le\operatorname{Aut}(J)$ with $J$ nonabelian simple. Take $W\in\operatorname{Syl}_2(X)$ through $R$. Then $R\triangleleft W$, and $T$ is characteristic in $R$ since the elements of order greater than two generate $T$ and all elements of $R\setminus T$ are involutions. Put
$$
                P=W\cap J,\qquad A=P\cap T.
$$
The group $P$ is Sylow in $J$ and normal in $W$. Since $J$ is perfect, (3) gives $P\cap R=A$ and $[P:A]\le2$. Every member of $W\setminus R$ induces a transposition on $E^\#$. Indeed $E=Z(R)$ is normal in $W$, and $C_W(E)=R$ by the Sylow hypothesis. An elementary abelian subgroup of $P$ in $T$ lies in $E$. One outside $T$ meets $T$ in a subgroup of the fixed line of such a transposition and has at most twice the order of that intersection. Thus $r_2(J)\le2$, with equality by Parts I and II.

### The four is inner in the simple subgroup

We claim $E\le J$. Otherwise $A$ is cyclic, since a noncyclic subgroup of the abelian 2-group $T$ has at least four elements of square one. Choose an involution $x\in P\setminus A$ using $r_2(P)=2$. This puts $x$ outside $R$. Choose $t\in T$ with $t^{m/2}$ moved by $x$, possible since the indicated powers fill $E$. Then
$$
             d=t^{-1}t^x\in P\cap T=A,\qquad
             d^{m/2}\ne1,\qquad d^x=d^{-1}.
$$
The inclusion uses normality of both $P$ and $T$ in $W$. Thus $|d|=m$ and $A=\langle d\rangle$ by cyclicity and the exponent bound. Consequently $P$ is dihedral of order $2m$, including the case $m=4$.

By [III, the dihedral theorem](../../RankTwo/14-dihedral.tex), $J$ is either $\mathrm{PSL}_2(u)$ with $u\ge5$ odd or $\operatorname{Alt}(7)$. Its outer group is abelian by [III, Lemma r08:automorphisms](../../RankTwo/08-four-recognition.tex) or [III, Lemma r10:seven](../../RankTwo/10-structure.tex). For the first case the determinant square class and field group give the abelian target, also at $u=9$. Hence
$$
             E\le T^2=[T,v]\le X'\le J,
$$
a contradiction. This proves the claim. Merely knowing the rank of $J$ would not by itself justify using its inner centralizers for the points of $E$.

### The odd cores inside the simple subgroup

For every simple nonabelian group $J$ of 2-rank two and every involution $h\in J$, $O(C_J(h))$ is cyclic. Here is the complete use of the rank-two results. Use [III, the Sylow shapes](../../RankTwo/02-shapes.tex).

* For a dihedral Sylow group, including a four, use the same two answers of III as above. In $\mathrm{PSL}_2(u)$ a lift of $h$ to $\mathrm{SL}_2(u)$ has square $-I$, since a noncentral element of square $I$ would have determinant $-1$. The eigenlines over the quadratic extension are distinct. The projective centralizer preserves their unordered pair, so its odd core fixes both lines and embeds by the eigenvalue ratio in a cyclic group. In $\operatorname{Alt}(7)$ the involution is a double transposition. Its centralizer preserves the support and the remaining three letters, and on the support lies in the centralizer of order eight in $\operatorname{Sym}(4)$. Hence the odd core embeds in a group of order three.
* In the exceptional unitary Sylow case all involutions of the Sylow subgroup lie in its center by the description in III, Chapter 2. [III, Theorem r03:exception](../../RankTwo/03-exception.tex) gives trivial odd core.
* For the wreathed and semidihedral types, [IV, Theorem f22:identify](../../FinalRank/22-catalogue.tex) gives the cyclic scalar odd core in the two projective plane families. For the group of order $7920$ the centralizer is $\mathrm{GL}_2(3)$. An odd normal subgroup there would, if nontrivial, be a normal Sylow 3-subgroup of order three. The upper and lower unipotent subgroups are distinct Sylow 3-subgroups. No identification of this permutation group with a presentation is needed here.

Now let $B_0=O(C_X(h))$ and $B_1=B_0\cap J$. The latter lies in $O(C_J(h))$ and hence is cyclic. As $R\le C_X(h)$ normalizes $B_1$, its commutator subgroup, in particular $E$, centralizes $B_1$. Also $[B_0,E]\le B_1$ since $E\le J$. For $b\in B_0$ and $e\in E$, write $b^e=b d$ with $d\in B_1$. Applying $e$ again gives $d^2=1$ and then $d=1$ by oddness. This proves (4). The argument uses no automorphism description of the three-dimensional groups or the table of order $7920$.

### Application and bounds

For $N=N_G(U)$ in [RotationTransfer, §§1–5](../lifting/RotationTransfer.md), $R$ embeds in $X=N/O(N)$ and $[X:R]_2\le2$ by the ambient 2-part $4m^2$. It is Sylow in $C_X(E)$ by the odd-fiber argument of §3. Every member of $R\setminus T$ is an involution with sign one in additive notation, so the transferred homomorphism on $X$ gives exactly (3). Apply (4) and the last argument of §3 to obtain (2) for this $U$. The transfer here needs the chosen linear projection at $p$ in RotationTransfer (2). This application makes no assertion about the existence of the sign at an arbitrary prime.

All subgroup choices, tests of commutators, powers and generators, and the restriction to the simple normal subgroup are bounded within the given finite tables. Only the dihedral theorem calls a recognition result in the innerness step. The subsequent four Sylow cases use conclusions of Parts III and IV for that same simple table. Those results include the primitive recursive bounds for the parameters and their isomorphisms. No search for an ambient automorphism or a catalogue witness is needed in addition.
