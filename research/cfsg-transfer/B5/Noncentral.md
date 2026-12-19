# B5 · Noncentral involutions in the quasisimple covers actually used

**Theorem.** Suppose $J$ is finite and perfect, $Z=Z(J)$, and $S=J/Z$ is nonabelian simple with a witness for $C(S)$ in [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). If $r_2(J)\ge2$, then $J$ has a noncentral involution.

In particular, [SharedCentres](SharedCentres.md) rules out **every block of size at least three** in the setting of [Blocks](Blocks.md). The witness here is for the quotient of a proper subgroup in $G$, so is available from $K_C(G)$. The ambient recognition and the transfer hypotheses in Blocks remain separate issues. We use neither a list of Schur multipliers nor a theorem classifying groups whose involutions are central.

## 1. Lifting criteria

Write $x^g=g^{-1}xg$, $[x,g]=x^{-1}x^g$. For $x\in S$ with $x^2=1$, define
$$
 q(x)=\widetilde x^2\bmod Z^2\in Z/Z^2,
$$
using any lift. The target is written additively. Changing a lift by a central factor does not change the class. It is constant on $S$-conjugacy classes. For $x\ne1$ its vanishing yields the desired involution by multiplying the lift by the inverse of a square root in $Z$.

For fixed $x$, commutation with a lift gives a homomorphism
$$
 C_S(x)\longrightarrow Z[2],\qquad
             y\longmapsto c(x,y)=[\widetilde x,\widetilde y].
$$
Indeed the commutators are central, independent of lifts and have square one since $\widetilde x^2$ is central. They are unchanged by simultaneous conjugation. On commuting elements of square one this gives
$$
 q(xy)=q(x)+q(y)+\bar c(x,y)
$$
by squaring a product, with bar denoting reduction modulo $Z^2$. On an elementary abelian subgroup, $\bar c$ is alternating and bilinear.

Here are four sufficient conditions on $S$.

* **P.** There are distinct conjugate involutions $x,y$ with $y$ or $xy$ a square in $C_S(x)$ or a member of $C_S(x)'$. This forces $c(x,y)=1$ and $q(xy)=0$.
* **E.** There is an elementary abelian eight whose seven involutions are conjugate in $S$. If their common value is $\delta$, then for any independent pair $\bar c(x,y)=\delta$. On a basis $x,y,z$, bilinearity gives $\delta=\bar c(x,yz)=\delta+\delta=0$.
* **F.** Four commuting conjugate involutions have nonidentity product and their six unordered pairs are conjugate under simultaneous conjugation in $S$. The product has $q$ equal to four times the common $q$ plus six times the common $\bar c$, hence zero.
* **Q.** There is a quaternion eight. For generators with common square and the second inverting the first, lifts $r,s$ satisfy $r^s=r^{-1}c$ and $s^2=r^2 d$ for $c,d\in Z$. Thus $(r^s)^2=r^2$, giving $r^4=c^2$. Now $r^2c^{-1}$ is an involution mapping to the nonidentity square. The same argument for $r^s=r^{-3}c$, $s^2=r^2 d$ gives $r^8=c^2$, so $r^4c^{-1}$ works if the projected $r$ has order eight.

One more criterion uses perfectness and the rank condition. Suppose a Sylow 2-subgroup of $S$ is dihedral, including order four. In a Sylow 2-subgroup $P$ of $J$ take lifts $r,s$ of the rotation and reflection. Together with the central kernel they generate $P$. As $r^s=r^{-1}c$ for $c\in Z$, the commutator $r^{-2}c$ is inverted by $s$ and commutes with $r$. Thus $P'$ is cyclic. The 2-part of $Z$ lies in $P'$ by [Quaternion §1](Quaternion.md). Since $P$ contains a four, some involution is noncentral in $J$.

We repeatedly use that involutions $x,y$ with $(xy)^m=1$ for odd $m$ are conjugate by a power of $xy$. In fact $x^{(xy)^a}=x(xy)^{2a}$, so take $2a\equiv1\bmod m$. This conjugator fixes anything commuting with both.

## 2. Alternating and classical witnesses

The cyclic tag is impossible. For $A_5$ a four is Sylow and for $A_6,A_7$ a dihedral eight is Sylow, by the orders and the embedding of $S_4$ with parity corrected on two extra letters. For degree at least eight, the regular action of the quaternion group on eight letters is even, giving Q.

For the Lie witnesses retain the fixed group $H$ of v2 §23 and the **actual quotient** $S=H'/Z(H')$. We use the explicit subgroup calculations in [Quaternion §§4–6](Quaternion.md), including their membership and survival proofs. Conjugators must be in $H'$ before central projection. A conjugacy known only in $H$ would not suffice.

