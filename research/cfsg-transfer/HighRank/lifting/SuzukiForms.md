# Quadratic maps for a Suzuki line

## 1. The involution families

We exclude the Suzuki line case in [FixedLines](FixedLines.md).
Use the notation of [SuzukiLines](SuzukiLines.md). Until §6
assume its (5), so $V=P/A$ is elementary. Write $r=2^b$.
Use additive notation in $V,A$. Define
$$
      Q_*(sA)=s^2\in A,\qquad
      B_*(sA,vA)=[s,v]\in A.
$$
These are a quadratic map and its alternating polar map,
since $[P,P]\le A\le Z(P)$. The nonzero singular vectors are
precisely the images of involutions in $P\cap Y$.

For any such involution $u$, the commutator into $A$ and
SuzukiLines (1)–(2) give
$$
            q^2r\le |C_P(u)|\le |C_C(u)|\le q^2r .
$$
Thus $C_C(u)=C_P(u)=Q_u\times R_u$, with $Q_u$ the root group
at $i$ on $\Delta_u$, and $R_u$ of order $r$ in the pointwise
stabilizer. In particular $R_u$ attains the maximal 2-part
through $i$, and $u\in Z(R_u)$ since $u$ itself belongs to
the pointwise kernel. By SuzukiLines §2 applied there, $R_u$
is elementary and
$$
               E_u=Z(C_P(u))=A\times R_u.
$$
As $C_P(u)$ is normal in $P$, so is $E_u$. Thus $P$ is
the unique Sylow 2-subgroup of $N_G(E_u)$ by the same
argument there. In particular the torus $T_u$ of that
root group normalizes $P$ and fixes $u$.

For $w\in E_u-A$ the entire centralizer $C_P(u)$ centralizes
$w$, giving equality of the centralizers and $E_w=E_u$.
Let $k$ be the number of distinct such groups, including $E$.
The number of nonzero singular vectors is
$$
                       N=k(r-1).                               \tag{1}
$$
Each family $E_u$ supplies exactly $q$ lines through $i$,
with all its nonidentity elements outside $A$ accounted for
by the kernels of the translation maps. If two families
give the same line, the associated involutions commute.
Indeed at any second point on the line the stabilizer in
$P$ has order at most $r$ by SuzukiLines §2 and already
contains a translation kernel of that order, elementary
abelian. Hence the two involutions belong to the same
family since every involution of $Q_u\times R_u$ belongs
to $E_u$. No further point off $i$ has nontrivial stabilizer
in $P$. Distinct lines through $i$ are disjoint there.
Counting the remaining points in free $P$-orbits gives
$$
         q^3r\mid q^3(q^2-q+1-k),\qquad k\equiv1\bmod r .     \tag{2}
$$
Here $r\mid q$ by SuzukiLines (4).

## 2. Form of the square map

Take a $T$-invariant complement for $P_0/A$ inside $V$.
Identify $V=X\oplus D\oplus R$ with respective coordinates
$x,d,z$, the first two in $F$ with torus weights $1,1+\theta$.
The pairing $D\times R\to A$ is multiplication $dz$ for an
identification of $R$ with an additive subspace $W\le F$.
Indeed each $z$ gives a $T$-linear endomorphism of the full
scalar module $D=A$, hence a scalar, nonzero for $z\ne0$ by
SuzukiLines (3). The other pairings with $R$ vanish.

The square map has the form
$$
             Q_*(x,d,z)=x^{1+\theta}+c(dx)^\phi+d(\delta+z)
                                      \qquad(c,\delta\in F). \tag{3}
$$
Here the commutator on two $D$ coordinates is zero, since
the weight required on the output after dividing by $1+\theta$
would have to be both a single digit and a sum of distinct
digits. Thus the restriction of the quadratic map on $D$ is
a scalar. For the mixed term write a binary bilinear function
on two copies of $F$ as a sum of monomials $x^{2^j}d^{2^h}$.
These functions are independent by the polynomial root bound
in each variable, and counting dimensions proves sufficiency.
We need
$$
                 2^j+2^h+2^{h+m}\equiv 1+2^m\bmod 2^n-1 .
$$
With three distinct positions the left side has three digits
or is zero modulo $2^n-1$. If $j=h$, the digits after carrying
are $h+1,h+m$, agreeing with $0,m$ exactly when $h=m-1$
modulo $n$. If $j=h+m$ the positions become $h,h+m+1$,
which cannot give $0,m$ in either order, including the
coincident case at $n=3$. This proves (3).

