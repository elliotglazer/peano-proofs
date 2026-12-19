# The exact Conway presentation

Let $P$ be the presentation of tag 3, index 15 in [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). This note proves that $P$ gives a simple group $S$ of order
\[
             4\,157\,776\,806\,543\,360\,000.
\]
It identifies $S$ with the pinned matrix model and finds the full centralizer of the first generator. This is a separate calculation about a **specified model**. To apply it to the ambient group $G$ of [Frames](Frames.md) we still need a generating tuple in $G$ satisfying the same relations, or another proof that $G$ is isomorphic to $S$.

The reproducible calculation is [co1_checks.mjs](co1_checks.mjs), with the small input [co1.json](co1.json). Use Node.js with no packages. All matrix arithmetic is binary. Integer order products in the script use BigInt.

## 1. Input and matrix lower bound

Use the actual [TauCeti words](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Conway/One.lean). The eight letters $a,\ldots,h$ square to 1. Products of distinct letters in alphabetical order have square 1 except for the following pairs, where the indicated power is 1.

| Pair | $ab$ | $ae$ | $ah$ | $bc$ | $bg$ | $bh$ | $cd$ | $ce$ | $cf$ | $df$ | $ef$ | $fg$ | $fh$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Power | 3 | 4 | 3 | 5 | 4 | 4 | 3 | 3 | 4 | 3 | 6 | 4 | 6 |

The final nine identities are
\[
 a=(cf)^2,\quad e=(bg)^2,\quad b=(ef)^3,\quad
 d=(bh)^2,\quad d=(eah)^3,
\]
\[
 (adfh)^3=(baefg)^3=(cef)^7=(adefcefgh)^{39}=1.
\]
These give 45 relators with 611 letters. Using a positive letter for a negative one is a derivation using its square and an inverse pair. The order in which the relations are tested is immaterial.

The two lists in `mat` pack rows of [seed 1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Data/Co1G1-f2r24B0.m1) and [seed 2](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Data/Co1G1-f2r24B0.m2), with the first entry at bit zero. Read these vectors as columns. Thus the group generated is the transpose of the row matrix group, which is isomorphic to it by inverse transpose. The two signed seed words and 275 register operations are transcribed from [the pinned program](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Co1/Data.lean). A pair of indices in the program means inverse into the second register. A triple means product into the third. Read registers $0,1,5,7,\ldots,19$ as $g_0,\ldots,g_9$.

The [eight image words](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/SurjDCo1Images.txt) index the interleaved list $g_0,g_0^{-1},\ldots$ from zero. They give matrices for $a,\ldots,h$. All 45 relations hold and the [two reverse words](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Data/CFSGNative/Bridge/SurjDCo1Surj.txt) on $a,\ldots,h$ indexed from one recover both seeds. Thus the seed group $S$ is the whole image. As negative tests, changing the final power to 38 or asking for $(ac)^3=1$ fails.

For each row $i$ below starting at zero, just the two elements $g_{2i},g_{2i+1}$ have the indicated orbit length on the given vector. Every later register in the selected list fixes that vector.

| Vector | Orbit length |
|---|---|
| 10303381 | 98280 |
| 3050853 | 46575 |
| 6054145 | 22528 |
| 5245446 | 3360 |
| 1 | 12 |

Compute a vector orbit by adjoining generator images to a growing list of distinct vectors until every entry has been processed. Invertibility ensures closure under inverses. The orbit-stabilizer theorem gives the product of the five lengths as a lower bound on $|S|$. The particular vectors in this calculation were chosen for the column convention.

## 2. The upper bound in the presentation

For an alphabet $D$ write $[D]$ for its generated subgroup of $P$. Work with right cosets $[B]u$ inside $[D]$. The numbers below are **upper** bounds. Equality follows for the order chain from the matrix lower bound. The first line is auxiliary.

| $D$ | $B$ | Rows ever created | Surviving rows | Additional check |
|---|---|---|---|---|
| $abcdf$ | empty | 66476 | 7920 | $d(cbc)d(bcbcb)d(cbcb)=1$ |
| $abcf$ | empty | 120 | 120 | $(abc)^5=1$ |
| $abcef$ | $abcf$ | 495234 | 336 | use $(abc)^5=1$ |
| $abcdef$ | $abcef$ | $13\cdot40320$ | 22275 | use the first line's identity |
| $abcdefg$ | $abcdef$ | 135985 | 47104 | |
| $abcdefgh$ | $abcdefg$ | 99881 | 98280 | |

