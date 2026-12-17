# Cross-checking the finite sphere predicates

The article at [A4](../../drafts/a4/pl4.tex), SHA-256 `6262d5f3edce130a7074e7089bfd11f3d204b3876977fe6e6ee90751cd332a33`, gives the numerical target in lines 81–156. I checked the same statement in [A5](../../drafts/a5/pl4.tex), SHA-256 `7e850572fcba84e2a3f39ab76986d6440b357953cf722a14891932bb8d67b30e`. This is a diagnostic of the formulation and its representation on small examples. In particular none of the computations tests nonexistence of a move sequence for the proposed exotic complex.

The original [checker](../../assemble/certificate.py) has SHA-256 `22803b5b1f65fd30db2b95d358e28a6cbbe35687a8c4e5752be3edf706f2ab80`. Its [specification](../../assemble/certificate.md) has SHA-256 `9e64f78d0f5e48f4e3a72f22cb55af7a79dcf87132a0a7abfe320ece6f8bcef7` and its [expected output](../../assemble/certificate.out) has SHA-256 `e315a960758c996953171d7648f46c0b91f8546df01d0316466e884bd8c3b477`. I used a further [comparison program](check_predicates.py), SHA-256 `5d7e376b15a8f7d54e923697776c750076951adb3cd919124b4c77faa83388a4`, and retained its [output](check_predicates.txt), SHA-256 `e2c8ec577a64355588987b7cf3298d0f243dc5aa68fae87cef28a1c4bcd4db02`. Both checks reproduced these outputs with Python 3.9.6 and the standard library. From the folder containing this note run

~~~sh
python3 -I -B ../../assemble/certificate.py
python3 -I -B check_predicates.py ../../assemble/certificate.py
~~~

The second invocation verifies the digest of the checker before loading it. It compares the two local tests against independent descriptions, then uses the supplied standard examples as inputs to a relabeling calculation.

## P4E-55. Input, destinations and stars

The checker reads sets of labels for simplices and stores a complex as a set of frozen sets including the empty set. At lines 21–59 it requires nonnegative integer labels, distinct within each simplex and within the vertex list. It rejects Boolean values as labels. It reads a nonempty list of distinct five-vertex facets with union exactly the supplied vertices. A vertex link is obtained from the full complex, so a link of an accepted input is pure of dimension three. At 62–83 the relabeling reads the images in increasing order of the original labels and tests their distinctness and exact length. The current vertices are read afresh after each move by the singleton faces. This handles both creation and removal of a vertex. The literal simplex boundary used as destination is legitimate because a final relabeling is allowed. This convention matters to the witness format even though it does not change the existential statement.

For the independent comparison use $m=d+2$, $U=\{0,\ldots,m-1\}$ and one extra label $z=m$. Generate every nonempty family of facets $U\setminus\{t\}$, $t\in T$ for $\varnothing\ne T\subseteq U$, closing it under faces. Unused labels are ignored. For each disjoint nonempty $A,B$ with $|A\cup B|=m$ chosen from $U\cup\{z\}$, a direct **facet** criterion for legality requires that $B$ be contained in no facet and the facets containing $A$ be precisely
\[
                    (A\cup B)\setminus\{b\},\qquad b\in B.
\]
Indeed the maximal faces of the link are those incident facets with $A$ deleted, since the complex is pure. In an affirmative case replace just those facets by $(A\cup B)\setminus\{a\}$ for $a\in A$, close under faces and compare to the result of the checker's operation on *all* faces. Test the reverse step as well.

The number of tests is $(2^m-1)(m+1)(2^m-2)$. There is a closed check on the number of successes. If $z$ is omitted, the absence of $B$ forces $T\subseteq B$, and the incident facets force $T=B$. This contributes $2^m-2$ cases. If $z$ is used it must be in $B$ and the displayed facets would contain it unless $B=\{z\}$. For each omitted $v\in U$ one needs $A=U\setminus\{v\}$, with $v\in T$. This contributes $m2^{m-1}$. The totals agree exactly with the computation.

| Dimension | Tests | Legal and reversed |
| --- | ---: | ---: |
| 3 | 5580 | 110 |
| 4 | 27342 | 254 |

## P4E-56. Elementary changes of a loop

