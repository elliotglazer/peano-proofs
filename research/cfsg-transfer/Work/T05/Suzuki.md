# T05.Z. Suzuki fixed sets

Use [T05.P §5](PointAction.md) with $f=q^2+1$, $d-1=q^3(q^2-q+1)$, $q=2^n$, $n\ge3$ odd. Write $F=\mathbf F_q$, $m=(n+1)/2$, $\theta=2^m$, $\phi=2^{m-1}$. On $F$ the $\theta$ power squares to the Frobenius, its inverse is the $\phi$ power, and the $\phi$ power squares to the square-root map. Put $A=A_i$, $C=C_G(A)$, $N=N_G(A)$, $L=N/C$. We use the group calculations of [SuzukiLines](../../HighRank/lifting/SuzukiLines.md) and the quadratic calculations of [SuzukiForms](../../HighRank/lifting/SuzukiForms.md). Sections 3–5 test isometries using singular vectors. When the mixed coefficient is zero, a full torus fixing a singular vector already contradicts the polar ranks. In the other case it suffices to fix one singular vector.

## 1. Centralizers and the action on a pencil of lines

For $y\in Y$ fixing $i$, $K=K_y$ has order $q^2(q-1)(q^2+1)$ and is transitive off $L_y$ by T05.P. Thus it acts regularly there. Its centralizer fixes the line pointwise (by the unique points of the attachments). It embeds in a copy of $K$, the permutation centralizer of the regular action, since commuting permutations are determined off the line by the image of one point and the whole action is faithful. In particular $C_{C_G(K)}(y)$ is a $2$-group since the centralizer of any involution in the Suzuki model is its root group by II.2. Two distinct lines through $i$ do not meet again. If $j$ were a second common point apply T05.P §5 to $\langle A_i,A_j\rangle\le K$. Its central quotient cannot be projective since $q+1$ is prime to $|K|$, or unitary since its orbit inside $L_y$ would be too large. The Suzuki order would force the whole $K$ and its orbit would determine the line uniquely.

Write $Q$ for the root group of $K$ at $i$, $T$ its pair torus. They have the action and square map of II.2 and T05.N §3. An automorphism of $K$ centralizing $A$ acts trivially on $Q/A$ by the bijection $x\mapsto x^{1+\theta}$ onto $A$, and is inner by a member of $Q$ by T05.N §3. Hence
$$
 C_C(y)=Q\times C_{C_G(K)}(y).
 \tag{1}
$$
Indeed the first group preserves $K$ and the inner action can be removed within $Q$.

Choose a line through $i$ of maximal pointwise stabilizer $2$-part $r$ and a Sylow $2$-subgroup $R$ in that stabilizer. Set $B=\mathcal I(Z(R))$ and take $y\in B^\#$. Then $L_y$ is the chosen line and (1) gives
$$
 S_0=C_C(y)=Q\times R,\qquad |S_0|=q^2r .
$$
This bounds $|C_C(u)|$ for every $u\in C\cap Y$. For any $a\in A^\#$, $R$ acts on $L_{ya}$ by root elements at $i$ by (1) and the automorphism calculation. The action is faithful since an involution cannot fix two distinct lines pointwise. Hence every involution of $R$ lies in $B$ and $R^2\le B$. The group $E=A\times B$ consists of all the elements of square one in $S_0$, and $C_G(E)=S_0$.

For every $a\in A$ the action of $E$ on $L_{ya}$ is by members of $A$ by (1), giving $\tau_a:E\to A$ identical on $A$. These $q$ lines are distinct. The kernels meet pairwise trivially by equality of line sizes, their nonidentity elements partition $E-A$ by counting, and $\tau_a+\tau_b$ is injective on $E/A$ for different $a,b$ by cancellation of an equal translation. As in [T05.L §3](Projective.md), a $2$-element of $N_C(E)$ fixes some nonzero coset of $E/A$, hence preserves an unordered pair of lines by translation on that coset, so acts trivially on $E/A$ by the injectivity. A shear fixing one member of $E-A$ fixes all lines and all labels, so is trivial. Thus the shears in the induced group form its normal elementary Sylow subgroup (a $2$-element of the image has a $2$-element lift), of order at most $q$. Evaluation on $y$ embeds it as an additive subgroup of $A$ invariant under $T$, so its order is $1$ or $q$.

