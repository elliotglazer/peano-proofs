# Six weights for the split hexagon

Use [MS-hexagon](MS-hexagon.md) and [MS-hexagon-elementary](MS-hexagon-elementary.md) for $G=G_2(q)$ with $K=\mathbb F_q$, $q=2^k\ge4$. All six root groups now have parameter field $K$. In this note $A,B,C,D,E,L$ are positive root groups as there. They are also used as torus characters with the corresponding simple coefficients, written additively, so
$$
      C=A+B,\qquad D=2A+B,\qquad E=3A+B,\qquad L=3A+2B.
$$
In particular $A,B$ are independent coordinates on the torus by the proof of (390). We use a binary module $V$ with nontrivial $G$ action, supplied in the application by $X$ of (313). The acting group extends $G$ inside $\operatorname{Aut}(G)$ by (389) and (310). We assume an elementary offender $S$ as in (313). Only the index condition is needed until §4.

## 1. A rank bound on the long subgroup

Set $c_0=d_V(L(1))$. Then
$$
                              c_0<4k.                             \tag{397}
$$
To see this suppose $c_0\ge4k$. For $S$ inner, conjugate it into $H=B C D E L$ as in (392). If it meets $L$ then $c_0\le r(S)\le3k$. Otherwise $2k\le c_0/2\le r(S)\le2k$ by (392)–(393), contradicting (394). For an outer direction, $k$ is even and the inner part of $S$ can be put in $H$ over the index-two subfield in field degree, by (390) and MS-hexagon-elementary §2. If it meets $L$ nontrivially then $r(S)\le1+3k/2$ contradicts (397)'s negation. Otherwise $r(S)\le1+k<2k$, impossible by (393) on a nonidentity inner element. If there is no such element, a field involution times a conjugate by a member of $L$ gives a nonidentity element of $L$ by taking a parameter outside the fixed subfield. This would give $c_0\le2$, impossible. These conjugations need only inner automorphisms.

Use the long subgroup $J$ of (388), with $s$ inducing its graph automorphism. By (157) and §4 of [MS-linear-factors](MS-linear-factors.md), the only nontrivial absolute $J$-factors of $V$ are **one complete orbit of columns and the corresponding orbit of duals**. Here are the details at the threshold $4k$.

* A word with any adjoint digit, repeating its minimal block $d$ times, costs at least $(k/d)8^d/2\ge4k$ on its field orbit.
* A word with just column and dual digits at the active positions and having at least two in its minimal block costs at least $(k/d)(9^d-1)/2\ge4k$. With just one in that block, $d\ge3$ costs at least $(k/d)(3^d-1)/2\ge4k$.
* For $d=2$ with one active position in the block, the two active digits are identical, so the graph change supplies a distinct orbit. The two together cost $4k$. For $d=1$ the two orbits cost $2k$.

There must be some nontrivial action of $J$ by simplicity of $G$. One pair of orbits therefore occurs and a second pair would exceed (397).

Work in a finite splitting field. Each nontrivial simple $G$-factor must itself have a nontrivial simple $J$-factor and the corresponding graph conjugate since $s\in G$. If one such $G$-factor uses a set of $h$ digit positions in those pairs, and its Frobenius orbit has length $e$, then $he=k$ by the preceding multiplicity count. We need that $h=1$. We prove it by the separation of the positions by the short root action in §2. The multiplicity count alone would not imply this assertion.

## 2. Separation of the positions

Let $Y$ be a nontrivial simple $G$-factor in this splitting. For a digit of scalar power $p=2^i$ occurring on $Y$ the associated six $T$-weights are
$$
                       p(\pm A,\ \pm C,\ \pm D)                  \tag{398}
$$
where the notation means the six separate characters. Indeed the elementary matrices in positions $12,23$ have roots $B,E$ and the ordered three weights of the column are $C,A,-D$ before twisting. One checks the labels on $h_B$ and $h_E$ by the root pairings. The three weights of the dual are opposite. The other weights of $Y$ are zero. Equalities of weights are read modulo $q-1$ in the two coordinates.