For $A_1$ in odd characteristic use the determinant-one group. Its only involution is $-I$. Its Sylow 2-subgroup contains the quaternion eight constructed in Quaternion §4 and has rank one, so is generalized quaternion by [the elementary 2-group proof](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/RankOne.md). The central quotient is dihedral. For even $q$ the allowed $q$ are at least eight. Upper transvections give E since the diagonal torus in $H'$ scales their parameters by all squares, which exhaust the nonzero field elements.

For the other linear chains in $A,B,C,D,{}^2D$ use $d=\ell+1$ as in Quaternion §4. In odd characteristic that proof gives Q even for $B_2$. In even characteristic with $d\ge3$ all nonzero upper first rows in the elementary subgroup are conjugate by the lower block $\operatorname{SL}_{d-1}(q)$ in $H'$. For transitivity extend nonzero rows to bases and correct the determinant by scaling a second basis vector. Thus E applies whenever $(d-1)\log_2 q\ge3$.

For the remaining $B_3(2),{}^2D_4(2)$ use the elements
$$
       R(v)R(w)R(v+w)=1+a(v)a(w)
$$
already constructed there on the three linear coordinates. The operators $a(v)a(w)$ represent exterior multiplication by $v\wedge w$. Products of two such operators vanish, and these operators form a three-dimensional vector space as $v,w$ vary. Indeed every nonzero bivector in dimension three over the binary field is decomposable. With a nonzero coefficient moved to the first pair of coordinates, write it as $(e_0+b e_2)\wedge(e_1+c e_2)$. The independent pair can be carried to any other by the linear chain $\operatorname{SL}_3(2)$. The operators are distinguished by their values on the empty subset. The conjugacy orbit therefore has seven elements and none centralizes $H'$. Their group together with identity survives in the quotient, giving E.

For $B_2$ with $q$ even, $q\ge4$, use the distinct conjugate commuting involutions $1+a_0,1+a_1$ in the insertion notation of Quaternion §4. Their product survives centrally by the degree-one test there. The last-node rank-one torus scales the second insertion by $s^2$ and fixes the first by the bit weights of §23. It belongs to $H'$ since on each last-bit pair it is the same product of opposite letter words of §24, whose letters are themselves in $H'$ by scaling. Use $s^2\ne1$ to express $1+a_1$ as a commutator of that torus element with $1+t a_1$ inside the centralizer of $1+a_0$. This gives P.

For $\,{}^2A$ in odd characteristic use Q from the orthogonal plane in Quaternion §4. In even characteristic with $q\ge4$ use its three-dimensional calculation with the same matrices
$$
 U(a,b)=\begin{pmatrix}1&a&b\\0&1&a^q\\0&0&1\end{pmatrix},
 \qquad b+b^q=a^{q+1}.
$$
The proof there for $q=4$ puts this subgroup in $H'$ for every even $q\ge4$ by scaling. The central elements $U(0,b)$ with $b\in\mathbb F_q$ are commutators in it. The commutator parameters are $a(a')^q+a'a^q$, attaining every base-field value at $a=1$ by the trace map with kernel of size $q$. The nonidentity central elements are conjugate by $\operatorname{diag}(s,1,s^{-1})$, which lies in $H'$ by the determinant-one group on the hyperbolic plane. Distinct elements remain distinct by the opposite group test. This gives P.

At $q=2$ use the four-dimensional identity Hermitian form over $\mathbb F_4$, extending trivially on the orthogonal complement. Put $\omega^2=\omega+1$ and take the six columns, numbered from zero,
$$
 (1,1,0,0),\ (0,1,1,0),\ (0,0,1,1),\ (1,1,1,1),\
 (1,1,1,\omega),\ (1,1,\omega,\omega^2).
$$
The columns $v_i$ are isotropic, so $G_i=1+v_i v_i^*$ is unitary of determinant one and square one. Read a digit string in successive **pairs**, each pair $ij$ meaning $[G_i,G_j]$, and write $W$ for the resulting product. Take
$$
              r=W(355342535310)^3,\qquad s=W(254301)^3 .
$$
[Direct multiplication](special.mjs) gives $r^2=s^2=(rs)^2=z$, $z^2=1$ and $z$ fails to commute with $W(10)$. These relations imply $r^s=r^{-1}$ and give Q after projection. This four-space is available in every allowed degree at $q=2$.

## 3. Exceptional and half-Frobenius witnesses

For the seven integral rows use the two tables of Quaternion §5. In odd characteristic Q applies there. In even characteristic the checks here and those in that section share the same [matrix reconstruction](exceptional.mjs).

