# Involution centralizers in §15.1

## 1. Reading the numerical input

I checked the [revised argument](section.tex#L246-L291) against [Fischer, §§1–2](Fischer.md#L3-L98). The four computations work for $G=\operatorname{Aut}(T)$, with $T$ the specified simple group identified with the inner subgroup. In particular they include the outer involutions at positions 18 and 20. No use of a character value, power map, presentation word or Fischer recognition theorem is needed in this argument. The inputs are the orders and the **exhaustive** numerical class lists of these four fixed groups. Their use as ordinary published data, after the comparison in [§15.1](section.tex#L86-L136), is independent of the classification induction on variable tables. The checks below test the reading and implications of those data. A class equation alone would neither prove the input list nor recover a centralizer structure.

I used Wilson et al., [*ATLAS of Finite Group Representations*, version 3.004](https://brauer.maths.qmul.ac.uk/Atlas/v3/), taking the class name and the order of its centralizer in the group named above that table. These are the exact tables and the SHA256 values for the two columns normalized as in §4.

| Group and reading copy | Classes | SHA256 |
|---|---:|---|
| [$J_4$](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/J4/) | 62 | `3d89ef160ab9afd3afe89b832122315e00083358f594af6a754ee7ec7e1759d9` |
| [$\mathrm{Fi}_{22}{:}2$, second table](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/Fi22) | 112 | `1b6bc886e3144d5215cb7a8ed9f292bf199abfa050c56f43ad26a9b7e4b1985f` |
| [$\mathrm{Fi}_{23}$](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F23/) | 98 | `309458d2e3f67ab4fe8c2a07b78522052efaaaa4121a9251126c48817b001e80` |
| [$\mathrm{Fi}_{24}'{:}2$, second table](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F24/) | 183 | `aa1fd4d9f6fe8f09ca8b92f7fd65ef19b1ff722169c91adb49f9ca2502203841` |

For $n$ the first centralizer order and $c_i$ the successive entries including the first, the integer sum $\sum_i n/c_i$ equals $n$ in each case. Blank-order rows such as $16A$–$B$ in $\mathrm{Fi}_{23}$ and $24A$–$B$ in $J_4$ record common words for already counted classes. The full last group has the separate entry `12A1` with order 144. Omitting it decreases the sum by $17433412627648079462400$. Its identity row is the exact integer $2510411418381323442585600$. The simple group's identity row on that page is displayed in rounded scientific notation.

There are two other reading conventions to guard against.

* In the [printed *ATLAS*, ch. 7, §§2 and 20](https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf), the centralizer is in the base group even for elements of an outer coset. The compressed notation $N/D$ represents $D$ classes of centralizer order $N$ each. An unadjusted reciprocal sum on the printed columns would mix conventions.
* Comparing the two electronic tables at $\mathrm{Fi}_{24}'$, the inner orders $258247006617600,160526499840$ double at $2A,2B$ in the extension, with $2C,2D$ outer. The analogous rows in $\mathrm{Fi}_{22}$ are $2A,2B,2C$ followed in the extension by $2D,2E,2F$. The inner classes are invariant since the three orders there, and the two in the last group, are pairwise distinct within each simple group. Compare [van Bon, §§3.20–3.22, pp. 389–391](https://ir.cwi.nl/pub/2336/2336D.pdf#page=13). His first list covers just three maximal centralizers in the simple group. His last includes $2\times\mathrm{Fi}_{23}$ for $2C$ in the full group.

## 2. The prime-order argument

Put $H=C_G(t)$, $h=|H|$, $U=O(H)$ for an involution $t$. For $x\in U$ of prime order, $|x^H|\le |U|-1$. In particular $|C_G(x)|>h/|U|$. My factorization of the involution rows gave the following checks. The primes in the third column divide at least one $h$ and are at least five. The maximum in the fourth column is over their prime-order elements in $G$.

| $G$ | $\min v_2(h)$ | Primes | Maximum | $v_2(|C_G(x)|)$ at $3A,3B,\ldots$ |
|---|---:|---|---:|---|
| $J_4$ | 19 | 5,7,11 | 31944 | 8 |
| $\mathrm{Fi}_{22}{:}2$ | 11 | 5,7,11 | 1200 | 9,8,7,4 |
| $\mathrm{Fi}_{23}$ | 18 | 5,7,11,13 | 25200 | 9,10,7,4 |
| $\mathrm{Fi}_{24}'{:}2$ | 19 | 5,7,11,13,17,23 | 1814400 | 13,11,9,6,7 |

In the last row the two orders at seven are $35280,4116$, both below $2^{19}$. Each $h$ includes seven, so exclusion of seven from $U$ first gives $h/|U|\ge7\cdot2^{19}$. This is enough for the remaining entries. In $J_4$ the two odd parts are $3^b\cdot5\cdot7\cdot11$ for $b=3,2$. After excluding primes above three, $|U|-1\le26$ gives $|C_G(x)|\ge1816657920/26$ if $U\ne1$, greater than the sole order $2661120$ at three.

In the Fischer rows suppose $U\ne1$. Then $V=\Omega_1 Z(U)$ is nontrivial elementary abelian and characteristic in $U$. Set $r=\log_3|V|$, $s=v_2(h)$ and take $m$ as the maximum in the last column, with the maximum taken separately for each group. The $H$-orbit of every nonidentity vector has size divisible by $2^{s-m}$, since its stabilizer is contained in the corresponding centralizer in $G$. I checked $2^{s-m}\mid 3^r-1$ for each candidate $1\le r\le v_3(h)$ in each class. The only surviving pairs are $(2F,2),(2F,4)$ in $\mathrm{Fi}_{22}{:}2$. In that class $h=5806080$ is divisible by seven. A subgroup of order seven acts trivially on $V$ since $3$ has order six modulo seven. This would force $9\mid84$, using the single class $7A$.

For $T\le B\le G$ containing $t$, the passage to $H\cap B$ uses $O(H\cap T)\le O(H)$ by characteristicity and $O(H\cap B)\le O(H\cap T)$ by the order of $B/T$. Thus the numerical calculation preserves the actual intermediate group. At the identity the same argument uses $O(T)=1$.

## 3. Independent check using elements of order twice an odd prime

This additional test uses the involution rows and composite-order rows. The four calculations above do not depend on it. It avoids a solvability assumption about $U$.

For odd $p\mid h$ prime, let $D_p$ be the set of centralizer orders of elements of order $2p$ in $G$ that divide $h$. For $x\in H$ of order $p$ one has

$$
 C_H(x)=C_G(tx).
$$

Indeed $t=(tx)^p$ and $x=t(tx)$. Thus $|C_H(x)|\in D_p$ even without knowing the class of the product.

Suppose $U\ne1$. Write $S$ for the nonempty set of its prime divisors, $b=\prod_{p\in S}h_p$ and $d=h/b$, using $h_p$ for the $p$-part. The following tests are necessary.

1. Each $D_p$ for $p\in S$ is nonempty, and
   $1+\sum_{p\in S}h/\max D_p\le b$. Choose in $U$ one element of each such order. Their $H$-orbits are disjoint and lie in $U$ off the identity.
2. For each $p\in S$ take $P\in\operatorname{Syl}_p(U)$, $K=N_H(P)$ and $V=\Omega_1 Z(P)$ of order $p^r$. Since $H=UK$ by Sylow conjugacy, $d\mid |K|$. Here $1\le r\le v_p(h)$ and $V$ is normal in $K$. For $1\ne x\in V$ the number $c=|C_H(x)|$ belongs to $D_p$ and $p^r\mid c$. Moreover $|x^K|$ is divisible by $d/\gcd(d,c)$, since $|C_K(x)|$ divides $c$. Thus the list
   $L_r=\{d/\gcd(d,c):c\in D_p,\ p^r\mid c\}$
   must be nonempty, with $\gcd L_r\mid p^r-1$ by partitioning the nonidentity vectors.
3. If $q$ is an odd prime divisor of $h$ outside $S$ with $q\nmid|\mathrm{GL}_r(p)|$, an element of order $q$ in $K$ centralizes $V$. Hence some member of $D_q$ must be divisible by $p^r$. The same $r$ must work for tests 2 and 3.

I tested every such $S$ and rank in the 25 tables identified in [columns.py](columns.py). The only surviving class is $2C$ of [He:2](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/He/), with $S=\{3\}$ and $r=1$. One can finish this case directly. Among $322560,43008,30240$ only $30240$ is divisible by $15120$, the centralizer order at $6C$. Thus the cube of $6C$ is in $2C$. Conjugation shows that precisely $30240/15120=2$ members of $6C$ cube to each $t$ of class $2C$. They are inverse since no other order-six class has this centralizer order. Their products with $t$ form the two nonidentity elements of a normal subgroup of order three in $H$. Conversely the full table has no element of order nine, so every nonidentity member of $U$ has order three. The remaining centralizer orders at six are at most $144$, giving $H$-orbit lengths at least $30240/144=210$ for the corresponding elements of order three, too large for $|U|\le27$. This proves $|U|=3$.

The [Aschbacher–Seitz article](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=40), (16.4)(5)–(6), p. 477, places the normal subgroup of order three in $C_{\mathrm{He}}(t)$ and gives quotient $S_7$. Its order $15120$ is half the order for $2C$ in the full automorphism group. The inner cases have centralizer orders $161280=8|L_3(4)|$ and $21504=128|L_3(2)|$ in He. The list in [Edition §2](Edition.md#L44-L77) groups the factors by the AS convention. Its comma order need not coincide with electronic class order.

I checked the surviving uses of AS Table 1 on pp. 440–442 with that convention and found no further discrepancy affecting the odd-core conclusions. The earlier Baby Monster inference is superseded by [Edition §6](Edition.md#L148-L154) and [Large](Large.md). At McL, omitted from the numerical test, the [older electronic page](https://brauer.maths.qmul.ac.uk/Atlas/spor/McL/) gives programs in place of a numerical table. Use [AS (16.2)(6)–(9), p. 476](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12268/ojm13_03_01.pdf#page=39). The inner centralizer has quotient $A_8$ by its central subgroup of order two. The outer fixed subgroup is $M_{11}$. Both odd cores vanish.

### Application to the six shorter tests

The revision at [lines 183–229](section.tex#L183-L229) uses the odd-order theorem in Part I to see that any nontrivial $U$ contains a nontrivial elementary abelian subgroup minimal normal in $H$. Indeed solubility forces the derived group of that minimal normal subgroup to be trivial, and then its characteristic subgroup of elements killed by any prime divisor of its order must be the whole subgroup. Write $b$ for the largest odd prime power dividing $h$. The orbit of a nonidentity element lies in this subgroup off the identity, so any common upper bound $d$ for the members of all $D_p$ must satisfy $h\le d(b-1)$. I checked the maxima by prime in [the six rows of the supplementary calculation](../BOUNDARY.md#L23-L38) before imposing the individual divisibility conditions, then computed the actual maxima for each class applying those conditions. All entries are in the order of the involution labels in the full groups.

| $G$ | Actual maxima of $\bigcup_p D_p$ | $h-d(b-1)$ using the article's $d$ |
|---|---|---|
| $J_2{:}2$ | 48,48,48 | 3648,288,384 |
| $\mathrm{HN}{:}2$ | 4000,2880,30240 | 351066240,6647040,4838400 |
| $\mathrm{He}{:}2$ | 144,56,15120 | 321408,42144,$-362880$ |
| $\mathrm{Suz}{:}2$ | 6912,144,6912,6912 | 6082560,267264,2239488,200448 |
| $\mathrm{O'N}{:}2$ | 144,60 | 321408,348528 |
| $\mathrm{Co}_1$ | 9953280,483840,3456 | 86772695040,1753989120,130498560 |

At the sole exception, the smallest possible orbit at five or seven has at least $504$ elements. This exceeds both $27\cdot5$ and $27\cdot7$. Thus either prime in $|U|$ forces both. The two orbits would have at least $504+540=1044>945$ elements. This yields $|U|\le27$ without tests 2–3. The preceding cube argument finishes the calculation.

## 4. Reproduction and versions

Run `python -I -B -X utf8 columns.py` from this directory. The embedded data give the orders of the involution centralizers and the selected composite-order data for §3, with duplicate sizes suppressed in each $D_p$. It includes the following controls. A cyclic group of order six must survive. After deleting the centralizer size supplied only by $6C$, the outer Held case must fail. I obtained the following output with CPython 3.12.16.

```text
short test 18 classes, only He:2 2C excepted
groups 25 involution classes 65
survivors [('He:2', '2C', {3: (1,)})]
controls OK (cyclic order six, deletion of 6C)
```

The optional `--columns DIR` checks the transcription and the class equations. [The source list](columns.py#L21-L45) gives the positions, counts, digests and page paths relative to the [version 3 index](https://brauer.maths.qmul.ac.uk/Atlas/v3/). Use the full automorphism group in each case. In displayed order take each row with a numerical centralizer order, one label, one ASCII space, then its decimal centralizer order with the grouping spaces removed. Terminate each line by LF, including the last. Use filenames `00.txt` to `25.txt`, omitting 10. The hashes cover these pairs only. The script checks each digest, divisibility by the element order, divisibility into the group order, the class equation and the selected inputs. I ran this same verification function directly on the normalized columns in memory. Its additional output was

```text
source rows 1615 combined SHA256 3b6d1a97600020e1372f9f6e192553b65c86210c8fe62454be0900cd8e34ea2f
```

The combined digest uses consecutive positions with no intervening bytes. The complete class tables are not included.

| Reviewed source | SHA256 |
|---|---|
| [section.tex](section.tex) | `68d3293e2e34c0d215a51536831ee97d7610f5f76c17446a89f5d1f53bbcfa98` |
| [Fischer.md](Fischer.md) | `ec937cca3288b45183c1ef4b1576a70384877c76377d06f512efe8df4e65b286` |
| [Edition.md](Edition.md) | `98316c832a55f7825a36de3671636384a41cc15a2a771f57916a26e2a3c60709` |
| [Large.md](Large.md) | `68af68e9e90d7e62436771dc404cc6ebe2bf6a083309135b0620f966aa53e238` |
| [BOUNDARY.md](../BOUNDARY.md) | `b3c91522056985df44ec287ab18768530060123632aefbcb06b2f69d67430a9d` |
| [edition-bib.tex](edition-bib.tex) | `ba1815c29013a6032a253b45696c12c26f4834a96124a9f78472a80bd2848f98` |
| [columns.py](columns.py) | `a176dafa48d93b7465b607c602f33fc4817951193c38eb2d14155d5e9835e51b` |