The zero weight space $Y_0$ is fixed by $J$. Indeed $B$ preserves character spaces of $\ker B$ in the torus. On that torus all six labels at position $p$ have nonzero characters, with exponents $\pm p,\pm2p$ modulo $q-1$. Thus $B$ preserves $Y_0$. By Weyl conjugacy in $J$ this holds for all long roots, so $Y_0$ is a $J$-submodule, and the sum of all nonzero weight spaces is another. The only possible $J$-factors in $Y_0$ are trivial since the two columns have no zero weights. Hence $J$ fixes $Y_0$ by perfection.

For $H=B C D E L$ of MS-hexagon-elementary, consider
$$
                       Y^{H}\cap Y^{\ker A}.
$$
This space lies in $Y_0$. Indeed $H$ contains the positive group of $J$, and in each possible column or dual factor the positive fixed line has weight $p C$ or $p D$. Neither restricts trivially to $\ker A$. Thus the intersection in the sum of all nonzero weight spaces vanishes, by taking a composition series there. Now $I=\langle A,X_{-A}\rangle$ preserves that intersection of fixed spaces. It centralizes $\ker A$ and normalizes $H$ by the root products and the action of $s$. As $J$ fixes the whole zero weight space, this makes the intersection a $G$-invariant subspace, since $I,J$ generate. It must be zero by simplicity and nontriviality.

The unique upper fixed line of $Y$, by (F2) in [MS-fixed-lines](MS-fixed-lines.md), therefore has a nonzero torus weight. In the list (398) every such character has field-squaring period $k$, since at least one coordinate has exponent a signed power of two modulo $2^k-1$. The Frobenius orbit of $Y$ has length at least $k$, forcing $e=k$ and $h=1$. This reasoning includes $k=2$, when opposite powers at different positions can agree as torus labels.

## 3. Recovering the six-space

After a field twist use position zero. Each of the six nonzero weights now occurs once, and they are pairwise distinct also at $q=4$. The sum of the three weights $C,A,-D$ is zero in the character lattice. Denote their lines by basis vectors $c,a,\bar d$, and the opposite lines by $\bar c,\bar a,d$. These two triples are the column and dual submodules of $J$. Indeed the exponents $1,1,-2$ of the first triple on $\ker B$ are disjoint from $-1,-1,2$ of the second, modulo $q-1$ for $q=4$ or $q\ge8$. Thus $B$ preserves both triples, and so do all long roots by Weyl conjugacy. This proves the splitting without invoking semisimplicity on restriction. Use the bases giving the standard column and dual actions, so for instance
$$
 B(v):a\mapsto a+v c,\quad \bar c\mapsto\bar c+v\bar a,
 \qquad
 E(v):\bar a\mapsto\bar a+v d,\quad\bar d\mapsto\bar d+v a
$$
with unlisted vectors fixed. The basis choices still allow separate scalings of the two triples.

The subgroup $A$ preserves the spaces
$$
               \langle c,d\rangle,\quad \langle\bar c,\bar d\rangle,
                      \quad \langle a,\bar a\rangle+Y_0
$$
by their distinct characters on $\ker A$. Since $A$ commutes with $E$, applying $E(1)-1$ to the last and the second spaces shows that $A$ fixes $d,a$ respectively. Its kernel on the second test, the line of $\bar c$, is also fixed. On each preserved line an element of a 2-group acts as the identity. Commutation with $E$ also shows that $A$ preserves $Y_0+\langle a\rangle$ by applying $E(1)-1$ there. Its action on the quotient by $\langle a\rangle$ of that space is trivial, because the torus is transitive on nonzero parameters and acts trivially on the quotient. Thus all nonidentity parameters induce the same transformation, necessarily the identity by adding two distinct nonzero parameters. Commutation with $L$, which sends $\bar d$ to $\bar d+v c$ and $\bar c$ to $\bar c+v d$, relates the first two coefficients below. Torus scaling gives the following action of $A(u)$:
$$
\begin{aligned}
 c&\mapsto c+\alpha u d, &\bar d&\mapsto\bar d+\alpha u\bar c,\\
 \bar a&\mapsto \bar a+\beta u^2 a+u z_0,\qquad&
 z&\mapsto z+u\,g(z)a\quad(z\in Y_0)
