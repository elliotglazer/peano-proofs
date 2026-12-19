# A degree-22 comparison for the Higman–Sims row

## 1. Recognition with a marked common subgroup

**Theorem.** Suppose a nonabelian finite simple group $G$ of order

$$m=44\,352\,000=2^9 3^2 5^3\cdot7\cdot11$$

has two involution classes $\mathcal Z,\mathcal T$, marked by $z,t$. Use these hypotheses.

1. $H=C_G(t)$ is the group $\langle t\rangle\times{\rm Aut}(A_6)$ with its marked direct factor. It is enough that the following data hold. It has order 2880 and single classes of elements of order three and of order five, of lengths 80 and 144. Its Sylow three is elementary of order nine. At a five the centralizer has a four-group as Sylow two. Its elements having involution power $t$ have the orders and centralizers in the second row of the table in §5.
2. The groups $K=C_G(z)$ and $N$, and $P=K\cap N$, are identified individually with the indicated groups of [HSInputs](../balance/HSInputs.md), of orders 7680, 1536 and 512. Involution labels in $K$ correspond. In the model coordinates the inclusion of $P$ from $K$ into $N$ may be any of $\alpha^i\beta^j$, $0\le i,j\le1$, of [the marking](../balance/hs_twists.py). Here $\alpha$ sends $p$ to $pz$, and $\beta$ sends $b$ to $bu_0$ and $t$ to $tz$, fixing the other elements of the nine-element generating list, with $b$ in this description a Sylow generator. Equivalently use the four dictionaries `twists(i,j)` in the file.

Then $G$ is isomorphic to the group of the literal catalogue presentation at zero-based index nine, HS. In particular the two model generators give word witnesses in $G$. The hypotheses do not include generation by $K,N$, any maximal subgroup list, the character table of $G$, or a rank-three action of $G$.

We first remove the two possible twists. From the remaining local data we construct a virtual character of norm one by the restriction criterion I.3.24. The resulting representation has multiplicity-free restriction to $P$. This allows two representations to be identified by rescaling along a tree.

Use [hs_glue.py](hs_glue.py) with [its output](hs_glue.txt). From this directory run

~~~text
python -B -X utf8 hs_glue.py ../../Shared/catalogue_data/words.json
~~~

Our model $M$ uses just the two 100-letter permutations $a,b$ in [hs_image.py](../balance/hs_image.py), composing from the right. The script tests all thirteen signed words with alphabet $a,a^{-1},b,b^{-1}$. To compute a centralizer, close the conjugacy orbit, keeping a transporter $r_x$ to each member $x$. Close under multiplication by $r_{gxg^{-1}}^{-1} g r_x$ for all edges labelled $g$. These generate by telescoping along a closed path. This gives $|M|=m$ and the indicated involution labels, 20 and zero fixed letters respectively. Coverage uses a class of odd length so its centralizer contains a Sylow two. Repeat the orbit and stabilizer computation with generators of $K,N$ in $M$ to get the same order. These checks are detailed in HSInputs. The upper bound $m$ for the word group is the separate coset count [in Presentations §3](Presentations.md), also V.11. The comparison below therefore needs only the literal action, independently of the binary matrices used to find it.

## 2. Fusion of the elements of order four

Write $Y=O_2(K)$, and call an order-four element $x$ **special** when $x$ is in the center of the two-core of $C_G(x^2)$. All squares in question are of type $\mathcal Z$, since they can be examined in $P$. In model coordinates let $v$ and $u$ be as in HSInputs. Thus $uvu^{-1}$ is in $\langle z,v\rangle$, $uzu^{-1}=v$, and $U=C_K(v)\le P$ has order 256 and is normalized by $u$. Also $N=\langle P,u\rangle$.

The map $\beta$ extends to $N$. Take the elements $y$ of the model $N$ such that
$$y\beta(w)y^{-1}=\beta(uwu^{-1})$$
on generators $w$ of $U$. There are four. For each candidate, assign $u\mapsto y$ and the nine generators of $P$ their prescribed images. Starting at $1\mapsto1$, multiply on the right by each generator and its assigned image, checking agreement on repetitions. Two candidates give bijections on all 1536 elements restricting to the prescribed map. This proves the extension. The two displayed changes commute on the marking. We may hence change the identification of $N$ to leave just $f=\alpha^i$.

