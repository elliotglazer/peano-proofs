# B3.19 · The semidihedral centralizer at $q=5$

**Theorem.** In the semidihedral setting of [B3.18](SemidihedralThree.md), take the field parameter $q=5$ instead. Under B1 and the same-parameter smaller-group premise of [the two-cover lemma](../B2/lowrank/sd-cover.md), the odd core of $H=C_G(z)$ is trivial and
\[
        |H|=240,\qquad |G|=126000,\qquad X=-125,\qquad Y_1=105.
\]
The smaller-group premise here is induction on the order of a simple group with this same centralizer parameter. No larger field is involved. We also compute the centralizer of the order-three torus and some character values for recognition. The test [sd-five-local.mjs](sd-five-local.mjs) checks the small arithmetic below.

## 1. The complementary representation

Use the [local table](../B2/lowrank/sd-local.md), [signed columns](../B2/lowrank/sd-columns.md) and [even-element evaluations and compatibility obstruction](../B2/lowrank/sd-twist.md). Here $h=-5$, $m=4$, $S$ has order 16 and $O=O_{2'}(H)$ has quotient
\[
 H/O=Y=L\rtimes\langle v\rangle,\qquad L=\operatorname{SL}_2(5)
\]
with $v$ the nonsquare outer involution. Write $y$ for an involution over $v$, $E=\langle y,z\rangle$, and use $H_i=C_G(i), O_i=O_{2'}(H_i)$ for $i\in E^\#$. As usual $N_G(E)$ induces the full symmetric group. We have
\[
 C_G(E)=E\times K,\qquad A_i=K\cap O_i,\qquad K/A_i=C_3.
\]
Indeed the centralizer of $v$ in $Y$ is $E\times C_3$ with the usual identification of $E$ and its image. The centralizer lifts by conjugacy of order-two lifts under the odd kernel. The preimage of the odd factor in $C_H(y)$ is the normal odd subgroup $K$, with central complement $E$. Put
\[
            b=[A_z:A_z\cap A_y]\in\{1,3\},
            \qquad e=[O:A_z].
\]
The test of signed divisors $25-X$ of 600 with $X+5\equiv Y_1-1\equiv8\bmod16$, integral $Y_1=X(X-1)/(25-X)$ and all five nonprincipal absolute degrees greater than one gives just
\[
\begin{array}{c|r|r|c|r|r|r}
 X&Y_1&[G:H]/e^2& \chi & \chi(1)&\chi(z)&\chi(zt)\\ \hline
 19&57&285&\widehat B_0&19&-5&1\\
 35&-119&357&\widehat B_0&35&-5&1\\
 -125&105&525&-\widehat P&20&-4&2 .
\end{array}
\]
Here $t\in K$ is any lift of a nonidentity element of $K/A_z$. The chosen $\chi$ is an actual irreducible and is real valued. Indeed the isometry in [sd-columns §1](../B2/lowrank/sd-columns.md) commutes with complex conjugation by its definition, the selected local rows being ordinary rows or their negatives. Conjugation permutes the $F_i$ so fixes their common nonprincipal constituent. It fixes $D,D'$ so also fixes their common constituent. In this field the local extensions over the field factor introduce no choices.

Write $V$ for the representation of $\chi$ and $R$ for the complement to $V^O$ on restriction to $H$. The latter is the kernel of averaging over $O$. For $g\in H$ with involution power $z$, the character on $R$ vanishes at $g$. Indeed every element of $gO$ has the same involution power, since the image has even order and the involution over $zO$ is unique. Thus the even-element formula is constant there. In particular the two $z$-eigenspaces $R_+,R_-$ have equal dimension.

For any $c\in K$ the trace of $yc$ on $V^O$ is
\[
 \frac{1}{|A_z|}\sum_{a\in A_z}\chi(yca).
\]
In fact the involution powers of the elements of $ycO$ form the $O$-orbit of $y$. The part with involution power $y$ is exactly $ycA_z$, and conjugation gives identical sums on the other parts. Interchange $y,z$ using $N_G(E)$. Each summand is $\chi(z)$ if $ca\in A_y$, and $\chi(zt)$ otherwise. Here one uses the single class in $Y$ of nonidentity odd torus elements of order three. At $c=1$ the trace on $R$ is therefore zero if $b=1$, and $-4$ if $b=3$, for every row of the displayed table.

All four noncentral involutions of $S$ are conjugate in $H$, and its other nonidentity elements have involution power $z$. Taking the trivial multiplicity on $S$ proves $16\mid\dim R$. Since $\dim V^O\ge|\chi(z)|$, and $\chi$ is faithful by simplicity, we have
\[
 O\ne1\quad\Longrightarrow\quad
 X\in\{35,-125\},\qquad \dim R_+=\dim R_-=8 .
\tag{1}
\]
Both eigenspaces have self-dual characters on $H$, by realness, averaging and the projectors $(1\pm z)/2$.

## 2. Forcing a normal copy of the layer

Suppose $O\ne1$. Write $D$ for the last derived subgroup of $H$, which maps onto $L$ by perfectness of $L$. Put $B=D\cap O$. The group $B$ is solvable by B1. We prove $B\le Z(D)$.

Otherwise take the last term $U$ of the derived series of $B$ which is noncentral in $D$. Then $U'\le Z(D)$. The group $D$ centralizes $Z(U)$. Indeed in each of the two eight-dimensional spaces the nonprincipal weights of $Z(U)$ come in at most four pairs of inverses. The permutation action preserving these pairs has solvable image, being contained in a group with elementary abelian kernel and quotient in $S_4$. Perfectness forces both actions trivial. The combined weights are faithful on $Z(U)$ since $R$ is faithful on $O$.

For each such weight $\alpha$, including a principal one if present, put
\[
              J_\alpha=\{u\in U:\alpha([u,U])=1\}.
\]
It is $D$-invariant. Choose a constituent of the corresponding eigenspace on restriction to $U$, of degree $n$. Then
\[
                          |U:J_\alpha|=n^2 .
\]
An element of $J_\alpha$ acts by a scalar by Schur's lemma. Outside $J_\alpha$ the trace is zero since some conjugate matrix is a nontrivial scalar multiple of the first. Row orthogonality proves the equality. The degree $n$ is odd as it divides $|U|$, and at most eight. If $n>1$ it is prime. The quotient is then elementary abelian of rank two since its commutator pairing through $\alpha$ is alternating and nondegenerate. Thus $D$ acts on it through $\operatorname{SL}_2(n)$.

This action is trivial. The involution $z$ belongs to $D$ by lifting from $L$, and is central. The quotient $D/\langle z\rangle$ has elementary abelian Sylow 2-subgroup of order four. In $\operatorname{SL}_2(n)$ the only involution is $-I$. Hence the image has Sylow 2-subgroup of order at most two, impossible for a nontrivial perfect group by transfer and B1. This proves $[D,U]\le\bigcap_\alpha J_\alpha=Z(U)$, using faithfulness on $Z(U)$. Since $D$ centralizes $Z(U)$ and is perfect, it centralizes $U$ as well. This contradiction proves the claim.

Now $B=1$. Each odd Sylow subgroup of $L$ is cyclic, so its full preimage is abelian by centrality of $B$. Transfer to an odd Sylow subgroup of $D$ is therefore an automorphism on the corresponding central prime part, and trivial by perfectness. In particular
\[
              D\cong L,\qquad [D,O]=1,\qquad
              H=(D\times O)\rtimes\langle y\rangle .
\tag{2}
\]
This supplies hypothesis (C) of [sd-layer](../B2/lowrank/sd-layer.md) directly.

## 3. Eliminating $b=3$

Suppose $b=3$. Then $O\ne1$. By (2) and [sd-layer §§2,4](../B2/lowrank/sd-layer.md), with the smaller-order premise stated above, $A_i\cap A_j=1$ for distinct $i,j$. Thus
\[
               K=A_i\times T_i\cong C_3^2,\qquad
                T_i=K\cap D_i,
\]
where $D_i$ is the copy of $D$ at $i$. Each transposition at $i$ acts on $K$ fixing $A_i$ and inverting $T_i$. The action of $S_3$ on $K$ is faithful since the three $A_i$ are distinct. Its subgroup of order three, being unipotent on a plane in characteristic three, has a unique invariant line. That line is $S_3$-invariant and so cannot be any $A_i$. It must be the negative eigenspace for each transposition. Hence all $T_i$ coincide, and $S_3$ acts trivially on $K/T_i$.

The trace of $y$ on $R_+$ is $-4$. Indeed $y$ and $yz$ are conjugate in $H$, so the trace on $R_-$ vanishes. The action of $D$ on $R_+$ factors through $L/Z(L)$, and the trace of each nonidentity element of its Sylow four-group is zero. To see this, lift to an order-four element $s$ of $D$ and use vanishing on $R$ at $s$ and $zs$. The fixed space of that four-group has dimension two by averaging. Thus the multiplicity of the trivial $D$-constituent is at most two. Every nontrivial constituent has degree at least three. In degree two the determinant would be trivial by perfectness, and the simple quotient $L/Z(L)$ would embed into $\operatorname{SL}_2(\mathbb C)$ with its unique involution. Consequently every $D$-multiplicity on $R_+$ is at most two.

By (2) the odd group $O$ acts on each multiplicity space, so only its linear characters occur there. The nonzero trace of $y$ forces some $y$-invariant $O$-weight $\lambda$ on $R_+$, since all interchanged weight spaces contribute zero. It is nonprincipal by the definition of $R$. Extend it trivially over $D$ and $y$ using (2). Its restriction to $E\times K$ kills $E$ and $T_z$ and hence is invariant under $N_G(E)$. This contradicts [the compatible-character obstruction (T)](../B2/lowrank/sd-twist.md).

## 4. The local restriction for $b=1$

We have $A_i=A_j$ for all three involutions. The formula of §1 thus determines the full even part of the character of $V^O$ on $Y$. Here is a short nonnegativity test. Let $u$ be the upper translation of order five and let $t$ now denote the image in $Y$ of the torus lift. Use the order-eight element $x$ of [sd-local §1](../B2/lowrank/sd-local.md). Write $d=\dim V^O$, $a,c$ for its traces at $u,t$. The column beneath the class sizes is the proposed restriction for each of the two types of $\chi$.
\[
\begin{array}{c|rrrrrrrrrrrr}
 &1&z&u&zu&t&zt&v&vt&vt^2&x&x^2&x^5\\ \hline
 &1&1&24&24&20&20&20&20&20&30&30&30\\
 \widehat B_0 & d&-5&a&0&c&1&-5&1&1&-1&-1&-1\\
 -\widehat P & d&-4&a&1&c&2&-4&2&2&0&0&0
\end{array}
\]
Both $a,c$ are integers, since nontrivial powers of $u$ of order five and of $t$ of order three are conjugate within each cyclic subgroup up to conjugacy in $Y$. Their differences from $d$ are multiples of five and three respectively by restriction to those cyclic groups.

For reproducibility the following are enough rows for testing the indicated real, power-invariant vectors. Take the inner product with each row using the class sizes above, reject any result outside $\mathbb Z_{\ge0}$, and also test each row after multiplying it by the sign of $Y/L$ (negative on $v,vt,vt^2,x,x^5$).
\[
\begin{array}{c|rrrrrrrrrrrr}
 1&1&1&1&1&1&1&1&1&1&1&1&1\\
 -B_0&5&5&0&0&-1&-1&-1&-1&-1&1&1&1\\
 -P&4&-4&-1&1&-2&2&0&0&0&0&0&0\\
 -C_2&6&6&1&1&0&0&0&0&0&0&-2&0\\
 -\operatorname{Re} C_1&6&-6&1&-1&0&0&0&0&0&0&0&0\\
 R&4&4&-1&-1&1&1&-2&1&1&0&0&0\\
 R'&4&-4&-1&1&1&-1&0&0&0&0&0&0
\end{array}
\]
Here the indices on $C$ are torus exponents. The last two rows are real parts of $-P_\theta$ for $\theta(t)$ a primitive cube root, $\theta(v)=1$ and $\theta(z)=1,-1$ respectively. The real parts give the same inner products as the original irreducibles since the test vectors are real. These rows follow directly from [sd-local §2](../B2/lowrank/sd-local.md).

Explicitly loop over $a=d,d-5,\ldots\ge-d$ and $c=d,d-3,\ldots\ge-d$. The surviving pairs are
\[
\begin{array}{c|r|c}
        &d&(a,c)\\\hline
 \widehat B_0&19&\varnothing\\
 \widehat B_0&35&(0,5)\\
 -\widehat P&4&\varnothing\\
 -\widehat P&20&(-5,2).
\end{array}
\]
By (1) this excludes $O\ne1$, since in that case the degree is 19 or four. It also excludes $X=19$.

## 5. The torus centralizer

Now $O=1$, $K=\langle t\rangle$ of order three. We claim
\[
                          |C_G(t)|=36 .
\tag{3}
\]
Put $M=C_G(t)$. The three-cycle on $E^\#$ centralizes $t$, as the action of $N_G(E)$ on $K$ factors through $S_3$. Also
$C_M(i)=E\times K$ for $i\in E^\#$ by the local torus calculation. Thus $E$ is Sylow in $M$. Indeed a larger 2-group containing $E$ has a central involution, necessarily in $E$ since $C_M(E)=E\times K$, contradicting the order of its centralizer.

Let $B=O_{2'}(M)\ge K$. All three involutions act fixed-point-freely on $B/K$ by lifting fixed cosets of odd size, since $C_B(i)=K$. A fixed-point-free involution acts by inversion, as the injective map $w\mapsto w^{-1}w^i$ is onto and has inverted image. Two inversions compose to the identity, so $B=K$.

In $Q=M/K$ all involutions are conjugate and have centralizer the Sylow four-group containing them, again by lifting over the odd kernel. Its normalizer has order 12 by the three-cycle and the 2-part of $|Q|$. Write $T$ for the subgroup generated by all involutions. By the Frattini argument $[Q:T]\mid 3$. If $T=Q$, this group is nonabelian simple since its odd core is trivial and any normal subgroup of even order contains all involutions. This is impossible by [B3.10 §1](KleinReduction.md), excluding the self-centralizing case of Sylow order four in a simple group. Otherwise the Sylow four-group is self-normalizing in $T$. Transfer gives a normal odd complement, characteristic in $T$ and hence trivial. Therefore $T$ is the four-group and $|Q|=12$, proving (3).

If $X=35$, then $\widehat B_0(t)=5$ by §4. For each of the three selected $C_i$, the identity $I F_i=1_G-\widehat B_0+\widehat C_i$ of [sd-columns §1](../B2/lowrank/sd-columns.md) vanishes on odd elements, whence $\widehat C_i(t)=4$. These four rows and the principal row contribute $25+3\cdot16+1>36$ to the norm squared of the $t$ column. This contradicts (3). Thus $X=-125$, proving the theorem.

For later use the order-three subgroup $\langle t\rangle$ is central in $M$ with $M/\langle t\rangle\cong A_4$. The normalizer of $\langle t\rangle$ has order 72 by inversion in $H$. Also the row $-\widehat P$ has degree 20 and traces $-5,2$ at $u,t$.

All arithmetic in §§1,4 has absolute fixed bounds. The remaining group operations are on subgroups and sections of the input table, with representations in §§1–3 used only for restriction, multiplicity, central character and scalar-action tests. The weight spaces there can equivalently be counted by inner products and the actions by conjugating characters. The only use of a smaller semidihedral identification is the intersection statement in §3.