\end{aligned}                                                     \tag{399}
$$
for scalars $\alpha,\beta$, $z_0\in Y_0$ and a linear functional $g$ there. Each dependence on $u$ is read by conjugating $A(1)$ by a torus element whose $A$ character is $u$. The zero parameter is immediate.

The functional $g$ has zero kernel. Indeed if $g(z)=0$ then $A$ fixes $z$. The reflection $s$ preserves $Y_0$, interchanges $a,\bar a$ up to scalars and satisfies
$$
                   s=A(1)\,s A(1)s\,A(1)
$$
by the rank-one relation with $X_{-A}(1)=s A(1)s$. Applied to $z$, the middle negative root sends it to $z+\eta\bar a$ for a scalar $\eta$. The left $A(1)$ cannot remove a nonzero $\bar a$ component, whereas $sz\in Y_0$. Hence $\eta=0$, $sz=z$, and $z$ is fixed by all generators $A,s,J$. This forces $z=0$. But $A(1)^2=1$ implies $g(z_0)=0$, so $z_0=0$. The six nonzero weight spaces together are then stable by $A,s,J$, forcing $Y_0=0$.

The coefficient $\alpha$ is nonzero. Otherwise $A$ fixes $\langle c,d\rangle$ pointwise, hence so does $X_{-A}$ by $s$-stability, contradicting the interchange of $c,d$ by $s$. Rescale the two triples to put $\alpha=1$. The long reflection $r$ exchanges $a,c$ and $\bar a,\bar c$, fixing $d,\bar d$. Hence $C(v)=r A(v)r$ sends $a$ to $a+v d$, $\bar d$ to $\bar d+v\bar a$, and $\bar c$ to $\bar c+\beta v^2 c$. Applying (391) to $\bar a$ gives
$$
                     \bar a+\beta u^2v d=\bar a+u^2v d ,
$$
so $\beta=1$. The reflection $s$ now interchanges each of the three pairs $a,\bar a$ and $c,d$ and $\bar d,\bar c$ with coefficients one. On each pair this follows either from (399) and the rank-one relation just used or by multiplying the two opposite elementary shears: the upper parameter is one and a zero diagonal of their interchange product requires lower parameter one.

Thus a single six-dimensional action defined over $K$ has been recovered, with explicit generators. It preserves the alternating pairing between each letter and its barred partner, by the elementary matrices. In particular
$$
 D(t)=s C(t)s:\quad
   \bar a\mapsto\bar a+t c,\quad \bar c\mapsto\bar c+t a,\quad
   \bar d\mapsto\bar d+t^2d .                                     \tag{400}
$$
The letter $d$ on the right is the basis vector.

Regard the six-space over $K$ as a binary module $W$. Its splitting into the $k$ twists after scalar extension is the usual coordinate splitting of $K$ by its embeddings. Its twists are inequivalent by the fixed-line argument just given, and a binary submodule would supply a Frobenius-stable subset of these factors. Thus $W$ is binary simple. There is exactly one nontrivial binary simple factor of $V$, isomorphic to $W$. Indeed its split factors have already been exhausted with multiplicity one, and a nonzero homomorphism from a binary simple factor to $W$ descends by the linear equations for homomorphisms, using that $W$ splits as the direct sum of those absolute factors. Any scalar-extension factor needed for this argument can first be taken as a simple quotient of the extended source, since the source has no trivial quotient, also after extension.

## 4. The possible elementary group