In the ordinary rows use all defining words supported on $D$ and the stated additional word if any. Each slot of the coset table is an involutive edge. Start with a row for the identity coset and loops at it for $B$. Fill the first missing transition on a surviving row by a fresh row with the corresponding word. After each new edge $x\xrightarrow{i}y$ scan both ways. For each cyclic relator $iw$ the required path labeled $w$ goes from $y$ to $x$. Follow known edges from the two ends. A single missing edge is now proved. If no edge is missing the final rows are identified. Whenever rows are identified, transfer their edges and identify competing targets. Reprocess the new edges until the queue is empty. The calculation in the script uses least representatives and stacks, with generator order as displayed. The final check requires all edges and their reverses. The additional checks are paths from the identity row back to itself with trivial subgroup.

The proof invariant associates a word $u$ to each created row. An edge records a proved coset equality. A merge also records a proved coset equality. Fresh words are freely chosen extensions of their parent, and all other operations use cancellation, substitution or a cyclic relator. In particular each equality lifts to a derivation $u\equiv hv$ with $h$ a word on $B$ whenever $u,v$ are the two asserted representatives. Composing derivations preserves this property. A complete table therefore bounds the number of cosets by induction on word length, even without any claim that distinct rows describe distinct cosets.

### The fourth line

Let $H=[abcef]$. The second and third lines give $|H|\le40320$. Right multiplication by the five corresponding matrices starting from the identity produces exactly 40320 distinct matrices. Thus all equalities in this small matrix table hold in $H$. For the arithmetic reading, the previous tables supply at most 40320 normal words and the distinct matrix images exhaust them. Words with identical images reduce to the same normal word by finite derivations.

Now create a block of rows labeled $Huh$ for every $h\in H$ whenever a new word $u$ is needed. The $H$-edges are known from the 40320-element table. Initially $u=1$ and all rows in its block are identified. Whenever a $d$-edge at a surviving label is missing, introduce a new block based at its extension by $d$. As before, process the consequences before resuming.

For a known $d$-edge use the words $d h_1 d h_2\cdots d h_k$ with chunk lists
\[
 (a,a),\ (b,b),\ (e,e),\ (c,c,c),\ (f,f,f),\
 (cbc,bcbcb,cbcb)
\]
and their cyclic rotations. Each is a previously proved identity. Scans now use $h_j^{-1}$ when tracing backward. Only $d$-edges can be missing. Upon a merge also merge the corresponding right translates by the five generators of $H$. Thus the same invariant holds, now using proved multiplications in $H$. The replay uses 13 blocks and 11457 explicit $d$-edge assignments. It verifies the $H$-translates of every merged pair of a row and its representative, and the two-way $d$ transition on every survivor. It leaves 22275 rows.

Consequently the upper bound on $|P|$ is
\[
 (120\cdot336)\cdot22275\cdot47104\cdot98280,
\]
equal to the lower bound on $|S|$. This proves $P\simeq S$. The use of two ordinary tables, a table with full subgroup blocks and two final ordinary tables gives an independent calculation of the result addressed by the [source bridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Kernel/Co1/Bridge.lean).

## 3. Simplicity

Let $X$ be the $S$-orbit of the first vector of §1. Direct generation under the seeds gives 98280 vectors spanning the ambient binary space, so the action is faithful. On $X$ the subgroup generated by $g_2,\ldots,g_9$ fixes the chosen vector and has orbits of lengths $1,4600,46575,47104$. No sum of 1 and a proper nonempty selection of the other three lengths divides 98280. Since a block containing this point must be a union of these orbits, the action is primitive. Every nonidentity normal subgroup is therefore transitive, in particular of even order.

We next produce a subgroup of odd index whose Sylow 2-subgroup has center $\langle a\rangle$. For a word $r$ put $u=a a^r$, $m=|u|$ and
\[
 t(r)=
 \begin{cases}
    u^{m/2}&m\text{ even},\\
    u^{(m+1)/2}r^{-1}&m\text{ odd}.
 \end{cases}
\]
Here $a^r=r^{-1}ar$. Inversion by $a$ on $\langle u\rangle$ gives $t(r)\in C_S(a)$. Use the following four words, in order.

~~~text
eghbecgfh
hbcdabdcabfhcbagcbdha
hedfafdfcfh
cefabehfhaeagfcfhfgdc
~~~

Let $D$ be generated by the first three $t(r)$, and put $q=t(r_4)^7$. The conjugation orbit of $q$ under $D$ has 270 involutions. Starting with $1,a$, double the list of matrices by right multiplication by the first missing conjugate until the list contains all 270. Eight doublings suffice. Multiplication by the eight chosen generators on every row stays in the list, and the row index divided by two, rounded down, changes by binary addition of the generator's index divided by two. Multiplication by $a$ just exchanges the entries of each pair. Every representative of a pair other than $\{1,a\}$ fails to commute with some chosen generator.

