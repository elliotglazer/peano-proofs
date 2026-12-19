# B3.5 · The four Sylow shapes

**Theorem.** Let $G$ be nonabelian simple of 2-rank two, and $P$ a Sylow 2-subgroup. Then $P$ has one of these types.

1. A dihedral group of order $2^n$, $n\ge2$, with order four denoting $V_4$.
2. A semidihedral group of order $2^n$, $n\ge4$.
3. A wreathed group $(C_{2^a}\times C_{2^a})\rtimes C_2$ with the swap action, $a\ge2$.
4. A Sylow 2-subgroup of $\operatorname{PSU}_3(4)$.

This is the Sylow split needed by [the source classification of rank two](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/SylowShapes.lean). The finite argument uses [B3.3](AbelianSylow.md), [B3.4](ZStar.md) and [v2 §§2 and 4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). It leaves group recognition from each shape as a further task.

## 1. A maximal subgroup admitting movement

Choose an involution $z\in Z(P)$. By B3.4 some conjugate of $z$ in $P$ differs from $z$. Choose $A\le P$ of **largest order** containing $z$ for which $A^g\le P$ and $z^g\ne z$ for some $g$. We write $u^g=g^{-1}ug$. In the conjugacy class of $A$ choose $Q\le P$ maximizing $|N_P(Q)|$. Set
\[
       H=N_G(Q),\qquad S=N_P(Q),\qquad D=Q C_G(Q).
\]
Then $S$ is Sylow in $H$. Indeed a Sylow 2-subgroup of $H$ containing $S$ can be conjugated into $P$ in $G$ and then normalizes a conjugate of $Q$ there. Maximality gives equality.

We claim $z\in Q$ and some element of $H$ moves $z$. If $A=P$ this is immediate. Otherwise, for each $Y=A,A^g$, choose a transporter $h_Y$ taking $Y$ to $Q$ and taking $N_P(Y)$ into $S$. Start with any transporter and then adjust on the right by an element of $H$, using the Sylow property. Since $z\in N_P(Y)$ and $|N_P(Y)|>|A|$, maximality of $A$ forces $z^{h_Y}=z$. Consequently $h_A^{-1}g h_{A^g}$ normalizes $Q$ and moves $z$.

The group of central involutions of $Q$, together with 1, is now a four-group $V$, since it contains $z$ and a different conjugate, and the 2-rank bound applies. Every involution of $Q$ belongs to $V$, since any other would commute with all of $V$ and give an elementary abelian eight.

Two more properties follow from the same maximality argument:
\[
                 C_P(Q)=Z(Q),\qquad O_2(H/D)=1. \tag{1}
\]
In fact, for any normal $R\triangleleft H$ containing $D$ with $R/D$ a 2-group, $S\cap R$ is Sylow in $R$ and contains $Q$. If $S\cap D>Q$, choose $R=D$. For a mover $h\in H$ adjust $h$ on the right by $d\in D$ to normalize $S\cap D$. This still moves $z$, since $D$ centralizes $V$. It contradicts maximality. Thus $S\cap D=Q$, giving the first assertion.

For general $R$, the image of $S\cap R$ covers $R/D$. Every element of $R$ acts trivially on $V$ or as an element of the image of $S$. More precisely that image on $V$ is normal in the image of $H$ and is a 2-group. The image of $H$ in $S_3=\operatorname{Aut}(V)$ contains a Sylow 2-subgroup coming from $S$ which fixes $z$, yet moves $z$ as a whole. Thus it is either $C_3$ or $S_3$ and has no nontrivial normal 2-subgroup. Hence $R$ centralizes $V$. If $R>D$ the same adjustment of $h$ by $R$ gives a mover normalizing $S\cap R>Q$. This proves (1).

The image on $V$ contains a 3-cycle. Lift it to an element of $H$ and take a suitable power to retain a 3-cycle and obtain 3-power order. Denote its automorphism of $Q$ by $\alpha$. This automorphism has no fixed point other than 1, since a fixed nonidentity element would yield a fixed involution by powering. In every $\alpha$-invariant section the induced automorphism again has no nonidentity fixed point. An invariant coset is a set of 2-power size permuted by a 3-group, so it has a fixed representative. It follows also that any nontrivial invariant section of order $2^d$ has $d$ even, by counting its nonidentity orbits modulo three.

