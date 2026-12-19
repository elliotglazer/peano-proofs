# Prime field automorphisms and the odd part of the regular subgroup

Use [root.md](root.md) and its notation $Q=S\times A$, $|U|=q=2^n$, $K$ cyclic of order $k=q-1$, $D=K\rtimes V$, $W=C_V(K)$ and $V/W$ acting faithfully by field automorphisms of $U$. Write $f=|st|$ for the distinguished pair of [root.md (S2)](root.md). We prove
$$
A=1,\qquad
W=1\ \Longrightarrow\ |C_U(P)|>2\text{ for every prime-order }P\le V .
\tag{S5}
$$
The case not settled by [mixed.md](mixed.md) is a field action with a rank-one centralizer. We use transfer on the full group twice. In particular the last transfer below is proved by directly identifying all the transporters needed for one cyclic subgroup. This specializes the strategy in [Peterfalvi, Chapter V §3](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=13) without a general theorem about weak closure or a classification of near-fields.

## 1. Counting fixed elements under a field automorphism

Let $P\le V$ have prime order $p$, acting nontrivially on $U$. Then $p\mid |Q|+1$ by [root.md (S4)](root.md), so $p\nmid|Q|$. For $B=Q,S,A$ we have
$$
|B|=|C_B(P)|^p .
\tag{S6}
$$
To prove this, use characteristic elementary abelian layers of the nilpotent group $B$. For example take each Sylow factor separately and repeatedly lift the subgroup killed by its prime in the center of the current quotient. On each layer no nonidentity member of $K$ fixes a nonzero vector. This follows from the free action on $Q\setminus\{1\}$ by taking a prime-order power and lifting a fixed coset by orbit counting. Hence over a finite splitting field for $K$ each weight occurring on such a layer is faithful, since a kernel element would have eigenvalue one, a property unchanged by field extension. A weight here is the homomorphism to the multiplicative group of the field giving the action on a common eigenline.

Every orbit of $P$ on these weights has length $p$, since $P$ acts nontrivially on $K$ and the weights are faithful. On the sum of the spaces for each orbit the fixed subspace has one $p$-th the total dimension, by freely choosing the component in one weight space and transporting it around the cycle. Descend by equality of matrix ranks. Finally fixed elements lift at each layer because the omitted kernel is a $p'$-group, proving (S6). This proof also applies to any $KP$-invariant subgroup of $Q$.

## 2. The affine centralizer in the exceptional case

Assume now that $P\le V$ has prime order $p$ with $|C_U(P)|=2$. By counting the fixed elements of a field automorphism we get
$$
q=2^p,\qquad V=W\rtimes P,\qquad
C_D(P)=Z\times P,\qquad N_G(P)=C_G(P),
\tag{1}
$$
where $Z=C_W(P)$. Indeed $V/W$ has order dividing $p$ and contains the image of $P$. Also $C_K(P)=1$, and $N_V(P)=Z\times P$ by normality of $W$ and $W\cap P=1$. The normalizer assertion follows from [root.md (S3)](root.md).

We will get a contradiction assuming either $A\ne1$ or $W=1$. Put $B=C_Q(P)$ and $B_1=C_A(P)$. If $A\ne1$ then $B_1\ne1$ by (S6). By [root.md §3](root.md) the faithful image of $C_G(P)$ on its fixed point set for $P$ has a regular normal elementary abelian translation group. Here and below the point set is $\mathrm{Fix}(P)$, of size $1+|B|$. Its size is divisible by $p$ by counting the $P$-orbits on $\Omega$ and using (S4). Consequently the translation space has order $p^m$ for some $m\ge1$ and
$$
|B|=p^m-1,\qquad |Q|=(p^m-1)^p,\qquad f=p .
\tag{2}
$$
The last equality holds since $st$ acts by a nonidentity translation and the kernel is centralized by $s$ and of odd order. Indeed this kernel is in $D$ and normalized by $s$, so [centralization.md](centralization.md) applies. An element of $\langle st\rangle$ in it is also inverted by $s$, hence trivial.

In fact the action kernel is precisely $P$. By (1) it contains $P$ and is contained in $Z\times P$, because it fixes $a,b$. If $W=1$ this suffices. Otherwise we have assumed $A\ne1$, and the kernel centralizes $B$ by [root.md §3](root.md). A nonidentity member of $Z$ centralizing $B_1\ne1$ is impossible, since $Z\le W$ fixes all of $U$, so its nontrivial subgroups have 2-group centralizers in $Q$ by that same result.

Choose $a$ as the origin and $b$ as a specified nonzero vector in the translation space. Its field of scalars at this stage is $\mathbf F_p$. The group $B$ acts linearly and regularly on its nonzero vectors, and $Z$ acts faithfully, fixes $b$ and normalizes $B$. In particular $B_1$ is cyclic. Indeed for any odd prime $r\mid |B_1|$, $r\ne p$, a noncyclic Sylow $r$-subgroup contains a plane of order $r^2$ by [elementary.md §2](elementary.md). The sum of the line operators on this plane would equal $r$ times the identity plus the full plane sum, as in [residual.md §2](residual.md), whereas each sum would vanish by freeness. Thus all these Sylows are cyclic, and $B_1$ is their direct product by nilpotence.

