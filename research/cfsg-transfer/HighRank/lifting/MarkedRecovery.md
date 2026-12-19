# The simultaneous section test in the odd normalizer

## 1. The precise replacement

Use the simple groups of [MarkedClassical §1](MarkedClassical.md).
The applications of test 4 in [MarkedPairs §§5–6](MarkedPairs.md)
and [SingleSign §3](../outer/SingleSign.md) need **no sporadic
generation input** under the numerical premises in §4 below.
This is an alternative in those specific applications, not a
claim that every four in every simple group generates by
its three centralizers.

Assume we are in §6 of MarkedPairs. Thus $N=N_G(W)$ with
$W$ a nontrivial odd subgroup, $Q=O(N)$, $Y=N/Q$, and
there are at least two components of $Y$ over $S$, the
set $\mathcal L$. For an involution $b\in N$ put
$$
             K=C_N(b),\quad X=H_b/U_b,\quad H_b=C_G(b),
                         \quad U_b=O(H_b).
$$
The map $K\to C_Y(\bar b)$ is onto with odd kernel.
All hypotheses used to get MarkedPairs (6) remain in force.
We continue to use the generation proof of MarkedPairs §7
for the alternating and Lie rows of the proper-section
catalogue. Section 2 describes the exact point where one
can treat the other rows by a different argument.

## 2. Projecting several perfect lifts at once

Take any list of distinct canonical lifts $T_i$ in $K$
with the following two properties.

1. For every involution $f\in T_i$ we have $H_f\le N$.
2. Each simple quotient $R_i$ of $T_i$ has a mark of
   rank at least one in the sense of MarkedPairs §1.
   At least one of the marks has rank two.

Use the rank-two mark for the first part of MarkedPairs §5.
Thus $U_b\le K$ and $K_1=K/U_b$ contains $O_2(X)$.
The argument up to this point uses no test 4.
In $X$ the image of **each** $T_i$ is in $E(X)$.
Indeed let $e$ be a sign in the indicated mark, lifted
in $T_i$ as in that argument. For the group $F_i$
of the lifted mark we have $C_K(F_i)=C_{H_b}(F_i)$
by property 1, including for a single sign. The
witness of $e$ in this centralizer projects into
$E(X)$ by LocalTransfer (2). Thus $eU_b$ is in the
layer. Moreover $e$ normally generates $T_i$, since
its image in $R_i$ is nonidentity and the resulting
quotient after normal closure is both soluble and
perfect.

If some component $L$ of $X$ is missing from $K_1$,
put $J=L/Z(L)$. Project the product of the $T_i$ to $J$
using the layer. For every $i$ this projection on $T_i$
is nontrivial. Otherwise the sign just chosen centralizes
$L$ by perfectness, giving $L\le C_X(e)\le K_1$
by property 1 and odd lifting. It follows that
$$
                 J\text{ has a section }\prod_i R_i .          \tag{1}
$$
Here is the kernel argument in detail. The subgroup
$D=\langle T_i\rangle$ maps onto $\prod_iR_i$ via the
distinct components of $K/O(K)$. The kernel of this
map is soluble. If the kernel $A$ of the projection
$D\to J$ has nontrivial projection to one $R_i$, then
it projects onto $R_i$. Each $T_i$ is normal in $D$
since its component in $K/O(K)$ is normalized by each
of the components and its lift is characteristic in
the full preimage. Thus $[A,T_i]\le A\cap T_i$ still
projects onto $R_i$. The quotient $T_i/(A\cap T_i)$
is soluble and perfect, a contradiction to the nontrivial
projection to $J$. This proves (1) even in the presence
of noncentral odd kernels.

## 3. Application to the two normalizer cases

Suppose first that $\bar b$ preserves every member
of $\mathcal L$. Choose **two** distinct such members.
From test 2 on each, as verified in MarkedClassical §3,
obtain a canonical lift of $K$ with quotient $R_i$ in
the table of [TwinSections §1](TwinSections.md). These
lifts are distinct by LocalTransfer (3), because the
supporting orbits are distinct. All involutions in each
are good by MarkedPairs (6). If one of the natural choices
is the six-dimensional symplectic group at five, use
also the following observation when needed.

The only way this particular **choice of a natural block**
can occur is in a split symplectic source at five of
dimension ten or twelve. Indeed formation of a quadratic
extension cannot give parameter five, and field descent
or taking a fixed form on the original space preserves
the dimension, at least nine. The other half-dimensional
symplectic entry in the table of TypeAFactors §3 changes
the parameter to its square. In the split case the
complementary block has dimension four or six. It
supplies an additional canonical lift of $K$ with
quotient $\operatorname{PSp}_4(5)$ or
$\operatorname{PSp}_6(5)$ and all involutions good,
since it lies on the same singleton orbit. It has a
rank-one mark on a symplectic plane as in MarkedClassical
§1. When the block has dimension four, a centralizing
projectivity may interchange the planes, but the two
special plane groups are still subnormal in their
index-at-most-two stabilizer and give the required
canonical lifts. They are individually normalized by
the odd core. Their quaternion images have nontrivial
central sign in the four-dimensional projective group.

Thus (1) would force two table factors, and in the
exceptional degree equality of TwinSections also a
third factor of the indicated order. In particular no
binary matrix image in degree at most $248$ qualifies.
If the extra factor has dimension six, use the
single-factor bounds and the disjoint-constituent proof
in TwinSections §§4–6, which works unchanged for three
table factors: every simultaneous irreducible retention
of at least two positions is excluded, and three separate
constituents use at least $3\cdot124$ positions.

Next suppose that $\bar b$ interchanges two members of
$\mathcal L$. As in MarkedPairs §6 take the single
canonical lift over their diagonal. Its simple quotient
is $S$ itself. Property 1 follows from the just proved
first case, and property 2 follows by the identity
instance of test 2. Hence (1) would force a section $S$.
This excludes every one of the binary images again,
now by the single section bound in [MarkedHosts §5](MarkedHosts.md).

## 4. Exact residual checks

For clarity, the presentations with the direct binary
tests here are $15,16,17,23$. We use their literal
images of degrees $24,22,22,248$ in
[SporadicLifts §2](../large/SporadicLifts.md). On
the other positions the following simple inequality
suffices, for $p$ the odd defining prime of $S$:
$$
              v_3(|J|)<25 \quad(p=3),\qquad
              v_p(|J|)<18 \quad(p\ge5).                       \tag{2}
$$
Indeed in the first case of §3 use (1) above and (1)
of TwinSections for the two chosen positions. They
have the same defining prime as $S$. In the second
case use $v_p(|S|)\ge25$ by MarkedHosts §5. No
condition on odd primes other than $p$ is needed here.

The checks on $0$–$12$ and $22$ follow from the direct
order multiples in [Orders §2](../projective/45-orders.md).
For $13,14,18,21$ use the orders in
[Lines §§2,4,5](../projective/47-lines.md) and
[StrongSporadic §5](../large/StrongSporadic.md).
For $19,20,24,25$ use (2) whenever supplied, or the
failure of (1) on the actual simple section $J$.
The corresponding four numerical multiples in Orders
§2 would suffice. A conditional input for a presentation
row is to be applied only after verification on the
literal simple table or a valid transfer for that row.

Consequently, subject to these inputs every component
of $X$ is contained in $K_1$. The end of MarkedPairs §5
and then §6 apply exactly as written. This argument
uses both singleton positions in the first case even
where $N$ was obtained via SingleSign §3 from only
one original selected component at $t$. It needs no
claim about $C_J(F)$ generating all of $J$ for an
arbitrary four at a residual index.
