# The odd rotation and the defining prime

This is the original partial working draft of T01-C of [the project statement](PROJECT.md). It stops after the proof of $3\nmid d$ at trivial field image. The numbering is preliminary. The complete argument is in [01-rotation.tex](01-rotation.tex) and [02-characteristic.tex](02-characteristic.tex). The proofs below are over the finite interpretation of Part I. [Checks](Checks.md) records the constructions, arithmetic bounds, sources, and the small numerical input. Conjugacies and normalizers are in the marked group unless a different ambient group is shown. $O(A)$ denotes the largest odd normal subgroup of $A$, and $A^\#$ omits the identity.

## C1. Markings, a rotation, and a general observation

Use the same marked hypothesis also at $q=5$ when indicated. Put

$$
 \epsilon\equiv q\pmod4,\quad \epsilon=\pm1,\quad
 d=(q-\epsilon)/4,\quad n=(q+\epsilon)/2,\quad m=qn.
$$

Here $f$ is odd since an odd square is $1\bmod8$. The two projective torus orders are $2d,n$ and $d,n$ are odd. A Sylow subgroup $P$ of $H$ at two is an eight, with a three-cycle in its normalizer from a four in $L$. By [VI.2.1 and the seven-point calculation](../../Abelian/02-eight.tex), $P$ is Sylow in $G$ and $N_G(P)$ induces order 21, transitive on both points and planes. To see the transitivity input directly, that odd image in $\mathrm{GL}_3(2)$ has order divisible by three. If it fixed $t$, fusion control by the normalizer of an abelian Sylow group would make $t$ the only conjugate of itself in $P$. Transfer to any linear quotient of $P$ nonzero on $t$ would be nonzero at $t$ by the fixed-coset count, contradicting perfectness. Thus the order is 21 and a seven-cycle is regular on both lists. All involutions are conjugate.

Transport $H_i=\langle i\rangle\times(L_i\rtimes\Gamma_i)$ and its field map from $t$ to each involution $i$. By [VI.11.1](../../Abelian/11-columns.tex) the maps agree on intersections, $g\mid r$, and

$$
 C_G(P)=P\times R,\quad |R|=g,\quad [R,N_G(P)]=1.
$$

In each $L_i$ for $i\in P^\#$ take the four $P\cap L_i$ over the prime field by Sylow conjugacy. The pure field group is then exactly $R$, the unique odd factor above. This works also at $p=3$, with prime-field group $A_4$.

Fix a four $F\le P$ through $t$. Its stabilizer in the group of order 21 fixes a point $u$ outside $F$, and $F=P\cap L_u$. Indeed the order-three stabilizer has just one invariant plane, and the normalizer of $P\cap L_u$ in $L_u$ induces this stabilizer. Take an actual element $\mu$ of order three in this normalizer. It centralizes $u,R$ and cycles $F^\#$. By VI.11.1

$$
 C_G(F)=WPR,\qquad W=[P,C_G(F)]\cong C_d,\qquad
 N_G(F)=WPR\langle\mu\rangle .
 \tag{C1}
$$

The last index is three since the induced action on $F$ is odd. At each $i\in F^\#$, $W$ is the odd part of the torus containing the nontrivial element of $F\cap L_i$. The elements in $P-F$ invert $W$. All the displayed factors normalize $W$. For $q>5$ we have $d>1$. The action of $R$ on $W$ is faithful. Indeed, for a prime $b\mid g$ take the field generator of its subgroup of order $b$. It acts on the torus by a power $\pm p^{f/b}$ by [III.8.3](../../RankTwo/08-four-recognition.tex), and $d\ge(p^f-1)/4>p^{f/b}+1$, using $p^{f/b}\ge3$ and $b\ge3$.