## 3. Excluding $p$ from $|Z|$

The case $W=1$ needs no argument. Assume $A\ne1$. For every prime $r\mid |A|$ we first show
$$
r\equiv 2^i\pmod {2^p-1}\quad\text{for some }0\le i<p .
\tag{3}
$$
Take the nontrivial elementary abelian subgroup killed by $r$ in the center of the Sylow $r$-subgroup of $A$. Its fixed subgroup under $P$ has order $r$ by (S6) and cyclicity of $B_1$. Its dimension over $\mathbf F_r$ is therefore $p$. In the weight calculation of §1 it has just one $P$-orbit of $p$ distinct faithful weights. The $r$-power Frobenius permutes them as the action is defined over $\mathbf F_r$. Conjugation by $P$ acts on $K$ by the group of powers of two modulo $2^p-1$. Comparing the image of one faithful weight gives (3).

Suppose $Y\le Z$ has order $p$. Since $Y$ centralizes $U$, the local model in [root.md §3](root.md) gives $p=f=3$ or $5$ and $C_Q(Y)$ a 2-group.

We claim $B$ is cyclic. Its Sylow 2-subgroup has the unique involution $s$, so is cyclic or generalized quaternion by the elementary calculation in [B3, RankOne §1](../B3/RankOne.md). If cyclic we are done by the decomposition with $B_1$. Otherwise $B$ has a cyclic subgroup $B_0$ of index two consisting of $B_1$ and the cyclic subgroup of index two of the quaternion factor. Conjugation by any member outside $B_0$ inverts that cyclic 2-factor of order at least four and fixes $B_1$.

Now $B_0$ acts irreducibly on the translation space. Indeed any nonzero invariant subspace contains an orbit of size $(p^m-1)/2$ and zero, too many points for a proper subspace. A generator therefore generates a field of scalar operators isomorphic to $\mathbf F_{p^m}$, as a vector generates a cyclic module over the polynomial ring with irreducible annihilator of degree $m$. Conjugation by a member outside $B_0$ acts on this field by an automorphism of order two. Thus $m$ is even. Put $y=p^{m/2}$. The fixed multiplicative group of order $y-1$ lies in $B_0$, the unique subgroup of index two of the field's multiplicative group, since $y+1$ is even. On the other hand the number of fixed elements in $B_0$ is $2|B_1|$ by the stated quaternion action. It follows that
$$
2|B_1|=y-1,\qquad |B|_2=2(y+1).
$$
So $y+1$ is a power of two. With $p=3,5$ and $y$ a positive power of $p$, this requires $y=3$. Indeed $y\equiv1\bmod4$ is impossible, and for odd $j>1$ the quotient $(3^j+1)/4$ is an odd integer greater than one. This forces $B_1=1$, a contradiction, proving cyclicity.

Since $B$ is cyclic regular, make the translation space into a field of size $p^m$ with identity $b$ and multiplication given by $B$, using the same distributivity argument as in [transfer.md §1.3](transfer.md). Then $Y$ acts faithfully by field automorphisms, since it fixes $b$ and normalizes the multiplications. Its fixed multiplicative group $C_B(Y)$ has order $p^{m/p}-1$, a power of two because $C_Q(Y)$ is a 2-group. The possibilities for $p^{m/p}$ are $3,5,9$. For an odd exponent greater than one, the quotient of $p^j-1$ by $p-1$ is odd and greater than one. For even exponent factor as $(p^{j/2}-1)(p^{j/2}+1)$, requiring the two powers of two to be two and four. Thus $|B|$ is respectively $3^3-1,5^5-1,9^3-1$. In the first and third cases $13$ divides $|A|$, whereas $13\bmod7$ is not a power of two. In the middle case $11$ divides $|A|$, whereas $11\bmod31$ is not a power of two. These contradict (3). This proves $p\nmid |Z|$.

By the $P$-orbit count on $W$ we also have $p\nmid |W|$. Since $2^p-1\equiv1\bmod p$, $|H|_p=p$ by (1) and (2). Expanding $1+(p^m-1)^p$ shows that its $p$-part is $p^{m+1}$. The term linear in $p^m$ is $p^{m+1}$ and each higher term is divisible by $p^{m+2}$ since $p$ is odd. Hence
$$
|G|_p=p^{m+2},\qquad |N_G(P)|_p=p^{m+1}.
\tag{4}
$$

## 4. The Sylow $p$-subgroups and their fusion