Suppose it is trivial. Then $S_0$ is Sylow in $C$ by normalizer growth and characteristicity of $E$. The members of $S_0$ with square in $A$ form $Q\times B$. The action on $A$ of $N_N(S_0)$ gives all of $L$ by Sylow conjugacy in $C$. On $(Q\times B)/E$ and $A$ its additive permutations $\beta,\alpha$ satisfy
$$
 (\beta x)^{1+\theta}=\alpha(x^{1+\theta}).
$$
Write $\beta x=\sum_j c_j x^{2^j}$ and similarly for $\alpha$. On the left the exponent positions of $\beta$ and $\beta^\theta$ must be disjoint modulo $n$ since a common position would give a single binary digit after carrying with no other contribution to it, absent on the right. Here single digits and distinct two-digit supports give distinct residues modulo $2^n-1$. By disjointness each pair $i,j$ in the support of $\beta$ contributes the pair $i,j+m$ without cancellation, so $j+m-i=\pm m\bmod n$. For distinct indices both $j-i$ and $i-j$ would be $-2m\bmod n$, impossible since $4m\equiv2\bmod n$. Thus $\beta$ is a monomial and so is $\alpha$ by the bijective power map. Hence $L$ is contained in a semilinear group of odd order $n(q-1)$. But the point stabilizers at $i$ in $K_{ya}$ normalize $E=A\times\ker\tau_a$, centralize the kernel and are transitive on $A^\#$. Together they act transitively on $yA$, each fixing $ya$ and transitive on the remaining members. This forces a nontrivial $2$-part in the kernel on $A$, contradicting triviality of the shears.

Thus $N_C(E)$ has normal Sylow subgroup $S$ of order $q^3r$, with kernel $S_0$ on $E$. It is Sylow in $C$. Indeed any nontrivial second stabilizer in a Sylow of $C$ preserves the unique line through the pair furnished by one of its involutions. It acts by root elements and fixes a second point there, so fixes the line pointwise. The bound $r$ on these stabilizers and $(d-1)_2=q^3$ give the assertion by orbit sizes. Choose $P$ through $S$, so $S=P\cap C$. We have
$$
 S/S_0\simeq A,\quad sS_0\longmapsto [y,s] .
 \tag{2}
$$
No member outside $S_0$ fixes any member of $E-A$. The subgroup $Q\times B$ of $S_0$ is normal in $S$ by its square definition, as is its centralizer $A\times R$ in $S_0$. Hence $R^2\le B$ is normal in $S$, so every element of it is fixed by the shears since $A\cap B=1$. This forces $R^2=1$ and $B=R$, with $r\le q$ by the faithful action on another line. In particular $E=Z(S_0)$.

## 2. The torus and the Sylow subgroup

The torus $T$ normalizes $S$ by uniqueness and centralizes $R$. Identify
$$
 X=S_0/E=F,\qquad D=S/S_0=F,\qquad E/A=R .
$$
The torus acts on $X$ by $\lambda$, on $D$ and $A$ by $\lambda^{1+\theta}$, and trivially on $R$. The section $X$ is central in $S/E$ because the common fixed subspace of the $2$-group on $X$ is nonzero and $T$-invariant, hence all of this irreducible space.

The alternating commutator $\bigwedge^2 D\to X$ vanishes unless $n=3$. Indeed a nonzero term needs a binary digit congruent modulo $2^n-1$ to
$$
 (1+2^m)(2^j+2^k),\qquad j\ne k\bmod n .
$$
The weight test follows by expanding binary bilinear maps as in T05.N §5, where alternation removes equal digit indices. Four distinct positions cannot yield one digit for $n\ge5$. On overlap take $k=j+m$ up to interchange. Carrying then yields positions $j,j+1,j+m+1$, distinct for $n\ge5$.