We use an observation about any group $A$ with $O(A)=1$, an elementary abelian Sylow two-group $S$ of order four or eight and transitive normalizer on $S^\#$. Every nontrivial normal subgroup contains $S$. It has even order, intersects $S$ by conjugacy, then contains every point by transitivity. Thus a minimal normal subgroup is $S$ or is nonabelian simple. Indeed the usual product argument in VI.2 applies. In the nonabelian case distinct minimal normal subgroups inside that subgroup, taken over its automorphisms, commute, have trivial centers, and give a direct product of simple groups. Each nonabelian simple factor requires a two-part at least four by I.11.1 and the normal complement theorem I.2.19. Hence there is only one factor.

## C2. Prime descent, retaining the full centralizer

Take $b\mid g$ prime, $B\le R$ of order $b$, $D=C_G(B)$, $q_0=p^{f/b}$. Then $q_0\equiv q\bmod8$. With bars for passage to $D/B$,

$$
 D=N_G(B),\qquad N_G(P)\le D,\qquad O(D)=B,
 \qquad C_D(i)=\langle i\rangle\times
        \big(\mathrm{PSL}_2(q_0)\rtimes R\big)\quad(i\in P^\#).
 \tag{C2}
$$

The projective factor is $L_i\cap D$ in the chosen coordinates. On it the field action has kernel $B$. A determinant-one representative fixed projectively by the odd order field group $B$ is fixed literally, since the possible signs give a homomorphism into a group of order two. Thus its entries are in the fixed subfield. This proves the centralizer statement. A normalizer of $B$ can be corrected by an element of $D$ to normalize its Sylow subgroup $P$, hence centralizes $B$ by C1. The odd core of each displayed centralizer is $B$. For $q_0\ge5$ the simple inner factor has trivial intersection with that core, so it centralizes the core. The field action modulo $B$ is faithful modulo inner automorphisms by III.8.3. For $q_0=3$, $g=f=b$ and the inner group is $A_4$ with trivial odd core. Apply I.2.16 to the action of a four on $O(D)$, generated by its three point centralizers. Each lies in $B$, and $B$ itself is central in $D$.

In $\bar D$ we have $O(\bar D)=1$. The action of $N_G(P)$ survives on $\bar P$. C1 gives two alternatives.

* If $\bar P$ is normal, necessarily $q_0=3$, as the intersection with a simple subfield group would otherwise be a normal four there.
* Otherwise there is a normal nonabelian simple $K$ containing $\bar P$. For $q_0\ge5$,

$$
 C_K(\bar i)=\langle\bar i\rangle\times
 \big(\overline{L_i\cap D}\rtimes\Gamma_0\big),\qquad
 \Gamma_0=K\cap\bar R,\qquad g_0=|\Gamma_0|\mid g/b .
 \tag{C3}
$$

Indeed the intersection of $K$ with the simple subfield group contains a four and is normal there. Thus the subfield group is contained in $K$. The full $\bar i$-centralizer in $\bar D$ is the image of $C_D(i)$ since each coset of an involution has a unique involution lift over the central odd kernel. Equation (C3) follows by intersecting that full image with $K$. All products here keep the specified subfield coordinates. For $q_0\ge5$, C1 in $K$ gives transitivity on its involutions, so $\bar D=K C_{\bar D}(\bar i)$ and $\bar D/K\simeq\bar R/\Gamma_0$. There is no requirement that $\Gamma_0=\bar R$.

Let $r_0$ be the number of involutions of $\bar D$. It is seven in the normal-eight case and the number in $K$ otherwise, by odd index. Counting $B$-fixed involutions of $G$ by the unique lifts gives

$$
 r_0\equiv r\equiv0\pmod b .
 \tag{C4}
$$

For $q_0>5$, the rotation in $K$ for $\bar F,\bar u$ can be taken to be $\bar\mu$. Indeed $\mu\in L_u\cap D$, and $B$ cannot contain it since it moves $F^\#$. The new torus of odd order $(q_0-\epsilon)/4$ is the image of $C_W(B)$ by computing the torus centralizing the same involution in the subfield group. The action of $\bar\mu$ is the restriction of the old action. The entire field group on this torus induced from $R$ has order $g/b$ by C1 in the subfield coordinates, independently of $g_0$.

## C3. When the rotation moves a field orbit

Suppose $q>5$. Take three inverse pairs of nonprincipal linear characters of $W$, represented by $\sigma_1,\sigma_2,\sigma_3$, in three different $R$-orbits permuted cyclically by $\mu$, each orbit of length $g$. Such pairs exist whenever $\mu$ acts outside the image of $R$. Take a faithful linear character and its two translates by $\mu$. Automorphisms of the cyclic group $W$ commute, and the generated odd action cannot take the faithful character to its inverse. When $g=1$ **any** triple of distinct inverse pairs cycled by $\mu$ will suffice.

We prove that there are four distinct ordinary irreducibles of degree $b_*$ with the following values at $t$ and with identical values at every odd element:

$$
 b_*=\frac{gr(q+\epsilon)}{q^2},\qquad
 \big(\chi_0(t),\chi_1(t),\chi_2(t),\chi_3(t)\big)
   =g(q+\epsilon)(3,-1,-1,-1).
 \tag{C5}
$$

Disjoint triples of orbits give disjoint sets of four positions. In particular $q^2\mid gr$.

Write $H=\langle t\rangle\times Y$, $Y=L\rtimes\Gamma$. Let $D_1=\langle a\rangle W\le L$ have order $2d$, with $F=\langle t,a\rangle$. Write $\mathrm{St}$ for the projective line augmentation. For each extension $\eta$ of $\sigma_j$ to $D_1$ set

$$
 \lambda_\eta=\mathrm{St}+\epsilon\,1_L+
      \epsilon\operatorname{Ind}_{D_1}^L(\eta-1).
$$

The induction term without its sign is zero off conjugates of $D_1^\#$, and $\eta+\bar\eta-2$ there. A nonidentity element determines its torus by eigenlines, including at the involution where the cyclic subgroup of order $2d>2$ is unique in its dihedral centralizer. The normalizer acts by inversion with index two over $D_1$. The induction term has squared norm $\tfrac12\|\eta+\bar\eta-2\|^2=3$, since $\eta\ne\bar\eta$. Its pairing with $\mathrm{St}+\epsilon\,1_L$ is $-2\epsilon$ by restriction, since $\mathrm{St}=\epsilon$ on $D_1^\#$. Thus $\lambda_\eta$ has norm one and positive degree $q+\epsilon$, and is irreducible. Its values $\epsilon(\eta+\bar\eta)$ on $D_1^\#$ distinguish the inverse pairs. The two extensions have equal values in the resulting rows on odd elements and opposite values on even elements, since the latter in $L$ are all conjugate into $aW$.

Use $+$ and $-$ for the signs of $\eta(a)$ and set $A_{j,\pm}=\operatorname{Ind}_L^Y\lambda_{j,\pm}$. Representatives of $Y/L$ may be taken in $R$. They normalize $D_1$, so restriction gives $g$ distinct rows with the indicated translates of the parameters. By adjunction the six $A_{j,\pm}$ are distinct irreducibles, zero off $L$, with the same equality and opposition property. Let $\rho$ be $-1$ on $t$ and trivial on $Y$. The three differences

$$
 B_j=\operatorname{Ind}_H^G(1-\rho)(A_{j,+}+A_{j,-})
$$

are induced isometrically from the section consisting of $tu$ with $u\in Y$ odd. Indeed the involution power is $t$, so all returning conjugations are in $H$. They have degree zero, squared norm four and are pairwise orthogonal. Degree zero excludes a single coefficient of absolute value two, so each uses four signed positions.

For any ordinary irreducible $\chi$, adjunction and the eigenspaces for $t$ give

$$
 [B_j,\chi]\equiv[A_{j,+}-A_{j,-},\chi|_Y]
  =[\lambda_{j,+}-\lambda_{j,-},\chi|_L]\pmod2 .
$$

The last pairing is
$$
 \frac{2\epsilon}{4d}\sum_{w\in W}
    (\sigma_j(w)+\bar\sigma_j(w))\,\overline{\chi(aw)}
   =\epsilon[\sigma_j,w\mapsto\chi(aw)]_W .
$$

Here the denominator is the centralizer of $a$, and inversion on $W$ is realized fixing $a$. The two eigenspaces for $a$ show that modulo two this is the multiplicity of $\sigma_j$ on $W$. These three multiplicities agree by conjugation. Thus the three rows have identical supports. If $E$ is their $3\times4$ sign matrix, $I-E^{\mathsf T}E/4$ projects onto the line of the positive degrees, with diagonal $1/4$. The degrees are therefore equal. Each row has two plus signs and the positive pairs meet pairwise in a point. Up to relabeling columns,

$$
 E=\delta
 \begin{pmatrix}
  1&1&-1&-1\\
  1&-1&1&-1\\
  1&-1&-1&1
 \end{pmatrix},\qquad \delta=\pm1.
 \tag{C6}
$$

The kernel consists of constant vectors, giving equality at odd elements.

To determine the common additive term in the involution values, take the sum of the central idempotents on $H$ for $A_{j,\pm},\rho A_{j,\pm}$. Its coefficients vanish off $L$ by the central signs and the inductions, and vanish on even elements by opposition. At odd $x\in L$ the coefficient is

$$
  \frac{1}{qd}\sum_{j=1}^3 A_{j,+}(x^{-1}),
$$

integral at two. Transport by conjugacy is well defined since this is central. On odd elements of $C_G(F)$ it agrees for the three letters of $F$. In fact, at nonzero field label all coefficients vanish by VI.11.1. At zero field label the element lies in $W$, and there the sum for a nonidentity element is $\epsilon$ times the sum over the entire three inverse-pair orbits. This is $\mu$-invariant, as is the identity coefficient. Conjugacy of fours now checks exactly the commuting-pair condition of [IV.2.4](../../FinalRank/02-projections.tex). The induced $B_j$ are fixed by the resulting projection. Consequently every column constituent has $p_\chi(u)=\chi(tu)$ for odd $u\in Y$, extended by zero, in the span of $A_{j,+}^\circ=(A_{j,+}+A_{j,-})/2$. These are orthogonal of squared lengths $1/2$. The pairings $[2A_{j,+}^\circ,p_\chi]=[B_j,\chi]$ therefore give the column of (C6) as its coefficients. Its value at $1$ is the claimed involution value up to $\delta$. Disjoint orbit triples give orthogonal spans, hence no common position with these nonzero values.

Finally let $a_G$ count ordered involution products. As in [VI.11.4](../../Abelian/11-columns.tex), the class square and then the count inside the involution centralizer give

$$
 \frac{r^2}{|G|}\frac{8\delta\,g^2(q+\epsilon)^2}{b_*}
 =[a_G,B_j]
 =\frac{2}{g}\frac{m^2}{|L|}\frac{8g}{q+\epsilon}.
$$

Indeed at $tu$ for odd $u\in L$ the two factors contribute $2a_L(u)$, and off $L$ in that section the count is zero. The $2g$ local constituents have absolute involution value two. As $|G|=2gr|L|$, this forces $\delta=1$ and (C5).

## C4. A centralizer test on the common odd torus

Suppose $w\in W$ has prime order $\ell$, is fixed by $\mu$, and $C_R(w)=1$. Put $A=C_G(w)$. For each $i\in F^\#$,

$$
 C_A(i)=FW,\quad F\in\operatorname{Syl}_2(A),\quad
 O(A)=W,\quad A/W\simeq A_4\ \text{or}\ A_5 .
 \tag{C7}
$$

Indeed in $H_i$ the remaining inner part after a field representative from $R$ must normalize the torus determined by $w$, so acts there by identity or inversion. Odd field action cannot induce inversion. This leaves trivial field component and the inner torus, proving the first assertion. Larger two-subgroups containing $F$ are abelian and would centralize $i$, impossible. The three fixed groups of $F^\#$ in $O(A)$ lie in $W$, hence $O(A)\le W$ by I.2.16. In $A/O(A)$ the four has a transitive normalizer from $\mu$. Centralizers of its involutions lift over the odd kernel by Sylow conjugacy in the inverse image of an involution group. They are abelian by the first assertion. If the four is normal, its centralizer is normal, so its odd part $W/O(A)$ vanishes. The action is of order three, giving $A_4$. Otherwise C1 supplies a normal simple subgroup with this Sylow four, hence a projective group by [III.8.10](../../RankTwo/08-four-recognition.tex). Abelian involution centralizer forces torus order two, hence parameter five by III.8.1. This gives $A_5$ by its action on the five Sylow fours. Its centralizer in the quotient is normal of odd order, hence trivial. There is no odd outer extension by III.8.3. The centralizer order four now gives $O(A)=W$ also here.

Normalizing $\langle w\rangle$ preserves $A$ and permits adjustment to normalize its Sylow four. Conversely (C1) preserves $\langle w\rangle$. Thus

$$
 N_G(\langle w\rangle)=A N_G(F),\qquad
 [N_G(\langle w\rangle):A]=2g
 \tag{C8}
$$

by inversion and faithful field action.

### Excluding $3\mid d$ when $g=1$

If $3\mid d$, choose $x$ of order three in the cyclic Sylow three-subgroup $T_3$ of $W$. Then $\mu$ fixes $x$. By (C7),

$$
 S=T_3\langle\mu\rangle\in\operatorname{Syl}_3(C_G(x)),
 \qquad E=\langle x,\mu\rangle\simeq C_3^2.
$$

Also $x\sim_G\mu$, since both are in conjugate projective groups with a single class of elements of order three. Here $p\ne3$, and the torus containing the three-elements has an inverter. The elements of $S$ killed by cubing form exactly $E$. For $|T_3|=3^c$, $c>1$, the conjugation exponent $a$ of $\mu$ satisfies $a\equiv1\bmod 3^{c-1}$ by $a^3\equiv1\bmod 3^c$ and expansion at $1\bmod3$. Hence $1+a+a^2\equiv3\bmod 3^c$, also for the inverse exponent. Thus $(v\mu^i)^3=v^3$ for $v\in T_3$. At $c=1$ this is immediate.

No section of $G$ has an element of order four, since its Sylow two-groups are elementary. In particular a subgroup of $\mathrm{GL}_2(3)$ induced on $E$ cannot contain nonidentity transvections with two different fixed lines. In bases on those lines their powers supply the two opposite elementary matrices, whose product in [VI.12.3](../../Abelian/12-short.tex) has order four.

If $S$ is nonabelian it acts on $E$ by nonidentity transvections fixing $\langle x\rangle$, as the commutator of a generator of $T_3$ with $\mu$ has order three. A Sylow three-subgroup of $C_G(\mu)$ through $E$ is conjugate to $S$, has the same subgroup $E$ of elements killed by cubing, and gives the other fixed line $\langle\mu\rangle$. If $S$ is abelian with $c>1$, the order-three subgroup of $S^3$ is characteristic and equals $\langle x\rangle$. By (C8), $S$ is Sylow in its normalizer, hence Sylow in $G$ by normalizer growth. Its normalizer controls fusion by abelianness, contradicting $x\sim_G\mu$.

Finally if $S=E$ and $E$ is not Sylow in $G$, normalizer growth gives an induced transvection on $E$, as $|C_G(x)|_3=9$. All transvections would have the same fixed line, invariant under $u$ which acts with distinct signs on $x,\mu$. The line must be one of their axes. Its pointwise centralizer would have three-part at least $27$, from $E$ and the transvection, contradicting the two centralizer orders. So $E$ is Sylow. Its normalizer image has order prime to three dividing $48$, hence is an elementary abelian two-group. It commutes with the action of $u$ and cannot fuse the two axes. This last contradiction proves $3\nmid d$ for $g=1$.
