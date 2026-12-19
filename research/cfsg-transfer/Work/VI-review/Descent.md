# Part VI, Chapters 17–26. The marked centralizer and the two descents

## Scope and finding

I read the [integrated text](../../Abelian/abelian-sylow.tex#L26-L35) at
`381ed33ddafde66a22efba2ce460897e4464b24b`. I found no mathematical
correction needed in these ten chapters on their stated hypotheses.
The main conclusion is [Theorem 26.2](../T02/05-orbit.tex#L141-L159).
It returns to the original simple table and the original marked
projective subgroup, with $q=3^f$, $f$ odd and at least three, and
trivial field image. The order, action, signed column, centralizers
and multiplication law of Chapters 20–22 then apply to that table.
Together they supply [Definition 27.1](../T03/01-thompson.tex#L16-L54).

I checked both uses of a smaller marked table, including the case
where the smaller simple group sees less of the field than the
centralizer of the field subgroup. I also checked the dependence
on the earlier character theory, the exceptional pair $(27,3)$,
and the arithmetic in the two product counts and the final matrix
argument. This is a mathematical reading using the preceding
theorems. The existence of the indexed group, the exponent selection
and the isomorphism to the model are separate arguments in Chapters
27–31.

| Chapter | Reviewed source | Git blob |
|---|---|---|
| 17 | [Rotation](../T01/01-rotation.tex) | `5e244e545f0f8fa8d02a106e68e7ada71001c756` |
| 18 | [Defining prime](../T01/02-characteristic.tex) | `2daeb5a75f20c6c91fe4ea6eede20fc0507492c8` |
| 19 | [Split torus](../T02/01-torus.tex) | `afb3ee32d0768cee3e066a1d54798a3aba51ef23` |
| 20 | [Index](../T01/03-order.tex) | `da36428c40dbab250db0d3a552bd46fe7932e30d` |
| 21 | [Action](../T01/04-action.tex) | `c880ac1f822649dfa1242e1a6d6773ee781d81f8` |
| 22 | [Three-group law](../T01/05-law.tex) | `00a5ecdfffd97cd73585f43ff921c4a91702607f` |
| 23 | [Fixed subgroups](../T02/02-subfield.tex) | `078573cfa4cdaf8434cca252d9e176cd4fd7230c` |
| 24 | [Translation normalizers](../T02/03-normalizers.tex) | `a68238babdeee6de3a281f763cb6839dd67e8a44` |
| 25 | [Fusion](../T02/04-fusion.tex) | `1e4f5db7b9d22f6f613189d58b44e57c62afa24a` |
| 26 | [Ordered pairs](../T02/05-orbit.tex) | `b373b86072e42d09940d917f3c787a74af80d0b4` |

The [Part VI manifest](../../Abelian/SHA256SUMS) has SHA-256
`8224a02b8be30928088ed4ab67e3f05ecffa13c3025217b3bc544a5dc8bd2cbb`.
I compared LF text to the Git tree and the corresponding entries in
each paper's manifest. The earlier texts checked this way were
OddOrder 1–4 and 11, Embedding 2 and 12, RankTwo 1 and 8,
FinalRank 2, Abelian 1–2 and 11–14, and the input to Chapter 27.
The [source index](../../Abelian/INPUTS.md#L58-L94) lists the
cited editions. The comparisons here use their copies in the
reviewed tree.

## Entry and order of implications

The starting point is the actual centralizer in
[VI.1.3](../../Abelian/01-reduction.tex#L103-L115),
$H_t=\langle t\rangle\times (L_t\rtimes\Gamma)$ with
$L_t\simeq\operatorname{PSL}_2(q)$, $q=p^f>5$, $q\equiv3,5\bmod8$
and $\Gamma$ a group of field automorphisms of order $g\mid f$.
It is also legitimate to start afresh with this marking on any
nonabelian simple table. No conclusion about an almost simple quotient
alone would justify the entry. The field degree is odd because an
odd square is $1\bmod8$. With $\epsilon=q\bmod4$ represented by
$\pm1$ we have
$$
d=(q-\epsilon)/4,\qquad n=(q+\epsilon)/2=2d+\epsilon,\qquad
m=qn,\qquad r=[G:H_t],\qquad |G|=grq(q^2-1).
$$
Both $d,n$ are odd, coprime and prime to $p$. At $q>5$, $d>1$.

* Chapters 17–19 allow all $g$. Chapter 18 descends to force the
  characteristic, and Chapter 19 proves the split Hall and normalizer
  assertions before the order argument.
* Chapters 20–22 assume $g=1$. They do not depend on exclusion of
  field automorphisms in larger tables.
* Chapters 23–26 minimize among marked sections with $g>1$ at
  characteristic three. They may apply Chapters 20–21 to a smaller
  simple section once its own field group is trivial. They never
  assume that such a section is the Ree model. The contradiction
  eliminates every bad marking on the original table.
* The exceptional centralizer at five used in Chapter 18 needs
  [VI.14.1](../../Abelian/14-five.tex#L21-L30) only. Neither the
  modular realization nor the Janko witness in Chapters 15–16 enters
  this descent. There is no direct use of Part V in Chapters 17–26.

## 17. The rotation and the descent to a fixed group

**Local hypotheses.** The computations with tori use
[III.8.1](../../RankTwo/08-four-recognition.tex#L23-L44) and
[III.8.3](../../RankTwo/08-four-recognition.tex#L148-L158).
The inner Sylow four is the product of the involution in the even
torus and a reflection. The single class and abelian Sylow fusion
give a three-cycle in its normalizer. Perfectness of $G$ supplies
the remaining hypothesis of [VI.2.1](../../Abelian/02-eight.tex#L10-L15)
for the eight $P$ of $H_t$. For the
[seven-point argument](../../Abelian/02-eight.tex#L161-L191),
[III.1.18](../../RankTwo/01-isolation.tex#L903-L909) moves $t$
into a different point of $P$. Its normalizer acts with odd order
dividing 21, contains a three-cycle fixing $t$, and must therefore
have order 21. In particular both points and planes are transitive.
One need not apply the reduction theorem again on a new section.
Simplicity of the inner projective group at $q\ge5$ also follows
from its primitive faithful action, soluble stabilizer and perfectness
by the two translation groups.

**Lemma 17.1.** For $F\le P$ of order four the rotation has a unique
invariant plane and a unique fixed point $u$ outside it. The order
twelve normalizer of $P\cap L_u$ in $L_u$ has an actual element $\mu$
of order three inducing the rotation, so $F=P\cap L_u$. Every
two-subgroup through $F$ centralizes it, hence the action of $N_G(F)$
on $F$ has odd order and is exactly the three-cycle group.
[VI.11.1](../../Abelian/11-columns.tex#L37-L91) gives the same pure
field factor $R$ of $C_G(P)$ at all seven points, centralized by
$N_G(P)$, and the same cyclic $W=[P,C_G(F)]$ of order $d$ at the
three points of $F$. Thus $\mu$ normalizes $W$. In the prime-field
coordinates a generator of the subgroup of $R$ of prime order $b$
acts by exponent $\pm p^{f/b}$. For $a=p^{f/b}\ge3$ and $b\ge3$
we have $(a^b-1)/4>a+1$, so this action is faithful. I checked
the divisibility $g\mid r$ in VI.11.1 separately. Agreement of the
field maps on intersections gives the value $\gamma_t(h)^r$ on $H_t$
by the telescoping coset product. The homomorphism is proved there
by reindexing and is trivial by perfectness. This use of the
construction from I.2.18 requires no Sylow hypothesis on $H_t$.

**Lemma 17.2 and Proposition 17.3.** In the auxiliary group with
trivial odd core every nontrivial normal subgroup meets the designated
Sylow subgroup by Sylow conjugacy, then contains it by transitivity.
An abelian minimal normal subgroup is the Sylow subgroup itself.
In the other case the [direct product argument](../../Abelian/02-eight.tex#L107-L118)
gives only one simple factor. Each such factor uses at least a four
by [I.11.1](../../OddOrder/11-conclusion.tex#L9) and
[I.2.19](../../OddOrder/02-solvable.tex#L941-L945).

For $B\le R$ of prime order $b$, put $q_0=p^{f/b}$ and $D=C_G(B)$.
A normalizer of $B$ preserves $D$ and may be adjusted by $D$ to
normalize $P$, hence centralizes $B$. In a marked inner group the
determinant-one representatives of $B$-fixed projectivities are
fixed literally, since any signs define a homomorphism $B\to C_2$.
This gives the full $\operatorname{PSL}_2(q_0)$ and leaves kernel
$B$ on restricting the field group. For $q_0\ge5$ the odd core of
each $C_D(i)$ centralizes the simple subfield factor and equals $B$
by III.8.3. For $q_0=3$ we have $f=g=b$ and the subfield group is
$A_4$ with trivial odd core. The three point centralizers in $O(D)$
are contained in $B$, giving $O(D)=B$ by the generation assertion of
[I.2.16](../../OddOrder/02-solvable.tex#L748-L762) on that odd group.

Every involution modulo the central odd $B$ has exactly one involution
lift. Existence follows by taking an odd power and uniqueness by
squaring the product with a member of $B$. Thus the involution count
$r_0$ below is the fixed count above, congruent to $r$ modulo $b$.
In $\bar D=D/B$ the order-21 action persists. For $q_0\ge5$ the
intersection with the four in the simple subfield factor precludes
a normal eight. The resulting simple normal $K$ contains that four,
hence the entire inner factor by normality. Its field group is
$\Gamma_0=K\cap\bar R$. Applying the local eight argument in $K$
gives conjugacy of its involutions, so
$\bar D=K C_{\bar D}(\bar t)$ and $\bar D/K\simeq\bar R/\Gamma_0$.
All involutions of $\bar D$ lie in $K$ by odd index. For $q_0>5$
the element $\bar\mu$ belongs to the subfield factor at $\bar u$,
and the new odd torus is the embedded $C_W(B)$. This verifies the
marked restriction of the rotation used in the second descent of
Chapter 18.

**Proposition 17.4.** If the action of $\mu$ is outside the image
of $R$, a faithful character of $W$ provides three inverse pairs
in distinct $R$-orbits of length $g$. The automorphisms commute,
and the generated group is odd, excluding inversion of a faithful
character. For $g=1$ only the cycled inverse pairs are needed.
I checked the following computations with the bracket linear in
the first argument.

1. Write $D_1=\langle a\rangle W$ for the even torus in $L=L_t$.
   Every nonidentity element of $D_1$ determines the torus. At $a$
   this uses the unique cyclic subgroup of order $2d>2$ in its
   dihedral centralizer. Consequently $\operatorname{Ind}_{D_1}^L(\eta-1)$
   is supported on the nonidentity torus conjugates with value
   $\eta+\bar\eta-2$ there, and has squared norm $6/2=3$. Its pairing
   with $\mathrm{St}+\epsilon 1$ is $-2\epsilon$. Thus the displayed
   signed sum has norm squared $2+3-4=1$ and degree $q+\epsilon>0$.
   The two extensions agree on odd inputs and are opposite on even
   inputs. Induction to $Y$ gives six distinct irreducibles by
   restriction and the full $R$-orbits.
2. For $B_j$ the inducing function is supported on $tu$ with $u$
   odd in $Y$. The involution power forces any transporter back to
   this section to centralize $t$. This gives isometry, the Gram
   matrix $4I_3$ and exactly four signed positions per degree-zero
   row. Reduction of the two $t$-eigenspace pairings modulo two
   replaces the sum of extensions by their difference. Its pairing
   on $L$ is
   $$
   \frac{2\epsilon}{4d}\sum_{w\in W}
       (\sigma_j(w)+\bar\sigma_j(w))\overline{\chi(aw)}
      =\epsilon[\sigma_j,w\mapsto\chi(aw)]_W .
   $$
   Here $[L:C_L(a)]$ counts the possible involution powers and
   inversion of $W$ fixes $a$. The eigenspaces of $a$ give the
   multiplicity modulo two on $W$. Conjugation by $\mu$ equalizes
   these multiplicities, so all three rows use the same four
   positions. The projection onto the degree line has diagonal
   $1/4$ and degrees are positive, forcing equality. Orthogonality
   gives the three pairs through a point or their complements.
   The same one-dimensional kernel gives equality of the ordinary
   values on every odd element.
3. For [IV.2.4](../../FinalRank/02-projections.tex#L211-L230),
   the sum of twelve local idempotents has coefficient factor
   $4g(q+\epsilon)/|H_t|=1/(qd)$, an odd denominator. It vanishes
   outside odd elements of $L$. Transport is well defined by
   centrality. At a commuting pair the field labels agree, the
   zero-label odd elements lie in $W$, and on $W$ the sum of the
   three full orbits is invariant under the rotation. This gives
   actual equality of the required coefficients. The global
   projection fixes each $B_j$. By projected restriction
   $p_\chi(u)=\chi(tu)$ on odd $u$, extended by zero, lies in the
   span of the three averages $(A_{j,+}+A_{j,-})/2$. Their squared
   norms are $1/2$. The pairing has a factor two, so the three signs
   in the relevant column are exactly the coefficients. Distinct
   cycled triples at $g=1$ give orthogonal spans with nonzero values
   at the identity, hence disjoint positions.
4. For the class square, [VI.11](../../Abelian/11-columns.tex#L317-L348)
   counts $2a_L(u)$ on $tu$ at zero field label, zero otherwise.
   Each of $2g$ rows on $L$ contributes $4/(q+\epsilon)$ times
   $m^2/|L|$. The signed square sum on $G$ is
   $\delta(9+1-1-1)g^2(q+\epsilon)^2$. Equating the two sides gives
   $$
   \frac{r^2}{2gr|L|}\frac{8\delta g^2(q+\epsilon)^2}{b_*}
       =\frac{2m^2}{g|L|}\frac{8g}{q+\epsilon}.
   $$
   Hence $\delta=1$, $b_*=gr(q+\epsilon)/q^2$ and $q^2\mid gr$.

**Lemmas 17.5–17.6.** At a prime-order $w\in W$ fixed by $\mu$,
with $C_R(w)=1$, any correcting inner element in a point centralizer
acts on the torus by the identity or inversion. Odd field action
cannot invert $w$. Thus $A=C_G(w)$ has $C_A(i)=FW$ for $i\in F^\#$,
$F$ Sylow, and $O(A)\le W$ by I.2.16. After odd lifting the
centralizers in $A/O(A)$ are abelian. A normal four has normal
centralizer with characteristic odd part, forcing that part to
vanish. The induced three-cycle then gives $A_4$. Otherwise
[III.8.10](../../RankTwo/08-four-recognition.tex#L646-L654) applies
to the normal simple subgroup with Sylow four. Its dihedral
involution centralizer is abelian only at order four, forcing
parameter five. Its centralizer in the quotient is normal of odd
order and the possible outer group has order dividing two. This
gives $A_5$, again forcing $O(A)=W$. Sylow adjustment reduces the
normalizer of $\langle w\rangle$ to $A N_G(F)$ with image of order
$2g$ on the line.

At $g=1$, if $3\mid d$, let $T_3$ be the cyclic three-part of $W$
of order $3^c$ and $x$ its element of order three up to inversion.
Then $\mu$ fixes $x$. The last quotient has three-part three,
so $S=T_3\langle\mu\rangle$ is Sylow in $C_G(x)$. Also $x$ and
$\mu$ are conjugate, by the single semisimple class of order three
in conjugate inner groups. For $c>1$ an exponent $a$ of order
dividing three modulo $3^c$ satisfies $a\equiv1\bmod 3^{c-1}$,
because $a^2+a+1$ has valuation one at $a\equiv1\bmod3$.
Consequently $1+a+a^2\equiv3\bmod 3^c$. The elements killed by
cubing are exactly $E=\langle x,\mu\rangle$ also at $c=1$.

If $S$ is nonabelian, its transvections on $E$ and those of a
Sylow subgroup of $C_G(\mu)$ through $E$ have distinct fixed lines.
Powers give the opposite elementary matrices of
[VI.12](../../Abelian/12-short.tex#L99-L139), generating an
element of order four. No section has such an element. If $S$ is
abelian and $c>1$, the order-three line of $S^3$ is characteristic,
so the normalizer calculation makes $S$ Sylow in $G$ by normalizer
growth. Abelian Sylow fusion now forbids $x\sim\mu$. For $c=1$
any growth would give a transvection, since the centralizer has
three-part at most nine. Its unique fixed line would be invariant
under $u$, hence an axis. But the centralizer at either axis has
three-part nine. Thus $E$ is Sylow and its normalizer image in
$\operatorname{GL}_2(3)$ is an elementary abelian two-group. It
commutes with the two distinct signs of $u$ and cannot fuse the axes.

**Proposition 17.7.** Here $3\nmid d$. Put $h=q$ at $p=3$ and $h=n$
otherwise. In either case $3\mid h$, $(h,d)=1$ and $h^2\equiv1\bmod d$.
The local calculation gives $|C_{H_u}(\mu)|=2hg$, hence a Sylow
subgroup $\langle u\rangle$ of $C_G(\mu)$ and odd normal complement
$N$ with $|C_N(u)|=hg$. For a hypothetical fixed $w$ as above of
prime order $\ell$, the image of $\mu$ in $A/W$ has centralizer
of order three, yielding $C_N(w)=C_W(\mu)\times\langle\mu\rangle$.
Faithfulness on $\langle w\rangle$ implies $\ell\nmid g$. The
cyclic Sylow $\ell$-subgroup $V_\ell$ of $C_W(\mu)$ is Sylow in
$N$ by the normalizer calculation and $\ell\ne3$.

Set $J=O_{\ell'}(N)$. In the soluble $N/J$ the Fitting subgroup is
an $\ell$-group, contained in and centralized by the cyclic Sylow
image of $V_\ell$. [I.2.9](../../OddOrder/02-solvable.tex#L362)
forces equality. The resulting quotient by this Sylow group acts
faithfully on its line of order $\ell$, since automorphisms of a
cyclic $\ell$-group fixing this line pointwise form an $\ell$-group.
Sylow adjustment in $JV_\ell$ gives index dividing $g$ from the action
on $w$, and the image of $R\le C_N(u)$ attains $g$. As $u$ inverts
$V_\ell$, the image of $C_N(u)$ misses the Sylow image off one.
This proves $|C_J(u)|=h$ even when $g$ and $h$ have common primes.
The image of $\mu$ centralizes the Sylow image and has order
dividing three, so $\mu\in J$. For $\pi$ the primes of $h$,
$|C_J(w)|_\pi=|C_J(u,w)|_\pi=3$.

On every characteristic elementary layer of $J$ at a prime in
$\pi$, $w-w^{-1}$ interchanges the $u$ signs invertibly on the
moved summand. Its order as an additive group is one modulo $\ell$.
All fixed orders lift by [I.2.13](../../OddOrder/02-solvable.tex#L555-L568)
because $J$ is odd and $\ell'$ and the acting group is dihedral of
order $2\ell$. Thus $1\equiv[J:C_J(w)]_\pi=(h/3)^2\bmod\ell$,
forcing $\ell\mid8$. The removal of the $\ell$-part before this
step is essential.

## 18. The defining prime and the exceptional field pair

**Lemma 18.1.** Assume all five listed conditions. Each of the six
translation groups is determined by its letter $i\in F^\#$ and
one of the two rational eigenlines of $W$. The two other letters
invert that group. The commuting $u,\mu$ act regularly on the six
groups, as $u$ swaps signs and $\mu$ cycles the three letters.
The scalar group of order $(q-1)/4$ cannot lie in a proper subfield
when $f>1$ since such a field has size at most $p^{f/3}$, with
$p\ge5$. This proves irreducibility, immediate also at $f=1$.

For a vertex $U$ the semilinear action $a\mapsto c a^\alpha$ fixes
all parameters only when $c=\alpha=1$, where $1$ on the automorphism
denotes identity. The two-part of $C_G(U)$ is two, giving the odd
complement $K_U$ with central $U$ and $C_{K_U}(i)=U$. By coprime
lifting $i$ inverts $K_U/U$. For another letter $j$, the fixed
group $C_{K_U}(j)$ embeds in this quotient. It is abelian, inverted
by $i$, and lies in $L_j$ since its odd image in $H_j/L_j$ would
be both fixed and inverted. A nontrivial $p$-element forces the
group into a translation group at a $W$-fixed point, hence gives
that entire vertex by irreducibility. A group with no such element
would lie in a torus with eigenlines fixed by odd $W$, so in the
torus of $W$, centralized by $i$. Thus the only nontrivial options
are neighboring vertices. Conversely commuting vertices are in
the odd complement because it has index two.

Generation by the three point centralizers of $F$ on $K_U$ gives
$K_U=U$ in the isolated case. Sylow adjustment of $i$ would make
$|N_G(U)|_p=q$ since $p\nmid g$, contradicting $q^2\mid gr$ by
normalizer growth. A matching invariant under the regular six-cycle
would match opposite vertices, which do not commute. This leaves
degree two. For an unlike-sign cycle the product of an adjacent pair
is normal in both odd complements, since both quotients by the
respective vertex are abelian. The other letter's two opposite
vertices therefore normalize this product and generate its full
projective group. Together with $F$ they supply $u$, which would
normalize the product's fixed group at $i$ while moving it.

In the remaining triangle the three distinct $F$ signs give an
elementary abelian product of order $q^3$. At each nonidentity
$x$ of one positive vertex the centralizer has two-part two and
its odd complement is $F$-invariant and contains the product.
Each inner point centralizer there is in a Borel group because two
distinct translation groups generate the projective group. Both
the Borel order $q(q-1)/2$ and the outer part dividing $g$ are
prime to three. The **order formula** of I.2.16 thus gives
$3\nmid |C_G(x)|$. The orbit product of one nonidentity translation
under $\mu$ is a nonidentity $p$-element in $N=O(C_G(\mu))$.
The four generated by $u$ and a torus inverter in $L_u$ acts on
this odd group. The order formula supplies a $p$-element there
commuting with an involution. It is conjugate into the chosen
vertex since $p\nmid g$. Its centralization by $\mu$ contradicts
the three-part computation.

**Theorem 18.2.** At $p\ne3$ and $g=1$, Lemma 17.6 and Proposition
17.7 give $3\nmid d$ and $d\equiv1\bmod3$. Since $3\mid n$,
$d\equiv\epsilon\bmod3$ and $\epsilon=1$. The free rotation
and Proposition 17.4 give $q^2\mid r$, completing the hypotheses
of Lemma 18.1. For a least remaining marked simple section and
$b\mid g$ prime, $q_0\ge5$. If $q_0>5$, the simple $K$ in
Proposition 17.3 has order at most $|D|/b<|G|$ and is a smaller
counterexample regardless of $|\Gamma_0|$. Thus $p=5$, $f=g=b$.
The fixed count at five gives $b\mid1463=7\cdot11\cdot19$.
Hence $(g,3p)=1$ and $b\nmid d$ since $5^b\equiv5\bmod b$.
Also $\epsilon=1$, $3\mid n$ and $3\nmid d$. The faithful field
action of prime order coprime to $d$ must be faithful on some
prime-order subgroup of $W$. Proposition 17.7 excludes a fixed
point there, so the nontrivial action of $\mu$ has different
prime order from the field action. Proposition 17.4 and the
same six-vertex obstruction finish the contradiction.

**Corollary 18.3.** Now $q=3^f$. At $g=1$ the rotation is free.
At $g>1$ and $f>b$ the smaller field has size at least 27 and
the restricted rotation stays nontrivial by induction on the
order of the marked section. At $f=b$ the congruence
$3^b+1\equiv4\bmod b$ permits the same faithful prime-order
subgroup test. Proposition 17.7 allowed $3\mid g$. If the
nontrivial rotation lies in the field image it has to come from
the order-three subgroup $B$. At $f>3$ this contradicts the
nontrivial restriction to $C_W(B)$. At $f=g=3$ we have $d=7$
and the two subgroups of order three in the automorphism group
coincide. The conclusion $q^2\mid gr$ is used only outside this
exception.

**Proposition 18.4 and Lemma 18.5.** When $g=1$, no product of
the free rotation and inversion fixes any $w\in W^\#$ except the
identity action. Thus the normalizer of $F$ in $C_G(w)$ centralizes
$F$ and I.2.19 gives an odd complement. Its three point fixed
groups all equal $W$, giving $C_G(w)=FW$. The normalizer of any
nontrivial subgroup of $W$ preserves the unique Sylow four of
$FW$ and conversely $N_G(F)$ preserves every such subgroup.
Since $|N_G(F)|=24d$ with $(24,d)=1$, Sylow growth proves the
Hall assertion. For arbitrary $g$, an inverter of an inner
three-element would give an inverter in a Sylow two-subgroup
of its line normalizer through the corresponding involution $i$.
This forces an inner action in $H_i$, impossible since $-1$ is
a nonsquare. For $\ell\mid n$ with $\ell\nmid g$, choose a
$u$-invariant Sylow $\ell$-subgroup of $N$ by
[I.2.14](../../OddOrder/02-solvable.tex#L599-L612). The action
is coprime and $|C_N(u)|=qg$, so $u$ inverts it. Sylow conjugacy
gives reality of every such $\ell$-element centralizing $\mu$.

## 19. The split torus

**Hypotheses.** For $q=3^f$ we have $n=(q-1)/2$ and $d=(q+1)/4$.
Every prime of $n$ exceeds five by odd $f$ and $\operatorname{ord}_5(3)=4$.
The line $A_t$ of order $\ell$ in $V$ meets
[VI.12's prime condition](../../Abelian/12-short.tex#L3-L14)
exactly when $\Gamma$ is faithful on it. Indeed the order of three
modulo $\ell$ divides odd $f$, so a field power cannot induce
inversion. A nontrivial kernel would contain a subgroup of prime
order $b$ acting by a generator with power $3^{f/b}$. In this
first case $\ell\nmid g$. The four is $F=\langle t,s\rangle$
with $s$ the prime-field interchange. Chapter 19 uses $u$ for
the point **outside** $F$ from Lemma 17.1. The third point called
$u$ in Chapter 12 is $ts$ here.

**Lemma 19.2.** The [three lists and triangle](../../Abelian/12-short.tex#L31-L151)
give perfect matchings and a triangle through the chosen line if
there is any edge. In the notation of Chapter 19,
$E=\Omega Z(R_*)$, $|R_*|=\ell^{3a}$, $K=C_G(E)$ is odd and
$J=N_G(E)$ contains a cycle of the axes normalizing $F$.
The $WP$ action on the $2d$ lines at $t$ is already transitive,
so the stabilizer has order four and equals $F$. Uniqueness of
neighbors identifies the full stabilizer in $C_G(F)$ with $C_J(F)$
of order $4g$. Thus $J\cap W=1$ and $|N_J(F)|=12g$. Modulo $W$
the projection to $\langle u\rangle$ kills $F$ and has domain
modulo $F$ of odd order. Comparing orders gives the actual direct
product $(F\rtimes\langle c\rangle)\times R'$ mapping to
$(F\rtimes\langle\mu\rangle)\times R$. In particular the lift $c$
has order three. It is conjugate to $\mu$ by Sylow conjugacy over
the $3'$-group $W$.

The scalars of $R'$ on the three lines agree by commutation with
$c$. Hence $KR'$ is odd normal in $J$ and $R'\le O=O(J)$.
The local normalizers bound $|C_J(i)|$ by divisibility by $4ng$.
Use I.2.14 in $O$ to extend $R'_3$ to an $F$-invariant Sylow
three-subgroup. All three fixed groups equal $R'_3$ by that bound,
so $|O|_3=g_3$ by I.2.16. In $J/O$,
[I.2.17](../../OddOrder/02-solvable.tex#L848-L858) applies to
the two-groups modulo an odd kernel. All point centralizer orders
divide $4n$ since $R'$ lies in their kernels, and
$N_{\bar J}(\bar F)=\bar F\rtimes\langle\bar c\rangle$ since
$O\cap N_J(F)$ centralizes $F$ and equals $R'$.

I checked nonreality even when $3\mid g$. A conjugation inverting
$\bar c$ lifts, after adjustment over $O$, to
$c\sim c^{-1}\gamma$ with $\gamma\in R'_3$, $\gamma^3=1$,
since $R'_3\times\langle c\rangle$ is Sylow in the preimage
of $\langle\bar c\rangle$. For $\gamma=1$ use Lemma 18.5.
Otherwise the two lifts of the abelian order-nine image over
$W$ are Sylow, and conjugacy matches the generators individually.
Write the resulting pair as $\mu,\gamma_0$ with $\gamma_0\in R$.
In $L_u$, $\mu$ is in the subfield group over $k=\mathbb F_{3^{f/3}}$,
so may be taken to be a translation over $k$ by conjugating within
that group. The trace for the degree-three extension is nonzero by
the root bound, even though it kills $k$. Its kernel is
$\operatorname{im}(\gamma_0-1)$ by dimension. Conjugation by a
translation then removes the translation part of $\mu^{-1}\gamma_0$.
This would conjugate $\mu$ to $\gamma_0$, whereas their centralizers
have two-parts two and eight. This argument also works over the
bottom field of size three.

If $\bar F$ is not normal, Lemma 17.2 gives a simple normal subgroup
containing it. Its four-normalizer strictly contains $\bar F$ by
I.2.19, hence is the full order-twelve normalizer and contains
$\bar c$. III.8.10 gives $\operatorname{PSL}_2(v)$, where nonreality
of $\bar c$ forces $v=3^e$, odd $e\ge3$. Its involution centralizer
would force $(3^e+1)/4>1$ to divide $n$. At each prime divisor the
order of three would be both even and a divisor of $f$. Thus
$\bar J=A_4$. The $F$-invariant Sylow extension of $R_*$ in $O$
has each point fixed group of order at most $\ell^a$. I.2.16
bounds its order by $\ell^{3a}$. Hence $R_*$ is Sylow in $J$ and
in $G$ by the characteristic subgroup $E$ and normalizer growth.

A nonidentity $z\in C_E(c)$ results from the three independent
axes. It is real by Lemma 18.5. Since $z\in Z(R_*)$, an inverter
can be corrected inside $C_G(z)$ to normalize $R_*$, hence $E$.
But the image of $N_J(\langle z\rangle)$ contains $\bar c$ and
is either of order three or all of $A_4$, with odd kernel.
Neither permits a quotient of order two, which the cyclic action
containing inversion would imply. This excludes edges and
[VI.12.5](../../Abelian/12-short.tex#L208-L221) gives the Sylow
and index conclusions.

**Lemma 19.3.** In $C_G(A_t)$ the odd complement $D$ has
$C_D(t)=V$ and $C_D(F)=1$. For $j=s,ts$ the group $C_D(j)$ is
inverted by $t$ and lies in $L_j$. A prime-order element $x$ in
it cannot have order three by nonreality. For a prime of $d$ move
$x$ into $W$. The point centralizers in $Y=C_G(x)$ now have the
form $F\times(W\rtimes C_R(x))$. In particular $F$ is central
in each, though the whole centralizer need not be abelian.
An $F$-invariant Sylow $\ell$-subgroup of $O(Y)$ vanishes by
I.2.14 and I.2.16. If the normalizer induces the identity use
I.2.19. Otherwise the quotient by the odd core has order twelve
or sixty by the Sylow four argument. Centrality of the four in
the dihedral centralizer suffices to force order four there.
Either way $Y$ is $\ell'$, contradicting the transported $A_t$.

At a prime of $n$, a Sylow $\ell$-subgroup of the inner torus
centralizing $x$ is Sylow in $G$ by Lemma 19.2. In the normal odd
complement of $C_G(x)$ it is centralized by $j$. The group $A_t$
is $j$-invariant in this complement. An invariant Sylow extension
is conjugate to the inner one by a $j$-fixed member, giving
centralization of $A_t$ in contradiction to inversion. Thus
$C_D(j)=1$ in both positions, $D=V$ by I.2.16, and uniqueness
of $t$ in the centralizer puts the normalizer in $H_t$.

**Lemma 19.4.** For the Möbius product
$D=\prod_{a\mid f}(3^a-1)^{\mu_0(f/a)}$, dropping denominators
in the product of $1-3^{-a}$ factors gives the strict lower
bound $3^{\varphi(f)}/2$. For odd $f>1$, $\varphi(f)^2\ge f$
prime power by prime power, and $3^j>2j^2$ for $j\ge2$. Thus
$D>f$. The two-valuation cancels because every divisor $a$ is odd.
For an odd prime $v\ne3$, let $e=\operatorname{ord}_v(3)$.
Only $e\mid f$ contributes. The binomial expansion at $1$ gives
$v_v(3^{ej}-1)=v_v(3^e-1)+v_v(j)$, using the strict least
valuation of the first term for a $v$-th power or a power prime to
$v$. For $m=f/e>1$ the constant cancels and the remaining valuation is
$$
\sum_{v^k\mid m,\ k>0}\;\sum_{i\mid m/v^k}\mu_0(i)
     =[m\text{ is a positive power of }v].
$$
Thus $D$ is an integer and the factors with $e<f$ contribute a
divisor of $f$. This forces a prime $\ell$ of full order $f$.

**Lemma 19.5 and Theorem 19.1.** At this $\ell$, the Sylow subgroup
$T_\ell$ of $V$ is Sylow in $G$ and its normalizer lies in $H_t$.
For $\Gamma_A\ne1$, let $D$ be the odd complement in $C_G(A)$ and
$J=O_{\ell'}(D)$. As in Chapter 17 the Fitting argument makes
$JT_\ell$ normal. Inside $C_D(t)$ the two disjoint normal subgroups
$C_J(t)$ and $T_\ell$ commute. On each characteristic elementary
layer of $J$ the $t$-fixed space therefore centralizes $T_\ell$
by coprime lifting. The moved space is inverted by $t$, so it
splits into the $s$-fixed and $ts$-fixed subspaces.

For $i=s,ts$, lift a fixed vector and commute with $t$, giving
multiplication by $-2$ on the indicated summand. The commutators
lie in $C_D(i)\cap L_i$. The intersection $C_D(F)\cap L_i$ is
trivial because its odd image lies in $W$ and in
$C_{L_t}(A)=V$. A field projection in $C_D(F)$ would not affect
this inner assertion. Hence $C_D(i)\cap L_i$ is inverted by $t$,
abelian, free of three-elements by Lemma 18.5 and therefore cyclic
if nontrivial. Each summand has dimension at most one. The odd
$\Gamma_A$ fixes each of at most two nontrivial weights. A fixed
nontrivial weight of a cyclic $\ell$-group forces the action
exponent to be one modulo $\ell$, contrary to full field order.
Thus all layers centralize $T_\ell$ and I.2.13 lifts this to $J$.
The Sylow $\ell$-subgroup of $JT_\ell$ is now characteristic,
so $D\le H_t$ and uniqueness of the involution gives the other
normalizer formula.

For general $A$, a characteristic prime-order subgroup puts its
normalizer in $N_G(V)$, and conversely $V$ is cyclic. To check
$(n,gr)=1$, take any prime $a\mid n$, with $|\Gamma_a^*|=a^j$.
If $j>0$ the order of three modulo $a$ divides $f/a^j$ and
$v_a(n)=v_a(3^{f/a^j}-1)+j$. Thus the field generator acts
nontrivially on $V_a$ and $S=V_a\rtimes\Gamma_a^*$ has
$1<S'\le V_a$. This characteristic subgroup places $N_G(S)$
in $N_G(V)$, where $S$ is Sylow. When $j=0$ use $S=V_a$
itself. Normalizer growth gives $a\nmid r$ and $g\mid r$
excludes $a\mid g$. This last step avoids assuming in advance
that the field order is prime to every split torus prime.

## 20. The signed rows and order at trivial field image

From here through Chapter 22, $g=1$. Double transitivity of $L$
transports the split torus calculation to any marked ordered pair,
and every interchange in $L$ is in one coset of $V$. For
$T=\langle t\rangle\times V$, $N=VF$ and
$\mathcal D=T-\langle t\rangle$, the odd part of any element of
$\mathcal D$ generates a nontrivial subgroup of $V$. A conjugation
returning to $\mathcal D$ must preserve that subgroup by cyclicity,
hence belongs to $N$. This is the precise isometry used for the
two inductions.

**Lemmas 20.1–20.2.** Each family has Gram matrix with diagonal
three and off-diagonal two, orthogonal to the other family.
A virtual row has three positions, two shared with matching signs
for each pair. Identical supports could only give an odd pairing.
If three supports fail to have a common pair, every support must
lie in their four-set. This gives at most four supports, whereas
$(n-1)/2\ge6$. Cross-orthogonality forces a constant signed
coefficient across all variable positions of the other family,
hence zero. The common pairs cannot intersect in one position,
and equality is excluded by adjunction to the principal row.
The $n-1$ independent local functions span the class functions
supported on $\mathcal D$, since each of $v,tv$ contributes one
class per nonidentity inverse pair. This proves the displayed
restrictions and vanishing of all other rows on $\mathcal D$.

For the induction from $XV$ the second double coset contributes
zero to the norm since $\alpha\ne\bar\alpha$. The resulting
$\Theta_\alpha$ has degree $q+1$, vanishes on even inputs and
restricts to $\varphi_\alpha=\alpha+\bar\alpha$ on $V^\#$.
Section induction of $(1-\rho)\Theta_\alpha$ has squared norm
two. The pairing with $f_\beta^\pm$ is $\pm[\alpha=\beta]$
since summing $\varphi_\alpha(\varphi_\beta-2)$ on $V$ gives
$2n[\alpha=\beta]$ with the identity contributing zero.
Any nonzero constant shift across the variable positions would
exceed the norm bound. Thus the induced difference is exactly
$Z_\alpha-Z'_\alpha$, zero on odd inputs. At the identity the
two family equations now give a common signed degree $z$.

The IV.2.4 check differs here from Chapter 17. There are two
idempotents, with coefficient factor $2(q+1)/|H_t|=1/(qn)$.
The intersection at a commuting pair has odd elements precisely
$W$ since $g=1$. The character vanishes on $W^\#$ because this
torus is nonsplit, so compatibility holds even without an orbit
sum. The projected restrictions have coefficients $1,-1$ on the
single $\Theta_\alpha$ by adjunction. This pins the signs at $t$.

**Principal rows.** The trivial twist has eight positions by
[VI.13.2](../../Abelian/13-seven.tex#L73-L77). On $V^\#$ the
first two local values are $1,-1$. The two others sum to zero
and are interchanged by the [root substitution](../../Abelian/11-columns.tex#L169-L185)
at three fixing the $n$-th roots, hence both vanish. The four
rows with $tv$ values $1,1,-1,-1$ and absolute $t$ values
$1,1,q,q$ must be the four common positions since the variable
ones have absolute $t$ value $q+1$. The other four principal
positions have $t$ value $n$, so vanish on $\mathcal D$.
Using $F_{02}(v)=0$ and then the $tv$ signs gives
$$
X_0=1,\quad Y_0=-W_1,\quad X_1=-W_0,\quad Y_1=W_2,\qquad
1+y=a+b,\quad z=1-a=b-y .
$$
Duality fixes $Y_0$ since it preserves the pair common to all
three principal differences and fixes the principal row.
Its underlying odd degree gives indicator $+1$ for that self-dual
row. The signed indicator is $\operatorname{sgn}(y)$. Duality
exchanges the last two distinct pairs, giving zero indicators there.
All squares in $G$ have odd order since the Sylow two-group is
elementary abelian. Therefore $F_{02}$ has zero indicator and
$y=-h$ for $h>1$ by perfectness.

**Theorem 20.3.** The $2n$ inverters of $v$ in $N$ are involutions
centralizing $t$. Each supplies a valid second involution for either
output $v$ or $tv$, and any factorization forces such an inverter
by taking the odd part. Subtracting the class squares and using
$\sum_\alpha\varphi_\alpha(v)=-1$ gives
$$
-\frac1y+\frac{q^2}{b}-\frac{(q+1)^2}{z}=0,\qquad
-bz+q^2yz-(q+1)^2yb=-(b+qy)^2.
$$
No degree denominator vanishes. Thus $b=qh$, $a=-m_0$ with
$m_0=(q+1)h-1$, and $z=(q+1)h$. The difference at indices zero
and one of [VI.11.4](../../Abelian/11-columns.tex#L350-L384)
uses $d_1=-q$, giving
$$
1-\frac{q+1}{h}+\frac{q^2}{m_0}
=\frac{(q+1)(h-1)^2}{hm_0}=\frac{q(q+1)(q-1)^2}{r}.
$$
Averaging $W_1$ on $V$ yields $n\mid h-1$, and $h$ is odd by
the congruence modulo eight. Thus $h-1=l(q-1)$ for a positive
integer $l$, $m_0=(q^2-1)l+q$ and $rl^2=qhm_0$.
Every prime of $l$ divides $q$ since $(l,h)=1$ and $m_0\equiv q\bmod l$.
Write $l=3^j$. At $j>f$ the valuation of $qm_0$ is $2f$, too
small. At $0<j<f$ the valuation of $r$ is $f-j$, contrary to
$q^2\mid r$. At $j=0$, $y=-q\equiv5\bmod8$ contradicts $Y_0(t)=1$.
Hence $l=q$ and
$$
h=q^2-q+1,\quad m_0=q^3,\quad z=q^3+1,\quad r=q^2h,\quad
|G|=q^3(q-1)(q^3+1).
$$
The common positions are distinguished by degree within each family
and fixed by all cyclotomic substitutions, hence rational.

**Proposition 20.4.** The zero-index equation now gives
$k=1-1/h-4m^2/r=(q-1)/h$. At $d_i=n$ the sum of the signed degrees
is $1-h=-q(q-1)$ and their product $-qn^2h/3$. Put
$u=3^{(f-1)/2}$, $A=q+1-3u$, $D=q+1+3u$, so $q=3u^2$ and
$AD=h$. The signed roots are
$\beta_\pm=n(-q\pm(q+1)u)$, i.e. $nuA,-nuD$. They are distinct
and duality exchanges the two pairs at the same sign. All inverse
pairs of nonidentity characters on $W$ are in three-cycles even
for imprimitive characters, since the difference of the rotation
from the identity is bijective on $W$. Their $(q-3)/24$ quadruples
are disjoint, including one at $q=27$. The absolute $t$ values
separate these positions from the others. The total squared column is
$$
2(1+q^2+2n^2)+(q-3)(q+1)^2/2+(q-3)(q-1)^2/2=q(q^2-1),
$$
exhausting it by column orthogonality. The odd-element sums use
the eight-row differences and $Z_\alpha-Z'_\alpha$, both supported
on even inputs.

## 21. The action and exact centralizers

**Lemma 21.1.** The full $\ell$-part of the order divides the
degree. Thus the ordinary central idempotent and its complement
have coefficients in the root ring with denominators prime to
$\ell$, so [I.3.13](../../OddOrder/03-characters.tex#L838-L854)
permits reduction. The two images divide the reduced regular
space into $x$-stable summands. With $A=x-1$, $A^\ell=0$.
Successive lifting modulo powers shows
$\ell\dim(S/AS)\ge\dim S$ on each summand. The two inequalities
sum to equality because the regular basis has $|D|/\ell$ cycles.
The translates of the lifted starting vectors are therefore bases
after replacing powers of $A$ by powers of $x$. The residue field
in I.3.13 is a quotient, so lifts exist. Projecting upstairs with
the ordinary idempotents preserves the reduced basis, hence gives
a basis by the determinant. The trace of $x$ on the first summand
is zero by cycles, and equals $\chi(1)\chi(x)$ by the regular
decomposition. The statement is used at elements of prime order.

**Lemma 21.2.** At $x\in X^\#$, $W_0(1)=|G|_3=q^3$, hence
$W_0(x)=0$. The two families vanish there as induced differences,
giving $Z_\alpha(x)=Z'_\alpha(x)=1$ and $W_1(x)+W_2(x)=1$.
The scalar on $Z_\alpha$ gives $|C_G(x)|\mid q^3(q-1)$ by
integrality. An element at a prime of $n$ in the centralizer
would be conjugate into $V$ by the Hall result, whose element
centralizer $T$ is prime to three. Thus $|C_G(x)|=2\cdot3^j$,
$f\le j\le3f$. The two nonzero translation orbits are inverse
to each other, so the rational $W_2$ is constant there. The
$X$-average forces divisibility by $q$. Its value $W_2(tx)=0$
from the signed augmentation gives integral rational trace
$W_2(x)/2$ on each eigenspace of $t$. Thus $W_2(x)=qa$ with
$a$ even.

The class product $x,x^{-1}\to v$ uses the two inverse-pair
families with a combined contribution $-2/(q^3+1)$. Multiplication
by $|G|$ gives the numerator
$$
q^3(q-1)\left(q^3-1+(q+1)((1-qa)^2+qa^2)\right)
=q^4(q-1)\left(q^2+((q+1)a-1)^2\right).
$$
For $j\ge2f$ write $l=3^{j-2f}\mid q$. The denominator
$4q^4l^2$ forces $l\mid a-1$. Column orthogonality bounds
$(1-qa)^2+(qa)^2\le2q^2l$. When $l\ge3$, evenness gives
$|a|\ge l-1$ and $(l-1)^2-(l-1)/q>l$, already strict at
$l=3,q=27$. Thus $j\le2f$, and the same estimate with $l=1$
excludes every nonzero even $a$.

**Theorem 21.3.** The odd part $M$ of $C_G(X)$ is a normal
three-group of order at most $q^2$. It contains $X$ and the
nontrivial center of any Sylow three-subgroup through $X$.
The center misses $X$ off one by the bound just proved. The free
action of $V$ on $M^\#$ and $\operatorname{ord}_n(3)=f$ now
force $|M|=q^2$ and equality of all translation centralizers.
This order of three follows from $3^{f-1}-1<n$.
For $B=N_G(M)$ the centralizer $C_B(t)$ normalizes $C_M(t)=X$,
so equals $XT$. The Sylow two-subgroup $\langle t\rangle$ gives
the normal odd complement $J$. At every prime of $n$ the Sylow
subgroup of $V$ is Sylow in $J$ with normalizer $V$ there.
By I.2.19 their characteristic complements intersect in $U$
with $J=U\rtimes V$, since the quotient embeds in the product
of the coprime individual quotients and maps onto each.

Here $M\le U$, and $V$ acts freely off one by the centralizer
formula. A prime-order element of $V$ and solubility of odd $U$
give nilpotence by [I.2.22](../../OddOrder/02-solvable.tex#L1045-L1049).
Any other Sylow factor would centralize $X$ and has odd order,
impossible. A Sylow three-subgroup of $G$ through $M$ has larger
normalizer of $M$ inside it, so $|U|>q^2$ and freeness forces
$|U|=q^3$. The center $Z$ lies in $M$, misses $X$ off one, and
has order $q$ by the same divisibility argument, giving $M=X\times Z$.
On $Z$ and $U/M$ the free $V$ action persists by coprime lifting.
Neither has a proper nontrivial invariant subgroup. Applying this
to the subgroup killed by three in the center makes both elementary
abelian. The involution $t$ inverts both since $C_U(t)=X$. This
gives regularity of $T$ on their nonzero vectors since $|V|$ is
odd. On $M/Z$ the $U$-fixed space is nonzero and $V$-invariant,
hence full. Thus $[U,M]\le Z$, and equality follows by
irreducibility and $X$ noncentral. For $x\in X^\#$ the central
commutator map has kernel $M$, giving $x^U=xZ$.

The permutation character $\Theta$ on $G/B$ has degree $q^3+1$
and contains the principal row once. The two variable families
are excluded by degree. Both $B,sB$ are fixed by $T$ and distinct
since $s\in H_t-XT$. Thus the table on $\mathcal D$
gives $4\le\Theta(v)+\Theta(tv)=2+2[\Theta,W_0]$. Degrees
force $\Theta=1+W_0$ and its norm gives double transitivity.
Simplicity gives faithfulness, the ordered pair stabilizer has
order $q-1$ and equals $T$, and $U$ is regular away from $B$.
Every nonidentity element of $U$ has exactly one fixed point.
This proves $B=N_G(U)$ and trivial intersection of distinct
Sylow three-subgroups.

**Proposition 21.4.** For $z\in Z^\#$ the single orbit and the
regular $T$ action give $C_G(z)=U$ and integral signed values.
Summing over $M=XZ$ using $x^U=xZ$ gives
$q^2(m_M-m_X)=(q-1)(\chi(z)-\chi(1))$.
The resulting residue modulo $q^2$ is unique in the column bound
since $4q^3<q^4$. In particular $W_1(z)=1-q$ and
$J_i^\pm(z)=(q\mp u)/2$ by reducing the signed $\beta_\pm$.
The $Z$-fixed dimension of $W_1$ is one.

For $y\in U-M$ the commutator with $X$ is injective onto $Z$ by
the translation centralizers. Hence $yZ$ consists of conjugates.
Averaging on $Z$ gives $W_1(y)=1$ by rationality and odd order
on the one-dimensional fixed space. The permutation character
gives $W_0(y)=0$ and the odd sums give $W_2(y)=0$ and
$J_i^+(y)=-J_i^-(y)$. Any centralizer fixes the unique point,
then is in $U$ by regularity of $T$ on $(U/M)^\#$.
Take $y=a^{-1}a^t$ with $a\in U-M$, so $y$ is inverted by $t$
and projects to $aM$. Write $|C_G(y)|=ql$ with $l\ge3$. Reality
and duality give $J_i^+(y)=\eta$ for both $i$.

The action of $H_t$ on ordered factorizations $y'z'=t$ with
$y'\in y^G$, $z'\in z^G$ is free. Any nontrivial stabilizer
would yield a commuting element of order three in $H_t$, hence
an inner translation up to conjugacy. This places $y'$ in a
conjugate of $M$, impossible since any transporter from $y$ back
to $U$ fixes its unique point and normalizes $M$. In the product
formula the moving quadruples and the two variable families
cancel pairwise or in fours. After division by $|H_t|$ the count is
$$
\frac{h}{q^2l}\left(1+\frac{q-1}{h}
       +n\eta\left(\frac{q-u}{\beta_+}-\frac{q+u}{\beta_-}\right)\right)
=\frac{1+2\eta/u}{l},
$$
since $(q-u)D+(q+u)A=2q^2$. Integrality makes $\eta$ rational,
hence integral, and $u$ odd gives $\eta=cu$ with $c$ integral.
Nonnegativity gives $c\ge0$, and $l\mid1+2c$. The four $J$ entries
and the principal row give $4c^2<3l\le3(1+2c)$, forcing $c=1,l=3$
since $l\ge3$. Finally the preimage $K_y$ of the centralizer
modulo $Z$ depends only on $yM$ because $M/Z$ is central.
The commutator map on $K_y$ is onto $Z$ already on $X$, so the
centralizer order $3q$ holds throughout by $T$-transitivity.
Thus $C_G(y)=Z\langle y\rangle$. The class size $q^2/3>q$ in
$U$ implies $U'>Z$, hence $U'=M$ by irreducibility and
$\Phi(U)=M$ by the elementary quotient.

## 22. Identifying the multiplication

**Conventions and weights.** This chapter explicitly changes to
$\Delta(a,b)=aba^{-1}b^{-1}$ so $ab=\Delta(a,b)ba$. The quotient
maps $b_0$ and $c$ are biadditive by centrality in $U/Z$ and
$[U,M]\le Z$, respectively, with $M$ abelian. The first is nonzero
alternating by $U'=M>Z$, the second has no zero on a pair of
nonzero inputs by $C_U(x)=M$ for $x\in X^\#$. Collecting $ABC$
to $CBA$ in the two orders gives the extra terms
$\Delta(B,\Delta(A,C))$ on one side and
$\Delta(A,\Delta(B,C))\Delta(C,\Delta(A,B))$ on the other.
This gives the cyclic identity with three plus signs in the text.

The three irreducible $T$-modules have dimension $f$ and may be
identified with the given $K=\mathbb F_q$ by sending the scalar
generator in each simple quotient of $\mathbb F_3[Y]$ to a root
of its degree-$f$ polynomial in $K$. Such a polynomial divides
$Y^q-Y$. Regularity on $U/M$ labels $T$ by $K^\times$, with
$[-1]=t$. On $M/Z$ the kernel has order two and on $Z$ it is
trivial. The $f$ Frobenius monomials give a basis over $K$ of
the additive maps by the root bound and dimension, hence products
give the biadditive basis.

For $b_0$ there is a single unordered pair of distinct indices
by ternary digits. Frobenius and rescaling put the two indices
at $0,j$. With $\sigma=3^j$ the second coordinate has weight
$\sigma+1$. A nonzero coefficient $c_{ik}$ has weight
$3^i+3^k+3^{k+j}$ modulo $q-1$, with subscripts modulo $f$.
The last two indices differ. The sum has no carry and is at
most $2\cdot3^{f-1}+3^{f-2}<q-1$, so the multiset is fixed.
If its three indices are distinct, the determinant in the
cyclic identity has columns $i,k+j,k$. The directed edges
$k\to k+j$ come from a permutation with no two-cycles since
$f$ is odd. Two edges on these three vertices form a directed
path, so the two column lists are cyclic shifts. This includes
the possibility of a full three-cycle. The determinant is a
nonzero function by its six distinct monomials of degree below
$q$ in each variable. Hence the coefficients sum to zero,
contradicting $c(1,1)\ne0$.

With repetition the directed edge is unique. If $i=k+j$, taking
the $3^{f-j}$ power of the middle coordinate changes the exponent
on its old input $3^k$ to $3^{k+j}$ in the new coordinate and
reverses the edge. A common Frobenius shift on the central output
and scaling of the two coordinates now give
$$
 b_0(z,w)=2(z^\sigma w-zw^\sigma),\qquad c(z,y)=zy.
$$
The kernel sizes on $M/Z,Z$ yield $(\sigma+1,q-1)=2$,
$(\sigma+2,q-1)=1$. For a lift $a$ of $z\ne0$, the kernel of
$b_0(z,-)$ has size $|K_a|/|M|=(q\cdot3q)/q^2=3$ by Chapter 21.
This equals $3^{(j,f)}$ by the fixed-field calculation, hence
$(j,f)=1$.

**Central term and sections.** In the equivariant section for
$U/M$ use the corrected lift $a^{-1}a^t$, projecting to $1$ if
$a$ did since $-2=1$. The lift is inverted by $t$. Comparison
under inversion and $t$ gives $b(z,w)=-b(w,z)$, so
$b(z,w)=z^\sigma w-zw^\sigma$ from $b_0$. Moving $D(z)$ past
$X(y)$ contributes $+zy$, and associativity on three lifts gives
$$
 k(z,w)+k(z+w,r)-k(w,r)-k(z,w+r)=z b(w,r).
$$
For $k_*(z,w)=z^2w^\sigma+z^{\sigma+1}w-z^\sigma w^2$ the three
contributions on the left in characteristic three are
$-zwr^\sigma$, $z^\sigma wr+zw^\sigma r$, $-z^\sigma wr$,
with the required sum.

The difference $\ell=k-k_*$ defines a normalized central extension
with the prescribed $T$ action. Its commutator is biadditive and
negated by $t$ on the output while unchanged by negating both
inputs. Hence it vanishes. Cubing on this abelian extension is
additive from the last axis to the first, since both factors are
killed by three. The weight $\sigma+2$ is below $q-1$ and is no
Frobenius power, so cubing vanishes as well. The extension is an
elementary abelian group. Averaging a linear section over $T$ in
this additive group is allowed since $3\nmid q-1$. Its first
coordinate $p$ satisfies $\ell(z,w)=p(z+w)-p(z)-p(w)$, so
$Z(p(z))D(z)$ is the lift with central term $k_*$. Linearity
of the section here is with respect to the extension addition.

In $Z(x)X(y)D(z)$ coordinates the cross term in the product is
$zy'$. We have $k_*(z,-z)=k_*(-z,z)=0$ and
$k_*(z,z)=z^{\sigma+2}$. The inverse is $(-x+zy,-y,-z)$ and
the cube is $(z^{\sigma+2},0,0)$, giving order nine outside
$M$. On the translation axis the additive coordinate bijection
divided by its value at one preserves multiplication by squares.
Every element is the sum of two squares since the set of squares
including zero has size $(q+1)/2$. This extends multiplicativity
to all elements. The weights of the torus on $X$ are exactly the
square multipliers, so one of a chosen $Y,Y^{-1}$ can receive
label one because $-1$ is nonsquare. This matches the explicit
normalization available to Chapter 27.

## 23. The fixed groups in the second descent

The choice here is among sections of the original table which are
nonabelian simple with the **actual** marked centralizer in
characteristic three at $q>5$ and $g>1$. The original table is on
the list under the contradiction hypothesis, and a section of a
section returns to it by inverse images. Chapter 19 gives
$(n,gr)=1$ and the full split normalizers before this choice.
For every prime $b\mid g$ use the preceding $B,D,\bar D$ with
$q_0=3^{f/b}$. The fixed translation and multiplier groups have
orders $q_0,(q_0-1)/2$ since odd extension degree preserves
square classes.

**Lemma 23.1.** If $f$ is composite, $q_0\ge27$. Proposition
17.3 gives $K$ with a marked inner subfield factor and field
group $\Gamma_0=K\cap\bar\Gamma$. Since $|K|\le|D|/b<|G|$,
minimality forces $\Gamma_0=1$. The remaining quotient is
$\bar D/K\simeq\Gamma/B$. Chapters 20–21 therefore give
$|K|_3=q_0^3$, $|C_K(\bar X_0)|_{2'}=q_0^2$ and
$|D|_3=g_3q_0^3$ after restoring both the quotient and $B$.

The order-nine assertion can be obtained without Chapter 22.
If $U_0$ had exponent three, the two cube relations for
$a(b')^{\pm1}$ give $aa^{b'}=b'a^{-1}(b')^{-1}=a^{b'}a$
with right conjugation $a^{b'}=(b')^{-1}ab'$. Thus $a$ would
centralize $[a,b']$. Some commutator lies in $M_0-Z_0$ because
$U_0'=M_0$. Its centralizer in $U_0$ is $M_0$ by writing it
as $xz$ with $x\in\bar X_0^\#$. This gives $a\in M_0$ and
contradicts $[U_0,M_0]\le Z_0$. There is an element of order
nine, and $(aw)^3=a^3$ for $w\in M_0$ since $M_0$ is elementary
and $[a,w]$ is central of exponent dividing three. Transitivity
on nonzero cosets proves the assertion on every Sylow subgroup.

**Lemma 23.2.** For prime $f$ we have $f=b=g$ and $q_0=3$.
Here $C_{\bar D}(\bar t)=C_2\times A_4$. Every involution belongs
to a unique Sylow eight by conjugacy and the unique Sylow subgroup
at two in this centralizer. If $\bar P$ is normal then $D=N_G(P)$
by uniqueness of lifts. Thus $|\bar D|=168$, $r_0=7$ and $b=7$.
The image of $\bar X_0$ in the group of order 21 has centralizer
of order three, as the seven-cycle has centralizer of order seven
on seven points. This gives the odd centralizer bound.

Otherwise $K$ is simple normal with Sylow eight. Its normalizer
of $\bar P$ is proper and strongly embedded, since all its
involutions lie in $\bar P$ and distinct eights have trivial
intersection. This meets [II.12.1](../../Embedding/12-recognition.tex#L12-L33)
on $K$. From [II.2](../../Embedding/02-models.tex#L709-L728) the
possible Sylow orders are $v,v^2,v^3$ for $v=2^j$, $j\ge2$.
Only $\operatorname{PSL}_2(8)$ survives. Its involutions are
conjugate with centralizer the translation eight. Thus
$|\bar D|=3\cdot504=1512$, $r_0=63$ and $b=3$ or $7$.
The norm-one group of $\mathbb F_{64}$ over $\mathbb F_8$
is cyclic of order nine and injects by the determinant-one
multiplication action, so every Sylow three-subgroup of $\bar D$
has an element of order nine in $K$.

The subgroup $\bar X_0$ projects nontrivially to $\bar D/K$
since $C_K(\bar t)=\bar P$. Its action is outer by
$C_{\bar D}(K)=1$, using normality, odd order and trivial odd
core. The permutation action on nine Sylow two-subgroups embeds
the automorphism group since the inner action is faithful.
After fixing infinity, zero and one by projectivity, the permutation
normalizes translations and multipliers, hence is a field map.
The nontrivial field powers two and four cannot preserve the
unordered eigenvalues of an element of order seven or nine since
neither is $\pm1$ modulo either order. Thus the centralizer of
$\bar X_0$ has no seven-part and cannot contain a Sylow subgroup
of order 27. Its odd part divides nine. In particular at $(27,3)$
the three-parts of $D$ and $D/B$ are **81 and 27**, respectively.
The outer factor of three in $\bar D$ comes from $\bar X_0$ even
though $\bar\Gamma=1$.

**Lemmas 23.3–23.4.** On characteristic central elementary layers
of a three-group $A$ with free $V$ action, coprime lifting for
$V$ preserves freeness. The eigenvalues of a generator have exact
order $n$ and hence degree $f$. Each isotypic component is over
a field of order $q$ and is stable under $\beta\in\Gamma$ of
order $l$ since its action on $V$ is a Frobenius power. The
semilinear field map $\tau$ has order $l$ by the same exact
order calculation. A functional annihilating all the fixed sums
$\sum_{j<l}\beta^j(cw)$ would vanish on $w$ by taking the
coefficient of $c$ in a polynomial of degree below $q$ with
distinct exponents. This gives a fixed basis over $\mathbb F_q$.
The identical root bound proves that the trace onto the fixed
field is nonzero and thus surjective. Its kernel equals
$\operatorname{im}(1-\tau)$ by dimension, also if $3\mid l$.

For a central layer and $w=(1-\beta)z$ in additive notation,
$w\beta=z\beta z^{-1}$ and $\beta(x)=xw$ implies $\beta(xz)=xz$.
The required trace vanishes respectively by the $l$-th power
condition and by $\beta^l(x)=x$. Induction up the layers gives
both conjugacy in the indicated coset and exact orders
$|A|=q^a$, $|C_A(\beta)|=(3^{f/l})^a$. For other characteristics
prime to $n$ the nonzero weights are faithful. Summing a vector
over a $B$ orbit gives a nonzero fixed vector because its terms
are in distinct weight spaces, even in characteristic $b$.
Matrix rank descends this conclusion to the ground field.

## 24. Recovering the Sylow three-group before excluding the field

**Lemmas 24.1–24.2.** For $A$ normalized by $V\Gamma$ with free
$V$ action and $A\cap\Gamma=1$, the fixed subgroup $C_A(B)$
injects in $\bar D$. At composite degree any nonidentity
$v\in V_0$ gives a bijective displacement map on $C_A(B)$.
Thus it is generated by its commutators with $V_0$ and its image
lies in $K$ by normality. For a three-group the fixed order $q_0^a$
forces $a\le3$. Equality supplies an order-nine element from the
Sylow image in $K$ or the second row of Lemma 23.2. This uses
injectivity after reduction by $B$, including for $b=3$.

For $M=O(C_G(X))$ the semilinear action on all parameters gives
$C_{H_t}(X)=\langle t\rangle\times X$, proving the Sylow two
and odd complement assertions and $C_M(t)=X$. The quotient $M/X$
is inverted by $t$, hence abelian, and $X\le Z(M)$ gives nilpotence.
The intersection $N_G(V)\cap C_G(X)=\langle t\rangle$ follows
by intersecting inside $H_t$, so $V$ is free on $M^\#$ and
$M\cap\Gamma=1$. Apply Lemma 24.1 to $M$. Its fixed image
centralizes $\bar X_0$, hence $|C_M(B)|\mid q_0^2$ in all cases.
A prime $a\ne3$ of $M$ would be outside $\pi=\pi(n)$ by the
Hall property in $MV$ and $M\cap V=1$. The subgroup killed by
$a$ in the center of its Sylow subgroup is nonzero characteristic
elementary abelian. Lemma 23.4 gives a nonidentity fixed point,
contradicting the divisibility. Thus $M$ is a three-group, and
$X\le M$ and Lemma 23.3 leave precisely the orders $q,q^2$.

**Lemma 24.3.** For $C_{N_*}(t)=XT\Gamma$, the group $N_*$
contains all of these factors. The Sylow subgroup at two has order
two, so $J=O(N_*)$ has index two and is soluble. As $N_G(V)$
centralizes $t$, $N_J(V)=V\rtimes\Gamma$. With $A=O_{\pi'}(J)$
the Fitting subgroup in $J/A$ is a normal $\pi$-group, so lies
in the cyclic image of the Hall subgroup $V$. This image centralizes
it, hence equals it by I.2.9. Thus $AV$ is normal. Hall conjugacy
[I.2.12](../../OddOrder/02-solvable.tex#L503) in the soluble $AV$
gives $J=A N_J(V)$. The intersection centralizes $V$ by disjointness
of $A,V$, and faithfulness of the field action on $V$ makes it
trivial. Also $[X,V]=X$ puts the image of $X$ inside the normal
image of $V$ of order prime to three, forcing $X\le A$.
Consequently $C_A(t)=X$ and $A\cap\Gamma=1$. The centralizers
of $v\in V^\#$ show freeness on $A^\#$. I.2.22 gives nilpotence
of $A$, and a Sylow factor at another prime would centralize $X$
and lie in $M$, already a three-group.

**Lemma 24.4.** Apply the preceding result to $N=N_G(M)$.
Its $t$-centralizer normalizes $C_M(t)=X$, verifying the hypothesis.
Write $U$ for the normal three-group there. Then $M\le U$ since
$M$ is normal, odd and $\pi'$, and $C_U(X)=M$. If $M=X$, the
nonzero $U$-fixed subgroup of $X$ is $V$-invariant, hence all
of $X$ and $U=M$. In the larger case the bounds give $|M|=q^2$
and $|U|=q^3$. The center $Z$ lies in $M$ and misses $X$ off
one since otherwise irreducibility puts $X\le Z$. Its order is
a power of $q$ by Lemma 23.3. Thus $|Z|=q$, $M=X\times Z$.
As in Chapter 21, $Z,U/M$ are elementary and irreducible, $t$
inverts them and $T$ acts regularly on each punctured space.
The $U$-fixed space in $M/Z$ gives $[M,U]\le Z$. Cubes are
constant on cosets of $M$ and one element has order nine by
Lemma 24.1. Transitivity therefore gives $\Omega(U)=M$ and
$N_G(U)=N$.

For $N_*=N_G(Z)\ge N$, a larger centralizer of $t$ would give
a subgroup strictly containing the Borel $XV$ in $L_t$, since
$XT\Gamma$ already projects onto $H_t/L_t$. The point stabilizer
is maximal by double transitivity, so $L_t$ would normalize $Z$.
Its kernel there contains $X$, hence all of $L_t$ by simplicity,
contradicting the free $V$ action. Apply Lemma 24.3 again.
Since $[U,V]=U$ by bijective displacement and the image of $V$
is normal of order prime to three in $N_*/A$, we have $U\le A$.
Lemma 24.1 forces equality and $N_G(Z)=N$.

**Proposition 24.5.** The subgroup $S=U\rtimes\Gamma_3$ is Sylow
in $N$. For $|M|=q^m$ and $y\in S$ projecting to an element of
order three, the bound $|C_M(y)|\le q^{m/3}$ uses the two factors
$X,M/X$ if $U=M$ and $Z,M/Z$ if $U>M$. The $U$ action is trivial
on these factors in the respective cases. Coprime lifting is used
for $V$ there. For $y$ only an upper bound by the product of
fixed orders on the two factors is needed, so this step holds
even when its order is larger than three.

When $U=M$, any automorphism carries $X,M$ to $X_1,M_1$ with
$X_1\triangleleft S$ elementary abelian and $X_1\le Z(M_1)$.
If $y\in X_1-M$ then the displacements on $M$ are in
$M\cap X_1\le C_M(y)$ and number $[M:C_M(y)]\ge q^{2m/3}$,
impossible. Hence $X_1\le M$. If $M_1$ projects nontrivially,
choose a power with projection of order three. It centralizes
$X_1$ of size $q>q^{m/3}$, again impossible. This proves that $M$ is characteristic in $S$
without requiring abelianness of $M$ here.
For $U>M$ an elementary abelian subgroup projecting nontrivially
has kernel in $M$ centralized by a member with projection of
order three. It has size at most $3q^{2/3}<q^2$, so $M$ is the
unique elementary abelian subgroup of order $q^2$. When
$\Gamma_3=1$ the characteristic assertion is immediate in both
cases. Thus $N_G(S)\le N_G(M)$ and normalizer growth proves that
$S$ is Sylow in $G$ without any moving-character estimate.

## 25. Fusion, centralizer containment and the action

**Lemma 25.1.** Suppose $3\mid g$ and $|B|=3$. No elementary
abelian subgroup of $\bar D$ has order $q=q_0^3$. At composite $f$
the intersection with $K$ has size at most $q_0^2$ by the cube
count. The quotient contributes at most
$(g/3)_3\le f/3<3^{f/3}=q_0$. At prime $f$ one has $f=3$ and
the Sylow subgroups of order 27 in $\bar D$ have elements of order
nine. Using $D$ alone would give the wrong bound. If $B^h\le U$,
then $B^h\le M$, so $X\le C_G(B^h)$. Moreover $B^h$ centralizes
an eight whereas each $x\in X^\#$ has centralizer of two-part
two by computing at $t$ and using abelianness of two-subgroups.
This proves $X\cap B^h=1$ and gives the forbidden embedding in
$D^h/B^h$.

For a generator $\sigma$ of $\Gamma_3$, any conjugate in $S$
of a nonidentity power $\sigma^i$ must retain its full order in
projection. Otherwise the order-three subgroup would lie in $U$.
Lemma 23.3 conjugates it by $U$ to that projection. The projection
and $\sigma^i$ generate the same cyclic subgroup $B_1$ of
$\Gamma_3$, and $N_G(B_1)=C_G(B_1)$ by the Sylow adjustment at
$P$ and centralization of $R$. Thus the projection equals
$\sigma^i$. The left-coset product of $r_{aj}^{-1}a r_j$ after
projection is multiplicative by reindexing. Each cycle for
$\sigma$ contributes its power by the cycle length, including
identity powers. The value $\sigma^{[G:S]}$ is nontrivial since
$S$ is Sylow, contradicting perfectness. This transfer uses the
whole cyclic three-part and covers all its powers.

**Corollary 25.2 and Lemma 25.3.** Now $S=U$, the exception
$(27,3)$ has gone, and $q^2\mid gr$ implies $q^2\mid r$.
The three-part of $|G|$ is at least $q^3$, giving equality and
$U>M$ by the preceding bounds. Thus $M$ is abelian and
$C_G(M)=M$, since all members outside $M$ of $C_G(X)$ invert $Z$.

For $a\in M^\#$ set $C=C_G(a)$ and $P_a=C_U(a)$. Then
$M\le P_a$, $\Omega(P_a)=M$ and $P_a$ is Sylow in $N_C(M)$.
Every normalizer of $P_a$ preserves $M$, giving Sylow in $C$ by
growth. If $C$ is even, $a$ is conjugate into $X$ because
$3\nmid g$ and any commuting involution may be carried to $t$.
It follows that $C$ has two-part at most two in every case.
Thus $J=O(C)$ has index one or two and is soluble.

I checked separately the use of [I.4.4](../../OddOrder/04-uniqueness.tex#L241-L248).
If $R_*=O_{3'}(J)=1$ then $Q=O_3(J)$ is the Fitting subgroup
and $C_J(Q)\le Q$. Here $J$ is odd soluble, $Q\triangleleft J$
is a three-group, and $M\le J$ is abelian and normalized by $Q$
since $Q\le P_a\le U$. These are the hypotheses in the required
direction. The inverse image of $O_3(J/C_J(Q))$ is $Q$ because
its kernel is a normal three-group. Thus $M\le Q$ and
$\Omega(Q)=M$ makes $M$ characteristic in $C$.

To prove $R_*=1$ in the even case it is legitimate to conjugate
$a$ to $x\in X^\#$ for **this assertion alone**. For its nonzero
translation parameter $b$, $C_J(t)=X\rtimes D_x$ with one lift
of each field map, of scalar $b/b^\sigma$ which is a square.
The subgroup $C_{R_*}(t)$ centralizes $X$ since these subgroups
are normal in $C_J(t)$ and have trivial intersection. Faithfulness
of $D_x$ on $X$ therefore places $C_{R_*}(t)$ in $X$, forcing it
to be trivial. The involution inverts $R_*$ and $Z$. Its action by
inversion on the abelian $R_*$ commutes with every automorphism,
so $z,z^{-1}$ induce the same action there, trivial by odd order.
Hence $R_*\le N_G(Z)=N$. Now $M$ and $R_*$ normalize each other
and intersect trivially, forcing $R_*\le C_G(M)=M$. This proves
the invariant kernel assertion. Returning to the original $a$
gives the centralizer containment there with the original $M$.

If $C$ is odd then for each $x\in X^\#$ the preceding even case
gives $C_{R_*}(x)\le C_G(x)\le N$. The abelian $M$ normalizes
$C_{R_*}(x)$, which in turn normalizes $M$ and is disjoint from
it. Again $C_G(M)=M$ forces triviality. A plane of order nine
in $X$ acts coprimely on the $3'$-group $R_*$. I.2.16 gives
$R_*=1$ and completes the argument.

**Proposition 25.4.** An order-three element of $U\cap U^h$ is
in $M\cap M^h$, whence $M^h\le C_G(a)\le N$. The unique Sylow
three-subgroup of $N$ is $U$, and $\Omega(U)=M$, so $M^h=M$
and $h\in N$. This proves freeness of $U$ on the other cosets.
With $D_*=[G:N]$ we get
$$
D_*=\frac{r(q+1)}{q^2}=1+jq^3,\qquad j\ge1,\qquad
j\equiv1\bmod(q+1).
$$
Here properness follows by simplicity, and the congruence uses
$q^2\mid r$. The square of the single degree $gr(q-1)/q^2$ is
strictly less than $|G|$ by the ordinary degree sum. Cancelling
positive factors gives $gr(q-1)<q^5(q+1)$, hence
$$
j<\frac{r(q+1)}{q^5}<\frac{(q+1)^2}{g(q-1)}<q
$$
since $g\ge3$ and $2q^2-5q-1>0$. Thus $j=1$, $r=q^2(q^2-q+1)$,
and the action is doubly transitive. The involution $s$ moves
the first projective point and so lies outside $N\cap H_t$.
It normalizes $T\rtimes\Gamma$, which fixes $N,sN$ and has the
required order $|N|/q^3$. This checks the ordered stabilizer
used in the matrix argument.

## 26. The matrix and return to the given table

**Proposition 26.1.** For $\ell\mid h=q^2-q+1$, $\ell\ne2,3$ and
$q^3\equiv-1\bmod\ell$. For the primitive $\ell$-th root $\zeta$,
[I.3.11 and its divisor assertion](../../OddOrder/03-characters.tex#L747-L796)
apply, since the proof explicitly covers $m\mid4g'$ and one may
take $g'=\ell$. Thus $\mathbb Z[\zeta]\cap\mathbb Q=\mathbb Z$
by monic division in the power basis. Evaluation at one modulo
$\ell$ is well defined since $1+X+\cdots+X^{\ell-1}$ takes value
$\ell$ there.

In the monomial module with $(am)e=\theta(m)ae$, both distinguished
lines have the same character on $D$ by $s$-invariance. Thus the
transport of the unit sending $e$ to $se$ is independent of the
choice of transporter of the ordered pair. Reversing the ordered
pair gives reciprocal entries since $s^2=1$. The diagonal of $A^2$
is $q^3$ and the commuting algebra is spanned by $I,A$ because
a diagonal and a single off-diagonal entry determine any commuting
matrix. Hence $A^2=q^3I+cA$. The basis $e_u=use$ and
$\theta(U)=1$ make the first row and column one off the diagonal.
For $v\in V$, $\theta(v)=\theta(s^{-1}vs)=1$ gives the exact
permutation $e_u\mapsto e_{vuv^{-1}}$. The sum for $c$ consequently
groups into orbits of length $n$ with identical terms. Thus
$c/n\in\mathbb Z[\zeta]$ and $c\mapsto q^3-1=-2\bmod\ell$.
In particular $c\ne0$.

For the trace argument no assumption on a splitting field is
needed. Each independent pair $v,Av$ spans an invariant plane
of trace $c$. Iterated quotienting solely by such planes would
give nonzero total trace. A line supplies a root and subtraction
from $c$ the other. A repeated root would give a square-zero
difference from $(c/2)I$ of trace zero, again impossible. The
two projections therefore split the space. For roots $a,b$ of
multiplicities $x\le y$, $ax+by=0$, $ab=-q^3$ and $a+b=c$
give $c^2=q^3(y-x)^2/(xy)$ and $x<y$. Both $c^2$ and $c^2/n^2$
are rational elements of the root ring, hence integers. After
dividing $x,y$ by their gcd their product is coprime to the
difference, so divides $3^{3f}$. In increasing order the reduced
pair must be $1,3^j$, $1\le j\le3f$. Thus
$$
 c^2=3^{3f-j}(3^j-1)^2,\qquad (1+3^j)x=q^3+1.
$$
The latter has right side $4\bmod8$. The common two-valuation
of $x,y$ is zero for odd $j$ and one for even $j$. The divisibility
$n^2\mid c^2$ gives $n\mid3^j-1$ since $3\nmid n$. By
$\operatorname{ord}_n(3)=f$, only $j=f,2f,3f$ remain.

* At $j=f$, $c^2=(q^2-q)^2\equiv1\bmod\ell$, contradicting
  the residue four since $\ell\ne3$.
* At $j=2f$, $q^2+1$ would divide $q^3+1$ and thus $1-q$.
* At $j=3f$ the eigenspace of multiplicity one is invariant,
  hence fixed by perfectness. The coefficient at infinity of a
  fixed vector is zero by the nontrivial scalar character there.
  Transitivity forces all coefficients zero.

**Theorem 26.2.** In the selected table a prime $\ell\mid g$
exists under the contradiction hypothesis. Now $3\nmid g$ and
$g\mid r=q^2h$, so $\ell\mid h$. The projection of $N$ through
$\Gamma$ to its quotient of order $\ell$ is onto, kills $U,V$,
and is unchanged by $s$ on $T\rtimes\Gamma$ since $s$ fixes
$t,\Gamma$ and inverts $V$. This contradicts Proposition 26.1
on exactly the action of Chapter 25. The selected section therefore
cannot exist. On the original table $H_t=\langle t\rangle\times L_t$,
so all of Chapters 20–22 apply with its given ordered projective
pair. The map $gB\mapsto gUg^{-1}$ identifies the cosets with
Sylow three-subgroups. The interchange inverts all of $T$ since
it fixes the unique involution and inverts $V$. Each nonidentity
three-element is in a Sylow subgroup and has its unique fixed
point by the regularity and trivial intersection proved above.
These checks give the character, group and action hypotheses at
the beginning of Chapter 27.

## Arithmetic interpretation and independent replay

The two minimizing arguments use
[I.1.4](../../OddOrder/01-arithmetic.tex#L180-L211) and
[I.1.7](../../OddOrder/01-arithmetic.tex#L335-L352).
For a table of order $k$, a subgroup and kernel pair is described
by at most $3^k$ choices of membership labels. Markings are finite
maps, with parameter at most the group order by the inner order
formula. The second rotation descent can include the plane, fixed
point and element in each marking. The tests require no search
for smaller proofs. Each characteristic series can be constructed
by successive characteristic subgroups, for example derived
factors refined by primary parts and powers as in
[I.2.8](../../OddOrder/02-solvable.tex#L313). The central series
in Chapter 23 instead uses the subgroup killed by three in the
center of each successive quotient. Strict steps are bounded by
the group order in both constructions.

For linear algebra, [I.3.1–2](../../OddOrder/03-characters.tex#L47-L166)
cover basis changes, rank, root counts and fields. In applications
of [I.3.6](../../OddOrder/03-characters.tex#L517-L530) the split
cyclic action is prime to the layer characteristic. The splitting
degree is bounded by the acting order, even where a second group
such as $B$ may have the layer characteristic. The raw numerator
and denominator of the Möbius product use at most $f$ factors
bounded by $3^f$ and the comparisons after division are integer
identities. In Chapter 22 the additive maps have $f$ coefficients,
the biadditive maps at most $f^2$, the auxiliary group has order
$q^2$ and the coordinate and scalar lists have lengths $q^3,q-1$.

For ordinary rows and projections I used
[I.3.27](../../OddOrder/03-characters.tex#L1625-L1651) at common
order parameter $|G|$ on the current table. The
[ordinary list and class scalars](../../OddOrder/03-characters.tex#L974-L995)
give the regular trace products. Replacing a row by its negative
changes the three values and denominator together. For a column
bound the omitted squared values have nonnegative normalized
rational trace by [I.3.14](../../OddOrder/03-characters.tex#L873-L883).
The entries retained in the numerical inequalities are rational
by the stage of use, including $\eta$ after the product count.
For Chapter 26 the dimension is $q^3+1$ and field degree $\ell-1$
in the application, both bounded by the selected table order.
Every quotient step decreases dimension. These are finite
constructions in the stated interpretation of $I\Sigma_1$.

### Replay

The following independent checks use Python 3 and its standard
library. From `research/cfsg-transfer` at the reviewed revision,
run the block with `python -B -` on standard input, with assertions
enabled. The ten input texts are read in manuscript order and
hashed as UTF-8 with LF newlines, concatenated with no additional
separators. The checks count the admissible ordered sign arrays
and evaluate cleared integer polynomial identities of degree at
most ten in each variable on eleven distinct inputs per variable.
The equality tests on this grid suffice by interpolation. The
two negative variations delete the inverse-pair term and exchange
$A,D$ in the second product sum. In the cocycle test the six input
symbols represent $z,z^\sigma,w,w^\sigma,r,r^\sigma$ independently.
After replacing sums under Frobenius by sums, the degree in each
symbol is at most two. Thus the full six-dimensional grid over
the prime field checks the formal identity, including the stated
specializations. A reversed sign is also tested. The ratio tests
for odd $3\le f\le101$ are illustrative. The general argument
uses the order modulo $n$ and the three exact cases above.

```python
from pathlib import Path
from hashlib import sha256
from itertools import product, combinations
import re

A = Path("Abelian")
files = re.findall(r"\\input\{(\.\./Work/T0[12]/[^}]+)\}",
                   (A/"abelian-sylow.tex").read_text("utf8"))
assert len(files) == 10
raw = b"".join((A/(x+".tex")).read_text("utf8").encode() for x in files)
assert sha256(raw).hexdigest() == "487902f77498bd6e95f61fa852314e5f2bc9f03de80150225c8e6976d449cb58"
rows = [v for v in product((-1,1), repeat=4) if sum(v)==0]
count = 0
for E in product(rows, repeat=3):
    if any(sum(x*y for x,y in zip(a,b)) for a,b in combinations(E,2)):
        continue
    c = sorted(map(sum,zip(*E)))
    assert c in ([-3,1,1,1], [-1,-1,-1,3])
    count += 1
assert count == 48
print("body and sign arrays OK", count)

for q,b,y in product(range(1,12), repeat=3):
    z = b-y
    assert -b*z+q*q*y*z-(q+1)**2*y*b == -(b+q*y)**2
    h = y
    m = (q+1)*h-1
    assert h*m-(q+1)*m+q*q*h == (q+1)*(h-1)**2
    assert 2*(1+q*q)+(q-1)**2+(q-3)*(q*q+1) == q*(q*q-1)
    a = b-6
    s = (q+1)*((1-q*a)**2+q*a*a)
    target = q*(q*q+((q+1)*a-1)**2)
    assert q**3-1+s == target and q**3+1+s != target
for u in range(1,12):
    q = 3*u*u
    h = q*q-q+1
    A0,D0 = q-3*u+1,q+3*u+1
    P,Q = (q-1)*u*A0,-(q-1)*u*D0
    assert A0*D0 == h and P+Q == -2*q*(q-1)
    assert 3*P*Q == -q*(q-1)**2*h
    assert P == (u-1)*q*q+q-u and Q == -(u+1)*q*q+q+u
    assert (q-u)*D0+(q+u)*A0 == 2*q*q
    assert (q-u)*A0+(q+u)*D0 != 2*q*q
print("column and product identities OK")

def k(z,Z,w,W):
    return z*z*W+z*Z*w-Z*w*w
wrong = 0
for z,Z,w,W,r,R in product(range(3), repeat=6):
    d = k(z,Z,w,W)+k(z+w,Z+W,r,R)-k(w,W,r,R)-k(z,Z,w+r,W+R)
    h = z*(W*r-w*R)
    assert (d-h)%3 == k(z,Z,-z,-Z)%3 == (k(z,Z,z,Z)-z*z*Z)%3 == 0
    wrong += (d+h)%3 != 0
assert wrong > 0
print("cocycle OK", 3**6, "reversed sign failures", wrong)

pairs = []
for f in range(3,102,2):
    q = 3**f
    n,h = (q-1)//2, q*q-q+1
    js = [j for j in range(1,3*f+1)
          if (3**j-1)%n == 0 and (q**3+1)%(3**j+1) == 0]
    assert js == [f,3*f]
    for ell in range(5,f+1,2):
        if f%ell or h%ell or any(ell%d == 0 for d in range(2,ell)):
            continue
        pairs.append((f,ell))
        assert [j for j in js if (3**(3*f-j)*(3**j-1)**2-4)%ell==0] == [3*f]
print("ratio tests OK", pairs)
```

I obtained the following output.

```text
body and sign arrays OK 48
column and product identities OK
cocycle OK 729 reversed sign failures 288
ratio tests OK [(7, 7), (35, 7), (49, 7), (57, 19), (77, 7), (91, 7)]
```