If this commutator vanishes, the square from $D$ to $X$ is linear, zero by the different weights, so $S/E$ is elementary. For $s\notin S_0$, $x\in S_0$ we have $[x,s]\in E$ and $s^2\in E$ centralizing $x$. Thus $s$ fixes $[x,s]$ and $[S_0,S]\le A$ by the shear test. The commutator $\bigwedge^2D\to E/A$ is now defined and vanishes since no two binary conjugates of the faithful scalar on $D$ are inverse ($n$ odd). The linear square into $E/A$ vanishes too by the weights. Hence $S/A$ is elementary. In the remaining case $q=8$ the nonzero commutator $\bigwedge^2D\to X$ is onto by irreducibility. The square from $D$ to $X$ is nonzero by polarization and bijective by transitivity. Thus for $s\notin S_0$ its fourth power determines its nonzero $D$-coordinate and is nonidentity by the bijective root square. All involutions then lie in $E$.

In both cases the number of nonidentity cosets of $A$ in $S$ consisting of involutions is odd. In the latter case this number is $r-1$. In the elementary case take the $n$ coordinate polynomials of the square map on $S/A$ of dimension $2n+\log_2 r$. Each has degree at most two by collecting squares with $[S,S]\le A\le Z(S)$. Modulo two the number of common zeros is the sum over the binary cube of the product of one plus each polynomial. Every monomial misses a variable, hence contributes zero. Remove the zero vector to prove oddness.

Consequently $P$ fixes such a coset $uA$ since it normalizes $S$. The $S$-orbit of $u$ fills it, by the centralizer bound $q^2r$ in (1) and $S$-invariance. Thus $P=S C_P(u)$. The latter centralizer preserves $K_u$ and $i$, so its action on $A$ normalizes the full scalar group from $(K_u)_i$. The scalar normalizer has odd order $n(q-1)$, by conjugation on the field of scalars. Hence $P=S$ and $A\le Z(P)$.

## 3. Singular vectors in the elementary case

Assume $V=P/A$ elementary until §6. Its square $Q_*:V\to A$ has alternating polarization $B_*$ the commutator. Call a nonzero vector singular when its square is zero. A lift $u$ of such a vector lies in $Y$ and
$$
 q^2r\le |C_P(u)|\le |C_C(u)|\le q^2r
$$
by (1) and $[P,u]\le A$. Hence singular vectors have full polar rank $n$, meaning $B_*(uA,V)=A$. Moreover $C_C(u)=C_P(u)=Q_u\times R_u$ by (1) on its own line with $R_u$ of maximal order $r$ and $u\in Z(R_u)$. The proof of §1 now gives $R_u$ elementary. More explicitly $C_P(u)$ is normal in $P$ since $P/A$ is elementary, so $P$ normalizes its characteristic square-one subgroup. The argument with shears and $R_u^2$ applies with this same $P$. Thus
$$
 E_u=Z(C_P(u))=A\times R_u
$$
is normal in $P$. Its corresponding pair torus $T_u$ normalizes $P$ since $P$ is the unique Sylow subgroup of $N_C(E_u)$, and fixes $u$. It acts transitively on $A^\#$.

For $w\in E_u-A$ the centralizer equality gives $E_w=E_u$. Hence the distinct $E_u$ meet pairwise in $A$ only. Write $k$ for their number. The number of singular vectors is $k(r-1)$. Each $E_u$ supplies exactly $q$ lines through $i$ by the kernel partition of §1. If two such groups give the same line, a second point on it has a stabilizer in $P$ of size at most $r$ already containing a translation kernel of that size. Thus the two involutions fixing it commute, so give the same $E_u$, since all involutions of $C_P(u)$ lie in $E_u$. All other points off $i$ have trivial stabilizer in $P$. Counting the free orbits gives
$$
 q^3r\mid q^3(q^2-q+1-k),\qquad k\equiv1\bmod r.
 \tag{3}
$$

Choose a $T$-invariant complement to $S_0/A$ in $V$ by averaging, writing $V=X\oplus D\oplus R$ as in §2. Identify $R$ with a binary subspace $W\le F$ of dimension $b=\log_2 r$ via the pairing $D\times R\to A$. Indeed for fixed $z\in R$ this pairing is a scalar on $D=A$ since it commutes with all scalars, and is nonzero for $z\ne0$ by the shear test. The other pairings with $R$ vanish. We obtain
$$
 Q_*(x,d_0,z)=x^{1+\theta}+c(d_0x)^\phi+d_0(\delta+z),
 \qquad c,\delta\in F .
 \tag{4}
