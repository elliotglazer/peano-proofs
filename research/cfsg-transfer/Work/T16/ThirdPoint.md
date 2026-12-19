# Adding the original involution to a rank-two position

## 1. Result

In [T08 J §§1–2](../T08/07-Multiple.md) replace the rank
assumption $r_2(M)\ge3$ by the following:
$$
 \begin{gathered}
 r_2(M)\ge2,\qquad |\operatorname{Out}(M)|\text{ a power of two},\\
             O(C_M(s))=1\quad\text{for each involution }s.
 \end{gathered}                                                \tag{1}
$$
Here $O=O_{2'}$. Keep the maximality of the simple order,
the requirement that the largest occurring cover be simple,
and the generation in (J1). Then condition 2 in J §2
holds for the initial Sylow groups. Thus the rest of J,
with [the exclusion of blocks](../T08/08-Blocks.md), gives
the same conclusion excluding multiplicity.

This supplies J for the literal row **0**, by [Signed](Signed.md),
[Sixty §2](Sixty.md) and [Eleven §1](Eleven.md). There
the Sylow groups have rank only two. No third simple
position is required, even when the maximal multiplicity
is exactly two.

## 2. Data and two odd-core observations

Use the notation and selection of J §2 at $t$, with at
least two simple positions $M_1,M_2$. The initial
$P=P_1,Q=P_2$ there still satisfy condition 1. Indeed the
rank comparison excluding a paired support there only
needs a four in $P_i$ through each involution. In any
2-group of rank at least two, a central involution gives
such a four with a noncentral involution, and the same
conclusion holds for a central involution by taking a
commuting independent one. To see the latter, if there
were no other involution the rank would be one.

Choose fours $F\le P,E\le Q$ and use the original
involution to put
$$
                         A=F\times\langle t\rangle .
$$
In particular $A$ has rank three and commutes with $E$.
Write $H_x=C_G(x)$ and $U_x=O(H_x)$ as in J. For all
$x\in A^\#$, $e\in E^\#$ we claim
$$
               C_{U_e}(x)\le U_x,\qquad
               [C_{U_x}(e),F]\le U_e.                         \tag{2}
$$
At $x\in F^\#$ we also have $C_{U_x}(e)\le U_e$.

For the first inclusion, in $X_x=H_x/U_x$ the involution
$e$ projects into the product of one or two simple selected
components, nontrivially on each. At $t$ this is direct.
Otherwise transport $M_2$ from $t$ to $x$, since $x$
projects into $M_1$ at $t$. The comparison in J §1 gives
a single component or a full diagonal in two. The
involution $e$ belongs to the common restriction because
$e\in C_{K_t(M_2)}(x)$ and its terminal derived group
has odd index there. This last assertion follows by odd
fixed lifting onto $M_2$, which is perfect.

In any odd-core-free $X$, for an involution $v$ in such
a product one has $O(C_X(v))=1$. Its centralizer
preserves the support since the components here are
simple. The odd core fixes the one or two positions
individually. Its action on each supported component is
inner by (1), with image normal odd in the centralizer
of the corresponding coordinate, since that centralizer
itself acts there. Thus it acts trivially on each.
The common centralizer of the support has trivial odd
core: it contains all other components, its odd core
centralizes them and lies in the centralizer of the
whole layer, where normality and $O(X)=1$ give the
assertion. The common centralizer lies in $C_X(v)$,
so the odd core in question is trivial. Apply this to
$X_x$ and use that $H_x\cap H_e$ maps onto the fixed
group by odd lifting. The image of $C_{U_e}(x)$ is
normal odd there, proving the first inclusion.

In the other direction, at $e$ the group $F$ projects
into the single simple component $M_1'$ transported
from $M_1$. The element $t$ acts trivially on $M_1'$
by single transport. When $x\in F^\#$ the preceding
argument applied to $X_e$ gives $C_{U_x}(e)\le U_e$.
For general $x$ write $x=v t^i$ with $v\in F$. Then
$C_{M_1'}(\pi_e(v))$ is subnormal in
$C_{X_e}(\pi_e(x))$ by intersection. It has trivial
odd core by (1), also when $v=1$. Hence the odd core
of the last centralizer centralizes the involutions
of this subnormal subgroup, in particular $\pi_e(F)$,
by the following argument.

## 3. The odd-core centralization used in (2)

We give the general elementary argument precisely.
Let $D\triangleleft\triangleleft L$ with $O(D)=1$ and
$B=O(L)$. For an involution $u\in D$, $[B,u]\le B$.
In a subnormal chain of length $n$, each commutation
with $u$ moves one step down the chain. The $n$-fold
commutator lies in $B\cap D=1$. Since $B$ is odd,
$[B,u]=[B,u,u]$ by coprime action, so $[B,u]=1$.
This proves exactly the claim needed for $\pi_e(F)$,
without asserting centralization of arbitrary odd-order
elements of $D$. Thus the second inclusion of (2) holds
also when $v=1$ or several other components are acted on.

## 4. Completion on the group of rank three

For $x\in A^\#$ put
$$
           \theta(x)=\langle C_{U_e}(x):e\in E^\#\rangle
                                \le U_x .
$$
It is $A E$-invariant. We prove
$$
                       C_{\theta(x)}(e)\le U_e
                                  \quad(e\in E^\#).           \tag{3}
$$
For $f,f'\in F^\#$ first note that
$C_{U_f}(f')\le U_{f'}$ by generating it with its three
$E$-fixed subgroups and applying (2) in both directions
at pure points. Next
$$
                         [C_{U_x}(f),F]\le U_f .
$$
Indeed generate $C_{U_x}(f)$ by its three fixed groups
for $e\in E^\#$. Their $F$-commutators lie in $U_e$
by (2) and centralize $f$, hence lie in $U_f$.
Use normality of $U_f$ in $H_f$ to pass to the generated
group.

Put $Z=[U_x,F]$. By [WeakBalance §§1–2](../../HighRank/lifting/WeakBalance.md)
applied to $F$ on the odd group $U_x$,
$$
 C_Z(F)=\langle C_{[C_{U_x}(f),F]}(F):f\in F^\#\rangle
                  \le \bigcap_{f\in F^\#} U_f .
$$
The final inclusion uses both preceding observations.
For each $e\in E^\#$ decompose $C_Z(e)$ into its
$F$-commutator group and its $F$-fixed group. The former
lies in $U_e$ by (2), the latter by belonging to
$C_{U_f}(e)$ at any $f\in F^\#$. Therefore
$C_Z(e)\le U_e$. In particular $Z\le\theta(x)$ by
generation on $E$. Now with $B$ the group generated
by the $C_{U_e}(x,F)$ we have
$$
                         \theta(x)=Z B,\qquad
                         B\le\bigcap_{f\in F^\#}U_f .
$$
Indeed decompose each $C_{U_e}(x)$ under $F$ and use (2).
The group $Z$ is normal in $\theta(x)$. A fixed coset
modulo $Z$ has a representative fixed by $e$ in $B$
by parity of the fibre in $B$. This gives
$C_{\theta(x)}(e)=C_Z(e)C_B(e)\le U_e$, as asserted.

Finally $C_{\theta(x)}(x')$ for $x,x'\in A^\#$ is
generated by its three fixed subgroups for $e\in E^\#$.
By (3) each belongs to $C_{U_e}(x')$, proving balance.
Apply [I.11.3](../../OddOrder/11-conclusion.tex#L64)
to $A$. The resulting odd subgroup contains every
$U_f\cap U_e$, as required for condition 2 of J §2.

This construction uses one additional elementary
coordinate in the original group and subgroups of the
given finite tables. No enlargement of the ambient
simple group or new search for a proper-section witness
is involved. The rank-three application has the
bounded finite scope of I.11.3.