For every element $x$ of order four in the model $K$ compute its special status as follows.

* If $x^2=z$, test membership in $Z(Y)$.
* Otherwise $x^2$ is in the $K$-orbit of $v$. Choose a transporter within $K$ putting the square at $v$. The moved root $r$ lies in $U$. In the coordinates of $N$ conjugate $f(r)$ by $u^{-1}$, and map back by $f^{-1}$. This is an element of $K$ squaring to $z$, to which the first test applies.

The orbit, membership and square tests are included in the calculation. Both values of $i$ give 872 roots, 720 transported, and exactly the 62 roots with zero fixed letters are special. This computation is needed because the model's fixed letters are not defined for the arbitrary group. For each class in $N$ of elements of order four take the members in the copy of $P$ there and check their inverse images by $f$. At $i=1$ one class of size 24 has eight special and sixteen ordinary members. This is impossible by conjugacy invariance. At $i=0$ every class meets $P$, and the special members in $N$ also correspond exactly to zero fixed letters. Henceforth we have a common $P$.

## 3. Three and the two largest primes

We use twice the following small consequence of III.8.10. Suppose $D$ has Sylow four-group $V$ and $C_D(i)=V$ for $i\in V^\#$. Then it is $V,A_4$ or $A_5$. Indeed $O(D)=1$ by coprime four-group generation, since each fixed group on it is trivial. A nontrivial normal two-subgroup is either a central involution, giving $D=V$, or a normal $V$ with faithful quotient of odd order in $S_3$. In the remaining case take a minimal nontrivial normal subgroup. It is a product of nonabelian simple factors by I.11.1 and the minimal normal subgroup lemma. Each has two-part at least four by transfer. Thus there is just one, containing $V$. By III.8.10 the involution centralizer has order $q\pm1=4$ in the simple group $\mathrm{PSL}_2(q)$, so $q=5$. Its centralizer in $D$ lies in $V$ and is trivial since it meets the simple subgroup trivially. The automorphism group of $A_5$ has order 120, whence $D=A_5$.

All threes of $G$ are conjugate by the Sylow group in $H$. The model of $K$ has 320 such elements forming one orbit. For $d$ one of them $C_K(d)$ has order 24 and is the product of $\langle d\rangle$ with a dihedral group $S$ of order eight. The latter has center $\langle z\rangle$, three involutions in $\mathcal Z$ forming the nonidentity elements of a four-group $V$, and two in $\mathcal T$. These checks use multiplication, the orbit and the involution labels. For every $i\in\mathcal Z$ centralizing $d$, $|C_G(i,d)|=24$, since $K$ has just one three-class. For $j\in\mathcal T$ centralizing $d$ the answer is 36 by $H$. Normalizer growth at $S$ in $C_G(d)$ would centralize $z$, so $S$ is Sylow there.

In $B=C_G(d)/\langle d\rangle$ these involution centralizers have orders eight and twelve. In taking the quotient each involution in it has a unique involution lift, by the central odd kernel. Use transfer to $S/V$. The map on $S$ is constant on conjugate elements, since its kernel consists of the identity and the three labelled involutions. In the coset-cycle formula for transfer in I.2.18 each length-$l$ cycle therefore contributes the $l$-th power of the original image. The total length is odd. We get a normal subgroup $D$ of index two with Sylow group $V$ and $C_D(i)=V$ for $i\in V^\#$. Here the centralizer of $i$ in $B$ is a Sylow group conjugate to $S$, and $D$ contains no such group.

Three divides $|B|$, so $D\ne V$. If $D=A_4$, $V$ is normal in $B$ with centralizer $V$ by the dihedral Sylow calculation. A labelled $\mathcal T$-reflection induces a transposition on $V$ yet commutes with a three by its centralizer of order twelve. That three acts nontrivially on $V$, impossible. Hence $D=A_5$. Its centralizer in $B$ has order at most two and cannot have order two since $S$ is dihedral. Thus $B=S_5$ and
$$|C_G(d)|=360.$$
In particular a five in $C_G(d)$ has centralizer of order fifteen there by the unique lift of a five and the five-cycle calculation in $S_5$.

