# Odd cores in the involution centralizers of the four automorphism groups

## 1. Data and scope

This replaces the $J_4$ and Fischer paragraphs in [the selection argument](section.tex#L204-L282), at SHA-256 `b68ee912cd9f50fdb68a3f04a181065f214949bd56ec439fb53612a0f434c134`. The original source comparison is in [Edition §§1–4](Edition.md), SHA-256 `9bf114ac02a57b1975dbd8eac8464e698becfd228a3bc7f334991eb888ac57f2` before the subsequent addendum. The question concerned the use of unpublished Fischer material behind Aschbacher–Seitz (13.1) in [Osaka J. Math. 13 (1976), 439–482, §13](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=31). This is a question about the source of the local information. The proof below makes no use of (13.1)–(13.8), the presentation by 3-transpositions, any centralizer shape, or any assignment of a particular presentation word to a conjugacy class. It also replaces the need to use the suborbit paper for $J_4$.

For $T=J_4,\mathrm{Fi}_{22},\mathrm{Fi}_{23},\mathrm{Fi}_{24}'$ put $G=\operatorname{Aut}(T)$ with $T$ identified with the inner subgroup. For **every** involution $t$ of $G$ I prove $O(C_G(t))=1$, where $O$ is the largest normal subgroup of odd order. This is uniform over the four fixed identifications of [Edition §1](Edition.md#1-the-identification-and-the-marks). In particular $G=\mathrm{Fi}_{24}'{:}2$ in the last case. The two outer classes there are included.

### The mathematical tables used

The numerical input is the published electronic reference R. A. Wilson, P. Walsh, J. Tripp, I. Suleiman, R. A. Parker, S. P. Norton, S. Nickerson, S. Linton, J. Bray and R. Abbott, [*ATLAS of Finite Group Representations*, version 3.004](https://brauer.maths.qmul.ac.uk/Atlas/v3/), Queen Mary, University of London. I checked the four versioned group pages linked below, including the headings above the tables and the version in each footer, on 19 December 2026. The [edition index](https://brauer.maths.qmul.ac.uk/Atlas/) identifies version 3 as no longer maintained. I use the numerical conjugacy tables of this edition directly, in columns “Conjugacy class” and “Centraliser order”. No class representative program, group construction, generated character-table query, test of a word, or computer algebra calculation of a centralizer is an input.

The order of the element is the numerical part of its class name. The orders in the lists below are in alphabetic class order within each order of elements. Repetitions are retained. Rows giving only words for several algebraically conjugate classes with a blank order are not additional classes. The first column in the group table below links to the exact reading copy. In the extension cases take the **second** conjugacy table. Odd-order elements of the extension belong to $T$ but their centralizers are taken in the extension.

| Group $G$ | Table and rows with centralizer orders | Involution classes in $T$ | Outside $T$ |
|---|---|---|---|
| [$J_4$](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/J4/) | $J_4$, $1A$ through $66B$ | $2A,B$ | none |
| [$\mathrm{Fi}_{22}{:}2$](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/Fi22) | $\mathrm{Fi}_{22}{:}2$, $1A$ through $42A$ | $2A,B,C$ | $2D,E,F$ |
| [$\mathrm{Fi}_{23}$](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F23/) | $\mathrm{Fi}_{23}$, $1A$ through $60A$ | $2A,B,C$ | none |
| [$\mathrm{Fi}_{24}'{:}2$](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F24/) | $\mathrm{Fi}_{24}'{:}2$, $1A$ through $84A$ | $2A,B$ | $2C,D$ |

Here and below the shortened row names $22,23,24$ mean exactly the groups in this table. In the two index-two cases the first conjugacy table is that of the normal simple group. One can check the inner labels directly by the unchanged class sizes, with centralizers doubled, on passage to the second table. The proof only needs all the rows of the second table.

Let $H=C_G(t)$, $s=v_2(|H|)$ and $a=v_3(|H|)$. The entries in the following display are $|H|$ and the two valuations, in every case taking $G$ as specified above.

| $G$ | Class | $\#H$ | $(s,a)$ |
|---|---|---:|---|
| $J_4$ | $2A$ | 21799895040 | $(21,3)$ |
| | $2B$ | 1816657920 | $(19,2)$ |
| $22$ | $2A$ | 36787322880 | $(17,6)$ |
| | $2B$ | 106168320 | $(18,4)$ |
| | $2C$ | 3538944 | $(17,3)$ |
| | $2D$ | 2090188800 | $(14,6)$ |
| | $2E$ | 6635520 | $(14,4)$ |
| | $2F$ | 5806080 | $(11,4)$ |
| $23$ | $2A$ | 129123503308800 | $(18,9)$ |
| | $2B$ | 73574645760 | $(18,6)$ |
| | $2C$ | 318504960 | $(18,5)$ |
| $24$ | $2A$ | 516494013235200 | $(20,9)$ |
| | $2B$ | 321052999680 | $(22,7)$ |
| | $2C$ | 8178940946586009600 | $(19,13)$ |
| | $2D$ | 441447874560 | $(19,7)$ |

For clarity these are the odd prime rows needed for the inequalities. The primes in the last column exhaust those $\ge5$ dividing at least one $|H|$ on that row. Thus there is no assumption concerning uninspected primes.

| $G$ | Orders on $3A,3B,\ldots$ | Their $2$-valuations | Prime and orders in its classes |
|---|---|---|---|
| $J_4$ | 2661120 | 8 | $5\mapsto6720$, $7\mapsto840,840$, $11\mapsto31944,242$ |
| $22$ | 39191040, 5038848, 279936, 34992 | 9, 8, 7, 4 | $5\mapsto1200$, $7\mapsto84$, $11\mapsto22$ |
| $23$ | 13756055040, 1632586752, 37791360, 944784 | 9, 10, 7, 4 | $5\mapsto25200$, $7\mapsto840$, $11\mapsto44$, $13\mapsto78,78$ |
| $24$ | 89139236659200, 4848782653440, 28570268160, 306110016, 76422528 | 13, 11, 9, 6, 7 | $5\mapsto1814400$, $7\mapsto35280,4116$, $11\mapsto264$, $13\mapsto468$, $17\mapsto34$, $23\mapsto46,46$ |

### Other editions and checks

The identification with the groups of J. H. Conway, R. T. Curtis, S. P. Norton, R. A. Parker and R. A. Wilson, [*ATLAS of Finite Groups*, Clarendon Press, Oxford, 1985](https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf#page=1), uses Table 1 and its column conventions, pp. viii–ix, as in [Edition §1](Edition.md#1-the-identification-and-the-marks). In particular the outer orders are $1,2,1,2$ in the order here. The first rows of the electronic tables have orders $86775571046077562880$, $129123503308800$, $4089470473293004800$, $2510411418381323442585600$, respectively, as obtained by multiplying those orders of outer groups by the simple orders.

I also checked the decimal orders in the first block of the printed $J_4$ table, pp. 188–190, against the electronic rows. On the scanned table the numbers are continued vertically across the first two lines. In particular the two initial involution columns begin with $2179$ over $9895040$ and $18166$ over $57920$. The $3A$ column has $26$ over $61120$. The two $7$ classes have the same centralizer order. The digital table distinguishes the two algebraically conjugate columns. On the Fischer character pages the scanned text does not return every number legibly, so the numerical statements used above are specifically those of the electronic edition. They do not depend on guessing any digit in the scan.

For an additional published check of the involutions, J. van Bon, [*On Distance-Transitive Graphs and Involutions*](https://ir.cwi.nl/pub/2336/2336D.pdf#page=13), Graphs and Combinatorics **7** (1991), 377–394, gives the conventions on p. 377 and the relevant centralizers in §§3.20–3.22, pp. 389–391. Section 3.20 concerns only the three maximal centralizers $2A,2B,2D$ in the **simple** $\mathrm{Fi}_{22}$. Their orders $18393661440,53084160,1045094400$ have to be doubled here. For $2D$ the outer element itself supplies the other coset. For $2A,2B$ the two sets of points and edges of the transposition graph are preserved under automorphisms, equivalently one can compare the two tables directly. Section 3.21 lists the three classes in $\mathrm{Fi}_{23}$. Section 3.22 specifies all four centralizers in the **full** last group. In particular at $2C$ it gives $2\times\mathrm{Fi}_{23}$, of order $8178940946586009600$, and at $2D$ the order is $2\cdot4\cdot|\mathrm{PSU}_6(2)|\cdot6=441447874560$. No assertion about the three nonmaximal cases in the first group is drawn from §3.20.

I compared [Wilson's correction index](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlas.html), [Norton's list](https://webspace.maths.qmul.ac.uk/r.a.wilson/Atlasmods.pdf), [the further corrections](https://brauer.maths.qmul.ac.uk/Atlas/info/newatlasmods.html) and [the second improvements list](https://brauer.maths.qmul.ac.uk/Atlas/info/fullatlasmods.html). The changes at pp. 160 and 163 concern additional columns at order twelve and the structure of the $2B$ normalizer. At p. 177 there are added normalizer descriptions. The count in the map on p. 207 is immaterial. These changes do not alter any prime-order centralizer value used above. Neither the power maps nor the structure of the $2B$ normalizer is used.

## 2. Odd core calculation

Set $U=O(H)$. For $1\ne x\in U$, normality gives $x^H\subset U\setminus\{1\}$. It follows that

$$
 |C_G(x)|\ \ge\ |C_H(x)|=\frac{|H|}{|x^H|}
            \ >\ \frac{|H|}{|U|}\ \ge\ 2^s.
$$

Whenever a prime divides $|U|$ we may take $x$ of that order by Cauchy's theorem. For completeness, cyclic rotation on the tuples of $p$ entries from $U$ with product one has $|U|^{p-1}$ points. Its orbits of size one are precisely the constant tuples with $x^p=1$. Their number is a multiple of $p$ and at least one.

In $J_4$ both odd parts divide $3^3\cdot5\cdot7\cdot11$. For each of $5,7,11$ the centralizer order is at most $31944<2^{19}$. Thus $|U|\le27$ and a nontrivial $U$ would give an element of order three with centralizer order at least $1816657920/26>2661120$. This is impossible.

For $22,23$ the corresponding maxima for primes $\ge5$ are $1200<2^{11}$ and $25200<2^{18}$. For $24$, first exclude seven, since its maximum is $35280<2^{19}$. All four involution centralizer orders there are divisible by seven. Thus $|H|/|U|\ge7\cdot2^{19}=3670016>1814400$, excluding every remaining prime $\ge5$. In each case $U$ is a $3$-group. No general solvability result about odd groups is needed.

Suppose $U\ne1$. Counting conjugacy classes of $U$ modulo three gives $3\mid |Z(U)|$. Its subgroup $V=\{x\in Z(U):x^3=1\}$ is characteristic in $U$, normal in $H$ and elementary abelian of order $3^r$ for some $1\le r\le a$. Let $m$ be the maximum $2$-valuation of a centralizer order on elements of order three in $G$. For each $1\ne x\in V$ the orbit length $|H|/|C_H(x)|$ is a multiple of $2^{s-m}$ since $C_H(x)\le C_G(x)$. The orbit partition implies

$$
 2^{s-m}\mid 3^r-1.
$$

For $r$ odd the valuation on the right is one. For $r=2^k b$ with $b$ odd and $k\ge1$, the odd geometric sum leaves $v_2(3^{2^k}-1)$. This starts at three for $k=1$, and every further squaring introduces a factor $3^{2^j}+1\equiv2\bmod 8$ for $j\ge1$. Hence the valuation is $2+k$.

| Group and classes | $m$ | Lower bound on $s-m$ | Upper bound on $r$ | Upper bound on $v_2(3^r-1)$ |
|---|---:|---:|---:|---:|
| $22$, $2A$ through $2E$ | 9 | 5 | 6 | 4 |
| $23$, all three | 10 | 8 | 9 | 5 |
| $24$, all four | 13 | 6 | 13 | 5 |

Each row contradicts the divisibility. In $22$ at $2F$, $s-m=2$ and $r\le4$, leaving $r=2,4$. Here $|H|=2^{11}\cdot3^4\cdot5\cdot7$. Take $y\in H$ of order seven. The action of $y$ on $V$ is trivial, since the free choice of independent columns gives $|\mathrm{GL}_r(3)|=\prod_{j=0}^{r-1}(3^r-3^j)$, and $3$ has order six modulo seven. Thus $3^2$ divides $|C_G(y)|$. The only value is $84$ with $3$-valuation one. This settles the last case.

### Use in the transfer

If $T\le B\le G$ and $t\in B$, $H\cap T$ is normal in $H$, so $O(H\cap T)$ is characteristic there and normal in $H$. Hence it is trivial. Every odd normal subgroup in $H\cap B$ maps trivially into $B/T$ and is normal in $H\cap T$. This proves the required conclusion for the actual intermediate group as well. At the identity use simplicity of $T$. The comparison is on every involution, so no word-level fusion statement or conjugacy choice is necessary. The ambient group, element and action are transported by the isomorphism in [Edition §1](Edition.md#1-the-identification-and-the-marks). The consumers in [Edition §4](Edition.md#4-substitution-in-the-transfer) use only vanishing in these four cases. Outer solubility and the Held exception do not change.

The assertions on the four fixed tables are now ordinary finite facts for the [fixed-instance rule](../transfer.tex#L464-L499). This is independent of the separate section-existence question in Supplement 22. The argument uses no unpublished Fischer source and no computed list of suborbits. As a cross-check of the reading conventions, the tables have $62,112,98,183$ numbered class rows respectively. In the full last group the entry $12A1$ with centralizer order $144$ is a separate row. This bookkeeping has no bearing on the proof from the prime-order columns.

## 3. Replacement text

In the snapshot named in §1 replace from “For $J_4$ use” through the end of the Fischer paragraph immediately before “These are closed tests”. The full electronic bibliographical entry and direct links are in §1. The earlier reference to Aschbacher–Seitz for the other sporadic groups remains restricted to those uses.

```tex
For $J_4$ write $G=J_4$, $H=C_G(t)$ and $U=O(H)$. For
$1\ne x\in U$ we have
\[
        |C_G(x)|\ge |H|/|x^H|>|H|/|U|\ge |H|_2 .
\]
The two values of $|H|$ are $21799895040,1816657920$.
Their odd parts divide $3^3\cdot5\cdot7\cdot11$. The centralizer
orders on $5A,7A,7B,11A,11B$ are at most $31944<2^{19}$,
so $|U|\le27$. The sole class of order three has centralizer
order $2661120<1816657920/26$, impossible if $U\ne1$.
See \cite[the $J_4$ table]{Atlas1985} and
\suppfile{07}{Fischer}{\S\S1--2}.

For the Fischer groups take $G=\Aut(T)$, so the three tables
are those of $\mathrm{Fi}_{22}{:}2,\mathrm{Fi}_{23}$ and
$\mathrm{Fi}_{24}'{:}2$. Keep $H,U$ as above.
Write $s=v_2(|H|)$, $a=v_3(|H|)$ and
$m=\max_{|x|=3}v_2(|C_G(x)|)$. The prime-order rows in
R.~Wilson et al., \emph{ATLAS of Finite Group Representations},
version 3.004, give the following data in class order from $2A$
(\suppfile{07}{Fischer}{\S1}).
\[
\begin{array}{c|l|c}
 & (s,a) &m\\ \hline
22&(17,6),(18,4),(17,3),(14,6),(14,4),(11,4)&9\\
23&(18,9),(18,6),(18,5)&10\\
24&(20,9),(22,7),(19,13),(19,7)&13
\end{array}
\]
For primes at least five dividing some $|H|$ in the
respective group, the centralizer orders are at most
$1200,25200,1814400$, respectively. In the last group first
exclude seven by the bound $35280<2^{19}$. Every $|H|$ there
is divisible by seven, so $|H|/|U|\ge7\cdot2^{19}>1814400$.
Thus $U$ is a $3$-group in all cases. If nontrivial,
$V=\Omega_1(Z(U))$ has order $3^r$ with $1\le r\le a$.
Its nonidentity $H$-orbits have lengths divisible by $2^{s-m}$.
But $v_2(3^r-1)$ is one for odd $r$ and $2+v_2(r)$ for even
$r$, by successive squaring. This leaves only $2F$ in the
first group, with $r=2$ or $4$. Here $7$ divides $|H|$ and
does not divide $|\mathrm{GL}_r(3)|$, since $3$ has order six
modulo seven. An element of order seven in $H$ centralizes
$V$, whereas its centralizer in $G$ has order $84$.
This contradiction proves $U=1$. The odd core in
$H\cap T$ is characteristic there, hence normal in $H$,
which gives the required assertion also for outer involutions.
```

## 4. Application check after insertion

I compared [the inserted argument](section.tex#L207-L253), SHA-256 `e913dafb153be6253df547346a89545674e6e3087f3b37daa162d8b7fda9a197` for the section, with the two tables in §1, the proof in §2 and the [electronic bibliography entry](edition-bib.tex), SHA-256 `63f5aaae2612817834c3441bcafcb633ed26aea0fdaac44518b2f620c83b6c5e` for the bibliography file. The insertion uses the $J_4$ page reference and the versioned electronic citation, and specifies explicitly that the primes in the bounds are those dividing some involution centralizer order. These are precisely the primes covered in the final column above. The data include all three outer involutions of $22$ up to conjugacy and both of $24$. The preceding transport argument retains $B$ and the element, and [the concluding applications](section.tex#L254-L267) use the stated odd-core implication only. The Baby Monster correction is recorded in [Edition §6](Edition.md#6-correction-to-2-and-replacement-of-the-fischer-input).

I also checked the subsequent copy of the section at SHA-256 `24e57f01a653365d5b0a3849928b8ee87be6c0b6c91280e7b9a2866b939186b7`. The only changes from the copy just checked are the removal of a comma after the electronic table citation and the updated reference to Edition §§1, 4, 6.