We show that every odd-order linear isometry fixing the
values of this map is trivial, except in a case excluded
directly by the tori $T_u$. This will apply to the action
of $N_C(P)$ on $V$.

## 3. Zero mixed coefficient

Let $c=0$. For $v=(x,d,z)$ call $v$ deficient if
$B_*(v,V)$ is a proper subspace of $F$. No nonzero
singular vector is deficient by the centralizer equality
in §1. If $x\ne0$, the pairing against $X$ has image
$$
                x^{1+\theta}\ker\operatorname{Tr}_{F/\mathbf F_2}
$$
by the map $s\mapsto s+s^\theta$. A nonzero $z$ gives
full image against $D$. The image against $R$ is $dW$.

If $b<n-1$, the vectors of polar rank at most $b$ are
exactly $D$, so $D$ is invariant. If $b=n-1$, write
$W=\mu\ker\operatorname{Tr}$ for some $\mu\ne0$ using
nondegeneracy of the trace pairing. The deficient vectors
have $z=0$, and either $x=0$, $d=0$, or
$d=\mu^{-1}x^{1+\theta}$. The only $n$-dimensional subspaces
of this set are $X$ and $D$. Indeed for a subspace with
nonzero projection on $X$ the kernel of that projection
has at most two elements. If it has two, its nonzero member
must be $\mu^{-1}x^{1+\theta}$ in the second coordinate
for every nonzero $x$ in the image. This forces image
dimension at most one, impossible since $n\ge3$.
If it has one, the graph of a linear map $d=L(x)$ results.
A nonzero kernel of $L$ together with any nonzero value
would contradict injectivity of $x^{1+\theta}$. In the
bijective case $L(x)=\mu^{-1}x^{1+\theta}$ would be linear,
contrary to its nonzero polarization. This proves the claim,
so an odd-order isometry again preserves $D$.

In both cases $\delta\ne0$, since otherwise $D$ has nonzero
singular deficient vectors. Thus $D$ is fixed pointwise by
(3), $D^\perp=X\oplus D$ is invariant and the quotient
$V/D^\perp$ is fixed by its pairing with $D$. The induced
action on $D^\perp/D$ preserves the Suzuki polar map on
$X$. This action is trivial. Indeed the scalar polar form
obtained by applying $\operatorname{Tr}(\lambda\,\cdot)$
for $\lambda\ne0$ has precisely one nonzero radical vector
on $X$, determined by $\lambda x^{1+\theta}=1$ by the
hyperplane formula above. These vectors exhaust $X^\#$.
The odd isometry is therefore trivial on the full flag,
hence trivial on $V$.

If $b=n$, the deficient set is exactly $X$. Both $X$
and its orthogonal complement $D\oplus R$ are preserved
also by all tori $T_u$, since the rank condition is
unchanged by their actions on $A$. Each $T_u$ acts
without a nonzero common fixed vector on $X$ by the
bijective square map to $A$, yet fixes the singular
vector $uA$. Its $X$ projection must therefore vanish.
This is impossible since with $d=1$ we can choose any
$x\ne0$ and solve for $z$ in (3).

## 4. Nonzero mixed coefficient and the count of singular vectors

Now suppose $c\ne0$. Replacing $d$ by $c^\theta d$ and
$z,\delta$ by $c^{-\theta}z,c^{-\theta}\delta$ gives (3)
with $c=1$ on a rescaled subspace $W$. There is no
assumption that $W$ contains 1.

If $k=1$ then $R$ is the entire singular set in $V$, and
$R^\perp=X\oplus R$. An isometry $j$ of $Q_*$ induces the
identity on $R^\perp/R$ by the bijective square on $X$.
Write its actions on the first two summands as
$$
           j(x,0,0)=(x,0,\beta(x)),\qquad
           j(0,d,0)=(\alpha(d),L(d),\gamma(d)).
$$
Here $L$ is bijective. Comparing the coefficient of $x^\phi$
in the mixed pairing after applying $j$ gives
$$
                       L(d)^\phi+uL(d)=d^\phi ,