Now require the quadratic condition of (313). The same calculation will apply to any elementary offender on a section with $W$ as simple quotient by its fixed kernel. The field automorphisms of (390) are represented on $W$ by the corresponding entrywise powers by (399)–(400) and generation. Any operator implementing one differs from that semilinear map by a scalar in $K^\times$. Indeed the commuting algebra on $W$ contains $K$ and has binary dimension $k$ by the inequivalent absolute factors. In particular an outer involution acts semilinearly with nontrivial field part. Its displacement spans $W$ over $K$. Otherwise a nonzero $K$-linear functional would have the same value at $gv$ and $v$ for every $v$, impossible on scaling by a nonfixed scalar. Any inner member of a quadratic group containing this involution fixes that displacement pointwise and hence is trivial. The elementary group would have order two, impossible since the spanning property alone gives binary rank at least six on $W$.

For an inner elementary group conjugate it into $H$ by (391)–(392). Put $P=\langle c,d\rangle_K$. All of $H$ fixes $P$ pointwise and on the middle coordinates $\langle a,\bar a\rangle_K$ the displacement into $P$ of
$$
                    B(b)C(u)D(t)E(e)L(l)
$$
is the matrix
$$
                      M=\begin{pmatrix} b&t\\u&e\end{pmatrix}.
$$
Its displacement on $\langle\bar c,\bar d\rangle_K$ into the middle coordinates modulo $P$ is $J_2M^{\mathsf T}$, where $J_2$ interchanges the coordinates. Both formulas follow from the six generators above. Quadraticity gives $M_1J_2M_2^{\mathsf T}=0$ for all members. Thus all rows of the matrices belong to a common line, unless all are zero. The latter possibility leaves only $L$, of rank $k$, yet each nonidentity member has binary rank $2k$ on $W$.

The joint displacement $[W,S]$ is totally isotropic for the alternating pairing by quadraticity, and its dimension over $K$ equals the fixed codimension by perpendicularity. It projects nontrivially to the middle coordinates and meets $P$ nontrivially since some $M\ne0$. If the dimension were two then the intersection with $P$ would be a line, forcing $S\cap L=1$ and all images of $M$ to lie in that line. With the common row line this gives at most $q$ matrices, too few for an offender of required order at least $q^2$. Hence the dimension is three, and $|S|=q^3$ by the upper bound (392). Conjugating by $I$ we can arrange the common row line to be the second coordinate line. In fact $I$ normalizes $H$ and preserves $P$, and on the middle quotient it acts as the full two-coordinate group by (399), $s$, and bijectivity of squaring. The resulting matrices have $b=u=0$. By order we have, in those coordinates,
$$
                        S=D E L,\qquad d_W(S)=3k .                \tag{401}
$$

## 5. Checks

* In §2 separation by a torus character only at a single digit would have been insufficient. The argument uses a nonzero upper fixed weight whose **own** field period is $k$. This forces all $k$ distinct field translates to be present. No assumption of distinctness between labels at different digits is made in deriving that fact.
* In (399) the coefficients at $q=4$ use the actual torus action on the field parameter. The possible reversed direction on the pair $c,d$ was eliminated by commuting with $E$ before using these coefficients.
* In §4 the action on $W$ must be available for the whole tested group. In the application below $W$ is $[V,G]$ modulo its fixed subspace, which is characteristic for the action of any normalizer of $G$. To see this, $[V,G]=[[V,G],G]$ by perfection. A maximal proper $G$-submodule thereof has a nontrivial simple quotient and is fixed since all its factors are trivial. This proves the required description.
* All scalar operations and splitting degrees are those of MS-linear-factors and MS-fixed-lines. The new calculation has just six nonzero weights after the period test and uses a single root chart. No list of exceptional-group simple modules is assumed.

Local SHA-256 inputs follow.

```
MS-hexagon.md CBA4D1C1E9A819376F5A50ED84CB560B0D3A5CBB3608C6DCD936A7715B56B779
MS-hexagon-elementary.md 501A1EE7C2E33059C29984A9E603C45885BDA72787F00ABF8420F7014228EA35
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-linear-factors.md 35170DAAE6771481301B575B08387D14586F614B95386E55DE0EA9175E111066
MS-fixed-lines.md 9DE7B8D6689534A7970487CDDF41D90E156983A719DEFB882E15988C7B104D36
```
