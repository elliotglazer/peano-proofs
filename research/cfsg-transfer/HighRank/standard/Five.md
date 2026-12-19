# The five-letter test in degrees eight and nine

## 1. The joint result

**Theorem F5.** Let $G$ be a nonabelian finite simple group and
$L=A_m$ a standard component with $r_2(C_G(L))=1$, where
$m=8$ or $9$. Assume the catalogue condition $K_C(G)$ and the
smaller-section hypotheses recorded in §4. Then this
configuration is impossible.

The local argument before the catalogue test starts at the
following weaker hypotheses. The involution $t$ has
$$
            H=C_G(t),\quad B=O(H),\qquad
            H/B=\langle\bar t\rangle\times T,\quad
            A_m\le T\le S_m ,
$$
with $L$ normal in $H$, mapping onto the pure alternating
factor. We obtain these hypotheses from the standard
component by [Roots](Roots.md), [NonSplit](NonSplit.md) and
[SmallFusion](SmallFusion.md). In particular $[B,L]=1$ by
normality and trivial intersection. For every double
transposition $a$ in $L$ there is an interchange of $t,ta$
centralizing the alternating group on the $m-4$ spare letters
by [SmallInterchanges](SmallInterchanges.md).

Use **five** letters at both degrees. This permits a common
fixed-subgroup test and avoids any classification of sections
with an involution fixing a six-letter group. The different
sizes of the two spare sets affect the proof.

## 2. The smaller centralizer and the orientations

Write $A_S$ for the alternating group on a subset $S$.
For $|S|=5$ take
$$
  K_S=C_G(A_{S^c}),\quad I_S=O(K_S),\quad
  D_S=\langle A_S^{K_S}\rangle,\quad Y_S=K_S/I_S .
$$
Both $K_S$ are proper, because the complementary three or
four letters support a nonidentity group. The interchange
centralizing the spare letters of $a\in A_S$ is in $K_S$.
Consequently [Nine §§2–3](Nine.md) applies from (3) onward.
The image of $A_S$ is an actual normal $A_5$ in the fixed
group of $\tau=tI_S$. Modulo the odd core that fixed group
is $\langle\bar\tau\rangle\times T_5$ for $T_5=A_5$ or $S_5$
according as $T=A_m$ or $S_m$. The only extra action on the
complement is the spare three-cycle group when $m=8$, which
dies in that quotient. For $m=9$ the centralizer of the spare
$A_4$ on its four letters is trivial. In both cases
$[I_S,D_S]=1$.

The unique minimal normal subgroup of $Y_S$ is simple or
an interchanged pair. The latter case is excluded at $m=8$
by [Triangle](Triangle.md). We give the shorter argument
when $m=9$.

Suppose a pair occurs. By transitivity of $L$ this happens
on every five-set. By [Overlap §6](Overlap.md), $D_S$ is
the direct product of two copies of $A_S$, with diagonal
the original group and $t$ interchanging the factors.
Above each four-set $P$ there are two intrinsic copies of
its regular four $V_P$ of doubles. For adjacent four-sets,
match the two pairs of copies by their factors on the
union of five letters. If these matchings are consistent
around every triangle, the gluing and transfer argument
of [Overlap §§3–6](Overlap.md) gives a contradiction.
In particular the rank comparison at degree nine is
$2\lfloor9/2\rfloor-2=6>5=1+\lfloor9/2\rfloor$.

Triangles on five letters are consistent in their own
product. If a triangle on six reverses the choices,
every triangle on six does by conjugation in $L$. They
have the form $R+i,R+j,R+k$ with a common triple $R$,
where $R+i$ denotes $R\cup\{i\}$. Parity can be corrected
on $R$. Fix $R=\{1,2,3\}$ and use the six indices $i$
outside it. Choose one sign at the first index and
opposite to its matches at all the others. Reversal
makes the six positive copies $V_i^+$ pairwise
unmatched. They commute by the direct products on five
letters. The choices are unique up to simultaneous
reversal. Hence $A_R\times A_{R^c}$ preserves them by
generation by elements of odd order.

For distinct $i,j$ outside $R$, the element $a=(1\,2)(i\,j)$
reverses the choices. Indeed the stabilizer of a four-set
acts on its two copies by at most the common sign of the
permutations on that set and its complement. If the
action were trivial then transport by $L$ would orient
all the copies equivariantly. By edge transitivity their
signs would be matched on every edge or unmatched on every
edge. The latter violates a triangle on five letters and
the former violates one on six. Therefore $a$ exchanges
the copies on $R+k$ for $k\ne i,j$. This proves the assertion
by uniqueness up to reversal.

Identify each regular four with the additive group of
$\mathbf F_4$, giving $(1\,2)(3\,i)$ label $1$ and letting
$(1\,2\,3)$ act by multiplication by a primitive scalar.
Use projection of the diagonal to give the positive
copies these same labels. Then
$$
             W=\langle V_i^+:i\in R^c\rangle