$$
where $u$ is the coefficient of $x^\phi$ in the linearized
polynomial for $\beta$. The polar term on $X$ involves
only $x,x^\theta$, which are distinct from $x^\phi$.
If $u\ne0$ the map $s\mapsto s^\phi+us$ has nonzero
kernel as $\gcd(m-1,n)=1$. Thus $u=0$ and $L$ is identity.
The pairing with $D$ then fixes $R$ pointwise, and an
odd-order $j$ is again trivial on the flag and on $V$.

Assume $k>1$. Use $\operatorname{Tr}=\operatorname{Tr}_{F/\mathbf F_2}$
and put
$$
        g(z)=z^\theta+z^\phi,\qquad
        W_0=\{z\in W:\operatorname{Tr}(g(z)w)=0
                                     \text{ for all }w\in W\}.
$$
This is the radical of an alternating form on $W$, by the
adjointness of the two powers under trace. Write
$b_0=\dim W_0$, so $b_0\equiv b\bmod 2$.

For $\lambda\in F^\times$ the radical of
$\operatorname{Tr}(\lambda B_*)$ consists precisely of
$$
          v_{a,z}=(az,a^{1+\theta}g(z),z),
           \qquad a=\lambda^{1-\theta},\quad z\in W_0 .       \tag{4}
$$
Indeed pairing against $D$ gives
$\lambda^\theta x=\lambda z$, pairing against $X$ gives
$\lambda^\theta d=\lambda x^\theta+(\lambda x)^\phi$,
and pairing against $R$ gives orthogonality of $\lambda d$
to $W$. Substitution yields (4) using $a^{1+\theta}=\lambda^{-1}$.

The sum of $(-1)^{\operatorname{Tr}(\lambda Q_*(v))}$ over
$V$ has a common value for $\lambda\ne0$ by transitivity
of the torus on $F^\times$. Its square is either zero or
$|V|\,2^{b_0}$. Indeed in the square sum, replace one
variable by the other plus a displacement. Summing over
the original variable kills every displacement outside (4)
by additive orthogonality. On that radical the remaining
sign is a character, giving zero or its full order. Thus
counting the zeros of $Q_*$ by all $q$ trace characters gives
$$
          k(r-1)= qr-1+\epsilon(q-1)2^{(b+b_0)/2},
                      \qquad \epsilon\in\{0,1,-1\}.            \tag{5}
$$
If $\epsilon\ne0$, (2) forces $b_0=b$, since $r=2^b$
and $q-1$ is odd. The negative sign would now give $k=1$.
For either $\epsilon=0$ or the remaining positive sign
we get $r-1\mid 2(q-1)$ by subtracting $r-1$ in (5).
Since $n$ is odd, $3\nmid q-1$. Thus $b$ is odd, and
$b_0$ is odd and positive.

## 5. Fixing each radical

An isometry fixing the values of $Q_*$ preserves every
radical (4). For fixed $a$ its action there gives a binary
linear bijection on $W_0$. On that radical
$$
  Q_*(v_{a,z})=a^{1+\theta}\bigl(z^{\phi+1/2}+\delta g(z)\bigr).
$$
Here $z^{1/2}$ denotes the unique square root. To check the
formula expand
$z^{1+\theta}+(zg(z))^\phi+g(z)(z+\delta)$ and use
$z^{\phi^2}=z^{1/2}$. Squaring the normalized value and
polarizing shows that the induced bijection preserves
$$
                           z^\theta w+z w^\theta .            \tag{6}
$$
It is the identity if $b_0=1$. If $b_0\ge3$, take any
independent triple $z_1,z_2,z_3$ in $W_0$ and the vector
$p$ of cyclic minors (6) on the other two entries. These
three entries of $p$ are nonzero and pairwise distinct,
since (6) vanishes precisely on dependent pairs. Thus
$p,p^\phi$ are independent over $F$, since their
proportionality would put all ratios in the fixed field
of $\phi$, which is binary. The column $(z_i)$ is
orthogonal to both, by expanding the determinants for the
columns $(z_i)$ and $(z_i^\theta)$ and taking the inverse
power in the second equation. Consequently the column
of images is a scalar multiple of $(z_i)$. Preservation
of a nonzero minor forces that scalar to have $(1+\theta)$th
power one, hence to equal one. Every nonzero vector is in
such a triple. This proves pointwise fixation of (4).