$$
Here $d_0$ denotes a field coordinate, distinct from the degree $d$. Indeed the commutator on $D$ vanishes since after cancellation of the faithful weight $1+\theta$ the output would need one digit equal to a sum of two distinct digits. The square on $D$ is thus linear and scalar. For the mixed term the needed congruence is
$$
 2^j+2^h+2^{h+m}=1+2^m\bmod(2^n-1).
$$
Three distinct positions do not give the indicated residue. For $j=h$ carrying gives $h+1,h+m$ and the sole match $h=m-1$. For $j=h+m$ the result $h,h+m+1$ cannot match, including the coincident positions at $n=3$. This proves (4).

An observation will shorten the isometry calculation. An odd-order element of $N_C(P)$ fixing one singular vector is trivial. Indeed $P$ is transitive on its lifts by the centralizer equality. After multiplication by $P$ the element lies in $C_C(u)\le P$, giving the claim.

## 4. Zero mixed coefficient

Suppose $c=0$. Write $\operatorname{Tr}=\operatorname{Tr}_{F/\mathbf F_2}$. For $x\ne0$ the image against $X$ is $x^{1+\theta}\ker\operatorname{Tr}$ by $t\mapsto t+t^\theta$, whose kernel has size two. The image against $R$ is $d_0W$, and nonzero $z$ gives full image against $D$.

If $b<n-1$ the vectors of polar rank at most $b$ are precisely $D$. If $b=n-1$, write $W=\mu\ker\operatorname{Tr}$ by the nondegenerate trace pairing. The vectors of rank less than $n$ have $z=0$ and satisfy $x=0$, $d_0=0$ or $d_0=\mu^{-1}x^{1+\theta}$. The only $n$-dimensional subspaces in this set are $X,D$. Indeed on a subspace with nonzero $X$ projection its kernel has size at most two by the two choices over any nonzero $x$. If of size two its nonzero member would be the same $\mu^{-1}x^{1+\theta}$ for every nonzero projected $x$, impossible for a subspace of dimension $n\ge3$. If the kernel is trivial we have a graph of a linear map on $X$. Its having a nonzero kernel and a nonzero value contradicts injectivity of $x^{1+\theta}$, while bijectivity would make that power map linear, contrary to its nonzero polarization. This proves the subspace assertion.

Thus for $b<n$, every $T_u$ preserves $D$, using odd order when there are two possible subspaces. It preserves $D^\perp=X\oplus D$ as well, taking perpendicular for $B_*$. We must have $\delta\ne0$ since nonzero vectors of $D$ have deficient rank. Choose any $x\ne0$ and a lift $u$ of the singular vector
$$
 v=(x,x^{1+\theta}/\delta,0).
$$
Its image $B_*(v,D^\perp)=x^{1+\theta}\ker\operatorname{Tr}$ would be preserved by $T_u$, a nonzero proper subspace of the transitive scalar module, impossible. If $b=n$ the deficient set is exactly $X$. Choose $v=(x,1,\delta+x^{1+\theta})$ with $x\ne0$, now singular since $W=F$. The same contradiction uses $B_*(v,X)$. This eliminates $c=0$.

## 5. Nonzero mixed coefficient

Replace $d_0$ by $c^\theta d_0$ and $z,\delta$ by $c^{-\theta}z,c^{-\theta}\delta$, so $c=1$ with a rescaled $W$. No assumption on whether $1\in W$ is made.

We show $N_C(P)=P$. Consider any odd-order element there acting by a linear isometry $j$ of (4), fixing output values. First suppose $k=1$. Then $R$ is the entire zero set and $R^\perp=X\oplus R$. The square on $R^\perp/R$ is bijective onto $A$, so $j$ acts trivially there. Write
$$
 j(x,0,0)=(x,0,\beta(x)),\qquad
 j(0,d_0,0)=(\alpha(d_0),H(d_0),\gamma(d_0))