This proves that the list is an extraspecial group $Q$ of order 512, normal in $C=\langle Q,D\rangle$, with center $\langle a\rangle$. Indeed the quotient by this center is elementary abelian of rank eight and the commutator subgroup is nontrivial. Compute the action of $D$ on $Q/\langle a\rangle$ by conjugation. For successive members of three hyperbolic pairs the calculation gives orbit lengths
\[
                     135,\ 64,\ 35,\ 16,\ 9,\ 4.
\]
At each step choose the first nonzero singular vector perpendicular to earlier vectors except for pairing to 1 with its partner, if already chosen. Use the square and commutator in $Q$ to test these conditions. For the next step take up to 12 distinct nonidentity stabilizer elements $r_x g r_{x^g}^{-1}$ from orbit representatives $r_x$ and current generators $g$ in discovery order. Directly check they fix every vector previously chosen. This selection need only give a subgroup, as the product of the orbit lengths is a lower bound.

Thus $|C|$ is divisible by $512\cdot174182400=89\,181\,388\,800$, with odd quotient in $|S|$. The kernel of the action of $C$ on $Q/\langle a\rangle$ has 2-part exactly $|Q|$. Take a Sylow 2-subgroup $R$ of $C$, also Sylow in $S$. It contains $Q$, and its center lies in the kernel, hence in $Q$ and then in $\langle a\rangle$. The reverse inclusion holds by construction.

Every nonidentity normal subgroup of $S$ now meets $R$ nontrivially and hence contains $a$ by the center lemma in $R$. Killing $a$ in the relations kills $b,c,d,e,f,h$ successively along odd edges. The word $(baefg)^3$ kills the remaining involution $g$. This proves simplicity.

## 4. Checking the entire centralizer in the model

Let $V$ be the 24-dimensional binary space, $W=(a+1)V$ and $F=\ker(a+1)$. We have $W\le F$ and $\dim W=8$. On $W$ the indicator of $X\cap W$ is a quadratic form of plus type. The check computes its polar form, verifies additivity on adding each basis vector, tests nondegeneracy and counts 120 nonsingular vectors. Hence $C_S(a)$ acts on $W$ through $O_8^+(2)$.

For $w\in W$ define $X_w=\{x\in X:(a+1)x=w\}$. For $y\in F/W$ count
\[
         n_w(y)=|\{(s,t)\in X_w^2:s+t+W=y\}|.
\]
An element inducing the identity on $W$ preserves every one of these counts. The computation reduces a translate of $X_w$ modulo $W$, records coset multiplicities $m_w$, and sums $m_w(v)m_w(v+y)$ over $v$. Translates give the same counts. It finds 136 vectors $y$ whose lists $(n_w(y))_{w\in W}$ occur just once. These vectors span $F/W$. Indeed the script checks that $F/W$ has been exhausted by reduction of the span of $X_0$ and that the singleton vectors have rank eight.

Thus the kernel on $W$ fixes $F/W$ pointwise. It fixes $V/F$ as well via $a+1$, so it is a 2-group. It contains $Q$ by direct multiplication. Since $C$ already has the full 2-part and its action on $Q/\langle a\rangle$ has order divisible by $174182400$, one further point is needed to bound the kernel on $W$. The kernel intersects $C$ in a normal 2-subgroup $U$ containing $Q$. The action of $D$ on the nonzero singular vectors of $Q/\langle a\rangle$ is transitive by the first orbit calculation. Those 135 vectors span the space. A normal 2-subgroup of this action group is trivial, since it has a fixed point on a set of odd size, hence by transitivity fixes the whole set. It follows that $U$ is in the kernel on $Q/\langle a\rangle$, so $U=Q$. The kernel on $W$ is normal in $C_S(a)$ and therefore lies in its Sylow 2-subgroup $R\le C$. It equals $Q$.

The order of $O_8^+(2)$ is $2\cdot174182400$, by counting hyperbolic bases as in [Width](Width.md). The full 2-part in $C$ excludes the factor two. This gives $C_S(a)=C$, $O_2(C)=Q$ and $|C_S(a)|=89\,181\,388\,800$.

## 5. Interface with the paper

The proof uses fixed finite arrays, row induction, and ordinary group-table arguments. Every edge deduction in §2 has a word derivation. Replacing each subgroup word in turn by a normal word from the previous level gives normal words for the full table. Evaluation and equality of the two bounds prove that these words have distinct images. This supplies the signed transition derivations of v2 §3 by induction and finite collection. It suffices to show their existence. The script does not print the full list for all $16|S|$ transitions. No general search for a proof of a false relation is needed.

In particular for a nontrivial finite $G$ it suffices to exhibit eight elements satisfying the displayed identities and generating $G$. Simplicity of $S$ makes the induced surjection an isomorphism. Transporting the words and derivations gives the specified tag-3 certificate. The calculations about $S$ alone do not construct such a tuple in an arbitrary $G$ satisfying the B8 hypotheses.