Fix $0\ne z\in W_0$. The vectors $v_{a,z}$ for all $a\ne0$
span a space containing $X$ and $(0,0,z)$. Indeed this is
a full torus orbit and its summands have the pairwise
distinct types $X,D,1$, each irreducible on a nonzero
coordinate. Alternatively summing the orbit gives
$(0,0,z)$, and the first two coordinates have inequivalent
binary scalar actions. Pairing with $(0,0,z)$ now fixes
the $d$ coordinate of every vector, and pairing against
$X$ fixes the $x$ coordinate since the Suzuki polar map
has zero common radical. Pairing against $D$ consequently
fixes the subspace $R$ pointwise. An odd-order isometry
must be identity, as desired.

## 6. From the isometries to the incidence count

Continue first under (5) of SuzukiLines. Every odd-order
element of $N_C(P)$ acts trivially on $V$ by §§2–5.
As it fixes $A$ pointwise it centralizes $P$, hence is
trivial by SuzukiLines (2). Thus $N_C(P)=P$. By Burnside's
normal complement criterion in [I.2](../../OddOrder/02-solvable.tex)
the group $C/A$ has a normal odd complement. Its preimage
has central Sylow subgroup $A$ so has a characteristic
normal odd complement by the same argument. Hence $C=WP$
for $W=O(C)$.

If $W\ne1$, all involutions in $P-A$ invert $W$ because
their centralizers in $C$ are 2-groups. The image of
$P$ on $W$ is elementary abelian since $A$ centralizes
$W$. Choose a linear functional taking one on the
nontrivial inversion. The resulting character of $P$
transfers nontrivially to $G$ by the last argument of
[Separated §5](Separated.md), as all $G$-conjugates
of $y$ in $P$ are in $P-A$. This contradicts simplicity.
Thus $C=P$.

The group $N_G(P)/P$ acts faithfully on $A$, by $C=P$,
and has odd order. It contains the full scalar group
induced by $T$. By [AbelianFusion §2](AbelianFusion.md)
it lies in a one-dimensional semilinear group on $A$.
Every element of order $q-1$ in that semilinear group
is scalar. Indeed if its field part has order $e>1$,
its $e$th power is a scalar in the fixed field, giving
order at most $e(2^{n/e}-1)<2^n-1$. Thus every torus
$T_u$ of §1 has the same image as $T$ in $N_G(P)/P$.
Since $P$ acts trivially on $V$, each $uA$ for
$u\in P\cap Y$ is fixed by $T$. Its fixed subspace in
$V$ is precisely $R=E/A$. This proves
$$
                     C=P,\qquad \Omega_1(P)=E.               \tag{7}
$$
In the exceptional commutator case (7) was proved directly
in SuzukiLines §4, so we can now include that case.

All lines through $i$ come from involutions of $C\cap Y$.
By (7) these give exactly the $q$ lines in the one pencil
of SuzukiLines §2. This holds at every point. For any
line $L=\Delta_y$ and external point $j$, exactly one point
of $L$ is joined to $j$ by a line. Indeed the unique
projection in [FixedLines §3](FixedLines.md) supplies such
a point, and at each point of $L$ the pencil from $yA_i$
accounts for every line there. This last assertion uses
only that these $q$ lines are distinct.

Put $s=q^2$ and form the ordinary adjacency matrix on
$\Omega$ for distinct points on a common line. Its valency
is $qs$. Adjacent points have $s-1$ common neighbors on
their line and none outside by uniqueness of projection.
Nonadjacent points have $q$ common neighbors, one on
each line through the first. Thus on the rational subspace
of coordinate sum zero the matrix is annihilated by
$$
                         (X-(s-1))(X+q).
$$
This follows by squaring the matrix and using the two
common-neighbor counts. Since the roots are distinct, the
multiplicities are integers by ordinary kernel dimensions.
Taking the trace zero on the whole space, the multiplicity
of $s-1$ is
$$
           \frac{q(|\Omega|-1)-qs}{s+q-1}
             =\frac{q(q-1)s(s+1)}{s+q-1}.
$$
The denominator is coprime to $q(q-1)s$ and exceeds $s+1$.
This contradiction excludes Suzuki lines.

The spaces here have binary dimensions bounded by the
binary length of the group order. Finite splitting, weight
comparison and trace duality use [I.3](../../OddOrder/03-characters.tex).
The sum leading to (5) runs over two copies of a section of
$P$ and the elements of $F$. The incidence matrix has at
most $|G|$ rows of zeros and ones. All integer divisibility
tests and rational kernel calculations therefore use the
finite bounds of I.1–3. No group of automorphisms was
identified by an external classification.