$$
with $H$ bijective. Comparison of the $x^\phi$ coefficient of the mixed polar pairing gives
$$
 H(d_0)^\phi+u H(d_0)=d_0^\phi
$$
where $u$ is that coefficient of the linearized polynomial of $\beta$. The other powers from the $X$ polar pairing are $x,x^\theta$, distinct from $x^\phi$. For $u\ne0$ the map $s\mapsto s^\phi+us$ has nonzero kernel since $\gcd(m-1,n)=1$, impossible. Thus $H$ is identity. Pairing with this axis fixes $R$ pointwise, and there is a nonzero singular vector as $r\ge2$. The observation of §3 applies.

Suppose $k>1$. Put
$$
 g(z)=z^\theta+z^\phi,\qquad
 W_0=\{z\in W:\operatorname{Tr}(g(z)w)=0\text{ for all }w\in W\},
 \quad b_0=\dim W_0 .
$$
This is the radical on $W$ of an alternating form by trace adjointness, so $b_0\equiv b\bmod2$. For $\lambda\ne0$ the radical of $\operatorname{Tr}(\lambda B_*)$ is exactly
$$
 v_{a,z}=(az,a^{1+\theta}g(z),z),\qquad
 a=\lambda^{1-\theta},\quad z\in W_0 .
 \tag{5}
$$
To verify this, pairing against $D$ gives $\lambda^\theta x=\lambda z$, against $X$ gives $\lambda^\theta d_0=\lambda x^\theta+(\lambda x)^\phi$, and against $R$ gives orthogonality of $\lambda d_0$ to $W$. Substitute $a^{1+\theta}=\lambda^{-1}$ to obtain (5).

The sign sum $\sum_{v\in V}(-1)^{\operatorname{Tr}(\lambda Q_*(v))}$ is constant for nonzero $\lambda$ by the torus action. Its square is either zero or $|V|2^{b_0}$. Indeed in the double sum substitute a variable and its translate by a displacement. Summing over the variable kills every displacement outside the radical (5). On the radical the sign is a character, summing to zero or the full size. Using orthogonality over the $q$ trace characters to count zeros gives
$$
 k(r-1)=qr-1+\epsilon(q-1)2^{(b+b_0)/2},\qquad
 \epsilon\in\{0,1,-1\}.
 \tag{6}
$$
If $\epsilon\ne0$, reduction modulo $r$ using (3) gives $b_0=b$. The negative sign then gives $k=1$, excluded. For either remaining sign, subtract $r-1$ in (6) to get $r-1\mid2(q-1)$. Since $n$ is odd, $3\nmid q-1$, hence $b$ is odd and $b_0$ is odd and positive.

The isometry $j$ preserves each radical (5). On it the normalized square is
$$
 a^{-1-\theta}Q_*(v_{a,z})=z^{\phi+1/2}+\delta g(z).
$$
Indeed expand $z^{1+\theta}+(zg(z))^\phi+g(z)(z+\delta)$ with $z^{1/2}$ the square root. Squaring the normalized expression and polarizing shows that the induced binary bijection of $W_0$ preserves
$$
 z^\theta w+z w^\theta .
 \tag{7}
$$
For $b_0=1$ it is identity. For $b_0\ge3$ take an independent binary triple $z_1,z_2,z_3$. Let $p$ be the column of cyclic minors (7) on the other two entries. Its entries are nonzero and distinct since (7) vanishes precisely on dependent pairs. Thus $p,p^\phi$ are independent over $F$, since proportionality would put all ratios in the binary fixed field. The column $(z_i)$ is orthogonal to both, as one sees by expanding the determinants against $(z_i)$ and $(z_i^\theta)$, then taking the $\phi$ power in the second equation. Its image column is therefore a scalar multiple of it. The scalar has $(1+\theta)$ power one by (7), hence equals one. Every nonzero vector belongs to such a triple. This proves pointwise fixation of every radical.