For $\ell=11,7$ in that order, the Sylow group has order $\ell$ and centralizer of odd order since $\ell$ divides neither involution centralizer. Three is excluded by the calculation above. Write its normalizer order as $\ell k e$, with $\ell k$ the centralizer order. Then $1<e\mid\ell-1$ by I.2.19 and simplicity. For eleven use $k\mid 5^3\cdot7$ and test $m/(\ell k e)\equiv1\bmod\ell$ among integral quotients. The only answer is $(k,e)=(1,5)$. For seven we can therefore use $k\mid5^3$, and obtain $(1,6)$. These elements account for fractions $2/11,1/7$ of the group. In particular there are no further odd orders involving either prime.

## 4. Two distinguished classes of fives

Call the fives centralizing some member of $\mathcal Z$ class $A$, and those centralizing some member of $\mathcal T$ class $B_5$. They are single classes, using respectively the 384 fives of $K$ and the 144 of $H$, transitive in each case.

For $x$ in the first class chosen in $K$, $C_K(x)$ is cyclic of order twenty. The Sylow two of this cyclic group is also Sylow in $C_G(x)$ since any normalizer growth would fix its unique involution $z$. Thus $x$ centralizes no member of $\mathcal T$, and the two classes are disjoint. Put $X=\langle x\rangle$. The cyclic Sylow group of order four is central in its normalizer in $C_G(x)$, since the normalizer fixes $z$. By I.2.19 we have a normal odd complement $Q$ containing $X$. The involution $z$ fixes nothing nontrivial on $Q/X$ by the centralizer of order twenty and odd lifting. Thus $Q/X$ is abelian inverted by $z$.

In $N_K(X)$ there is an element $b_8$ of order eight with $b_8^4=z$, checked by testing the fives and their four possible images in $X$. It acts on $Q/X$. A three-part there could have order at most three, since any three commuting with $x$ has common centralizer of order fifteen with it, by §3. Such a three-part is impossible since an automorphism of a group of order three cannot have fourth power equal to inversion. Similarly the five-part cannot have order five or be cyclic of order 25. No further primes occur, and at least 25 divides $|C_G(x)|$ because $X$ lies in a group of order 125, where its normalizer properly contains it and centralizes it. Therefore
$$|C_G(x)|=500,\qquad |Q|=125,\qquad Q/X=C_5^2.$$

Take now $y\in B_5$ centralizing $t$, and put $D=C_G(y)$. Every involution in $D$ is of type $\mathcal T$ and has centralizer of order twenty there with Sylow four-group. Taking a central involution of a Sylow two shows the latter is itself a four-group. Modulo $\langle y\rangle$ the involution centralizers have order four, so the small consequence in §3 applies. Again $25\mid |D|$, forcing $D/\langle y\rangle=A_5$. Hence
$$|C_G(y)|=300.$$
This proves that the Sylow five-groups of $G$ are nonabelian, as an abelian one through $y$ would centralize it. In particular $Z(Q)=Q'=X$. The fifth-power map into $X$ is a homomorphism since the class is two and the commutator has exponent five. It vanishes on $X$, and $z$ inverts $Q/X$ while fixing $X$. Thus it is zero. The Sylow five-groups have exponent five, and their centers give precisely the lines of type $A$. Each line of type $A$ is the center of just one Sylow five, by uniqueness of the normal odd complement above and the fact that it is a five-group.

## 5. Counting the remaining elements

The even-order classes are tabulated by putting the involution power at $z$ or $t$. Conjugacy and centralizer can then be calculated within $K$ or $H$, respectively. Listed below are the pairs (order, centralizer order), with repetitions for distinct classes. The code closes the conjugacy orbits and keeps exactly the ones with the specified involution power.

| Power | Pairs |
|---|---|
| $z$ | $(2,7680),(4,64),(4,256),(4,3840),(6,24),3\times(8,16),(10,20),(12,12),2\times(20,20)$ |
| $t$ | $(2,2880),(6,36),(10,20)$ |

Here the order-four class with centralizer 3840 is special. The fraction of elements of order fifteen is $24/360=1/15$ by counting commuting threes and fives. Indeed $C_G(d)/\langle d\rangle=S_5$ has 24 fives with unique lifts of order five. All such fives lie in $B_5$. To prove this, count the same pairs from $B_5$. Each of its members centralizes precisely twenty threes by the quotient $A_5$, giving $20/300=1/15$, already the full count. There are no other composite odd orders by the Sylow calculations.