In lines 86–129 the given connected graph on the specified tree edges, with $|V|-1$ distinct edges, is a tree. Propagating known root paths over the edges $|V|$ times reaches all connected vertices, since a shortest path is simple. Each such root path is unique in a tree. The checker takes the off-tree edges in increasing lexicographic order, from smaller endpoint to larger. The opposite choice reverses an entire reduction, by reversing each path, preserving all the allowed changes. Agreement of endpoints, the existence of all edges, the initial loop and the final singleton are checked separately. Thus testing just the deletions in both directions suffices at each consecutive pair.

I generated the 365 based loops on $\{0,1,2\}$ beginning and ending at $0$, of list lengths one through seven. I used both the unfilled three-cycle and the filled triangle, retaining the allowance for constant steps in both. For every shorter candidate $p$ generate all single insertions. At any vertex insert a duplicate, or go to a different neighbor and return. At a nonconstant edge in the filled case insert the unique third vertex. Compare this membership test on **all** $365^2=133225$ ordered pairs to `shortens` in each complex.

Here is an independent count. For a loop of list length $l$ put $b$ equal to its number of nonconstant steps. Constant insertions give $1+b$ distinct words, one per run. Backtrack insertions give $2l-b$. To see this, insert $v,w,v$ in place of an occurrence of $v$. Insertions at consecutive positions can agree for exactly one choice on each nonconstant step, by going to the other vertex and back. If insertions at positions $i<j$ agree, comparing the inserted words forces the old substring from $i$ to $j$ to alternate between those two different vertices. Thus every intervening insertion with the corresponding choice agrees as well. Equivalence classes are paths of these adjacent coincidences, so subtracting their number of edges gives the count. A triangle insertion gives another $b$ distinct words when the triangle is present. Each changes the next vertex at its first affected edge to one different from both endpoints, distinguishing it from a duplicate insertion there and from every later insertion. It also cannot coincide with an earlier duplicate insertion since at that first affected edge it has no repeated endpoint.

There is one loop at each of lengths one and two, both with $b=0$. At $l\ge3$ there are $3^{l-2}$ loops with sum of $b$ equal to $2(l-1)3^{l-3}$, by counting choices at each edge. Allow lengths $l\le6$ for a single-vertex insertion and $l\le5$ for two extra vertices. This gives 486 constant insertions, 272 backtrack insertions and 364 triangle insertions with duplicates removed. The counts of accepted ordered pairs are 758 and 1122 respectively, agreeing with the tests.

## P4E-57. Integral signs under an order reversal

In the checker at 132–175, writing $S_j$ for the matrix with the specified columns, $R_j$ for that with the specified inverse rows and $d_j$ for the oriented simplex differential, the two tests are
\[
            R_j S_j=S_jR_j=1,\qquad
                    \widehat d_j=R_{j-1}d_j S_j .
\]
In the second product for the inverse check the transposes read the rows of $S_j$ and columns of $R_j$. The differential is an alternating deletion computed on each expanded column separately. Every nonzero entry of $\widehat d_j$ must be one. The set of occupied pairs of degree and basis index is shared over the entire calculation, preventing reuse at the next degree as well as at the current one. The remaining counts give exactly one free generator at either end.

For a test sensitive to the display, relabel each supplied example with $0,1,3$ subdivisions by $f(i)=2^{130}-37i$. Use the image of the original vertex list and reverse the input facet order. In each new link use an initial relabeling to the old neighbor labels and run the original trace, placing the traces in order of the new labels. In the four-dimensional trace likewise make an initial relabeling. Transport the tree, exchange the endpoints of every off-tree edge, reverse each individual path and sort the transferred lists by the new ordered edges.

For degree $j$ the induced permutation matrix on the simplices must be multiplied by $(-1)^{j(j+1)/2}$, since reversing $j+1$ vertices has exactly $j(j+1)/2$ inversions. Call this signed matrix $P_j$. Replace $(S_j,R_j)$ by $(P_j S_j,R_j P_j^{-1})$. As $P_j$ is an orthogonal signed permutation, this acts by the same position change and sign on each listed column and on each listed inverse row. The transported witnesses pass both tests. Dropping the orientation signs preserves both inverse checks but changes the sign on every odd differential. In particular the first differential has a negative entry in these bases, and all three modified witnesses fail exactly at the coefficient test.

These checks gave no discrepancy with the stated witness convention. They use finite examples only and do not enter the proof of the number sentence.