$$
is an elementary abelian quotient of $\mathbf F_4^6$.
Its kernel is an $\mathbf F_4$-subspace invariant under
permutation by $A_{R^c}$. No kernel vector of support one
or two is nonzero by independence in each pair of factors.
In any nonconstant list of six entries of four possible
values there is a pair of unequal entries disjoint from
a pair of equal entries. For a value of multiplicity at
least three reserve two and use a third against a different
entry. Otherwise reserve any repeated pair and the remaining
four cannot all be equal. Subtract the word obtained by
the two swaps. This rules out any nonconstant kernel
vector. Thus $\dim_{\mathbf F_2}W\ge10$.

Now $v=ta$ normalizes $W$ and acts nontrivially since $t$
exchanges the copies and the resulting action exchanges
the distinct positive groups at $i,j$. Hence $v\notin W$.
The fixed space of $v$ has binary dimension at least five
by $(v-1)^2=0$. This puts an elementary group of rank at
least six in $C_G(v)$, though $v$ is conjugate to $t$.
The latter centralizer has rank at most five by projection
through the odd kernel, since an elementary permutation
group on nine letters has rank at most four. For this
bound each orbit of length $2^b$ contributes at most
$b$ dimensions, using regularity of the induced action.
This is the required contradiction.

## 3. The remaining sporadic check

We now have a nonabelian simple normal subgroup $J$ of $Y_S$
containing the indicated $A=A_5$, with $Y_S$ acting
faithfully on $J$. The automorphism $\tau$ has order two,
and $C_J(\tau)$ satisfies [Nine (2)](Nine.md) with $9$
replaced by $5$. There is an interchange of $\tau,\tau a$
induced by $Y_S$ for each involution $a\in A$. In fact
all the interchanges centralizing the complementary
$m-4$ letters of §1 are available in $K_S$.

By [FiveLetters §1](../balance/FiveLetters.md) the
sporadic tests leave only the inner class in $M_{12}$
with
$$
          C_J(\tau)=\langle\tau\rangle\times S_5 .
$$
It follows that $T=S_m$. Indeed the group in the display
has trivial odd core, so injects into the fixed quotient
of §2 by normality, and its order already exhausts the
symmetric possibility. Modulo the central line the two
identifications of $S_5$ agree up to automorphism. Every
such automorphism preserves transpositions by their
centralizer order. A change of sign of their lifts will
be immaterial.

Take a transposition $p$ in the displayed $S_5$. The
class check of [MixedFour §2](../balance/MixedFour.md)
gives $\tau,p,\tau p$ all $J$-conjugate. Lift their
four-group through $I_S$ to a four containing $t$. It
lies in $C_{K_S}(t)$, and its other two involutions
project to a single transposition on the original $m$
letters, one for each central coordinate. Indeed at
$m=8$ the extra group of order three on the complementary
letters has no involution, and at $m=9$ there is no extra
group. The three lifted involutions are $K_S$-conjugate
by adjustment through the odd kernel on each involution.
This violates [MixedFour §1](../balance/MixedFour.md),
which applies at both $m=8$ and $m=9$.

## 4. Dependencies and strength

For the other catalogue entries use the following results.
All employ the actual fixed $A$ and the hypotheses just
obtained.

* [FiveAmbient §11](../outer/FiveAmbient.md) excludes
  alternating entries, including the exceptional
  automorphisms in degree six.
* [AlternatingTest §6](../outer/AlternatingTest.md)
  treats the exceptional Lie entries.
* [FiveClassical](../outer/FiveClassical.md) reduces the
  classical entries to six possibilities. The two small
  projective lines and the four ternary cases require
  the actual interchanges in $G$. Use
  [FiveAmbient §§1–10](../outer/FiveAmbient.md) at $m=8$
  and the changes there in §12 at $m=9$.

In this last step the complementary alternating subgroup
on the spare letters really is centralized pointwise.
Having a conjugacy solely in $\operatorname{Aut}(J)$ would
lose that information. In degree nine the rank-four
permutation positions on eight letters acquire one
additional fixed point. An orbit of length eight already
uses eight letters and contributes just three dimensions.
Thus the normalizer bounds $24,12,72$ for four pairs,
one regular four with two pairs, and two regular fours
remain unchanged. The natural spare $A_5$ after a change
of position contains the preserved $A_4$ on four letters.
All its three-cycles are therefore natural three-cycles,
since they are conjugate inside this $A_5$. Their connected
supports give exactly five letters. This checks the two
changes affecting the two-position construction.

The smaller-section hypotheses in the theorem comprise
the corresponding automorphism and fixed-group results
of those papers with their stated source assumptions,
and the sporadic table and power data of
[FiveLetters](../balance/FiveLetters.md) and
[MixedFour](../balance/MixedFour.md), or proved replacements
for their tests. Only proper sections are used. The
separate local $M_{12}$ example demonstrates why the
ambient four-group test cannot be deleted merely on
the strength of the five-letter orders. The orientation
argument uses at most six four-groups and the linear
kernel of a map on a binary space of dimension twelve.
No search on groups of unbounded degree and no
classification of six-letter automorphism fixed groups
is needed here.