The construction above supplies the mover and the two structural conditions used in the [fusion step of the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/AlperinFusion.lean). Only a single maximality search is needed for this application.

## 2. The abelian alternative

Any $\alpha$-invariant abelian subgroup containing $V$ is homocyclic $C_{2^a}^2$. For an element $x$ of maximum order $2^a$, the involutions in $\langle x\rangle$ and $\langle\alpha x\rangle$ are distinct. The two cyclic groups generate by the squaring-fibre bound of B3.3. Further, an odd-order automorphism of this abelian group fixing $V$ pointwise is trivial by the same argument as in B3.3.

Suppose $Q$ is abelian. If $Q=P$, B3.3 gives $P=V$. Otherwise $H/D$ acts faithfully on $Q$ and has trivial 2-core by (1). Its kernel on $V$ is a 2-group by the odd-order observation and Cauchy's theorem, hence is trivial. Since $S>Q$ the image is $S_3$ and $[S:Q]=2$.

An element $u\in S\setminus Q$ swaps two involutions in $V$. Choose $x\in Q$ of order $2^a$ with its involution moved, and put $y=x^u$. Then $x,y$ are a homocyclic basis and $y^u=x$ since $u^2\in Q$. Now $u^2$ is fixed by $u$ and thus equals $(xy)^k$. Replacing $u$ by $ux^{-k}$ makes it an involution. Therefore $S$ is the wreathed group. If $a\ge2$, any abelian subgroup of $S$ meeting $S\setminus Q$ has intersection with $Q$ contained in the diagonal and has size at most $2\cdot2^a<|Q|$. Thus $Q$ is characteristic in $S$. This forces $N_P(S)\le S$ and hence $P=S$.

The case $a=1$ requires only the following elementary calculation.

### A self-centralizing four-group

Suppose a finite 2-group $P$ has $V=\langle z,t\rangle$ elementary of order four, $z\in Z(P)$ and $C_P(V)=V$. Thus $C_P(t)=V$. We prove by induction that $P$ is dihedral or semidihedral. For order four this is immediate. At order eight $V$ is normal. Take $u\notin V$. It sends $t$ to $tz$ and has square in $\{1,z\}$. One of $u,ut$ has square $z$, generating a cyclic group of index two which $t$ inverts.

For $|P|\ge16$ take a maximal subgroup $M$ containing $V$. It is normal of index two by the normalizer property and Cauchy's theorem. By induction it is dihedral or semidihedral and has a characteristic cyclic subgroup $X=\langle x\rangle$ of order $m=|P|/4\ge4$. In the dihedral presentation it is the unique cyclic subgroup of that order. In the semidihedral presentation $m\ge8$ and elements outside it have order at most four. Thus $X\triangleleft P$. Its involution is $z$ since both presentations have centre of order two. Also $t\notin X$ and $txt^{-1}=x^r$ with $r=-1$ or $r=-1+m/2$ in the semidihedral case. In particular $r\equiv-1\bmod4$ and $\gcd(r-1,m)=2$.

If $B=C_P(X)>X$, then $B$ has index two and is abelian, generated by $X$ and one other element. If it were noncyclic it would contain an involution $v\notin X$ by cyclicity of abelian 2-groups with a unique involution. Then $v^t=v$ or $vz$, since $t$ preserves both $B$ and $X$. One can solve $(r-1)c=0$ or $m/2\bmod m$ respectively to make $vx^c$ fixed by $t$. This contradicts $B\cap C_P(t)=\langle z\rangle$. Hence $B$ is cyclic.

If instead $C_P(X)=X$, the group $P/X$ of order four embeds in the units modulo $m$, so $m\ge8$. It cannot be cyclic since its involution would be the square of an odd unit, whereas $r\equiv-1\bmod4$. The three nonidentity order-two units are $-1,1+m/2,-1+m/2$. Thus some $v$ acts by $s=1+m/2$. Write $v^2=x^b$ with $b$ even since $(s-1)b=0\bmod m$. As $\gcd(1+s,m)=2$, replacing $v$ by $vx^c$ makes it an involution. Now $v^t=vx^d$, and squaring forces $d=0$ or $m/2\bmod m$. The preceding correction again makes some $vx^c$ fixed by $t$, impossible since $v\notin M$ and $C_P(t)\le M$.

