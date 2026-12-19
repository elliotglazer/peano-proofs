# The binary Zorn group and the unitary quotient at three

The target model in MS93Case10 depends on the action of the **derived group** on the trace-zero Zorn space modulo scalars. This note identifies the groups and the cells directly. The small computation is recorded in [checks/hex2.mjs](checks/hex2.mjs), with [saved output](checks/hex2-results.txt). It is a finite-table computation, separate from any theorem prover.

## 1. Coordinates and the order test

Let $\mathcal O$ be the binary Zorn algebra on coordinates $(a,u,v,b)$ with two triples $u,v$. Write $Z$ for the group of its invertible multiplicative linear maps. The multiplication in [QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/QuasithinDefs.lean) becomes
$$
 (a,u,v,b)(c,w,z,d)=
   (ac+u\cdot z,\ aw+du+v\times z,\ cv+bz+u\times w,\ bd+v\cdot w).
$$
The maps already form a group, so the closure in quasithinG2 introduces no others. They preserve the identity $(1,0,0,1)$. A nonzero idempotent other than the identity has $a+b=1$ and $u\cdot v=0$, by squaring. This gives exactly $2(8+7\cdot4)=72$ choices. The stabilizer of $(1,0,0,0)$ also fixes the complementary idempotent. The two triple spaces are the corresponding simultaneous left and right eigenspaces of multiplication by the first idempotent, with eigenvalue pairs $(1,0)$ and $(0,1)$. The maps on them are contragredient by preservation of the dot product. Hence
$$
                         |Z|\le72\,|\mathrm{GL}_3(2)|=12096 .
$$

Encode the eight coordinates as successive bits of an integer starting at the least significant, first $a$ then $u$ then $v$ then $b$. Encode linear maps by the images of the eight unit vectors, in that order. Use
$$
\begin{array}{c|rrrrrrrr}
 A&5&66&4&24&16&165&64&132\\
 B&1&2&6&8&48&32&64&128\\
 j&128&16&32&64&2&4&8&1 .
\end{array}
$$
Here $165=32+4+129$. Put $A^-=jAj$ and $B^-=jBj$. The four letters $A,B,A^-,B^-$ are checked to square to one and preserve all 64 ordered products of basis elements, sufficient by bilinearity. Each fixes the identity and preserves $a+b$. Starting with the identity matrix, for each listed matrix in order append its products on the right by the four letters in the given order if new. The final count is 12096, so this is the full $Z$. Its action on
$$
   W_7=\{a+b=0\},\qquad
   W=W_7/\langle(1,0,0,1)\rangle
$$
uses the first seven coordinates and the middle six respectively. For the first retain the common endpoint bit in the first position, with the scalar identity as first basis vector. The middle six coordinates give distinct matrices for all 12096 elements on $W$, hence a faithful action. The triple pairing on $W$ is the alternating form $u\cdot v'+u'\cdot v$, preserved by the four generators. It can also be checked by the fixed bivector in the replay.

## 2. Signed letters and cells

For this paragraph use $S=A A^- A$, $R=B B^- B$, $C=RAR$, $D=SCS$, $E=SBS$ and $L=RER$. Let $P=\langle A,B,C,D,E,L\rangle$. The following check supplies the cell data of [MS-fixed-lines](MS-fixed-lines.md) with $T=1$.

* $P$ has order 64 and $\langle S,R\rangle$ has order twelve. List its words by successively multiplying on the right by $S,R$ starting at the identity, appending only new elements. These are the alternating words of lengths zero through six, with a single longest word $w_0$. The two signed groups $\langle A,S\rangle,\langle B,R\rangle$ have order six.
* For each word $w$ mark all positions of $x w y$, $x,y\in P$. All positions are covered and the numbers of marked positions divided by 64 are
$$
                      1,2,2,4,4,8,8,16,16,32,32,64 .
$$
The sum of the cell sizes is 12096, so the cells are disjoint. Each marked position multiplied on the right by $S$ or $R$ lands in the same cell or the one with the multiplied label. This also checks the rule for multiplication by the whole simple cell.
* For each length-increasing next letter test that the corresponding positive generator conjugated by the prefix lies in $P$, and the negative one lies in $P^-=w_0 P w_0^{-1}$. These two groups intersect trivially. For both alternating words and all their prefixes, insert an optional corresponding positive generator before each letter. The resulting $2^m$ products at length $m$ cover the whole marked cell on right multiplication by $P$, hence are distinct representatives. Thus the hypotheses on the reduced products hold in both expressions for the longest element.

These tests also show that $P$ is Sylow and $N_Z(P)=P$, the latter because it fixes only the identity coset on $Z/P$ by the orbit sizes.

## 3. The matched group

Parity on the four generators, with $A,A^-$ odd and $B,B^-$ even, is consistent on all generator edges in the first list. Thus it is a homomorphism, with kernel $D_*$ of order 6048. The following pair of generators of $D_*$ and pair in the antidiagonal unitary group give an isomorphism
$$
                 D_*\simeq \mathrm{SU}_3(3)=\mathrm{PSU}_3(3).
                                                                    \tag{406}
