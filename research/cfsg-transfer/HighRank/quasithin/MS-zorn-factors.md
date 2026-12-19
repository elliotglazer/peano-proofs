# Simple factors for the full binary hexagon

Let $Z$ be the binary Zorn group and $D_*=Z'$ its unitary subgroup from [MS-zorn](MS-zorn.md). We use the faithful six-space $W$, the positive Sylow $P$ and the involution $L$ in that note. No external modular character table is used.

## 1. The large simple module

We record the elementary chamber argument in a form valid also for the other full cells of [MS-fixed-lines](MS-fixed-lines.md), provided the cells have their indicated Weyl positions and the longest word has all simple descents. Use cosets $gB$ for chambers, with the group acting by left multiplication. The position of $(gB,hB)$ is the label of $Bg^{-1}hB$. A panel of type $s$ is a translate of $(B\cup B n_s B)/B$. Each has $q_s+1$ chambers with $q_s=|X_s|$ even. Put
$$
 Y=\left\{v:\text{chambers}\longrightarrow\mathbb F
             \ \left|\ \sum_{c\in P'}v(c)=0
                        \text{ for every panel }P'\right.\right\}
$$
over any field $\mathbb F$ of characteristic two. Then $Y$ is absolutely simple, of dimension the size of the positive group, and that positive group acts regularly on a basis.

Indeed a chamber in position $w$ other than the longest $w_0$ from the identity chamber has an ascending next simple step. The other panel members in that direction are all at the longer position by the reduced-product rule. Therefore the panel equations determine a vector by its coordinates on the opposite chambers, by descending length. The vector supported with value one on the Weyl representatives $n_w B$ belongs to $Y$, since the panels on these representatives pair them by right multiplication by $s$ and have no third such representative. To check the latter assertion, the position of two representatives is their relative Weyl word by the homomorphic representatives. The positive translates of this vector restrict to different unit vectors on the opposite chambers, since that cell is a regular positive orbit. They give the asserted basis. The unique positive fixed line is spanned by the sum $\nu$ of this basis. It is the indicator of the opposite cell, since each shorter orbit has size strictly smaller than the positive group and hence even stabilizer order. In the sum, the Weyl representative in that orbit contributes that even multiplicity.

For completeness the pairing of $\nu$ with the opposite indicator based at $n_{w_0} B$ is one. Write $A_w$ for the 0–1 matrix of the position $w$ on ordered pairs of chambers. Along a reduced word the product of the corresponding $A_s$ is $A_w$. Indeed from a prescribed first chamber, the choices of a next chamber at each step are precisely the products of the simple coset representatives, uniquely parametrizing the end chamber by the reduced-product rule. Also $A_s^2$ is $A_s$ in characteristic two since the number of two-step returns is $q_s$, and between distinct members of a panel there are $q_s-1$ two-step paths. Thus $A_{w_0}A_s=A_{w_0}$ for every $s$, giving $A_{w_0}^2=A_{w_0}$. The matrix $A_{w_0}$ is symmetric since $w_0^{-1}=w_0$. Its two rows at opposite chambers therefore have dot product one.

The dot product restricted to $Y$ has zero radical, since otherwise the radical contains the unique positive fixed line by the 2-group fixed-space argument, contrary to the preceding calculation. A proper nonzero submodule and its orthogonal complement inside $Y$ would both be nonzero and would both contain this unique line. By group invariance they would both contain the entire orbit of $\nu$, contradicting the same nonzero pairing. This proves simplicity over every field of characteristic two.

For the binary hexagon $B=P$, $|P|=64$, and each $q_s=2$. Thus there is an absolutely simple module of dimension 64, and a nonidentity involution of $P$ has displacement rank 32 on it by the regular basis.

## 2. The two smaller modules

On $W$ use the pairing of opposite triples from MS-zorn. On $\bigwedge^2 W$ take contraction by that alternating form and let $W_{14}$ be its kernel of dimension 14. In the six-space basis indexed from one, the invariant bivector
$$
                         e_{14}+e_{25}+e_{36}
$$
has contraction one, where $e_{ij}=e_i\wedge e_j$. Hence the kernel is a direct summand. Both $W$ and $W_{14}$ are absolutely simple already on $D_*$. Here is a precise replay of the tests in [hex2.mjs](checks/hex2.mjs).

1. Use the sign-zero subgroup $P\cap D_*$ of order 32. Compute its common fixed vectors over the binary field. Use the natural coordinate order on $W$, and lexicographic order on the 15 wedge pairs on $\bigwedge^2 W$, omitting pair $(3,6)$ as the coordinate solved for by the contraction. The vectors in the corresponding basis of the kernel are obtained by adding $e_{36}$ whenever needed. In integer bit notation the only nonzero fixed vectors are respectively $32$ and $16$.
2. Take the linear orbit spans of these vectors under $D_*$. For each list start with its fixed vector, and for every vector presently listed apply each generator of $D_*$, adding a result precisely when it increases the rank. The ranks reached are respectively 6 and 14. The replay obtains a generating set greedily from the list of sign-zero matrices, taking each matrix outside the subgroup so far generated. Equivalently one may use the two matched generators in (406).
3. The fixed-space dimensions and the orbit-span ranks are unchanged under field extension by matrix rank. Every nonzero submodule contains a nonzero $P\cap D_*$ fixed vector, so these tests prove the assertion. The computation also verifies both commuting endomorphism dimensions are one by solving the matrix commutation equations. This justifies the independent use of the six-space commutant in (407).

The label bound (F3) for $Z$ is four since both simple tori are trivial. The modules just exhibited and the trivial one exhaust it. Their dimension and displacement rank at $L$ are
$$
\begin{array}{c|rrrr}
 \text{dimension}&1&6&14&64\\ \hline
 d(L)&0&2&6&32 .
\end{array}                                                       \tag{408}
$$
The two intermediate ranks are checked by subtraction of the identity in the listed coordinates. They can also be obtained on the wedge from the two regular pairs and two singletons of the involution on $W$: the product of the regular pairs costs two, and pairing each with each singleton costs four more. The fixed bivector contributes zero.

## 3. Consequences for the derived subgroup

Every absolute simple $D_*$-module occurs in the restriction of some absolute simple $Z$-module. For example induce the given module, take a simple quotient and use the natural adjunction. The restriction of a simple module of $Z$ is semisimple on $D_*$, as the translates of a simple $D_*$-submodule span it. With index two there are at most two summands obtained by this argument, either a single submodule or the direct sum of it with its distinct translate. For the last module of (408) the displacement rank at an inner involution on either summand is at least 16 since all inner involutions are conjugate in $D_*$. Hence
$$
 \begin{gathered}
     \text{each nontrivial binary }D_*\text{-module has }
                       d(L)\ge2,\\
     d(L)\le3\quad\Longrightarrow\quad
       \text{its only nontrivial factor is one copy of }W
       \text{ if the action is nontrivial}.                        \tag{409}
 \end{gathered}
$$
The first assertion concerns nontrivial action. Perfection ensures some nontrivial simple factor, and ranks on layers add as lower bounds. To use the conclusion over the binary field, a nontrivial binary simple with absolute constituents of the allowed type has a simple quotient of type $W$ after splitting. There is no trivial quotient after extension by linear descent of homomorphisms. A nonzero homomorphism to $W$ descends by the same linear equations, giving the binary identification.

## 4. The fixed-kernel extension

Suppose $Y$ is a binary $D_*$-module, $[Y,D_*]=Y$ and $Y/C_Y(D_*)\simeq W$. Then
$$
               Y\simeq W\quad\text{or}\quad Y\simeq W_7.         \tag{410}
$$
Moreover if the acting group is $Z$ with the prescribed action on the quotient, the isomorphism also intertwines $Z$.

Here are the details. A binary functional on the fixed kernel $F$ extends to $Y$. The displacements of the extension give a 1-cocycle in $W^\vee\simeq W$. Its cohomology class is independent of the extension, and the map from the binary dual of $F$ is injective because an invariant functional vanishes on $[Y,D_*]=Y$. The cocycle space on $D_*$ with values in $W$ has dimension seven, computed as follows. Assign arbitrary binary six-vectors to the two matched generators of (406), giving twelve variables. On the right generator edges propagate
$$
                       f(hg)=f(h)+h f(g)
$$
from $f(1)=0$, using first visits. On a repeated target equate the two vectors. The matrix on the twelve variables has rank five, as in the replay. These equations are sufficient by induction on a word for the second factor and are necessary by the cocycle identity. There are six dimensions of coboundaries since $W$ has no fixed vector. Hence $\dim F\le1$.

The seven-space $W_7$ supplies a nonsplit extension on $D_*$. Indeed a $D_*$-invariant complement to its scalar line, if present, would be unique because there is no homomorphism from $W$ to the trivial module. It would therefore be $Z$-invariant. In §1 of MS-zorn-offenders the displacement of an elementary group on $W_7$ is checked to have dimension four while that on $W$ has dimension three. Since the scalar line is fixed, a $Z$-invariant complement is impossible. This particular calculation uses just the matrices in MS-zorn, independently of any conclusion from (410).

For a one-dimensional kernel the cocycle class of its nonzero functional must consequently be the class just found. Change a lift of the functional by a functional on the quotient to make its cocycle identical with the one for $W_7$. Matching quotient coordinates and lifted functional values then gives the required $D_*$-isomorphism. If $Z$ acts, both actions of an outside member implement the same automorphism of $D_*$ and the same action on the quotient and kernel. Their discrepancy is a commuting automorphism inducing the identity on both sections, hence a homomorphism $W\to F$ invariant under $D_*$. It vanishes. This proves the extended assertion.

## 5. Dependencies and finite scope

The cell argument uses binary matrices on 189 chambers and their translates, with 64 opposite chambers. The two absolute-simplicity tests and the cocycle computation use the common [replay and versions of MS-zorn §5](MS-zorn.md). Only an involution rank lower bound is taken on the restriction of the 64-space. Its full decomposition is unnecessary. The label count uses a finite common splitting field as in (F3).

SHA-256 inputs follow.


```
MS-zorn.md 75187229634B46D117E8486316F9510B6F48461BCBD5200798A7AFF01529912D
MS-fixed-lines.md 9DE7B8D6689534A7970487CDDF41D90E156983A719DEFB882E15988C7B104D36
hex2.mjs C14CCB462DEA5269E4428BF30921523E068507A72D5F450DBB723CCCE58C546A
hex2-results.txt 8FD3E389FFD856477732AE4E22199928885D83F5C21CBF0297BEBCCA10A2B7DF
```