We have proved existence of a cyclic subgroup $B$ of index two, with $P=B\rtimes\langle t\rangle$. The action of $t$ on $B$ is an involutory unit with exactly two fixed points. The congruence list gives inversion or $-1+|B|/2$. The latter can occur only for $|B|\ge8$. This proves the assertion. The argument supplies generators in the [source conventions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/FourShapes/SelfCentralizingFour.lean).

## 3. The order of the moving automorphism

From now on let $Q$ be nonabelian. We first show that $\alpha$ has order exactly three. This is the role played by the [generator-rank calculation in the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/ThreeAutomorphism.lean). Here a bound on one central section suffices.

Choose an abelian normal $\alpha$-invariant subgroup $A$ of $Q$ of largest size containing $V$. By §2 it is homocyclic, and $\alpha^3$ is the identity on $A$. We will use the following observation twice. If an odd-order automorphism fixes a normal subgroup $L$ pointwise, then it induces the identity on $Q/C_Q(L)$, since it preserves the conjugation action on every element of $L$. If also $C_Q(L)\le L$, it is the identity on $Q$. Indeed it sends $q$ to $qv$ with $v\in L$ fixed, so iteration through its odd order forces $v=1$.

If $C_Q(A)=A$ this applies to $\alpha^3$. Otherwise form the nonzero elementary abelian section
\[
   T=(C_Q(A)/A)\ \cap\ \{u\in Z(Q/A): u^2=1\}
\]
and let $L$ be its full preimage. Nontriviality follows by the orbit count for a nontrivial normal subgroup in a 2-group. Now $A\le Z(L)$ and $[L,L]\le A$. Commutators depend only on the cosets in $T$ and give an alternating bilinear map $B:T\times T\to V$, since squares lie in $A$. The map
\[
             q:T\to A/A^2,\qquad q(lA)=l^2 A^2
\]
has no zero other than zero. A different zero would allow multiplication by a member of $A$ to give an involution outside $A$. The polar map of $q$ is $B$ reduced modulo $A^2$, by expanding a square.

If $A$ has exponent at least four then $V\le A^2$ and $q$ is linear and injective. Hence $\dim T\le2$. If $A=V$, $q$ consists of two quadratic polynomials over $\mathbb F_2$, obtained by expanding in a basis using the polar form. Here $\dim T\le4$. Indeed, for dimension larger than four the sum modulo two of $(1+q_1)(1+q_2)$ over all inputs is zero since each monomial omits a variable. But this function counts the unique common zero.

The dimension is even by §1. Dimension two is impossible. In a two-dimensional binary space the alternating form $B$ is determined by the value on a basis and that value is unchanged by a basis change, as the determinant is one. Equivariance would make the value fixed by $\alpha$ on $V$, so it vanishes. Then $L$ is a larger abelian normal invariant subgroup. We conclude $A=V$ and $\dim T=4$.

On the fifteen nonzero vectors of $T$, the orbits of $\alpha$ have length three or nine. An orbit of length nine would leave six vectors in orbits of length three. The fixed subspace of $\alpha^3$ would then have seven elements including zero, impossible. Thus $\alpha^3$ is trivial on $T$ as well as on $A$. It fixes $L$ pointwise by the same odd-order iteration argument.

The radical of $B$ is zero. Otherwise it is invariant, of even positive dimension, and $q$ is linear and injective there. This forces dimension two and surjectivity onto $V$. For $v$ outside the radical choose $r$ in it with $q(r)=q(v)$. Then $q(v+r)=0$, impossible. Hence $Z(L)=A$. If $C_Q(L)>A$, its image modulo $A$ contains a nontrivial central involution of $Q/A$. Such a coset belongs to $T$, so a lift lies in $L\cap C_Q(L)=A$, a contradiction. Thus $C_Q(L)=A$, and the observation applied to $L$ shows $\alpha^3=1$ on $Q$. In every case $\alpha$ has order three, since it cycles the involutions.

## 4. Identifying the nonabelian subgroup

We give the commutator details for comparison with [FixedPointFreeThree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/FixedPointFreeThree.lean). The map $u\mapsto u^{-1}\alpha u$ is bijective by fixed-point-freeness and finiteness. Telescoping gives
\[
              x\,\alpha(x)\,\alpha^2(x)=1
\]
for every $x$. Applying this also to $x^{-1}$ shows $x$ commutes with $\alpha(x)$. With $[x,y]=x^{-1}y^{-1}xy$, the commutation of $xy^{-1}$ with $\alpha(xy^{-1})$, after cancellation using the individual commutations, gives
\[
              [\alpha x,y]=[x,\alpha y].
\]
Apply this to $xy,z$ and expand $[xy,z]=[x,z]^y[y,z]$. Cancelling the second factors gives $[x,\alpha z]^{\alpha y}=[x,\alpha z]^y$. Since $\alpha(y)y^{-1}$ also ranges over $Q$, all commutators are central.