On $E_6,E_7,E_8,F_4,{}^2E_6$ use the four node sets $A,B,C,D$ in the second table. For each $(P,Q)=(A,B),(C,D)$ the commutator formulas there also hold with $P,Q$ reversed, checked in both signs. Thus all four $w_P$ belong to $H'$. Put
$$
 c=X_A X_B,\qquad z=c^2=[X_A,X_B],\qquad v=X_A^u,
 \qquad
 u=\begin{cases}
 w_B w_D & E_6,E_7,E_8,\\
 w_B w_D w_B & F_4,{}^2E_6 .
 \end{cases}
$$
Then $z^{w_B}=X_A$ and the calculation checks $[v,c]=1$ and that $vz$ fails to commute with a member of $H'$. Thus $z,v$ give P. The entries lie in the binary prime field, so this works for all even $q$.

For $G_2,{}^3D_4$ with $q\ge8$ even, use $i$ from the first table. Its additive node survives by v2 §24. The torus scaling by $s^2$ belongs to $H'$. Indeed the identity for $w_i(s)w_i(-1)$ from the usual rank-one words holds on the natural pairs and the symmetric-square block of Quaternion §5 over the rational Laurent polynomial ring, where the change by $u_i/2$ is allowed. Both sides in the original basis have integer Laurent coefficients, so the identity reduces in every characteristic. For the minuscule tables only the natural pairs occur. All letters in this word belong to $H'$ by §24. This gives E.

For the same rows at $q=4$ use $i,D$ of the first table, $h=w_Dw_i$ and
$$
 c=x_i(1)x_i(1)^{w_D},\qquad z=x_i(1)^h,\qquad v=x_i(\omega)^h.
$$
The calculation gives $z=c^2$, $[v,c]=1$ and $[vz,y_i(1)]\ne1$. Conjugation by $w_i(\omega)w_i(1)$ sends $x_i(1)$ to $x_i(\omega)$, with $w_i(t)=x_i(t)y_i(t^{-1})x_i(t)$. Membership in $H'$ for both signs on $i$ and for the products on $D$ was proved in Quaternion §5. This gives P.

In $\,{}^3D_4(2)$ use the $X(t),Y(t),T$ over $\mathbb F_8$ there. For each sign the commutators of all eight elements with $T$ run over all eight elements of that sign, proving membership in $H'$ and therefore $T\in H'$ as well. Conjugating $X(1)$ by $T^j$, $0\le j<7$, gives every $X(t)$ with $t\ne0$. Since $X(t)$ is additive, the rank-three test there shows that the eight elements survive, giving E.

For the Suzuki row use $U_+(t)$ and $J(c)$ of v2 §24. The additive parameter survives, with $J(c)$ scaling it by $c^u$, $u=2^{a+1}$. Here $J(c)$ is in $H'$. Indeed in the four coordinates the two $w_i(1)$ permute by $(0\,1)(2\,3)$ and $(1\,3)$, using the signed letters of §23 reduced modulo two. The square of their product is $(0\,2)(1\,3)$, unchanged by reversal of the two nodes, so the corresponding matrix belongs to $H$. It inverts $J(c)$ since opposite positions have opposite weights. Thus $J(c)^2\in H'$, and $J(c)$ has odd order. The scaling is transitive on nonzero parameters since $u$ is a power of two. This gives E.

For both Ree families and Tits use the digits $G_0,\ldots,G_3$ of Quaternion §6. In the following new words $W$ takes commutators in successive pairs as in §2 above. All such words belong to $H'$, since the digits are fixed elements of $H$.

* For Ree $G_2$, take $a,b,c$ in order from the triple of Quaternion §6, and $t=a^{W(3023)}$. The seven products of $t$ with $a,b,c,ab,ac,bc,abc$ have orders dividing $7,9,7,3,9,7,9$ respectively. This proves conjugacy inside $H'$ by the odd-product test, giving E.
* For Ree $F_4$ and Tits, take $r=W(01323123)^2$, $s=W(011001321031)^2$. The equalities $r^2=s^2=(rs)^2=z$, $z^2=1$ and $[z,W(10)]\ne1$ give Q.

These are [literal prime-field products](special.mjs) on the same coefficient tables as Quaternion §6.

## 4. Sporadic witnesses

The proof uses the transition derivations of tag 3 to embed $S$ into any nontrivial tuple satisfying its relators, as proved in [Sporadic §1](Sporadic.md). Its §§2–4 also explain the encoding of tuples and the label identifications used to certify word consequences. The [additional verifier](sporadic-lifts.mjs) replays those tests first and uses the same ordered relators for this theorem.