Subtract from one the identity fraction, the sum of the reciprocals of centralizer orders in the table, and
$$\frac1{360}+\frac1{500}+\frac1{300}+\frac17+\frac2{11}+\frac1{15}.$$
The remainder is $1/25$, entirely fives of neither distinguished class.

It is important here to determine the locations of the elements of $A$ **within each Sylow group**. There are $m/2000=22176$ Sylow five-groups by counting their centers. Thus the remaining fives require at least $80$ places per Sylow, since each occurs at least once and the count in one Sylow is constant. There are $m/1200$ lines of type $B_5$. Each lies in six planes of order 25, precisely the inverse images of the six Sylow fives of its centralizer modulo the line. Each plane lies in a Sylow five-group and contains its center, since otherwise the product with that center would give an abelian Sylow group. Thus there are at least $(6m/1200)/5=m/1000$ distinct planes meeting $B_5$. This requires at least two per Sylow. In one such Sylow, the plane is normal and conjugation induces a nontrivial transvection, since a plane cannot be central. The five lines apart from the center therefore all have type $B_5$. Distinct planes in a Sylow meet at the center. The required $80+40+4=124$ places exhaust the nonidentity elements. In particular the four central elements different from one are the only elements of $A$ in that Sylow.

## 6. A forced character

Define the integer class function $\chi$ by the following lists.

| Odd elements | $1$ | $3$ | $5$ in $A$ | other $5$ | $7$ | $11$ | $15$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\chi$ | 22 | 4 | $-3$ | 2 | 1 | 0 | $-1$ |

| Power $z$ up to conjugacy | $2$ | special $4$ | other $4$ | $6$ | $8$ | $10$ | $12$ | $20$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $\chi$ | 6 | $-6$ | 2 | 0 | 0 | 1 | 0 | $-1$ |

On all elements with involution power of type $\mathcal T$ put $\chi=-2$. The contribution of the identity and the even orders to the squared norm is $17473/31500$. With the odd counts we get
$$\frac{17473}{31500}+\frac{16}{360}+\frac9{500}+\frac4{300}
+\frac17+\frac1{15}+\frac4{25}=1.$$

Here is an independent source of the restrictions to $K$ and $N$. For the model permutations, close the orbits of ordered pairs under the two simultaneous actions. The three lengths are $100,2200,7700$. The second is symmetric, giving a zero-diagonal adjacency matrix $D$ of row sum 22, with
$$D^2=16I-6D+6J$$
by counting common neighbors, where $J$ has all entries one. On the complement of constants the two eigenvalues are $2,-8$. Thus
$$E=(2I-D+J/5)/10$$
is the symmetric projection onto the space for $-8$, of dimension 22 by its trace. This is an irreducible model representation since the whole permutation character has squared norm three by the three orbitals, and constants and the two eigenspaces are nonzero invariant summands. It is faithful. If a permutation fixes the projected space pointwise it fixes each projected basis vector, and these have the unique largest coordinate at their own index.

For every member $w$ of the model $K,N$ calculate the trace
$$\frac{2\,{\rm fix}(w)+20-|\{i:D_{i,w(i)}=1\}|}{10}.$$
The values equal the displayed prescriptions. For even orders use §2 and the involution power labels. For odd orders all fives in $K$ are of class $A$ and $N$ has no fives. This identifies the restrictions without assuming that the arbitrary group acts on the graph.

We check the elementary subgroups of I.3.24. Write $\rho_D$ for a regular character and $1_D$ for a trivial character.