Let $Z=Z(Q)$. It is homocyclic by §2. The quotient $Q/Z$ is abelian. If $Z$ had exponent at least four, apply the square map of §3 with $A=Z$ to the involution subgroup of $Q/Z$. It injects linearly into $Z/Z^2$, so this involution subgroup has dimension two by the fixed-point-free action. A maximal-order coset and its $\alpha$-image then generate $Q/Z$ by the squaring-fibre argument. Their lifts $x,\alpha x$ commute, making $Q$ abelian. Thus $Z=V$. Central commutators now have exponent at most two, so $[x^2,y]=1$ for all $x,y$.

Consequently $T=Q/V$ is elementary abelian. As in §3, the anisotropic square map $q:T\to V$ has a polar form $B$ given by commutation, and $T$ has dimension at most four. The same dimension-two exclusion applies since $Q$ is nonabelian. Thus $\dim T=4$ and $|Q|=64$.

Let $k=\mathbb F_4$ and choose $\omega\in k$ of order three. Make $T$ a vector space over $k$ by letting $\omega$ act as $\alpha$. On $V$ let $\omega$ act as $\alpha^2$. These are field actions because $1+\alpha+\alpha^2=0$ on each space. The balance identity gives
\[
 B(\alpha^2 x,y)=B(\alpha x,\alpha y)=\alpha B(x,y),
 \quad B(\alpha x,y)=\alpha^2 B(x,y).
\]
Thus $B$ is $k$-bilinear, and $q(\omega x)=\omega^2 q(x)$. This identifies $q$ with an anisotropic binary quadratic form over $k$. Its polar form is nondegenerate because $Z(Q)=V$. Choose a basis $e,f$ with $q(e)=1$ after identifying $V$ with $k$, and with $B(e,f)=1$. Then
\[
            q(xe+yf)=x^2+xy+b y^2.
\]
The polynomial $X^2+X+b$ has no root in $k$. In $L=k[u]/(u^2+u+b)$ of order 16 one has $u^4=u+1$, and the quadratic form is the norm $a\mapsto a^5$ in the coordinates $a=x+uy$.

It follows that $Q$ is isomorphic to the group
\[
  W=\{(a,b)\in L^2:b+b^4=a^5\},
  \qquad (a,b)(c,d)=(a+c,b+d+a c^4).
\]
Indeed $W$ has centre $\{(0,b):b\in k\}$ and its square and commutator maps on the quotient $L$ are $a^5$ and $ac^4+a^4c$. To see sufficiency, lift an ordered binary basis of $T$ to each group and follow it by the same centre coordinates. Every element has a unique expression in the ordered lifts with exponents zero or one and a central factor. Multiplication in these expressions uses just the recorded commutations and squares. This constructs the isomorphism and avoids a classification of extensions.

In degree three with the antidiagonal Hermitian form $J$, $(a,b)$ corresponds to the upper unitriangular matrix with entries $a,b,a^4$ in positions $(0,1),(0,2),(1,2)$ respectively. The isotropic lines other than $\langle e_0\rangle$ are spanned by $(b,a^4,1)$ with $b+b^4=a^5$, giving 64 such lines. The group $W$ acts transitively on them and the reversing matrix $J$ interchanges the first and last coordinate lines. The special unitary group is therefore transitive on 65 lines. A stabilizer of the first line preserves its orthogonal plane and is upper triangular. Its diagonal image has odd order in $(L^\times)^3$ and its unitriangular kernel equals $W$ by the form equations. Hence $W$ is Sylow. A determinant-one unitary scalar satisfies both $\lambda^3=1$ and $\lambda^5=1$, so the projective quotient has the same Sylow group.

## 5. Excluding an overgroup of the unitary shape

