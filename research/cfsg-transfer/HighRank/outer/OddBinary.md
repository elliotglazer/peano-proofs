# A small binary action cannot carry the noncentral odd kernel

## 1. Precise form of the test

Take $R$ one of the classical simple groups at an odd prime
power $q=p^a$ in these dimensions:
$$
\begin{array}{c|cc}
         &q\ge5&q=3\\ \hline
  \mathrm{PSL},\ \mathrm{PSU}&h\ge5&h\ge9\\
  \mathrm{PSp}&h\ge6&h\ge10\\
  \mathrm{P}\Omega&h\ge9&h\ge17 .
\end{array}
$$
Let $P$ be perfect, $I=O(P)$ its largest normal odd subgroup,
and $P/I$ quasisimple with simple quotient $R$. If $P$
embeds in $\mathrm{GL}_n(2)$ for $n\le248$, then
$$
                              I\le Z(P).                       \tag{1}
$$
This test concerns actual subgroups, as needed for canonical
lifts in a simple matrix group. It does not assert the
same for arbitrary sections. We give details to include
$\operatorname{PSp}_6(5)$ and $\operatorname{PSp}_{10}(3)$.

We will use
$$
    v_p(|R|)\ge9\quad(p\ge5),\qquad
    v_3(|R|)\ge18\quad(p=3).                                  \tag{2}
$$
Indeed the exponents over $q$ in the four families are
$h(h-1)/2$ in the first two, $h^2/4$ in the third, and
$r^2,r(r-1)$ in quadratic dimensions $2r+1,2r$. The
simple scalar denominators are prime to $p$. Use
[TypeAFactors §2](TypeAFactors.md). At $q=3$ the lower
bound is 25. For $p=3$, $q\ge9$ the exponent over $q$
is at least nine and the base field degree at least two.

Each $R$ has a section $\mathrm{PSL}_2(q^u)$ where
$u=2$ for $q\ge5$ and $u=4$ for $q=3$. Indeed one has
room for restriction of scalars on $2u$ coordinates in
linear type, and in symplectic type use the trace of the
alternating determinant form. In unitary type use $u$
hyperbolic pairs, acting on the first space by restriction
over $\mathbf F_{q^2}$ and on the second by inverse adjoint.
In the quadratic case use the $2u$-dimensional linear action
on one half of $2u$ hyperbolic pairs, and its contragredient
on the other. Even in the nonsplit case the dimensions
allow these pairs. The special plane group is perfect here,
so the actions belong to the required derived groups and
scalar projection costs only a central subgroup. By
[Orders §5](../projective/45-orders.md), in any field of
characteristic different from $p$, a linear group with
section $R$ thus requires dimension at least
$$
                       (q^u-1)/2\ge12 .                       \tag{3}
$$

## 2. A permutation bound

Every nontrivial permutation representation of $R$ has
degree greater than $248$. We prove this separately since
a bound for a cross-characteristic representation alone
need not suffice for this assertion. All the indicated
unipotent groups embed under scalar projection.

In the linear case restrict the permutation matrices in
characteristic two to the additive radical of a line
stabilizer, of order $q^{h-1}$. A nonprincipal weight
occurs by simplicity and the special group on the
remaining $h-1$ coordinates is transitive on all such
weights. Here and below linear weights of an elementary
group are identified with the prime-field dual, using
one primitive $p$th root, and with the ordinary dual
over the parameter field by the nondegenerate trace
pairing. This gives at least $q^{h-1}-1>248$ weights.

For the orthogonal group use instead the additive radical
$T_e(z)$ on a singular line with a chosen hyperbolic
partner, as in [FixedGeneration §3](FixedGeneration.md).
Its parameter space is the nonsingular perpendicular
$(h-2)$-space $V$ of that pair. A nonprincipal weight is
given by a nonzero vector $b\in V$ via the bilinear form
and trace. There is a singular $f\in V$ with $(f,b)\ne0$.
Indeed the singular vectors span $V$, by adjoining
residual vectors to a hyperbolic pair with the coefficient
of the second vector chosen to cancel the norm.
The line radical inside $\Omega(V)$ for $f$ has $q^{h-4}$
elements and gives that many distinct translates of $b$.
In the perpendicular complement of the new hyperbolic
pair the displacement is the parameter times $(f,b)$.
The resulting lower bound exceeds $248$.

For the unitary and symplectic cases consider the radical
$U$ of a singular line with one hyperbolic partner.
Write $Z$ for its center. Then $|Z|=q$, and on putting
$r=h-2$ in unitary type or $r=(h-2)/2$ in symplectic type
we have
$$
                      U/Z\simeq\mathbf F_q^{\,2r},
$$
with commutator form a nondegenerate alternating form
over $\mathbf F_q$ after identifying $Z$ with the
additive field. To verify this, use columns in the
order line, residual, partner, with Gram matrix
$$
             \begin{pmatrix}0&0&1\\0&H&0\\ \epsilon&0&0\end{pmatrix},
       \qquad H^*=\epsilon H .