**Seventeen image tests.** For $M_{11}$ use the quaternion eight already exhibited there. For $J_1$ take the elementary abelian eight there and the conjugate $t^b$ of its first generator by the second presentation letter. The verifier finds an odd exponent at most 63 annihilating the product of this conjugate with each of the seven involutions, giving E.

For the other twelve images of Sporadic §2 and for Ru, HN and O'N, use [lift.json](lift.json). An entry $(w,d,u,k,v,l,m,h,s,n)$ gives a P test. With $a=w^d$, put $D(u)=aa^u$ and set
$$
 C(u,k)=
 \begin{cases}
 D(u)^{k/2} & k\text{ even},\\
 uD(u)^{(k-1)/2} & k\text{ odd}.
 \end{cases}
$$
Take $X=C(u,k)C(v,l)$, $y=X^m$, $b=a^h$. The verifier checks that $a,y$ are distinct involutions, $X$ centralizes $a$, $m$ is even and
$$
                 (ba)^s=(by)^n=1
$$
for odd $s,n$. Thus $a,y$ are conjugate with $y$ a square in $C_S(a)$. The checks also include $D(u)^k=D(v)^l=1$. The [three extra tuples](more-images.json) use dimensions 28 over $\mathbb F_2$, 133 over $\mathbb F_5$ and 154 over $\mathbb F_3$ respectively.

**Nine word tests.** In these rows only consequences of relators and generation in the forward direction are needed. Capitals in [the input](presentations.json) stand for inverse letters.

* For $\mathrm{Co}_3$ set $r=bdced$, $s=bcbdc$, $z=bdcbcd$. Label identifications using just the relators in letters $a$ to $e$ prove $z^2=1$, $r^2=s^2=(rs)^2=z$. For this use the same edge invariant as Sporadic §4, now requiring that the four words $zz,rrz,ssz,rsrsz$ at label zero end at its class. Adjoining $z=1$ to the full input collapses all generators, so $z\ne1$. This gives Q.
* For Suz take $a,c$ conjugate via $b$ by odd products. We have $a=(fg)^2$ with $f,g$ commuting with $c$. For $\mathrm{Co}_1$ take $d,e$ conjugate via $c$. Here $e=(bg)^2$ with $b,g$ commuting with $d$. For Th take $a,c$ conjugate via $b$ with $ac=h^2$ and $h$ commuting with $a$. In each case adjoining the identity of the indicated pair product collapses all generators. Since the pair is conjugate with squares one, both entries are involutions and P applies.
* For Ly, $a^8=1$, $f^2=a^2$, $a^f=a^{-3}$ and $a^4=1$ collapses all generators. This gives the second calculation in Q.
* For $\mathrm{Fi}_{23}$, B and M take the four letters $a,c,e,g$. For $\mathrm{Fi}_{24}'$ take $b,d,f,g$. Each of these four-letter products is nonidentity by the collapse test. Among letters with square one, join two by an edge if a relator kills the third or fifth power of their product. Such letters are conjugate by the odd-product formula, also allowing identity. The four selected letters lie in one connected component, so all are involutions. They commute by the square-product relators. On unordered commuting pairs allow one endpoint to move over an odd edge if the other endpoint commutes with the new endpoint too. Each move is conjugation fixing the other endpoint. All six selected pairs are reached from the first one by this rule. This proves F. When extracting edges, signs may be dropped only for the letters whose square is one, including both endpoints of every tested edge.

This exhausts the catalogue.

## 5. Arithmetic, provenance and replay

The argument needs only cosets in a central subgroup, commutators, Sylow groups and witnesses for existing finite tables. The lift corrections can be found by testing every central element. The calculations for the variable indices are bounded by the finite matrix constructions in v2 §§23–24. The supplementary numerical tests have constant bounds, including matrices of dimension at most 248 and the label caps of Sporadic §4. Verifying consequences on a bounded label trace uses the same induction as verifying collapse. For the pair graph close a set of at most the square of the number of letters. All inductions on variable input can use finite positive traces of primitive recursive constructions. The argument is at paper level, with no claim of a checked MM0 derivation.

Run **node outputs/B5/exceptional.mjs**, **node outputs/B5/special.mjs** and **node outputs/B5/sporadic-lifts.mjs**. The latter two accept respectively the half-certificate and v2 signed-word JSON files described in Quaternion and Sporadic. Their optional comparisons are included in the development tests.

The additional coordinates in more-images.json use the same basis conversion, [license](LICENSE), [ATLAS attribution and source convention](Sporadic.md) as eights.json. Their generator inputs were obtained from the pinned AxiomMath/CFSG data for [Ru](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/SurjDRuImages.txt), [HN](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/HNImages.txt), [HN matrices](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/HN/Data.lean) and [O'N](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/ONGPLImages.txt). All lift test words were found independently.
