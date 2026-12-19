# The two small projective-line residues

## 1. Extra hypotheses and conclusion

Use [projective 32 §1](../projective/32-field.md), [33 §§1–2](../projective/33-fours.md) and [34 §§1–3](../projective/34-descent.md). In particular $G$ is simple, $\mathcal T=t^G$, $H_a=C_G(a)$, $O_a=O_{2'}(H_a)$, $X_a=H_a/O_a$, and $X_t$ has a normal $L=\mathrm{PSL}_2(r^2)$ with centralizer $\langle t\rangle$ and even field image. Here $r$ is five or seven. In row I or II use the choice of $E,U,c$ in 34 §1, including its actions (1), and put
$$
 Y=X_c/\langle c\rangle,\qquad x=t\bmod O_c\langle c\rangle.
$$
In particular $c,tc\notin\mathcal T$. We exclude both single-socle residues of [LineCentralizers §1](LineCentralizers.md). Together with that result this excludes the single-socle case whenever its simple socle has a native Lie index and satisfies 34 (4). This paper needs no order comparison once the two residues have been specified.

At $r=5$ we would have $J=\mathrm{PSL}_2(16)$, $J\le Y\le\operatorname{Aut}(J)$ and $x$ the quadratic field change. Then
$$
 C_{\operatorname{Aut}(J)}(x)=\mathrm{PSL}_2(4)\rtimes C_4
$$
by entry normalization, where $x$ is the square of the generator of $C_4$. By 34 (2) the quotient of $C_Y(x)$ by its odd core has order at least $2\cdot120=240$. Hence $C_Y(x)$ equals this full group and would be $C_2\times\mathrm{PGL}_2(5)$. The first group has a cyclic quotient of order four, while every abelian quotient of the second has exponent at most two by perfectness of $\mathrm{PSL}_2(5)$. This excludes five.

## 2. Coordinates at seven

Suppose $J=\mathrm{PSL}_3(4)$, $J\le Y\le\operatorname{Aut}(J)$ and $x$ acts by squaring entries. Write $\tau$ for inverse transpose followed by reversal of the three basis vectors. The description of automorphisms in [Linear §1](../balance/Linear.md) gives
$$
 C_{\operatorname{Aut}(J)}(x)
     =\langle x\rangle\times(\mathrm{PSL}_3(2)\rtimes\langle\tau\rangle).
$$
Indeed each of the two indicated outer operations commutes with $x$, and a projectivity fixed by $x$ has a matrix over the binary field by normalizing one entry. The displayed order is $2\cdot 168\cdot2=672$. By 34 (2) this is exactly $C_Y(x)$, its odd core is trivial, and $\Delta=\mathrm{PSL}_3(2)\simeq\mathrm{PSL}_2(7)$ is its derived group. In particular $\tau\in Y$. The remaining possible index of $Y$ in the automorphism group divides three.

We will compare both ends of a commuting pair $a,b$ of involutions. The two projections of $H_a\cap H_b$ onto $C_{X_a}(b)$ and $C_{X_b}(a)$ are surjective by conjugacy of the lifts of an involution through an odd normal subgroup. Their kernels are odd. Consequently the groups modulo their respective odd cores are identified, with $a,b$ marked, and they have isomorphic Sylow two-subgroups preserving these marks. For $t,c$ one has in fact
$$
 C_{X_c}(t)\ \simeq\ C_{X_t}(c)
     =\langle t,c\rangle\times\mathrm{PGL}_2(7).                 \tag{1}
$$
For the right-hand side use 34 §2 and the fact that the full field group at $49$ has order two. On the left, $C_{X_c}(t)$ surjects onto $C_Y(x)$ since conjugacy of $t$ to $tc$ is excluded. Its kernel has order two and its odd core is trivial. The identification therefore follows without any splitting assumption on the extension $X_c$ of $Y$.

In $J$ let $W$ consist of upper unitriangular matrices $w(a,b,d)$ with entries $a,b,d$ in positions $12,23,13$ respectively. Write $W_1$ for $b=0$, $W_2$ for $a=0$, and $R=W_1\cap W_2$. We have
$$
 \begin{split}
 w(a,b,d)w(a',b',d')&=w(a+a',b+b',d+d'+ab'),\\
 w(a,b,d)^\tau&=w(b,a,d+ab),\\
 w(a,b,d)^x&=w(a^2,b^2,d^2).
 \end{split}                                                    \tag{2}
$$
Both $W_i$ are elementary of order sixteen. The Sylow subgroup $W$ of $J$ has order $64$. Its binary subgroup $C_W(x)$ is dihedral of order eight and is Sylow in $\Delta$. Every four in $\Delta$ can be put into this subgroup, then equals $C_{W_i}(x)$ for some $i$ since the involutions have $ab=0$. After conjugating coordinates and possibly using $\tau$, the image of $U$ is $C_{W_1}(x)$.

All involutions of $J$ are conjugate in $J$. Indeed they can be put into $W$ and have a single Jordan block of length two. The determinant of a conjugating matrix can be corrected on a complementary one-space for that block. Their lifts to $X_c$ are involutions since this holds over the nonidentity elements of the image of $U$, and the two lifts differ by the central involution $c$. Thus the full preimage of each $W_i$ is elementary of order $32$.

The centralizer in $\operatorname{Aut}(J)$ of the image of $U$ is $W_1\rtimes\langle x\rangle$. Indeed a matrix commuting projectively with $I+E_{12},I+E_{13}$ commutes exactly by eigenvalues. It is scalar plus a first row supported on columns two and three, up to the invertible scalar. No graph operation occurs since the images of $g-I$ for the three nonidentity unipotents $g$ have a common line, whereas after duality they span a plane. The preimage of this centralizer in $X_c$ centralizes the actual $U$ there by the preceding elementary preimage and $[t,U]=1$. Thus row II contradicts the second entry of 34 (1), which changes $w$ to $wc$ for $w\in U\setminus\langle u\rangle$. In the sequel we are in row I.

## 3. A characteristic subgroup and three cosets

Choose $P$ Sylow at two in $H_c$, identified via the odd quotient with the full preimage of
$$
                       P_0=W\rtimes\langle x,\tau\rangle
$$
in $X_c$. This group has order $512$ before passing to $P_0$. Choose the lift through $O_c$ to contain $E$ by Sylow conjugacy on the preimage. Write $\widehat W$ for the inverse image of $W$ in $P$.

Here is the full calculation on the three nonidentity cosets of $W$ in $P_0$. For each listed $e$, all involutions in $We$ are $W$-conjugate to $e$.
    
| $e$ | condition on $w(a,b,d)e$ to square to one | count | $C_W(e)$ |
|---|---|---|---|
| $x$ | $a,b\in\mathbf F_2,\ d+d^2=ab$ | $8$ | dihedral of order $8$ |
| $\tau$ | $a=b$ | $16$ | $R$ of order $4$ |
| $x\tau$ | $b=a^2,\ d\in\mathbf F_2$ | $8$ | quaternion of order $8$ |

Indeed (2) gives the equations and counts. In the last fixed group one has $b=a^2,\ d+d^2=a^3$, and the square has central parameter $a^3$. Thus the group has exponent four and only one involution, giving the quaternion group. The three counts equal the respective orbit lengths.

Any elementary subgroup of $P_0$ projecting onto one nonzero direction modulo $W$ has rank at most three by intersecting with the indicated fixed group. If it covers both directions it contains a representative of $Wx\tau$, so its intersection with $W$ has rank at most one. Thus every elementary subgroup of order sixteen in $P_0$ lies in $W$. The only such groups are $W_1,W_2$, since multiplying an element with $a\ne0,b=0$ by one with $a=0,b\ne0$ gives an element of order four. By §2 the full preimages of these two groups are precisely the elementary groups of order $32$ in $P$. They generate $\widehat W$, which is therefore characteristic in $P$.

## 4. Which coset can contain a conjugate of $t$?

Take $y\in P\cap\mathcal T$ and write $\bar y$ for its image in $P_0$. It cannot be the identity since $c\notin\mathcal T$. If it belongs to $W$, it is $J$-conjugate to the image of $z\in U^\#$. Then $y$ is conjugate in $X_c$ to $z$ or $cz$, and the conjugacy lifts through the odd kernel for involutions. Neither belongs to $\mathcal T$ by row I in 33 and the choice of $c$. We compare the other cosets using $C_{X_c}(y)$ and $C_{X_y}(c)$ with the markings of §2.

At $y$ the element $c$ acts nontrivially on $L_y\simeq\mathrm{PSL}_2(49)$ since it is independent of $y$. We have the following alternatives.

* If $c$ acts by a projectivity, the centralizer in $\mathrm{PGL}_2(49)$ preserves or interchanges its two eigenlines and is dihedral of order $96$ or $100$ in the split and nonsplit cases. In the nonsplit case the eigenlines are over a quadratic field and conjugate, giving the torus of order $50$. There is a possible further index two from the field and a kernel of order two on $L_y$. Thus $C_{X_y}(c)$ is soluble. If the determinant is nonsquare, the case must be nonsplit since $-1$ is a square, so $|C_{X_y}(c)|_2\le16$.
* If $c$ has field part, its projective semilinear representative rescales to one squaring to the identity by the norm map, and has a fixed basis by [LineCentralizers §3](LineCentralizers.md). Then $C_{L_y}(c)=\mathrm{PGL}_2(7)$ as in 34 §2. It contains a perfect simple group of order $168$, surviving modulo the odd core. Also $5\nmid |C_{X_y}(c)|$ by the same fixed basis and the two factors of order at most two.

For $\bar y\in W\tau$ use the conjugacy in §3 to take $\bar y=\tau$. The fixed group in $J$ contains $\mathrm{SL}_2(4)$ on the alternating plane perpendicular to the middle coordinate, since the defining form is the antidiagonal symmetric matrix. This simple group of order $60$ is contained in the image of $C_{X_c}(y)$ in $C_Y(\bar y)$. Indeed the image has index at most two, given by the homomorphism measuring displacement of $y$ by the central involution $c$. The inverse image of the simple group in $C_{X_c}(y)$ still has it as a section modulo the odd core since it is an extension by a group of order two. Both alternatives at $y$ are impossible.

Suppose next that $\bar y\in Wx\tau$, so we may take $\bar y=x\tau$. Then
$$
            |C_J(\bar y)|=72,\qquad |C_Y(\bar y)|_2=32.           \tag{3}
$$
Indeed commuting projectivities preserve the antidiagonal Hermitian form up to a scalar, which is in $\mathbf F_2^\times$ and hence one. The special unitary group has order $2^3(2^2-1)(2^3+1)$ and its scalar group order three, giving the first count by [LineCentralizers §3](LineCentralizers.md). More explicitly $\mathrm{PSL}_3(4)$ requires determinant one since the scalar cubes are all one. The group $\langle x,\tau\rangle$ centralizes $\bar y$, and the remaining outer index is odd and divides three. This gives the second count and also $7\nmid|C_Y(\bar y)|$.

The image of $C_{X_c}(y)$ again has index at most two, with kernel of order two. Hence
$$
        32\le |C_{X_y}(c)|_2=|C_{X_c}(y)|_2\le64,
           \qquad 7\nmid|C_{X_c}(y)|.
$$
By comparison at $y$ only an inner action is left. Moreover $c$ itself belongs to $L_y$ in $X_y$, since a product of $y$ with an inner involution would be in $\mathcal T$ by row I and conjugacy of inner involutions. Move $c$ to the half-turn in the coordinates of 33 §1 at $y$. Then
$$
            D_{16}\times\langle y,h\rangle \le C_{X_y}(c)
$$
where $D_{16}$ has order sixteen, $c$ is its central involution and $\langle y,h\rangle$ is a four. This accounts for the full upper bound of $64$. Thus the map $C_{X_c}(y)\to C_Y(\bar y)$ is surjective, and the Sylow comparison marked at $c$ gives
$$
                     \operatorname{Syl}_2(C_Y(\bar y))
                       \text{ of type } D_8\times C_2^2 .
$$
But the fixed subgroup $C_W(x\tau)$ of §3 is quaternion of order eight. It cannot embed in this product since its image of order at most eight in $D_8$ is proper, hence abelian. This excludes the last graph possibility.

It follows that $\bar y\in Wx$. By §3 an element of $W$ conjugates $\bar y$ to $x$. Lift the conjugator to $\widehat W$. In $P$ the result is $t$ or $tc$, and $tc\notin\mathcal T$. Consequently
$$
                             P\cap\mathcal T=t^P.                \tag{4}
$$

## 5. Normalizer and transfer

By (1) and §3,
$$
 |C_P(t)|=64,\qquad |C_{\widehat W}(t)|=16.
$$
Indeed $C_{P_0}(x)=C_W(x)\rtimes\langle x,\tau\rangle$, and every element of this centralizer has both lifts centralizing $t$. Via (1) the images in $X_t$ are
$$
 C_P(t)=\langle t,c\rangle\times D,\qquad
 C_{\widehat W}(t)=\langle c\rangle\times D_0,\qquad
 D_0=D\cap\Delta .
                                                                    \tag{5}
$$
Here $D$ is Sylow of order sixteen in $\mathrm{PGL}_2(7)$, and $D_0$ is the subgroup of order eight in its derived subgroup. For the second identification, the image of $C_{\widehat W}(t)$ modulo $c$ is $C_W(x)$ inside the derived group, and the full inverse image there is the product with $c$. These identifications use the actual projections of $H_t\cap H_c$ through their odd kernels, so the indicated subgroups are unambiguous.

Suppose $P$ is properly contained in a Sylow two-subgroup of $G$. By normalizer growth there exists a two-subgroup $B$ of $N_G(P)$ properly containing $P$. By (4), $B=P C_B(t)$, so $C_B(t)>C_P(t)$. Its projection through $O_t$ to $X_t$ is injective. Since $\widehat W$ is characteristic in $P$, this larger two-group preserves both groups in (5). In particular it preserves $D_0=C_{\widehat W}(t)\cap L$.

This is impossible even when determinant changes are present. The image on $L$ of $C_P(t)$ has order $32$ and contains $D$ and a field involution. The kernel $\langle t\rangle$ on $L$ is already in $C_P(t)$. Thus the larger image has order at least $64$ and its intersection with $\mathrm{PGL}_2(49)$ contains a two-subgroup of order at least $32$ normalizing $D_0$. The projective group has dihedral Sylow subgroups of order $32$, by its split torus and interchange. No subgroup of order eight and dihedral type is normal in such a Sylow subgroup. In fact with rotation $b$ of order sixteen its rotation subgroup would be $\langle b^4\rangle$, and conjugating a reflection by $b$ changes it by $b^{\pm2}$. This contradiction proves $P\in\operatorname{Syl}_2(G)$.

Finally transfer from $P$ by the homomorphism to $C_2$ reading the exponent of $x$ in $P_0/W$. On $t$ the paired cosets contribute identity, while the fixed cosets are odd in number, each contributing the nonidentity value by (4). This contradicts simplicity.

All uses of conjugacy through odd kernels above are on two-subgroups, or on a single involution to check its label. The characteristic subgroup test uses two elementary subgroups of order $32$ in a group of order $512$ and three explicit cosets of a group of order $64$. The additional field arithmetic is over the fields of orders $4,16,7,49$ or a quadratic extension thereof, so the argument uses the ordinary finite table and transfer operations of Parts I–III. No central extension list or sporadic-group tests enter.