* On a Sylow three the character is $4\cdot1+2\rho$. On a Sylow five $Q$ it is $2\cdot1$ plus the four induced characters obtained by extending each nontrivial linear character of the center to a plane and inducing from the plane. The five conjugates of an extension run over all extensions, by the transvection of §5. Hence each induced character vanishes off the center and is five times the given one on it. On seven and eleven the answers are $1+3\rho$ and $2\rho$.
* An odd elementary subgroup with two primes is cyclic of order fifteen, by the common centralizer of order fifteen. On the product of the groups of order three and five, the multiplicity of a linear character is two if either factor is trivial, one otherwise. This follows by summing the indicated values on the four order types.
* A two-group is conjugate into $K$. Any elementary subgroup with a central involution of type $\mathcal Z$ likewise lies in a conjugate of $K$. The model representation already supplies these restrictions.
* In a remaining mixed even subgroup take a central involution of type $\mathcal T$. Such an involution exists since an elementary subgroup is nilpotent. The subgroup lies in a conjugate of $H$. Its odd part has just one prime, three or five, by $|C_H(3)|=36$. With three present the two-group centralizes a three, so embeds into the dihedral group of §3. Any subgroup there of order at least four contains the central involution of that dihedral group as a central member, of type $\mathcal Z$. Thus the two-group has order two. On $C_2\times C_3^2$ the positive and negative eigenspaces of the involution have characters $1+\rho$ and $3\cdot1+\rho$ on the three-group. Restrict further if needed.
* With five present it is of class $B_5$ and the subgroup lies in the product of its line with a Sylow four-group $V$ of its centralizer. On $V\times C_5$ use
$$\rho_V\otimes\rho_{C_5}+(\rho_V-2\cdot1_V)\otimes1_{C_5}.$$
All three involutions there have type $\mathcal T$.

Thus $\chi$ is virtual. Norm one and positive degree prove that it is an irreducible character. This proof has used neither an existence test for integral character tables nor a uniqueness theorem for a sporadic group.

## 7. Matching the two representations

Here is the general comparison argument used in this case. For a representation of $\langle K,N\rangle$ irreducible over a common splitting field of characteristic zero, suppose its restriction to $P\le K\cap N$ is multiplicity-free. Then each of the restrictions to $K,N$ is multiplicity-free as well. Take a bipartite graph with the respective constituents as vertices, joining the two vertices containing each given $P$-constituent by an edge labelled by that constituent. Use the constituent subspaces themselves. The graph is connected since a component gives a sum of $P$-subspaces which is both $K$- and $N$-invariant. If the squared norms for $K,N,P$ are $k,n,p$ with $p=k+n-1$, this graph is a tree, allowing parallel edges in the count.

For a second representation with the same separate restrictions to these two groups, take one intertwiner for each group from the first representation to the second. On every $P$-constituent they differ by a nonzero scalar. Multiply on each source vertex subspace by an adjustable nonzero scalar. Fix one scalar to one and propagate the equality required on each edge along the tree. The resulting intertwiners agree on the whole space. Thus the two groups of matrices generated by the two restrictions are conjugate. The second representation may come from another group with these marked subgroups.

In the present model the trace calculations give

| Group | Sum of squares | Sum of traces of squares | Squared norm |
|---|---:|---:|---:|
| $K$ | 23040 | 23040 | 3 |
| $N$ | 7680 | 7680 | 5 |
| $P$ | 3584 | 3584 | 7 |

The projected space has a nondegenerate invariant symmetric form by symmetry and idempotence of $E$. On restriction to $P$ the space of invariant alternating bilinear forms has dimension zero. Indeed the trace on the exterior square is $(\chi(w)^2-\chi(w^2))/2$ by diagonalizing the finite-order matrix, and its average is zero. Equivalently use the dual, identified by the symmetric form. Hence every commuting endomorphism is self-adjoint, since the alternating part of its corresponding bilinear form vanishes. The product of any two such endomorphisms is also self-adjoint, so they commute. This gives multiplicity one for each constituent by the matrix-unit decomposition of the endomorphism algebra. The tree test applies with $7=3+5-1$.

Take as second representation the one with character $\chi$ on $G$, restricting to the given $K,N$. It is faithful since $G$ is simple and the character nontrivial. The first representation is faithful on $M=\langle K,N\rangle$ in model coordinates. It follows that the subgroup generated by $K,N$ in the arbitrary group already has order $m$, proving the theorem.

All uses of characters and intertwiners can be made in the common field of I.3 with input order $m$. The fixed computations consist of lists of permutations on 100 letters, subgroup and orbit closure inside them, products, equality and integer sums with the displayed divisions. In particular the four twist options reduce to extension of one map and the two class tests after that extension. The new character argument uses the elementary restriction theorem only for a single explicitly given rational-valued function. After clearing denominators all model calculations use integer arithmetic. The final map can be witnessed by a table of size $m$ or by the two images of the literal generators together with the closed list of their products. No inference from the truth of a general recognition statement outside arithmetic is needed.