Fix $0\ne z\in W_0$. Summing $v_{a,z}$ over $a\ne0$ gives $(0,0,z)$ by the bijective scalar power and oddness. All these $a$ occur since $\gcd(m,n)=1$. Thus $j$ fixes a nonzero singular vector. The observation of §3 proves the assertion also when $k>1$, since a group with no nonidentity odd-order element is a $2$-group.

Now $P/A$ is abelian and self-normalizing in $C/A$. By [I.2, Corollary 2.19](../../OddOrder/02-solvable.tex#L939) the latter has a normal odd complement to $P/A$. The preimage has central Sylow subgroup $A$, hence a characteristic normal odd complement again. Thus $C=O(C)P$. If $O(C)\ne1$, every involution in $P-A$ inverts $O(C)$ by (1) and the fixed-point-free involution argument (the map $w\mapsto w^{-1}w^u$ is bijective). This inversion is nontrivial, and the image of $P$ is elementary since $A$ centralizes $O(C)$. A linear functional taking one on inversion detects every conjugate of $y$ in $P$, impossible by transfer in $G$ at $y$ as in T05.L §5. Thus $C=P$.

It follows that $N=N_G(P)$, using strong closure for one containment and $C=P$ for the other. Its odd quotient by $P$ acts faithfully on $A$ and contains the full scalar group. By [VI.7.1](../../Abelian/07-rotations.tex#L19) the quotient is semilinear in suitable coordinates. A member of order $q-1$ must be scalar, since field image of order $h>1$ would bound its order by $h(2^{n/h}-1)<q-1$ on raising to the $h$th power. Hence all $T_u$ have the same image as $T$ modulo $P$. Since $P$ acts trivially on $V$, every singular vector is fixed by $T$. Its fixed space is precisely $R$, so all involutions of $P$ lie in $E$.

## 6. The exceptional commutator at eight

Return to the case $q=8$ of §2 with $P/E$ nonabelian. All involutions lie in $E$. Any odd-order member of $N_C(P)$ preserves $E$ and $S_0=C_P(E)$, fixes $X$ by squares and $D$ by fourth powers. It fixes $E/A$ by commutation with any fixed choice of $s\in P-S_0$, since this commutation injects $E/A$ into $A$ and changing $s$ by $S_0$ does not change it. Thus it fixes $E$ pointwise by odd order and is trivial by $C_G(E)=S_0$. Hence $N_C(P)=P$.

For every $U\le P$ the group induced by $N_C(U)$ on $U$ is a $2$-group. Otherwise choose a largest counterexample and conjugate so $N_P(U)$ is Sylow in $N_C(U)$ by placing a Sylow normalizer into $P$. Then $J=C_P(U)$ is Sylow in $C_C(U)$. If $J\not\le U$, the equality $N_C(U)=C_C(U)N_{N_C(U)}(J)$ reduces the action to the larger subgroup $UJ$ by maximality. Thus $J\le U$. If $U\le S_0$, this puts $E\le U$, characteristic there as the set of elements of square one. Hence $N_C(U)$ normalizes $E$, thus $P$ by §1, and cannot be a counterexample. Otherwise an odd-order member of $N_C(U)$ preserves $U\cap S_0$ by fourth powers and $U\cap E$ by squares. It fixes the first two sections of
$$
 U\ \ge\ U\cap S_0\ \ge\ U\cap E\ \ge\ U\cap A\ \ge\ 1
$$
by those powers, the next by commutation with an element of $U-S_0$ as above, and the last by definition. An odd-order operator trivial on all these sections is trivial by induction up the chain. Once a subgroup is fixed pointwise, displacements in it iterate to the identity only if trivial. This contradiction proves the normalizer test.

For precision, this test gives a normal odd complement to $P$ in $C$. It implies fusion control by $P$. Descend on subgroup order for maps between subgroups of $P$, comparing both with a common conjugate $U$ whose $N_P(U)$ is Sylow in $N_C(U)$. Any map by $g$ from $B$ to $U$ extends after adjustment to $N_P(B)$ with image in $N_P(U)$. Indeed conjugate the image of $N_P(B)$ there inside $N_C(U)$, choosing the correction in $C_C(U)$ since $N_C(U)=C_C(U)N_P(U)$ by the test. Apply normalizer growth when $B<P$ and the test itself for $B=P$. Transfer to $P/P'$ under fusion control now gives a proper normal kernel of $2$-power index if $P\ne1$, by the odd index power rule of I.2. The test passes to this kernel by conjugating its $2$-subgroups into $P$ and restricting actions. Induction on group order gives its characteristic normal odd complement, of $2$-power index also in $C$. Thus $C=W P$ with $W=O(C)$.

If $W\ne1$ every member of $E-A$ inverts $W$ by (1), so $W$ is abelian and $r=2$ by taking products inside $R$. The $q$ lines $L_{ya}$ lie in different $W$-orbits. Otherwise $(ya)^w$ and $yb$ for $w\in W$ would lie in the same pointwise line stabilizer, a subgroup of $C$ of $2$-part at most two. Its image in $C/W$ therefore has order at most two, forcing the two involutions to agree there and $a=b$. Stabilizers in $W$ of two different lines through $i$ intersect trivially. Any element in the intersection acts as a root element on each line by §1, thus trivially by oddness. Consequently it centralizes the first line group and fixes another point off that line, forcing identity by transitivity on the complement. The $q$ stabilizers have equal order $u$ by transitivity of $P$ on $yA$. Thus $u^2\le |W|$. Counting lines through $i$ by their disjoint punctured sets gives
$$
 q|W|/u\le(d-1)/q^2=q(q^2-q+1),\qquad |W|\le57^2 .
$$

On the other hand commutation gives a pairing $X\times D\to E/A=R$ since $[S_0,P]\le E$, $[E,P]\le A$ and $[S_0,S_0]\le A$. It is nonzero. Otherwise $[S_0,P]\le A\le Z(P)$ gives $[S_0,P']=1$. Since $P'$ covers $X$ this would make $S_0$ abelian. Thus the pairing is perfect by $T$-irreducibility and the two three-dimensional spaces with one-dimensional target. For a prime $\ell\mid |W|$ take the nonzero $\ell$-torsion space of $W$. The action of $P$ kills $A$ and $y$ acts as minus identity. The elementary $S_0/A=X\times R$ has simultaneous sign spaces by successive splitting in odd characteristic. An occurring sign is nontrivial on $R$, so its conjugates by $D$ give eight different signs by the perfect pairing. Thus $|W|\ge3^8>57^2$, impossible. This proves $C=P$ and again all involutions of $P$ lie in $E$.

## 7. Incidence contradiction

Every line through $i$ is fixed by an involution centralizing $A$ by T05.P §5. Since $C=P$ and all its involutions are in $E$, the pencil of $q$ lines in §1 gives exactly the lines through $i$, and similarly at every point. For any external point and fixed line, exactly one point of the line is joined to the external point by a line. Indeed T05.P §5 gives a unique pair, and the $q$ candidate lines at any point in that argument exhaust its pencil.

Write $s=q^2$. The adjacency matrix $B$ for distinct points joined by a line has row sum $qs$. Adjacent points have $s-1$ common neighbors on their line and none outside by the uniqueness just proved. Nonadjacent points have $q$ common neighbors, one on each line through the first. Therefore on the rational space of coordinate sum zero,
$$
 (B-(s-1)I)(B+qI)=0
$$
by the entries of $B^2$. The roots are distinct. The trace on the full space is zero, so the multiplicity of $s-1$ must be the integer
$$
 \frac{q(d-1)-qs}{s+q-1}
 =\frac{q(q-1)s(s+1)}{s+q-1}.
$$
The denominator is prime to $q(q-1)s$ and exceeds $s+1$. This contradiction finishes the Suzuki case.

The only new induction on groups in this calculation is the normalizer test in §6, applied to subgroups of the original $C$ with inherited normalizer condition and degrees bounded by $|C|$. The fields, finite sums on $V^2\times F$, binary linear maps, traces and rational kernel computations are within I.1–3. For input order $m_0$, the parity sum in §2 has at most $m_0$ cube entries. Its coordinate polynomials can be expanded using at most $(2n+\log_2 r+1)^{2n}$ choices before collecting. The incidence matrix has at most $m_0$ rows. The argument needs no computation over unknown extension degrees.
