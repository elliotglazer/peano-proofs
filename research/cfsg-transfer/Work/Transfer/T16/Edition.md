# The marked central cover of $M_{22}$

## 1. The two uses in §24

For [applications 24.12–13](../APPLICATIONS.md) we prove directly that the multiplier of the specified permutation group $X$ is cyclic of order $12$. In the specified presentation of the perfect cover, $y^{11}$ generates the kernel. In particular the centre of every perfect group with central quotient $X$ is cyclic of order dividing $12$ and its $2$-part has order at most four.

All source links below use AxiomMath/CFSG at `a41915e0ff87cecea74bdae2913db9b498a39c90`. The $M_{22}$ case of [TableFromLedger](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec4/Census/Karpilovsky/Coordinator/TableFromLedger.lean#L30-L38) calls [ProvedRows](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec4/Census/Karpilovsky/Coordinator/ProvedRows.lean#L51-L58), which uses [SmithB45HM22Cover](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/SmithB45HM22Cover.lean#L18-L39). Thus the order calculation shares the cover input of the [cyclicity theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/M22Multiplier.lean#L80-L116). The separate `hBig` and `fi23_three` issues are treated in [T30](../T30/Edition.md).

The [three premises](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/M22MultiplierCert.lean#L14-L23) are the ten word tests `h`, a presentation bound `hbd` and a cover bound with a specified word order `hcov`. The source supplies them by [TabCheck](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Kernel/MatCC/M22/TabCheck.lean#L23-L28), [two coset certificates](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Certificate24093.lean#L17-L21) and [seven central relations followed by a monomial action](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Kernel/Multipliers/M22Cov.lean#L162-L265). The inspected source pack indexes the auxiliary data for the last two calculations but lacks required binary blobs. The proof here replaces those calculations. It makes no claim to have replayed their binary certificates.

## 2. The group and the base presentation

Write $X=\langle A,B\rangle$ for the [native permutations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L37-L39). In [the input and word tests](m22.py#L7-L55), `A,B,Bi` are the arrays `tabA,tabB,tabBi`, and `wx,wy,ra,rb` are in order the two generator words and the two recovery words of [M22MultiplierInputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/M22MultiplierInputs.lean#L12-L58). The letters $\pm1,\pm2$ denote the first and second generators with the indicated signs. The [table fold](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/SurjA.lean#L18-L26) uses [composition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Th/Tables.lean#L18-L21) $ab(i)=a(b(i))$. All entries lie between $0$ and $21$. The commutator is $[a,b]=aba^{-1}b^{-1}$.

Set $x=wx(A,B)$ and $y=wy(A,B)$. The six words $R$ are

$$
x^4yx^{-1}yx^{-1}y,\quad x^2yx^{-1}y^{-1}xy^2x^{-1}y^{-1},
\quad y^{11},\quad x^5,\quad (xy^{-1})^3,\quad (xy^2)^5.
$$

Put $U=xy^{-2}$ and $V=x^{-2}y^{-1}x^{-1}y$. The tests verify $A=A^{-1}$ and `Bi` $=B^{-1}$, all six words trivial, and

$$
x=c_x=[y^{-1}x^{-1}y,x^{-1}][xy,x^2y^{-1}],\qquad
y=c_y=[U,V],\qquad ra(x,y)=A,\quad rb(x,y)=B.
$$

Substitution is composition of words, so this proves `h`. In particular $x,y$ generate and $X$ is perfect.

The [orbit calculation](m22.py#L137-L163) uses the unordered pair of subsets $\{\{0,1\},\{2,9\}\}$. If $t_i$ transports the initial point to $i$, the non-tree edges give the stabilizer generators $t_{gi}^{-1}gt_i$ by telescoping along paths, with reversed edges giving inverses. The orbit has $3465$ members and the set of these generators is closed under multiplication and has $128$ members. Hence it is the full stabilizer $P$, and

$$
h_X=|X|=3465\cdot128=443520=2^7\,3^2\,5\cdot7\cdot11 .
$$

The [point calculation](m22.py#L333-L361) verifies transitivity on $22$ points. Two commuting independent elements of order three in the stabilizer of $0$ generate $Q$ of order nine fixing only $0$. A central permutation therefore fixes $0$ and every point. Thus $Z(X)=1$.

For `hbd`, [coset_bound](m22.py#L58-L134) starts with a $y$-loop at $\langle y\rangle$ in the abstract presentation $\langle x,y\mid R\rangle$. Each new row denotes the right coset obtained from a known row by its indicated letter. Insert inverse edges simultaneously. Read a relator loop from both ends along known edges and fill gaps with fresh rows until its last edge is forced. When two rows must coincide, retain the smaller and identify conflicting targets for each letter, resolving these identifications in turn. Each identification is valid for the actual cosets by the relator or by equality of inputs of the same map. The queue adds at most four entries per successful merge. After $174254$ allocations, below the stated cap, the $40320$ surviving rows have all transitions, inverse transitions and relator loops checked. Completeness represents every coset by induction on word length, even if representatives repeat. Thus the order is at most $11\cdot40320=h_X$. Surjectivity onto $X$ gives equality.

## 3. A finite cover and the restriction bound

Let $D$ have the [cover relators](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Multipliers/CoverWords.lean#L19-L29), making the six words central and imposing $x=c_x,\ y=c_y$. Then $D$ is perfect and $M=\ker(D\to X)$ is generated by the six central words by §2. For any subgroup $H$ of finite index in $D$, transfer to $H/H'$ takes a central $m\in H$ to $m^{[D:H]}H'$. Indeed multiply the transporter labels $t_{gi}^{-1}gt_i$ over $D/H$ modulo $H'$. This is a homomorphism by permutation of the indices, hence trivial. Taking $H=M$ kills $M$ by $h_X$, so $D$ is finite.

For a central extension of $X$ choose any lifts of $x,y$, then replace them by $c_x,c_y$ on these lifts. The new lifts satisfy the cover relations since changes by central elements preserve all commutators. This defines the unique map from $D$ over $X$. It is onto for a perfect extension since the image times the central kernel is everything. Consequently $D$ identifies over $X$ with the cover in the [finite Hopf theorem](../../Papers/transfer.tex#L1382-L1401) by composing their unique maps. In particular $M$ is its multiplier.

For $H$ the preimage of a Sylow $p$-subgroup, transfer gives $M_p\le H'$ since the index is prime to $p$. For $p\ge5$ the Sylow subgroup is cyclic and $H$ abelian. For $p=3$ take $Q$ above. Now $H'$ is generated by the commutator of the two lifts, central and killed by three since their cubes are central. Hence $|M_3|\le3$.

For $C_q=\mathbb Z/q$ with $q=2,128$, take normalized factor sets on $X$ with multiplication $(u,g)(v,k)=(u+v+f(g,k),gk)$. Their classes modulo $\delta b(g,k)=b(g)+b(k)-b(gk)$ correspond to $\operatorname{Hom}(M,C_q)$. Indeed the unique map from $D$ restricts to a character $\chi$ on $M$. Conversely $(D\times C_q)/\{(m,-\chi(m)):m\in M\}$ recovers the extension by the induced map, which is onto with precisely the indicated kernel before passage to the quotient. Sections differ by exactly such a $b$. For $q=128$ the number of classes is $|M_2|$. In fact $128M_2=0$, so on adjoining a generator $g$ of order $d$ modulo a subgroup, each character extends in exactly $d$ ways. The prescribed value on $dg$ is killed by $128/d$ and therefore divisible by $d$ in $C_{128}$.

For $S\le X$ choose representatives $t_i$ of $X/S$ and put $a(g,i)=t_{gi}^{-1}gt_i$. A normalized cocycle on $S$ gives one on $X$ by

$$
(Tf)(g,k)=\sum_i f(a(g,ki),a(k,i)).
$$

The identity $a(gk,i)=a(g,ki)a(k,i)$ proves the cocycle equation by reindexing the sum and carries coboundaries to coboundaries. Applied to a restriction from $X$, this operation multiplies the class by $[X:S]$. To see this, write lifts in the global extension as $\hat g\hat t_i=\hat t_{gi}\widehat{a(g,i)}$ times the central scalar $u(g,i)$. Associating $\hat g\hat k\hat t_i$ both ways gives $[X:S]f=T(f|_S)+\delta(\sum_i u(-,i))$. Thus restriction to $P$ is injective for these $q$.

For each $P$-orbit representative $tP$ on $X/P$ put $J=P\cap tPt^{-1}$. A restriction must satisfy

$$
f(v,w)-f(t^{-1}vt,t^{-1}wt)=\delta b(v,w)\qquad(v,w\in J)
$$

for some $b$ on $J$, since conjugation by a lift of $t$ identifies the two extensions there. Only necessity is used.

## 4. The calculation on $P$

[Choose seven elements](m22.py#L166-L203) $g_0,\ldots,g_6$ successively outside the preceding subgroup, normalizing it and squaring into it. The descending square-free words $W(v)$ give unique representatives by the successive index-two steps. Choose lifts of these seven generators in an extension by $C_q$ and use these words for the section. For $i\le j$ write the product of the lifted $g_i,g_j$ as the lift by $W(g_i g_j)$ times a central scalar $r_{ij}$. Index the $28$ coordinates by $i+j(j+1)/2$ starting at zero.

For each $W(v)W(w)$, replace the leftmost offending pair and record its coordinate. All products finish within $35$ replacements with the checked normal word $W(vw)$. The resulting factor set is $f(v,w)=C(v,w)\cdot r$, where $C$ counts replacements. Impose

$$
C(v,w)+C(vw,s)-C(w,s)-C(v,ws)
$$

paired to zero with $r$ for all $v,w\in P$ and $s$ among the seven generators. There are $4422$ distinct integer rows including zero. These imply full associativity by induction on the last word. For last word $zs$, combine the equations for $(v,w,z),(vw,z,s),(v,wz,s),(w,z,s)$. Normalization holds from the empty word. Thus every solution produces an extension. Products in descending order introduce no scalar, so the section in this extension is precisely the prescribed one, and each offending pair recovers $r_{ij}$. All changes of lifts act by adding

$$
u_i+u_j-\sum_{k\in W(g_i g_j)}u_k
$$

in that coordinate. This accounts for exactly the equivalences of extensions over $P$ fixing the kernel, as such an equivalence sends each chosen lift to one differing by a central element.

The [intersection equations](m22.py#L205-L236) use fresh unknowns $b(v)$ for $v\in J$ other than $1$, with $b(1)=0$. The nontrivial intersections for representatives other than $P$ occur $11,13,6,7,3,2$ times at orders $2,4,8,16,32,64$ respectively. Eliminate each set of $b$ variables separately, then intersect the residual equations on $r$.

In [project](m22.py#L238-L267), take a nonzero pivot in the column with least $2$-adic valuation and multiply its row by an odd unit making the pivot a power $d$ of two. Subtract multiples to clear that column. Retain the pivot row multiplied by $q/d$, which requires divisibility of its remaining part by $d$. Each solution of the residual system lifts in precisely $d$ ways. A zero column gives $q$ choices. This proves the fibre counts also for $q=128$.

Write $Z$ for the number of associative vectors, $H_0$ for the kernel size of the change-of-lifts map and $L$ for the number of vectors left after the intersection tests. The [counts](m22.py#L311-L331) give the following values. The final column is explained in §5.

| $q$ | $Z$ | $H_0$ | $L$ | $LH_0/q^7$ | Size of word image |
|---|---|---|---|---|---|
| $2$ | $1024$ | $8$ | $32$ | $2$ | $2$ |
| $128$ | $2^{53}$ | $8$ | $2^{48}$ | $4$ | $4$ |

The intersection tests are invariant under changes of section. Hence the fifth column counts candidate restriction classes. The second row proves $|M_2|\le4$.

## 5. Detecting the specified generator

We need the order of the particular word $\zeta=y^{11}$ in $D$. For any cocycle on $S=P$ or $Q$ use the extension of $X$ associated to $Tf$. An element over $g$ can be represented by the arrows $i\mapsto gi$ carrying arbitrary lifts of $a(g,i)$ in the extension of $S$. Multiply by composing the arrows and multiplying their labels, the left factor acting last. The kernel consists of arrays of central elements. Quotient by the arrays with sum zero, a normal subgroup since conjugation permutes entries. Choosing each label with scalar zero now gives precisely the defect $Tf$.

In this extension the image of $y$ under the unique homomorphism of §3 is $[\hat U,\hat V]$ for **any** lifts of $U,V$, by the commutator formula. [The word calculation](m22.py#L269-L308) therefore follows $V^{-1},U^{-1},V,U$ in that order eleven times. If the current label projects to $h$ and the next arrow has label projecting to $g$, add $f(g,h)$ and replace $h$ by $gh$. For an inverse arrow also subtract $f(g,g^{-1})$, the scalar correction for inversion. Every cycle of $y$ on $X/S$ has length eleven, checked in the loop. Its eleven initial positions give cyclic permutations of a product projecting to $1$. The products are conjugate and central, so it suffices to evaluate once and multiply by eleven.

For $P$, using $C$ produces the linear form $\lambda$ printed in [m22.txt](m22.txt). Adjoining $\lambda=0$ to the surviving equations and dividing $L$ by the new solution count gives the final column. In particular an actual cocycle gives a value of order four in $C_{128}$. Every such cocycle can be transferred, irrespective of whether its class is itself a restriction.

For $Q$ use the determinant $f((i,j),(k,l))=il-jk$ over $\mathbb F_3$ in the basis of §2. Bilinearity gives the cocycle identity. The [representatives](m22.py#L333-L378) are the products of the $22$ point transporters by $2240$ representatives of $X_0/Q$ in the point stabilizer of order $20160$. The same calculation on $49280$ cosets gives $1$ modulo three.

Consequently $12$ divides the order of $\zeta$. The upper bounds give $|M|\le12$, so $M=\langle\zeta\rangle$ has order twelve and $|D|=5322240$. This proves `hcov` and supplies the marked kernel in [C48SporCoverM22](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L113-L145). The universal map of §3 sends $M$ onto the kernel of every perfect central extension. Equal-order perfect covers have the same kernel in $D$ by cyclicity, as required in [SmithB45HM22Cover](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/SmithB45HM22Cover.lean#L51-L76). In particular taking the projection modulo the centre proves [the $2$-group assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSporadicStandard/CentralTwoM22.lean#L21-L28).

For the arithmetic application these are fixed finite checks. The presentation bound uses a bounded list of elementary coset deductions. The equalities proving centrality and the transfer identities on the six central words use only the fixed transversal and finite word calculations. One can use the resulting fixed finite table of $D$ throughout, identifying it with the finite Hopf cover by uniqueness. The passage to varying perfect groups uses only the map given by the two corrected lifts and the finite cyclic kernel.

## 6. Replay

Run `python -I -B -X utf8 m22.py` in this directory with assertions enabled. The recorded run used CPython 3.12.14, MSC v.1944, 64-bit AMD64. The [script](m22.py) requires only standard integer and tuple operations, lists, dictionaries, sets and `itertools.product`. It uses exact equality, no random choices or external data. The recorded [standard output](m22.txt) corresponds to exit status zero. Both files use UTF-8 without BOM, LF endings and a final newline.

| File | SHA-256 |
|---|---|
| `m22.py` | `cec2d8555b53c439ecd223f1a0adadaf171545775cca3323f506961dbdcb2d84` |
| `m22.txt` | `2f77c9f2f5d33395d041042ee032774452f12be5ee81c06539acab41549713cc` |

The first negative control reverses the sign of the first letter of the first relation and requires failure on the native group. The second replaces $\zeta$ by $\zeta^2$ in the test modulo two and verifies that its image is then trivial while the original image is nontrivial. The elimination check $2x+y=0\bmod 8$ requires residual row $4y=0$ and fibre size two.

## 7. Addendum for Corollary 24.2 on centres

### 7.1. Scope of the replacement

This addendum supersedes the source route for applications 24.12–13 of the preceding edition. The [revised proof](section.tex#L178-L231) preserves the corollary and the original labels. It replaces the appeals to the ledger and the cyclicity certificate in [Supplement 16, M3](../T16.md#L290-L339), [the earlier reading](Reading.md#L107-L116), [the fixed bounds](../T11/Bounds.md#L60-L66) and [the model comparison review](../T29/Reading.md#L10) **for these conclusions**. In particular it does not need the separate large-prime or $Fi_{23}$ three-primary inputs described in [Supplement 30, Edition §1](../T30/Edition.md). Sections 1–6 above supply the actual marked calculation. None of the missing binary certificates is treated as replayed.

| File and scope | SHA-256 |
| --- | --- |
| `section.tex` before this change | `f8c629237494a82f28f9535f4e63069caeddc5b9bbeaefc36cb9b32d6e23300b` |
| `Edition.md` before this addendum | `dbffc910e25c08c39de4e0c23e8c796963ee3c73fed167b6ebcc8994ef59fd9b` |
| [Revised section](section.tex) | `ff187fd12981d61613642f1c4f1bb924053e8d7e450f60e79cf7d569e7821faf` |
| [Shared bibliography entries](edition-bib.tex) | `d7a44ce235297c6edf1ba1ef251ba5b22bf051358c58859694f48faff583125d` |
| [Supplement 30, Edition](../T30/Edition.md) | `9cb069ec25af9a52545cad0b62f0da59cd429ebeb2616a63cd1ee1cf6e37e585` |
| [Supplement 29, Sources](../T29/Sources.md) | `e802d49ba2b2e6a6fa7df0ecf78f0c7cf5e7ceddae07e8b07ca9a96c5c47ecb7` |
| [§15 order comparison as checked](../T07/section.tex#L86-L117) | `0192693559deb5075064ecf6743152360b795cf6ee5c9b81db6d995a31d5a620` |

### 7.2. Fixed groups and scope of ordinary classification

I checked the printed Table 1 on p. viii, the meaning and cyclicity of column M on p. ix and the universal-cover convention on p. xvii, §1 of the [1985 Clarendon ATLAS][a16]. The book and journal details are in [the shared entries](edition-bib.tex). The [corrections index][w16], [Norton list][n16] and [Improvements II][i16] leave this input unchanged. In Table 1 the correction at $O'N$ interchanges the placement of the factors $5,7^3$. The map correction for $Fi_{24}'$ concerns a different page. In [Kimmerle, §2, p. 263][k16] the assertion after Proposition 2.2 concerns pairs of finite simple groups of equal order. It does not require an isomorphism of group algebras. I found no correction affecting that assertion.

Apply this comparison only to the fixed presentations of [§12](../T29/section.tex) with the simplicity and exact orders of [Table L](../../T29/Catalogue.md#table-l) and [the individual arguments](../T29/Sources.md#5-earlier-project-proofs-for-the-other-positions). At 23 use [T7](../../T11/Thompson.md#t7-simplicity-from-the-index) after the index calculation. At 20 use the simple index-two group, and at 24 and 25 retain [the actual diagram quotients](../T29/Sources.md#42-orders-and-the-exact-map-at-25). These inputs are independent of Corollary 24.2.

The order exclusion in [§15](../T07/section.tex) and [Supplement 30, Edition §2](../T30/Edition.md#2-identifying-the-fixed-groups-in-the-published-table) has the following checks. No listed order is $20160$. For the other pair one order is that of $PSp_{2r}(p^f)$ with $p$ odd and $r\ge3$, of $p$-valuation $fr^2$. The odd valuations of at least nine in the table are $9,10,13,16,20$ at three and $9$ at five. Only $f=1$ and $r=3,4$ remain. At $3^9$ the two candidates require $11$, absent from the symplectic product. At $3^{16}$ the product contains $41$ from $3^8-1$, absent at $Fi_{24}'$. At $5^9$ the product lacks $71$ required by the Monster. Thus ordinary identification applies to all twenty-six fixed tables. I used the published numerical input for this list. The alternative diagram proof of Supplement 30, Edition §3 is optional.

For $h=|X|$, [the finite Hopf theorem](../transfer.tex#L1382-L1401) computes a table of size at most $h^{1+h^2}$ and its map to $X$. The kernel has the published convention by uniqueness over the perfect base. Order and existence of a generator are primitive recursive tests of each fixed construction. [The closed calculation rule](../transfer.tex#L464-L481) gives the corresponding proofs on numerals. In $I\Sigma_1$ for a varying quasisimple $L$ compose the given map $L\to L/Z(L)$ with the specified identification with $X$. Every preimage under $U_X\to L$ of an element of $Z(L)$ maps to one in $X$. This proves surjectivity on kernels as the map to $L$ is onto by perfectness. The classification input is wholly in the ordinary comparison of the fixed models.

### 7.3. Consumer checks

All source paths in this subsection use the revision in §1.

* In [the rank-three census][r16], lines 34–40, the nontrivial orders are twelve at position 2, six at 13 and 18, three at 7, 10, 14 and 20, and two at 1, 6, 9, 12, 15 and 24. The other thirteen entries have order one. Relabelling the Hopf construction via §12 gives the first conjunct. The separate [native O'Nan model][o16] at position 14 has multiplier order three by the same map. This handles the nontrivial $2$-centre contradiction at lines 134–143. At lines 233–266 the nontrivial $2$-centre and divisibility leave at $M_{22}$ just orders two and four. The separate rank test for the double cover is still needed. This replacement supplies no rank or fusion tests.
* [The sporadic reduction][s16], lines 13–32 and 107–171, needs divisibility by four at $M_{22}$, by two at the eight other even entries, and by one elsewhere for a $2$-group centre. Its first input also requires cyclicity at $M_{22}$. The revised proof supplies all of these before any standardness assumption. In [the standard-subgroup split](../T08/section.tex#L230-L265) the ambient group is simple with the proper-section hypothesis, standard subgroup and cyclic centralizer Sylow subgroup. The involution centralizers have trivial odd cores. [The residual alternative](../T15/section.tex#L390-L423) supplies the $2$-group condition and excludes Held. The extra $M_{12},J_2$ exclusions of double covers remain the separate lemma `s08:double`. [Proposition 24.3](section.tex#L235-L274) still sends $M_{12}$ to $Co_3$, $2.HS$ to $HN$, $2.Fi_{22}$ to $Fi_{23}$ or $Fi_{24}'$, and $2.B$ to $M$. The $M_{22}$ exclusion in [child 4][c16] takes the quotient even for a centre of order four.
* For [the signalizer and Held arguments][h16], lines 1158–1165 and 1328–1333, the entire multiplier of $He$ is trivial. This gives the [required statement][hh16] without restricting the centre to a $2$-group. The Harris identification at the second site also receives the separate general $2$-centre bound. Its [application in Supplement 14](../T14.md#L125) bounds the perfect cover over a specified quotient, without bounding the ambient group. Proposition 24.1 and the last four Lie rows of the corollary are unchanged. Their $2$-parts have exponent two, so only the cyclic images there have order at most two.
* The order of a multiplier alone would leave the word in [the quasithin application](../T20.md#L237) unidentified. Comparing the [marked inputs][m16] and the [commutator convention][d16] with §§2–5 gives $y^{11}$ as the central word. The two transferred factor sets detect images of orders four and three. The unique map over the marked base sends this generator to a generator of the kernel of each perfect quotient cover. This supplies the precise cyclic subgroup in [C48SporCoverM22][q16]. In [SmithB45HM22Cover][b16], two equal-size perfect covers give subgroups of equal index in this same cyclic kernel, hence equal subgroups and an isomorphism over the base. This argument leaves the specified actions and marked maps in [the triple-cover hypothesis](../T20/section.tex#L201-L219) intact.

I reran the check of §6 with CPython 3.12.14, MSC v.1944, 64-bit AMD64, using `python -I -B -X utf8 m22.py`. Exit status was zero. All output lines matched [the recorded output](m22.txt), including both negative controls, and the nonunit pivot assertion passed. The two hashes in §6 are unchanged. No evaluation of a general sporadic multiplier program is assumed.

[a16]: https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf#page=8
[w16]: https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlas.html
[n16]: https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlasmods.pdf
[i16]: https://brauer.maths.qmul.ac.uk/Atlas/info/fullatlasmods.html
[k16]: https://revistas.usp.br/resenhasimeusp/pt_BR/article/download/75099/78663/0#page=3
[r16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec4/Census/Item44TwoCoverList.lean#L34-L266
[o16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L173
[s16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSporadicStandard/Reduction.lean#L13-L171
[c16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/EvenSporadicStandard/Frontier/Child4.lean#L20-L36
[h16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/KProperComponentLocalBLeavesFlat.lean#L1158-L1333
[hh16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/HeMultiplier.lean#L105-L119
[m16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/M22MultiplierInputs.lean#L12-L58
[d16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Multipliers/CoverWords.lean#L19-L29
[q16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L113-L145
[b16]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/SmithB45HM22Cover.lean#L51-L76
