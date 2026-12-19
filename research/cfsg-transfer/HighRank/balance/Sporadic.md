# Involution centralizers in sporadic groups

**Status, 18 December 2026.** The numerical implications below are proved from the stated class data. Both finite screens have been run on a pinned public archive. The association of those data and of the automorphism bounds to a common image of each precise presentation is a separate input. Section 5 lists the outstanding checks under [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). No conclusion about the classification of arbitrary simple groups is used.

## 1. Statements and inputs

Let $S$ be a finite nonabelian simple group. In a class list of $S$ let $c_i$ be the centralizer order of class $i$, let $1$ index the identity and let $I$ index **all** the involutions. The only other datum in the main calculation is that the list has one entry per conjugacy class. Unrelated classes of equal size have to be kept separate.

* **SP-C.** Assume these data agree, after consistent reindexing, with one of the 26 ordinary records in §5. Then $O(C_S(t))=1$ for every involution $t\in S$. Here $O$ is the largest normal subgroup of odd order.
* **SP-Δ.** If in addition $|\operatorname{Out}(S)|\le 2$, then for every $S\le X\le\operatorname{Aut}(S)$ and four-group $V\le X$ we have
  $$
     \Delta_X(V)=\bigcap_{v\in V^\#} O(C_X(v))=1.
  $$
  Indeed $V\cap S$ contains an involution $t$. The odd group $O(C_X(t))$ maps trivially to $X/S$ and is normal in $C_S(t)$, so SP-C kills it. This handles an outer $V$ and gives the trivial action of $C_X(V)$ on the intersection. In [Cross, §§5–6](../lifting/Cross.md) use this for the actual subgroup of automorphisms generated on the active simple quotient, enlarged by its inner group. No hypothesis on a central cover or the centralizers of outer involutions is needed here.
* **SP-9.** If the additional automorphism and extension data in §4 hold, $S$ cannot serve as $J$ in [Theorem N9, display (2)](../standard/Nine.md#1-result). This assertion concerns the nine-letter case even if one does not require the extra interchange condition of that theorem.

## 2. A class-size argument for SP-C

Fix an involution $t$ of class $i$ and write $C=C_S(t)$, $m=(c_i)_{2'}$. Suppose $1\ne D\triangleleft C$ has odd order. For $x\in D^\#$, put $z=tx$. Then $t$ is the unique involution of $\langle z\rangle$ and $x$ is its odd part in this product. Consequently

$$
 C_S(z)=C_S(t)\cap C_S(x)=C_C(x).
$$

Two such products $tx,tx'$ are conjugate in $S$ precisely when $x,x'$ are conjugate in $C$, since the conjugator has to fix $t$. Hence each $C$-orbit in $D^\#$ uses a distinct ambient class $j$ and has length $d_j=c_i/c_j$. The following necessary conditions determine an overestimate of the available lengths.

1. $j\notin I\cup\{1\}$, $2\mid c_j$, $c_j\mid c_i$ and $d_j<m$.
2. There is some $k\notin I\cup\{1,j\}$ with $c_j\mid c_k$. Indeed $x$ is in such a class because $C_S(z)\le C_S(x)$ and $|z|=2|x|$.

Keep a length once for each passing $j$. No distinctness or simultaneous realization of the auxiliary indices $k$ is required. Some nonempty subset of the retained indices must have

$$
                 1+\sum_j d_j \mid m. \tag{1}
$$

The first seven columns of [the replay output](sporadic_balance.tsv) are the complete result. The column $t$ is the one-based class index $i$. *Lengths* is the sorted list with multiplicity, *orders* the left sides of (1) passing the test, also with multiplicity. A dash denotes the empty list. There are 49 rows. The longest list has nine entries, so direct enumeration takes at most 511 nonempty subsets per row. Only the following patterns survive.

| Group | $i$ | $c_i$ | $m$ | Available lengths | Selected lengths | $\lvert D\rvert$ |
| --- | --- | --- | --- | --- | --- | --- |
| $J_1$ | 2 | 120 | 15 | 4, 4, 4, 12, 12 | one 4, in three ways | 5 |
| $\mathrm{Co}_3$ | 3 | 190080 | 1485 | 44, 880, 990, 990, 1320 | 44 | 45 |

In $J_1$ a transitive action on the four nonidentity elements of cyclic $D$ must induce the full cyclic automorphism group of order four. A preimage of a generator has order divisible by four. In the $J_1$ record the centralizer orders outside the identity and involutions are $30,30,30,6,7,10,10,11,15,15,19,19,19$. None is divisible by four, excluding such an element. In $\mathrm{Co}_3$ one orbit on $D^\#$ contradicts Cauchy's theorem at 3 and 5. These exclusions finish SP-C. They use only Lagrange, Cauchy, orbit-stabilizer and elementary properties of cyclic groups. In particular the argument is independent of the odd-order theorem.

## 3. A second calculation

As an arithmetically different check, one can use the prime-power maps in the sense of the separate class maps $z\mapsto z^p$ for prime exponents $p$. This route uses [Part I, Theorem 11.1](../../OddOrder/11-conclusion.tex) as well as extra table entries. For nontrivial $O(C)$ take its last nontrivial derived term, abelian by solvability, and a nonzero characteristic Sylow subgroup thereof. This gives a nontrivial normal $p$-subgroup of $C$. Take $x$ in it of order $p$. Its orbit has size strictly below $(c_i)_p$. Now the class $j$ of $tx$ differs from $i$ and satisfies $j^p=i$. Conversely such a class has order $2p$ since an element of order two is fixed by an odd power. Therefore a contradiction follows if

$$
 \min_{p,j}\{c_i/c_j:\ p\mid c_i,\ p\ {\rm odd\ prime},\ j\ne i,\ j^p=i\}
 \ \ge\ \max_{p\mid c_i,\ p\ {\rm odd\ prime}} (c_i)_p.
$$

For all 151 choices of group, involution class and odd prime divisor of $c_i$, pooling the minima and maxima for each involution class as shown, the inequality is strict. The last two output columns give the right and left sides respectively. The two calculations share a source for the centralizer orders, so they do not independently verify those orders.

## 4. Outer involutions and the nine-letter test

Assume the outer automorphism groups have order at most two, with possible nontrivial cases among

$$
 M_{12},M_{22},J_2,J_3,\mathrm{HS},\mathrm{McL},\mathrm{He},
 \mathrm{O'N},\mathrm{Suz},\mathrm{Fi}_{22},\mathrm{Fi}_{24}',\mathrm{HN}.
$$

Whenever the extension exists, use the ordinary record with suffix `.2` in §5 for $A=\operatorname{Aut}(S)$. It suffices to know the orders of involution centralizers in $A$ with multiplicities. The involution classes of $S$ have pairwise distinct centralizer orders in each of the twelve groups, so no two can fuse. Thus each inner class of centralizer order $c$ in $S$ contributes one class of centralizer order $2c$ in $A$. For each outer involution $t$, the subgroup $\langle t\rangle$ maps onto the quotient of order two. Hence $|C_A(t)|=2|C_S(t)|$ there as well. Halve all involution centralizer orders in $A$ and remove the inner entries once each. Each match is unique in the data.

[The second output](sporadic_nine.tsv) lists the 49 inner and 18 outer entries. It uses the class index in $S$ for inner rows and in $A$ for outer rows. The centralizer order always refers to $C_S(t)$. Ignore the last two columns on other ranks for now.

* If $t$ is inner, SP-C makes the odd kernel in N9 trivial. The only possibilities for $|C_S(t)|/181440$ are 2 and 4. Neither occurs. For instance the ratio in $\mathrm{Ly}$ is 220, which would pass a test on the 2-part alone.
* If $t$ is outer, the ratio has to be an odd integer or twice an odd integer. The only integral ratios are $5760,16$ for $\mathrm{Fi}_{22}$, $22538968657920,1216512$ for $\mathrm{Fi}_{24}'$, and $20$ for $\mathrm{HN}$. All are multiples of four. No assertion about $O(C_S(t))$ for outer involutions is being used.

This proves SP-9 with precisely display (2). Replacing $181440$ by $s!/2$ for every $s\ge8$, the same necessary tests leave just the following numerical possibilities.

| $s$ | Inner | Outer |
| --- | --- | --- |
| 8 | McL | HS |
| 10 | none | HN |
| 11 | Ly | none |

The loop starts at $8!/2=20160$ and stops at the first value larger than the centralizer order, so higher $s$ are included. A surviving order does not establish a splitting, a component, or the interchange condition.


**SP-all.** For the full N9 hypotheses these four remaining cases are impossible too. Here we also require the order-three centralizer entries in the two extension records HS.2 and HN.2.

In the inner cases the centralizer order is $s!$ and SP-C makes the kernel trivial, so $C_S(t)=\langle t\rangle\times A_s$ under the stated identification. In both McL and Ly the data have only one involution class in $S$. The alternating factor contains an element of order four, for example a four-cycle times a disjoint transposition. Its square is conjugate to $t$. Hence some square root of $t$ belongs to $S$, necessarily to $C_S(t)$. Its projection to the first factor gives a contradiction.

In the outer cases $|C_S(t)|=s!$ as well. An odd kernel in the display of N9 now forces $C_S(t)\cong S_s$, with the specified alternating group as the index-two subgroup. The alternating identification can be used to label its letters, since every automorphism of $A_s$ is a permutation for $s\ge8$ by [Theorem A, §1](Alternating.md#1-the-full-intersection). We have $C_A(t)=\langle t\rangle\times C_S(t)$ as $A/S$ has order two. For a three-cycle $c$ in the alternating group we obtain
$
              |C_A(t,c)|=6(s-3)! .
$
Each double transposition $a$ supported on the remaining $s-3$ letters has $ta$ conjugate to $t$ by an automorphism centralizing $c$. Indeed $c$ lies in the alternating group on the $s-4$ letters outside the support of $a$. The $C_A(c)$-orbit of $t$ has at least $1+3\binom{s-3}4$ members, counting $t$ itself.

| Extension | $s$ | All order-three centralizer orders in $A$ | Orbit upper bound | Required |
| --- | --- | --- | --- | --- |
| HS.2 | 8 | 720 | 1 | 16 |
| HN.2 | 10 | 1088640, 58320 | 36 | 106 |

The last column of the output identifies this additional test. The upper bounds use the largest tabulated order divided by $6(s-3)!$. In both cases this contradicts the interchange requirement. We use no fusion map, character values or external description of the embedding of the alternating component.

## 5. Evidence, transfer and remaining source obligations

### SP-DATA. Pinned inputs

I read the [CTblLib release page](https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/), the [manual on library format](https://docs.gap-system.org/pkg/ctbllib/doc/chap4.html), and the data and format routines of the [1.3.11 release archive](https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbllib-1.3.11.tar.gz) directly. The tarball is the replay input, with SHA-256

~~~text
f201e9da571c681a7bbfb1e4683bdb2c80a23b005099ed0453521f59cb443434
~~~

Use the ordinary tables in `ctbllib-1.3.11/data/` below. Add suffix `.2` to the record name for each extension in §4. The distinct spelling `F3+` denotes $\mathrm{Fi}_{24}'$ and `ON` denotes O'Nan.

| File | Base identifiers in the calculation |
| --- | --- |
| `ctomathi.tbl` | M11 M12 M22 M23 M24 |
| `ctoconja.tbl` | J1 J2 J3 J4 Co1 Co2 Co3 |
| `ctospora.tbl` | HS McL He Ru Suz ON HN Ly Th |
| `ctofisc1.tbl` | Fi22 |
| `ctofisc2.tbl` | Fi23 F3+ |
| `ctomonst.tbl` | B M |

In this version `gap4/ctadmin.gd` lines 489–504 and `gap4/ctadmin.gi` lines 683–695 identify the third and fourth arguments of `MOT` as centralizer orders and the list of power maps respectively. Position $p$ in the fourth argument gives the map for exponent $p$. All indices start at one. Involutions are exactly the nonidentity columns whose square is column one. Other square-map entries and all odd maps can be discarded in §§1–2 and the nine-letter calculation. Only the order-three markings in HS.2 and HN.2 are added for SP-all. The positive test in §3 uses the odd maps.

The records attribute origin to Conway, Curtis, Norton, Parker and Wilson, *Atlas of Finite Groups*, Oxford University Press, 1985. This attribution was checked in the library headers. A header is a provenance statement, not a certificate for a group. The conventional checks recorded in the headers are not assumptions about generated models. In particular one must not infer that every stored power map has received the same validation. The ordinary records for Fi22, Fi23, F3+, B and M have no explicit power-test list there. The final published tables and applicable corrections have not all been checked against the entries here. We have no need to establish the irreducible character rows, the outer action on the remaining classes, maximal subgroup lists, or Schur multipliers for the argument in §§1–4.

### SP-AUT. Automorphism input

The list in §4 agrees with Richard Lyons, [*Automorphism groups of sporadic groups*, arXiv:1106.3760v1](https://arxiv.org/pdf/1106.3760v1), Theorem 1.1 p. 2 and Table 1 p. 3. Read the $G$ and $\operatorname{Out}(G)$ columns. The alternative labels there include HJ, HHM, Mc, $F_5,F_3,F_2,F_1$ for J2, He, McL, HN, Th, B, M. The argument needs only the upper bounds for the inner reduction. For SP-9 it needs the extension data whenever an outer involution actually exists. Lyons explicitly points to local-structure charts in Gorenstein, Lyons, Solomon, *The Classification of the Finite Simple Groups*, Number 3. Naming that reference does not discharge the source and noncircularity checks on the local facts. The consulted text is a preprint. A checked published theorem or a direct argument remains necessary under Protocol A.

### SP-HIT. Exact input bridge

The [v2 presentation test, lines 496–570](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L570) includes all the signed transitions. Let the certified simple table be $S$ and let $D$ be a fixed finite group with a tuple meeting the **actual** relators for the selected row. Write $M$ for the subgroup generated by that tuple. For the supplied representative $u_s$, set $\phi(s)=u_s(D)$ by evaluating at that tuple. Each relator move preserves evaluation. Each certified transition therefore implies $\phi(s\bar a)=\phi(s)a(D)$ for every signed letter $a$. Induction along $u_w$, using the empty word at identity, proves $\phi(sw)=\phi(s)\phi(w)$. Its image is $M$. If one generator image is nonidentity, simplicity makes $\phi$ an isomorphism onto $M$. In particular the screen applies if this very $M$ has the required class and automorphism data. The containing group $D$ can be larger. An order comparison or a successful evaluation of the relators in $D$ alone does not transfer the data of $D$ to $M$. In the reverse direction, to produce a new catalogue hit from a recognized group, the v2 transitions must still be supplied.

The [presentation-source index](source-notes.md) gives specific locators and cautions. A usable completion for each row would exhibit one model with a nontrivial tuple, generation, the centralizer list with involution marks, and the automorphism bound on that model. SP-9 additionally needs the outer involution centralizer orders when applicable. SP-all adds the order-three data just specified. It suffices to certify the numerical conclusions SP-C and SP-9 directly on the same model in place of the class lists. One must check the same carrier at every step. Separate witnesses with no proved comparison are insufficient.

### SP-AR. Fixed instances in arithmetic

There is a distinction between a uniform family and these 26 fixed instances. For a particular standard integer $N$ one can ask for a table on $0,\ldots,N-1$ and a tuple for a **fixed numeric** list of signed words, such that the table is a group generated by the tuple and has the needed properties. For generation start with the identity and close under signed generator products for $N$ rounds. Check conjugacy and centralizer counts by bounded loops. Automorphisms are tested among the permutations, or among all $N^N$ maps with bijectivity and multiplication tests. Inner automorphisms are obtained from $N$ conjugations. To test for involutory outer automorphisms enumerate precisely this same list of maps, discard the inner maps, check the square and count the fixed points. An odd normal subgroup of a centralizer is a subset of an $N$-element set and can instead be tested directly over $2^N$ subsets. All these bounds are primitive recursive. A multiplication table uses $N^2$ digits to base $N$. A fixed length $d$ tuple uses $d$ further digits. Thus even the existence assertion on this fixed size admits a terminating finite test.

If a mathematical proof in the metatheory establishes the truth of one such exact closed instance, then $I\Sigma_1$ proves that instance. For explicit standard witnesses, calculate each primitive recursive operation on the corresponding numerals by its defining equations. A bounded universal with a fixed numeral bound expands into finitely many cases, with the elementary arithmetic proof that all smaller numbers occur in that list. Equivalently, one can give existential computation traces with bounded correctness tests, using completeness for true closed $\Sigma_1$ sentences. This argument needs neither a uniform reflection principle nor an assumption that all primitive recursive predicates have bounded definitions in the bare language without traces. It supplies a metamathematical existence argument for the fixed proof, while the transfer along the variable v2 certificate is uniform by the preceding paragraph. Choosing 26 such proofs is a finite disjunction. No bound here claims feasibility of printing the enumerations.

The exact truth premise is substantial. This observation does not turn software output into a theorem, establish an unidentified isomorphism, validate a preprint, or make an appeal to the classification itself noncircular. If exact instances are proved by acceptable published mathematics, expanding a new exhaustive search is unnecessary for the numeral argument. If an essential instance is instead credited to a computation, Protocol A still requires available replay evidence. For the present test the arithmetic from the specified data is reproducible, and the published-model bridge remains conditional.

## 6. Replay and findings

The scripts are independent Python source using only the standard library, checked under CPython 3.12.14 on Windows with the release archive above. Download the archive by its release link. From this directory run the following with the archive path substituted. Capture stdout as raw bytes, for example by using the final command in place of shell redirection on Windows.

~~~text
python -B -X utf8 sporadic_balance.py path/to/ctbllib-1.3.11.tar.gz
python -B -X utf8 sporadic_nine.py path/to/ctbllib-1.3.11.tar.gz
python -B -X utf8 -c "import subprocess,sys,pathlib; a=sys.argv[1]; sys.exit(int(any(subprocess.check_output([sys.executable,'-B','-X','utf8',s+'.py',a]) != pathlib.Path(s+'.tsv').read_bytes() for s in ('sporadic_balance','sporadic_nine'))))" path/to/ctbllib-1.3.11.tar.gz
~~~

I reproduced both outputs byte for byte. The archive is the sole input beyond the source. The scripts check its digest before reading any table. The data are read in memory without executing GAP. No copy of the external table library is distributed here.

| File | SHA-256 with LF |
| --- | --- |
| [sporadic_balance.py](sporadic_balance.py) | `4b150e825d3208502e390bb336869975e4e1ed095b1385232ab23b1442814416` |
| [sporadic_balance.tsv](sporadic_balance.tsv) | `b8ead4710dc76419ac4a5d9222881143048210ccb56cfe29fa3a3bc3835b3120` |
| [sporadic_nine.py](sporadic_nine.py) | `5ea1e74d7784a82988eb49e04d6249dfd41a8b9d3dcdb1b34174b76c5971a629` |
| [sporadic_nine.tsv](sporadic_nine.tsv) | `6fdffc8c7f7b491a5779320c19d6350de86118137fcf94ad64aced5e5cc7cf33` |

**Verification logic.** The first script restricts the parser to the displayed record form and verifies the class equation, divisibility, complete prime domains of the supplied maps, their commutativity and centralizer divisibility on powering. These are necessary consistency checks. A separate loop over noninvolutory indices implements the two tests in §2 literally. The mask loop uses each indexed length at most once and does not discard duplicates. The separate comparison of §3 uses only prime images and integer division. The second script imports the parser, checks extension orders, subtracts the inner entries with uniqueness checks, and applies the two order conditions of §4 at every possible rank. It checks the single-class square test or the order-three orbit inequality for each residual candidate. Both scripts check the complete lists of residual cases. All comparisons use exact integers. No external search output or oracle determines which subsets or ranks to check.

**Challenges and controls.** A cyclic group of order six has a real nontrivial odd normal subgroup in its involution centralizer. The first screen must leave it alive and the second comparison must reject the proposed strict inequality. Additional controls reject changed orders, missing prime data, an invalid power-map image, a duplicate table name and a corrupted archive. Single-orbit boundary $2+1=3$ and two equal lengths $4+4+1=9$ must pass the divisibility test. The extension test rejects fused inner labels, an ambiguous matching index or a missing entry. An initial synthetic expected-output test for $10\cdot181440$ incorrectly omitted $s=8$. Its quotient by $20160$ is $90$, and the corrected control requires all three $8,9,10$. This correction changed no real input or order criterion.

**Limits of this review.** These checks assume the standard Python interpreter's file reading, decompression, regular expressions, indexing, hashing and exact integer semantics. Table authenticity beyond the byte pin and necessary checks is not verified by these programs. The proof is conditional on the indicated data for each claimed group. The present record is an author check of the implications and computations, with no independent review claimed.