Let $R$ be the preimage of the translation subgroup in $C_G(P)=N_G(P)$. It is the unique Sylow $p$-subgroup there by (4), of order $p^{m+1}$. If nonabelian, $R'=P$ since $R/P$ is abelian and $P$ has prime order. But then $N_G(R)\le N_G(P)$, impossible since $R$ is not Sylow in $G$ and must be properly contained in a larger $p$-subgroup of its normalizer. Thus $R$ is abelian. Only $P$ is fixed in $R$ by $s$ since $s$ acts by inversion on the translations. The odd-group fixed and inverted decomposition gives
$$
R=P\times T,\qquad T=J(R,s)\cong R/P
$$
with $T$ elementary abelian. The subgroup $T$ is normalized by $N_G(P)$ since the point stabilizer $B(Z\times P)$ centralizes its unique involution $s$ while $R$ is abelian. Equivalently, $N_G(P)=R\,B Z$ and these factors normalize $T$ directly.

No conjugate of $P$ lies in $T$, because the involution $s$ inverts $T$ and $N_G(P)=C_G(P)$. The lines of $R$ outside $T$, other than $P$, form one orbit of $B$ since it centralizes $P$ and acts regularly on the nonzero vectors of $T$. The normalizer of $R$ strictly contains $N_G(P)$ because the latter has Sylow $R$ and $R$ is not Sylow in $G$. Thus the orbit of $P$ under $N_G(R)$ consists of all $p^m$ lines outside $T$. By (4) this forces $m=1$.

Now $Z=1$, since it acts faithfully on a one-dimensional translation space fixing the nonzero vector $b$. We have $N_G(P)=R\rtimes B$ with $B$ of order $p-1$, and $C_G(R)=R$ by the faithful action of $B$ on $T$. The line $T$ is preserved by $N_G(R)$ as the only line in $R$ not conjugate to $P$. Its action on $R/T$ is trivial because $N_G(P)$ acts trivially there and has index $p$ in $N_G(R)$. Thus in a basis of $R$ given by $T,P$ the image of $N_G(R)$ consists of all matrices
$$
\begin{pmatrix}a&b'\\0&1\end{pmatrix},
\qquad a\in\mathbf F_p^\times,\quad b'\in\mathbf F_p,
$$
by its order $p(p-1)$. Let $J$ be the preimage of the subgroup with $a=1$. It is the unique Sylow $p$-subgroup of $N_G(R)$ and has order $p^3$, hence is Sylow in $G$. It is nonabelian with center $T$, since it acts on $R$ with fixed subgroup $T$ and $C_G(R)=R$. Thus $J/T$ is elementary abelian of order $p^2$, as a cyclic central quotient would make $J$ abelian.

We claim $N_G(J)=N_G(R)$. The right side is contained in the left by uniqueness. On $J/T$ the element $s$ fixes $R/T$ and induces inversion on $J/R$ by conjugation of the displayed matrices. Thus there is a second line inverted by $s$. Its preimage in $J$ is abelian of order $p^2$ and inverted by $s$, since the action on its subgroup $T$ and on its quotient by $T$ is inversion and $p$ is odd. Indeed the product of an element with its image is fixed and belongs to $T$, hence is one. This preimage cannot contain a conjugate of $P$. The group $B$ preserves the second line since it centralizes $s$, and on this line it induces all nonzero scalars as it does on $J/R$. It fixes $R/T$ pointwise. The other $p-1$ lines therefore form one $B$-orbit. If $N_G(J)$ moved $R/T$, its orbit would have size $p$ since it must avoid the inverted line. This is impossible since the stabilizer contains the Sylow subgroup $J$. This proves the claim.

Finally let $P^g\le J$. This subgroup is distinct from $T$ by the inversion obstruction. Then $P^gT\le C_J(P^g)$ has order $p^2$ and lies in the unique Sylow $p$-subgroup $R^g$ of $N_G(P^g)$. Thus $R^g=P^gT\le J$ and $J$ normalizes it by index $p$. The unique Sylow $p$-subgroup of $N_G(R^g)$ is $J^g$, so $J=J^g$. This shows $g\in N_G(R)$, which acts trivially on $R/T$.

Take a linear functional $J/T\to\mathbf F_p$ nonzero on $R/T$ and compose with the quotient to get $\mu$ on $J$. The last paragraph shows that any conjugation of $P$ into $J$ preserves $\mu$ there. Transfer from $G$ to this cyclic quotient of $J$, evaluated at a generator of $P$, gives its nonzero image multiplied by $[G:J]$. Indeed the cycles of length $p$ give the identity and each fixed coset contributes that same image by the transporter calculation. The index is prime to $p$, so the transfer is nontrivial, contrary to simplicity.

This rules out the exceptional subgroup $P$ whenever $A\ne1$ or $W=1$. If $A\ne1$, [root.md §5](root.md) therefore gives the free action already excluded in [mixed.md](mixed.md). This proves (S5).

## 5. Arithmetic bounds

All the translation spaces and Sylow factors are obtained from subgroups and quotients of the input. In particular $p^m=|B|+1\le |G|+1$. The splitting field bound in [coprime.md §4](coprime.md) suffices for the weight count on each elementary abelian layer. The degree-$p$ field, congruence, centralizer and line calculations are on bounded tables, and the final transfer uses only the cosets of $J$ and one generator of $P$. The inequalities between orders and factorizations of integers use only finite induction. No general theorem on transfer from weak closure is assumed.