$$
The two binary column lists, with the first the element $L$ of §2, are
$$
          (1,2,4,10,80,32,64,128),\qquad
          (176,48,94,24,181,8,14,49).
$$
Represent an element $a+b i$ of $\mathbb F_9$ with $i^2=-1$ by $a+3b$, $0\le a,b<3$. The corresponding unitary matrices are
$$
             \operatorname{diag}(2,1,2),\qquad
             \begin{pmatrix}4&8&4\\3&3&0\\8&0&0\end{pmatrix}.
$$
Test unit determinant and $g\operatorname{rev}(\bar g^{\,t})=1$ by field arithmetic, with reversal of both rows and columns. The orders are two and seven. Starting at the pair of identities, multiply on the right by the first or second matched generator, appending each new binary matrix with its corresponding unitary matrix. Check that every repeated binary matrix has the same second matrix. This tests all 12096 generator edges of a list of 6048 pairs, with distinct second matrices. Since the unitary group has order 6048 by [OddThree §§2–3](../../B6/OddThree.md), the relation is a full isomorphism. That group is perfect with trivial scalar center, so $Z'=D_*$.

For use in later sections, the six-space is absolutely simple on $D_*$, by the fixed-space and spanning test given in MS-zorn-factors. Hence conjugation embeds $Z$ into $\operatorname{Aut}(D_*)$. Indeed an element centralizing $D_*$ acts by a binary scalar on $W$, hence trivially, and the action of $Z$ is faithful. OddThree §2 bounds the outer order by two at three, since the quotient of the norm-one scalars by their cubes is trivial. Thus
$$
                              Z=\operatorname{Aut}(D_*).          \tag{407}
$$
One involution class lies in $D_*$, since the determinant-one involutions on the unitary space are isometrically conjugate by their orthogonal eigenspaces with determinant adjustment, as in OddThree's introduction.

## 4. Odd central kernel

Any perfect odd central lift of $D_*$ has trivial kernel. Indeed its central subgroup at an odd prime divides the derived group of a Sylow subgroup there by transfer, applying the index power to central elements. For the prime seven the projected Sylow is cyclic. At three use the lower unitriangular group $P_3$ of OddThree §2, of order 27 with center $Z_3$ cyclic of order three, and $t=\operatorname{diag}(-1,1,-1)$. In the Sylow lift the commutator of the preimage of $Z_3$ with the whole Sylow is central and factors through a biadditive pairing
$$
                    Z_3\times P_3/Z_3\longrightarrow
                          \text{central kernel}.
$$
Indeed the first preimage is abelian by cyclicity and centrality. Conjugation by the lift of $t$ fixes the first argument and inverts the second, so the pairing vanishes. Thus the Sylow lift has class at most two with derived group generated by the commutator of lifts of a basis of the plane $P_3/Z_3$. That commutator has order three by the pairing on the plane and nonzero projection. Hence the Sylow derived group misses the central kernel. This is the kernel part of OddThree §4, whose proof here does not use the larger-prime rank estimate.

## 5. Replay and limits

Run from the workspace root.

```powershell
node --version
node --max-old-space-size=256 outputs/HighRank/quasithin/checks/hex2.mjs
```

The saved run used Node v24.22.3. This script also performs the module, cocycle and elementary-group tests of the next two notes. For the isomorphism proof the final pair is supplied literally. There is no need to reproduce the preliminary search for the pair. The negative tests change a bit of the order-seven binary element, change a field entry of its mate, and replace the unitary element by its square. The last has the right order and satisfies the unitary equations but fails the matched-edge test. All three mutations were rejected.

The largest group list has 12096 rows. The overlapping double-coset tests use at most $12\cdot64^2$ products before repetitions, and each paired transition uses ordinary matrix arithmetic. Element indices are zero-based and independent of any external group library. All rank and span checks use the binary prime field.

The target coordinates are in [Open/QuasithinDefs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/QuasithinDefs.lean), blob 7db6786385c67d15f99ed8e2e2cbe5b2ce7f1475, and [Background/B4ModelsLie](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/B4ModelsLie.lean), blob b72ebf353fcab196d9003795d80dbe0d59d296a1. In particular the desired six coordinates are on the quotient of the trace-zero space by the scalar line. No arbitrary six-dimensional action can be substituted without this identification.

SHA-256 records follow.


```
hex2.mjs C14CCB462DEA5269E4428BF30921523E068507A72D5F450DBB723CCCE58C546A
hex2-results.txt 8FD3E389FFD856477732AE4E22199928885D83F5C21CBF0297BEBCCA10A2B7DF
OddThree.md 8B1B102D164ED893A97AF4CEC5E05B6B7BB0863414468EAD811AB0B96915DCAF
MS-fixed-lines.md 9DE7B8D6689534A7970487CDDF41D90E156983A719DEFB882E15988C7B104D36
```