$$
Here $*$ is conjugate transpose and $\epsilon=1$ in
unitary type, transpose and $\epsilon=-1$ in symplectic
type. In an upper unitriangular matrix with residual
last column $z$ and corner entry $c$, the top middle
row is $- \epsilon z^*H$ and
$c^*+\epsilon c+z^*Hz=0$. Thus the commutator on
two columns is the difference of the two cross terms
$-\epsilon z^*Hw,\ -\epsilon w^*Hz$. This is a nonzero
multiple of the symplectic form or the skew part of the
nonsingular Hermitian form. For each nonzero first vector
it maps onto the stated one-dimensional field space,
so is nondegenerate.

Choose a $U$-orbit on which $Z$ acts nontrivially, with
point stabilizer $D$. A nonprincipal character of $Z$
trivial on $Z\cap D$ gives a nondegenerate alternating
form over $\mathbf F_p$ via trace on $U/Z$. Its restriction
to $DZ/Z$ is zero. Hence the orbit size is
$$
                    [U:D]\ \ge\ p q^r .                       \tag{4}
$$
In unitary type this exceeds $248$ in the stated ranges.
In symplectic type it does also except when $(q,h)=(5,6)$,
$(9,6)$ or $(3,10)$. In all three cases (4) is greater
than $124$. There is therefore at most one such orbit
at degree at most $248$. The symplectic group on the
residual space normalizes $U,Z$ and must preserve it.
Consequently it preserves $DZ/Z$, since changing a
point stabilizer within the orbit is conjugation by $U$.
It is transitive on nonzero residual vectors, so this
totally isotropic prime-field subgroup must be zero.
This gives the stronger index bound $p q^{2r}>248$,
a contradiction.

## 3. Passing through the odd kernel

Suppose $A$ is abelian normal in $P$ and contained in $I$.
The weights of $A$ over a finite splitting extension of
the binary field separate its elements. If $P$ acts on
them nontrivially, so does a subgroup $D$ of least order
mapping onto $R$. Indeed $P=D K$ for the soluble kernel
$K$ of $P\to R$, and a trivial action by $D$ would make
the image soluble and perfect. On a nontrivial $D$-orbit
the subgroup $D\cap K$ cannot be transitive, since then
a point stabilizer would cover $R$. Its orbits therefore
give a nontrivial permutation representation of $R$ on at
most $n$ letters, contrary to §2. Hence $A\le Z(P)$.

If $I$ is noncentral then some Sylow subgroup $D$ of
its Fitting subgroup is noncentral. Otherwise that
Fitting subgroup would centralize $I$ and then equal
$I$ by Part I. The group $D$ is normal in $P$, of
odd prime-power order, say at $s$. Let $\gamma_j(D)$
be its last lower central term not in $Z(P)$. Then
$\gamma_{j+2}(D)=1$. If $j\ge2$ then $\gamma_j(D)$
is abelian since $2j\ge j+2$, contradicting the preceding
paragraph. Hence $D$ has class two and $Z(D)\le Z(P)$.
If the exponent of $D/Z(D)$ were $s^b$ with $b\ge2$,
the subgroup generated by the $s^{b-1}$-st powers would be
abelian since the commutator exponent divides $s^b$, yet
not central. Thus $D/Z(D)$ is elementary abelian. The
$P$-action on it is nontrivial. Otherwise it would act
by central displacements fixing the center, an abelian
action, contradicting perfectness and the choice of $D$.

For a weight $\lambda$ of $Z(D)$ form the alternating
pairing on $D/Z(D)$ induced by $\lambda([x,y])$.
Its values lie among $s$th roots, identified with
$\mathbf F_s$. Choose $\lambda$ for which the action
of $P$ on the quotient by the radical is nontrivial.
Such a weight exists because the intersection of the
radicals is zero, as the weights separate the center.
The quotient has dimension $2j>0$ and $P$ acts there
by symplectic transformations. Its image has $R$ as
a section, since it is a nontrivial perfect quotient
of $P$ and every proper normal subgroup of $P$ maps
into the center of $P/I$.

The $\lambda$-space has dimension at least $s^j$. In
fact the preimage of a maximal isotropic space is abelian
on it. A common eigenvector has at least $s^j$ distinct
weights under translation by $D$, by nondegeneracy on the
quotient and the commutator formula. The weight $\lambda$
is nontrivial, and the distinct weight $\lambda^2$ has
the same multiplicity by coefficient squaring in the
original binary representation. Consequently
$$
                             2s^j\le248.                       \tag{5}
$$
If $s\ne p$ then $j\le4$ as $s\ge3$, contradicting
(3). If $s=p\ge5$ then $j\le2$, and the $p$-valuation
of the order of $\operatorname{Sp}_{2j}(p)$ is at most
four. If $s=p=3$ it is at most sixteen. Both contradict
(2). This proves (1).

The operations here use composition in the input tables,
weights over fields obtained by adjoining roots of unity
of odd order at most the group order, and linear algebra
over the indicated finite fields. The least preimage in
§3 is obtained by enumerating subgroup masks. The degree
bound uses at most $248$ weight spaces or permutation
points at a time.
