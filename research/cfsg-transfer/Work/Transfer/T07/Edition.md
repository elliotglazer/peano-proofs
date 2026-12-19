# The sporadic inputs at §15.1

This note supplies both sporadic assertions in [§15.1](section.tex#L15-L38) of the [transfer](../../Papers/transfer.tex) at revision `21115db5cceb25fff3bce4fcfbb27600ee69eb6c`. It replaces [Models M1–M4](Models.md) for these assertions, including the [earlier paragraph on the Monster](section.tex#L86-L103). We use published local group structure and the fixed comparisons of §12. No enumeration of automorphisms, generation test on the rational Monster matrices or calculation of suborbits is a premise here.

## 1. The identification and the marks

Let $S$ be a nonabelian simple group with the given identification at position $i$, $0\le i<26$. Take the isomorphisms of [§12](../T29/section.tex) between the native model and the literal group $P_i$ and the ordinary comparison in [T30, Edition §2](../T30/Edition.md#2-identifying-the-fixed-groups-in-the-published-table) of the latter with the named simple group $T$. That comparison requires the simplicity and order of each $P_i$ and checks both exceptions to determination of a finite simple group by its order. In particular the indices $20,24,25$ refer to the simple groups $Fi_{24}',B,M$, respectively. Neither the full Fischer group nor a double cover qualifies. These are fixed ordinary group isomorphisms.

I checked the printed [*ATLAS of Finite Groups*](https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf#page=1), J. H. Conway, R. T. Curtis, S. P. Norton, R. A. Parker and R. A. Wilson, Clarendon Press, Oxford, 1985, Table 1, p. viii and the column conventions on p. ix. In the [order of the presentations](../../T29/Catalogue.md#table-l), column A gives

$$
 |\operatorname{Out}(T)| =
 \begin{cases}
 2 & i\in\{1,2,6,7,9,10,11,13,14,18,20,21\},\\
 1 & \text{otherwise}.
 \end{cases}
$$

The [corrections index](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlas.html), [first list](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlasmods.pdf) and [second list](https://brauer.maths.qmul.ac.uk/Atlas/info/fullatlasmods.html) give no numerical change here or to the $M_{12}$ centralizer orders used below. The change in Table 1 reorders factors at $O'N$. In particular the outer group is soluble, every automorphism of odd order is inner and $|\operatorname{Aut}(T)|\le 2|T|\le |T|^2$.

Now let $S=F^*(X)$ and let $z\in X$ be an involution. Fix the resulting isomorphism $\theta:S\to T$. The map
$x\mapsto\theta(c_x|_S)\theta^{-1}$
is injective since $C_X(S)\le S$ and $Z(S)=1$. Denote its image by $B_0$, the image of $S$ by $I=\operatorname{Inn}(T)$ and the image of $z$ by $\alpha$. Then $S<X$ exactly when $I<B_0$. For $O=O_{2'}$ one has

$$
 O(C_X(z))\ \simeq\ O(C_{B_0}(\alpha))
      =O(C_I(\alpha))\ \simeq\ O(C_T(\alpha)).
$$

Indeed a normal odd subgroup maps trivially into $B_0/I$ and is normal in $C_I(\alpha)$. Conversely $C_I(\alpha)$ is normal in $C_{B_0}(\alpha)$ and its odd core is characteristic. The last identification sends $s\in T$ to $c_s$, using $\alpha c_s\alpha^{-1}=c_{\alpha(s)}$. This retains the actual subgroup, element and action, including the case $z\notin S$. It does not assume that an arbitrary extension splits.

## 2. Fixed groups of involutions

The local assertion is

$$
 O(C_T(\alpha))\simeq
 \begin{cases}
 C_3 & T=He,\quad\alpha\notin I,\\
 1 & \text{otherwise}.
 \end{cases}
$$

For the 25 groups other than $J_4$ use M. Aschbacher and G. M. Seitz, [*On groups with a standard component of known type*](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf), Osaka J. Math. **13** (1976), 439–482, cited as AS. I used the Osaka journal scan, the conventions on pp. 440–442, Table 1 on p. 441 and the local statements of §§9–16. The entries concern centralizers **in the simple group**, inner classes first. The extension notation there starts with the top quotient. The global standard-component theorem is unnecessary. The [sequel](https://www.i-repository.net/contents/osakacu/sugaku/111F0000002-01803-10.pdf#page=2) concerns the recognition step at $L_3(4)$ and $G_2(4)$. I found no correction affecting the local conclusions used here.

AS allow all groups satisfying the defining conditions in cases where existence or uniqueness was still unsettled. We use these statements only on the named groups. Compare AS §15, pp. 473–474 with the centralizer naming convention immediately preceding the *ATLAS* Table 1. The four groups $F_5,F_3,F_2,F_1$ there are $HN,Th,B,M$, with the four indicated orders. In AS §13 the simple Fischer groups are $M(22),M(23),M(24)'$, and $M(24)$ is the full automorphism group of the last one. The symbol $Sz$ in AS (16.5) denotes the sporadic Suzuki group.

If a group has normal subgroup and quotient both with trivial odd core, its odd core is trivial by projection and intersection. Thus one may suppress 2-group sections of the indicated series. One may also use an almost simple section directly. An odd normal subgroup intersects the simple socle trivially and hence centralizes it, which forces triviality. In $S_4$ use the normal four-group with centralizer itself.

The following records the surviving factors or almost simple groups for the elementary rows. Entries separated by commas belong to different classes. A dash indicates no outer involutions. The arguments following the table and in §3 treat every omitted row.

| $T$ | Inner | Outer | AS location in addition to Table 1 |
|---|---|---|---|
| $M_{23}$ | $L_3(2)$ | — | §9 |
| $M_{24}$ | $L_3(2),S_5$ | — | §9 |
| $J_1$ | $A_5$ | — | (16.1) |
| $J_2$ | $A_5,A_5$ | $\mathrm{PGL}_2(7)$ | (10.1) |
| $J_3$ | $A_5$ | $L_2(17)$ | (11.1), (11.5) |
| $HS$ | $S_5,\operatorname{Aut}(A_6)$ | $S_5,S_8$ | (12.1)–(12.6) |
| $McL$ | $A_8$ | $M_{11}$ | (16.2) |
| $Ru$ | $S_5,Sz(8)$ | — | (16.6) |
| $Suz$ | $\Omega_6^-(2),L_3(4)$ | $\operatorname{Aut}(J_2),\operatorname{Aut}(M_{12})$ | (16.5) |
| $O'N$ | $L_3(4)$ | $J_1$ | (16.7) |
| $Co_3$ | $\mathrm{Sp}_6(2),M_{12}$ | — | (16.2) |
| $Co_2$ | $\mathrm{Sp}_6(2),A_8,\operatorname{Aut}(A_6)$ | — | (14.1) |
| $Co_1$ | $\Omega_8^+(2),\operatorname{Aut}(M_{12}),G_2(4)$ | — | (16.8) |
| $HN$ | $HS,A_5\times A_5$ | $S_{10}$ | (15.1) |
| $Ly$ | $A_{11}$ | — | (16.3) |
| $Th$ | $A_9$ | — | (15.2) |
| $B$ | $\vphantom{E}^2E_6(2),Co_2,F_4(2),O_6^+(2)$ | — | (15.3) |
| $M$ | $B,Co_1$ | — | (15.6) |

In the fourth Baby Monster case one can directly use (15.3)(7). The centralizer of the normal 2-subgroup is of order two, and any normal odd subgroup centralizes that 2-subgroup. For Held the inner cases have factors $L_3(2)$ and $L_3(4)$ after the same suppression. By (16.4)(5)–(6) there is one outer class with fixed subgroup having a normal subgroup of order three and quotient $S_7$. Its odd core is exactly that subgroup.

For $M_{11}$ the fixed group $\mathrm{GL}_2(3)$ modulo its scalar centre is $S_4$ by the action on four lines. For $M_{12}$ use (9.14)–(9.16) and Table 1. The $2\times S_5$ and $2\times A_5$ cases are immediate. In the remaining centralizer of order $192$, a nontrivial odd core would be cyclic of order three. The centralizer of its generator in $M_{12}$ would have order at least $192/2=96$. But the $3A,3B$ columns of the simple group in the *ATLAS*, pp. 32–33, give $54,36$. For $M_{22}$ use (9.8)–(9.11). The first two cases have sections $S_4,L_3(2)$ over 2-groups. In the remaining case the normal $V$ of order 16 has quotient $5:4$. A nontrivial normal odd subgroup would centralize $V$ and map onto the subgroup of order five, contradicting $[V,5]=V$ in (9.11).

For $J_4$ use P. Rowley and P. Taylor, [*Involutions in Janko's simple group $J_4$*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CD343135A9938A4976E439CAF6D8A60B/S1461157009000540a.pdf/involutions-in-jankos-simple-group-j4.pdf), LMS J. Comput. Math. **14** (2011), 238–253, publisher's version, introduction and §§2.1–2.2, pp. 240–242. I found no correction affecting these structural statements. There are two classes. At $2B$ the centralizer modulo its normal elementary group of order $2^{11}$ is $\operatorname{Aut}(M_{22})$. At $2A$, writing $C=C_T(t)$, the subgroup $Q=O_{2,3}(C)$ has structure $2^{1+12}.3$, with $Z(Q)=\langle t\rangle$ and $C/Q\simeq M_{22}:2$. Thus $O(C)\le Q$ and, if nontrivial, has order three by projection modulo $O_2(C)$. It centralizes $O_2(C)$, so $Q=O_2(C)O(C)$ would have a central element of order three, contrary to the stated centre. This uses the local structure at the start of each calculation, independently of the subsequent search for orbit representatives.

## 3. Fischer groups

We give details since a description as 2-constrained, or a series containing a factor of order three, would not by itself settle the question. Use [AS (13.1)–(13.8)](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=31), pp. 468–471. Work in each of $Fi_{22},Fi_{23}$ and the **full** $Fi_{24}$. In the last group all involutions, including those outside the derived group, occur in (13.5)(1). The conclusion on its centralizers passes to the intersections with the normal simple group by characteristicity of the odd core.

Consider first a product $t$ of one, two or three distinct commuting members of the indicated class of 3-transpositions. Call the first member $u$ and write $U=O(C(t))$. For one member the centralizers, modulo $\langle u\rangle$, are respectively $U_6(2), Fi_{22}, Fi_{23}$ by (13.8)(1), (13.7)(1), (13.6)(1). For two or three members every $u^x$ for $x\in U$ is a 3-transposition centralizing $t$, hence centralizes $u$ by (13.2)(1)–(2). Thus $uu^x$ belongs to the odd group $U$ and has order dividing two. This puts $U$ in $C(u)$, normal in the intersection $C(t)\cap C(u)$.

Write $H=C(u)$ and $\bar H=H/\langle u\rangle$. The image of $C_H(t)$ is normal in $C_{\bar H}(\bar t)$. Indeed on the inverse image of the latter centralizer the map $h\mapsto [t,h]$ is a homomorphism into the central subgroup $\langle u\rangle$ and its kernel is $C_H(t)$. Consequently if $O(C_{\bar H}(\bar t))=1$ the image of $U$ is trivial and so is $U$. This proves the three cases successively from the inner involution calculation in $U_6(2)=\mathrm{PSU}_6(2)$, since (13.5)(2) exhausts the classes in the first two Fischer groups. The case $\bar t=1$ just uses simplicity.

Here is the unitary calculation. An involution has an involutory lift $y$ to $\mathrm{SU}_6(2)$ since the scalar kernel is odd. Commutation with $y$ modulo scalars is genuine commutation since a nontrivial odd scalar times an involution cannot be an involution. Put $E=\operatorname{im}(y-1)$, a nonzero totally isotropic space since $(y-1)^*=(y-1)$ and $(y-1)^2=0$, with kernel $E^\perp$. The centralizer stabilizes $E$. In Witt blocks $E,W,E^\vee$ let $P$ be the kernel of the diagonal-block action of the stabilizer. It is a 2-group centralizing $y$, since $y-1$ maps the last block into the first and kills the other two. Hence a normal odd subgroup of the projective centralizer centralizes the image of $P$, and its lifts centralize $P$ by the same order argument for 2-elements.

In these blocks $P$ contains the maps with just a Hermitian block $D$ added in position $(1,3)$. If $A$ is the first diagonal block of a lift, then $ADA^*=D$ for every such $D$. Taking $D=vv^*$ gives preservation of each line and hence $A=\lambda I$. Over the field of four elements every nonzero $\lambda$ has norm one, so the last block is also $\lambda I$. If $W\ne0$, choose an orthonormal basis there. The block $L$ in position $(1,2)$ of an element of $P$ is arbitrary. Put $L^*$ in position $(2,3)$ and solve $D+D^*=LL^*$ using surjectivity of the trace on diagonal entries. Thus the middle diagonal block $B$ satisfies $\lambda L=LB$ for all $L$, giving $B=\lambda I$. The lift is scalar times a member of $P$, so its image has 2-power order. This proves the required vanishing.

The remaining class of the full $Fi_{24}$ is $t=dabc$ in (13.6)(4). Inside its centralizer the group $R$ generated by the 3-transpositions commuting with $t$ is normal, $R/O_2(R)$ is a perfect central extension of a nonabelian simple group by a group of order three, and $C_{Fi_{24}}(R)=\langle t\rangle$. Therefore $U\cap R$ embeds in the central group of order three. The conjugation action of $R$ on $U\cap R$ kills $O_2(R)$ because normal subgroups of coprime orders commute. It then factors through a perfect group into an abelian group, so it is trivial. This puts $U\cap R$ in $\langle t\rangle$, hence $U\cap R=1$. Now $[U,R]=1$ and $U=1$.

For outer involutions at $Fi_{22}$ the three cases (13.8)(3)–(6) have fixed groups of the following forms. The first is an automorphism group of a simple orthogonal group, the second $2\times\mathrm{Sp}_6(2)$ and the third an elementary abelian 2-group extended by a group of orthogonal type in dimension eight over the field of two elements. In the last case use the faithful action on the elementary group, so that any normal odd subgroup acts trivially and is trivial. This finishes the fixed-group calculation.

## 4. Substitution in the transfer

All links here have the same source revision. These are substitutions at the conclusions consumed by the argument.

* [CatalogueSchreierAssembly, 61–73](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatalogueSchreierAssembly.lean#L61-L73) uses solubility of the quotient by inner automorphisms. The isomorphism in §1 carries each $c_s$ to $c_{\theta(s)}$. It carries the entire inner subgroup onto the inner subgroup, proving precisely this assertion. The same §1 bounds give both sporadic inputs for the graph isomorphism argument, outer solubility and the square bound on the automorphism group.
* In [CatalogueUAlmostSimple, 91–155](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/CatalogueUAlmostSimple.lean#L91-L155) and [FooteLitCatalogueU, 10–23](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitCatalogueU.lean#L10-L23) a nontrivial odd core forces the original model to be Held and $\alpha$ outer. We retain the given Held identification and get $S<X$. This handles [the Monster case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/KProperComponentLocalBFrontier.lean#L17-L24) by exclusion. At $X=S$ all sporadic cases are excluded. The conclusions are also valid for the actual intermediate group at [the fixed-lift step](Lifts.md#1-odd-normal-image-across-a-central-2-kernel).
* At [Reduction, 669–796](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md42047359a2a/Reduction.lean#L669-L796), every non-Held case has trivial odd core in the fixed subgroup of any automorphism of order two. For the identity use $O(T)=1$. At [FooteLitCoreHe, 20–37 and 143–152](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitCoreHe.lean#L20-L152) the odd automorphisms are inner and the odd core in the **full automorphism centralizer** is abelian by §1 with $B_0=\operatorname{Aut}(T)$ and the Held calculation in §2.

For the arithmetical use take the resulting closed facts on the 26 fixed tables as in [the fixed-instance argument](../transfer.tex#L464-L499). Each is a bounded assertion about permutations, subgroups, centralizers and multiplication. Its truth has been proved above before using the fixed-instance rule. Conjugation by the specified isomorphism, projection to a subgroup image and comparison of subgroup orders in §1 are uniform operations on the supplied finite tables. No choice of a class representative in the native presentation is required, because the statements apply to all involutions with the indicated inner or outer status. This substitution gives no asserted matching of designated words with particular classes in a different application.

## 5. Editorial changes and verification

The revision described in the opening paragraph is the source of the old paragraph. The replacement is in [the main text, lines 86–294](section.tex#L86-L294), within the existing subsection now labelled `s07:sporadic-orders`. The statement of the proposition is unchanged. In [Supplement 07, §3](../T07.md#L68) and [Lifts, §1](Lifts.md#L26), replace the earlier citations of Models M1–M4 for the sporadic outer groups and odd cores by §§1–4 above. The Lie calculations in Models M5–M6 stay in force. The rational matrix argument for the Monster is no longer used for these conclusions.

### 5.1. Fixed comparison

The inputs to the equal-order test are the [output column of Table L](../../T29/Catalogue.md#table-l), the [maps and proof locations](../T29/Sources.md#5-earlier-project-proofs-for-the-other-positions), including [T7 for Thompson](../../T11/Thompson.md#t7-simplicity-from-the-index), and the [two diagram quotients](../T29/Sources.md#42-orders-and-the-exact-map-at-25). The exception argument is given in full in [lines 86–117](section.tex#L86-L117), using the published result specified in [Supplement 30, Edition §2](../T30/Edition.md#L13-L36). In particular the argument for simplicity at 23 is separate from equality of two matrix groups. The subsequent [multiplier calculation](../T16/section.tex#L187-L194) can use these isomorphisms. No multiplier bound is needed to eliminate the order coincidences here.

I checked the arithmetic again using the decimal orders in [Table L](../../T29/Catalogue.md#L23-L48), taking positions 19, 20, 24 and 25 in that order from [the diagram order list](../../T11/Checks.md#L26-L29). The 26 numbers are distinct and none is 20160. Repeatedly divide each number by the integers 2 through 71 in increasing order until each division leaves a nonzero remainder. Every final quotient is one. The odd-prime exponents of at least nine, in the form $(i,p,v_p)$, are

$$
 (15,3,9),(18,3,9),(19,3,13),(20,3,16),
 (23,3,10),(24,3,13),(25,3,20),(25,5,9).
$$

For each $r\ge3$ with $r^2\mid v_p$ put $q=p^{v_p/r^2}$. The residues of the candidate table order and of $q^{r^2}\prod_{j=1}^r(q^{2j}-1)/2$ respectively are as follows.

| $i$ | $(r,q)$ | Modulus | Table | Symplectic group |
|---|---|---|---|---|
| 15, 18 | $(3,3)$ | 11 | 0 | 8 |
| 20 | $(4,3)$ | 41 | 26 | 0 |
| 25 | $(3,5)$ | 71 | 0 | 69 |

### 5.2. Checks on the revised applications

* In [the balance argument](../T06/section.tex#L30-L54) the hypothesis covers every simple section of the indicated group, including the full numerator. In [the layer argument](section.tex#L451-L455) the group $H_b$ is proper in $G$. The required section is $D/Z(D)$ and the induced action is carried to the outer quotient by the isomorphism of §1. The separate centralizer calculation for general primes in Supplement 06 remains necessary. In [the maximal triple argument](../T06/section.tex#L222-L240), a model among the unbalanced outcomes supplies a catalogue witness by composition. The earlier classification of smaller sections suffices at these uses.
* At [the fixed lift](Lifts.md#L7-L26), $A\triangleleft KA\triangleleft C_X(\alpha)$ gives $A\le O(C_X(\alpha))$ through $O(KA)$. Apply the equality in §1 to the actual $X=I A\langle\alpha\rangle$. It allows $K<D$ and requires no splitting of $X$. In [the almost simple case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/FooteLitCatalogueU.lean#L10-L23) the Held identification keeps the strict inclusion since the involution is outer. In [standard recognition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/StandardRecognitionCatalogRoute.lean#L923-L940) and [the large degree case](../T13/section.tex#L204-L214), $X=S=G$ after recognition, so the outer Held case is impossible.
* For [Reduction, 669–796](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Md42047359a2a/Reduction.lean#L669-L796), the assertion in §4 includes the **full automorphism centralizer**. Put $B_0=\operatorname{Aut}(T)$ in [lines 119–136](section.tex#L119-L136). The identity case uses $O(T)=1$. The Held application requires only an abelian odd core and innerness of odd-order automorphisms. The odd core has order one or three and the outer group has order two. The graph bounds in §4 follow for the same 26 models. None of these applications needs a class label for a word.
* In [Supplement 22, lines 109–121](../T22/section.tex#L109-L121), the replacement for [the earlier Monster step](../T22.md#L151-L153) uses [AS (15.6)(1)–(2), p. 475](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=38). The names $F_1,F_2$ are fixed by the orders at the start of AS §15 and the *ATLAS* convention in §2 above. If $\pi:H\twoheadrightarrow F_1$ realizes a section of $X$ and $t$ is the specified involution, the restriction to $\pi^{-1}(C_{F_1}(t))$ followed by the quotient onto $F_2$ has kernel $\pi^{-1}(\langle t\rangle)$. Transport by the two fixed isomorphisms therefore gives the required Baby Monster section in $X$. The [Baby Monster lift](../T22.md#L136-L149) is unchanged. In particular it uses the nontrivial Sylow two-subgroup $R$ of the preimage of the central subgroup, with $D\le N_X(R)$, before taking the odd-rank bound.
* The [coprime argument](../T22/section.tex#L276-L285) and [the strongly embedded case](../T23/section.tex#L40-L61) use this exclusion on the original proper subgroup $X$. A subgroup in $X/\theta(X)$ or $X/B$ pulls back to a section of $X$. The inequality $e(X)\le e(G)$ follows from $N_X(R)\le N_G(R)$ for each nontrivial $2$-subgroup $R\le X$. No bound on $e$ of an arbitrary quotient is needed. The [identity section in the census](../T22.md#L226) is also allowed.

### 5.3. File checks

Only the two passages and the subsection label above changed in the paper sources listed below. The new bibliography file adds AS and Rowley–Taylor. The *ATLAS* and Kimmerle entries occur in [the shared bibliography](../T16/edition-bib.tex). The 19 keys across the main and two supplementary bibliographies were distinct at this check. I compiled both sections together using the main preamble and these bibliographies with Tectonic 0.17.0, cached resources only. The two-section test produced 13 pages with no missing characters, missing citations or box warnings. For cross-references to omitted sections I checked the full source set separately. Every label referenced in either edited section had exactly one definition.

| File | SHA256 before | SHA256 after |
|---|---|---|
| [T07/section.tex](section.tex) | `119a8dbc78a1624e35e79e0264e1e9c148a853275e2cb1b161ff8d46de00ac7e` | `b68ee912cd9f50fdb68a3f04a181065f214949bd56ec439fb53612a0f434c134` |
| [T22/section.tex](../T22/section.tex) | `3389cc72e13c30bce889c47007268e73b60cc8b1522fa68b0e9498d3a45b51b7` | `6fc531c4a95589729eb50e4576edb9e9e932e673fc3be7b6206f163b6edffe9e` |
| [T07/edition-bib.tex](edition-bib.tex) | new | `bcb6fa97fab1119205a270007aaaea5c2e6548642b5bf7530466d78d9eeeefbb` |

The original 103 lines of this record have SHA256 `b5ed1081b4a19db72f793cb4558b5249191abccd8e46cbcd40713fc3e7acc02e`.

## 6. Correction to §2 and replacement of the Fischer input

This addendum supersedes the first two sentences of [the fourth Baby Monster case in §2](#2-fixed-groups-of-involutions). The preceding version of this record has SHA-256 `9bf114ac02a57b1975dbd8eac8464e698becfd228a3bc7f334991eb888ac57f2`. I misread the last operator in [AS, p. 474, (15.3)(7)](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=37). I checked the printed page again. For $H=C_{\mathrm B}(\theta)$, the first occurrence is $O_2(H)$, the largest normal $2$-subgroup. The centralizer assertion at the end concerns $O^2(H)$, the intersection of normal subgroups of $2$-power index. The earlier assertion here about $C_{\mathrm B}(O_2(H))$ is false.

Indeed $O_2(H)$ lies in a Sylow $2$-subgroup $S$ of $\mathrm B$ and contains $\theta$. Thus $1\ne Z(S)\le C_{\mathrm B}(O_2(H))\le H$. If this centralizer had order two then $Z(S)=\langle\theta\rangle$ and $S\le H$, although $|H|_2=2^{38}<2^{41}=|\mathrm B|_2$. See [Large §§1–3](Large.md), SHA-256 `68af68e9e90d7e62436771dc404cc6ebe2bf6a083309135b0620f966aa53e238`. The valid proof uses [van Bon §3.25, p. 392](https://ir.cwi.nl/pub/2336/2336D.pdf#page=16). The successive factors have orders $2^9,2^{16}$, then the simple group $D_4(2)$, then order two. Projecting and intersecting down this series proves $O(H)=1$. The [revised section, lines 181–183](section.tex#L181-L183), SHA-256 `315cf0c102eda2d013091ec76bc5e06f80a6ff11f9a3f309742843078eb5f42f`, uses this argument. Neither assertion about a centralizer of an operator is needed.

For $J_4$ and the three Fischer groups use [Fischer §§1–2](Fischer.md) in place of the last paragraph of §2 and §3 above. That proof uses the prime-order centralizer values of the published electronic tables directly. It includes the full automorphism groups and avoids the unpublished Fischer source behind AS (13.1). These changes preserve the odd-core conclusions for actual intermediate groups and all the uses listed in §4.