It remains to prove $P=Q$ when $Q\simeq W$. Keep $T=Q/V=L$. Every automorphism acts on $T$ and $V=k$ by binary linear maps $A$ and $D_0$, preserving $q$ and $B$ in the sense that $q(Ax)=D_0(q(x))$ and $B(Ax,Ay)=D_0(B(x,y))$. Any binary linear bijection on $k$ is $v\mapsto d v^\sigma$, where $d\ne0$ and $\sigma$ is identity or squaring. The six formulas give all six bijections. Nondegeneracy of $B$ now implies
\[
             A(cx)=c^\sigma A(x)\qquad(c\in k).
\]
Put $a=A(1)$, so $a^5=d$. Compose $A$ on the input with the inverse of the corresponding identity or squaring automorphism of $L$ and divide the output by $a$. The resulting $k$-linear norm isometry fixes 1. It preserves both the norm and the polar pairing with 1, hence the field trace. It sends $u$ to one of $u,u^4$, the roots of its quadratic. In the original coordinates all maps therefore have the form
\[
                        x\longmapsto a x^{2^j},\quad 0\le j<4. \tag{7}
\]

The action of $H$ on $T$ has kernel exactly $D=Q C_G(Q)$. Certainly $D$ is in the kernel. An automorphism trivial on $T$ fixes $V$ by the surjective square map. It sends each lift to itself times a central involution or 1, so its square is trivial. The kernel modulo $D$ is consequently a normal 2-subgroup of $H/D$ and (1) applies. Thus $I=H/D$ embeds into the group in (7), which is cyclic of order 15 extended by a cyclic group of order four. The order of $I$ is divisible by three by its action on $V$. It has a unique subgroup of order three, since such subgroups must be in the scalar group.

To lift an involution carefully, first remove the odd kernel of the centralizer. The Sylow 2-subgroup of $C_G(Q)$ is $V$ by (1) and the Sylow property of $S$. It is central there. By §4 of v2 this centralizer has a characteristic odd complement $K$ normal in $H$, and $C_G(Q)=VK$. In $\bar H=H/K$ the subgroup $Q$ embeds normally and $\bar H/Q=I$.

Let $R$ be the inverse image in $\bar H$ of that unique subgroup of order three, and choose $r\in R$ of order three. Its action on $T$ is multiplication by a nonidentity scalar $c$ of order three, and on $V$ multiplication by $c^5\ne1$. Thus $C_Q(r)=1$. Every conjugate of $\langle r\rangle$ in $\bar H$ is a Sylow 3-subgroup of $R$, so Sylow conjugacy gives
\[
           \bar H=Q N_{\bar H}(\langle r\rangle),
           \qquad Q\cap N_{\bar H}(\langle r\rangle)=1.
\]
For the intersection use that conjugation by $Q$ preserves the image of $r$ modulo $Q$, hence cannot invert $r$. The normalizer is therefore a complement isomorphic to $I$.

If $I$ has even order, lift an involution through this complement. In (7) an involution has $j=2$ and $a^5=1$, by squaring and using odd order of the scalar group. Its action on $V$ is $v\mapsto a^5 v^4=v$. Together with $V$ this gives an elementary abelian eight in $\bar H$. Its inverse image in $H$ has an odd kernel, so a Sylow 2-subgroup of that inverse image maps isomorphically to the eight, contrary to rank two. Therefore $I$ has odd order. Now $S=Q$, so the normalizer property forces $P=Q$.

This proves the four-way split, including the [unitary overgroup exclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/UnitaryOvergroup/TwoCore.lean).

## 6. Arithmetic cost

The mover is selected by maximizing subgroup size over the $2^{|G|}$ masks and testing conjugators in $G$. Every subsequent maximality in the argument is over a finite subgroup list. The induction about $C_P(t)=V$ can be run over all subgroup masks within the fixed $P$, increasing the order bound and checking the two explicit generator presentations by powers and equality tests. The abelian normal subgroup in §3 is found by the same mask method. All central sections, actions and quotient orders are explicit.

In the dimension argument, a binary basis can be chosen by adding vectors outside the current span. Its dimension is bounded by $|G|$ before the improved bound. Evaluating the two quadratic coordinate polynomials and the monomial identity uses finite binary sums, with at most a degree-four expansion. The fields of sizes 4 and 16 are fixed tables. A crossed action or abstract extension theorem is unnecessary. The finite lifting arguments use Sylow searches on subgroups or quotients of the input. Each induction in this proof concerns primitive recursive predicates with their finite traces as in v2 §2.
