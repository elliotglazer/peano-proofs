# Four short tests for the sporadic rows

## 1. Exact implication

This note can replace [35 §2](35-sections.md) and the corresponding numerical test of [39 §3](39-support.md) in the single-support case. We assume the maximum on the order of a simple component quotient specified in [Selection §5](../lifting/Selection.md). Once [HS](../balance/HS.md) and [PureFour](../balance/PureFour.md) handle $m=4$, we have the following necessary conditions, with the letters local to this note.

* $J$ is a nonabelian simple table with a literal tag-3 witness in [v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L496-L573).
* An involution in $\operatorname{Aut}(J)$ has fixed subgroup with section $\Delta=\operatorname{PSL}_2(r)$, where $r$ is an odd prime power, $r\ge5$, $r\equiv\pm1\bmod8$.
* $|J|\le B(r)$, where $B(r)=r^2(r^4-1)/2$.

The last condition is the only use of the maximum. Neither an involution fusion condition nor any assumption on the structure of the kernel of the section is needed here.

**Conclusion.** These conditions exclude the indices $0$ through $12$, $15$ through $17$, $22$, and $23$. For each other row they also give the exclusion under the numerical assumptions in §2. We separate numerical inputs proved on literal rows from conditional inputs. We do not assume that any presentation denotes the group suggested by its name.

## 2. The arithmetic sieve

Let $N$ be any multiple of $|J|$. Necessarily
$$
                  r(r^2-1)\mid 2N.                              \tag{1}
$$
In the table, $R$ is the greatest possible $r$ from (1) and the congruence in §1. Here $N$ is specified by its prime powers. The last column gives a sufficient extra lower bound, **strict** in every row with a number. A dash refers to a direct argument below. Labels serve only to distinguish indices.

|Index|Label|$N$|$R$|Strict lower bound|
|---:|---|---|---:|---:|
|0|M11|$2^4\,3^2\,5\,11$|9|–|
|1|M12|$2^6\,3^3\,5\,11$|9|–|
|2|M22|$2^7\,3^2\,5\,7\,11$|9|265680|
|3|M23|$2^7\,3^2\,5\,7\,11\,23$|23|–|
|4|M24|$2^{10}\,3^3\,5\,7\,11\,23$|23|74017680|
|5|J1|$2^3\,3\,5\,7\,11\,19$|7|58800|
|6|J2|$2^7\,3^3\,5^2\,7$|9|265680|
|7|J3|$2^7\,3^5\,5\,17\,19$|17|12068640|
|8|J4|$2^{21}\,3^3\,5\,7\,11^3\,23\,29\,31\,37\,43$|31|443751360|
|9|HS|$2^9\,3^2\,5^3\,7\,11$|9|265680|
|10|McL|$2^7\,3^6\,5^3\,7\,11$|9|265680|
|11|He|$2^{10}\,3^3\,5^2\,7^3\,17$|49|–|
|12|Ru|$2^{14}\,3^3\,5^3\,7\,13\,29$|25|122070000|
|13|Suz|$2^{13}\,3^7\,5^2\,7\,11\,13$|25|122070000|
|14|O'N|$2^9\,3^4\,5\,7^3\,11\,19\,31$|31|443751360|
|15|Co1|$2^{21}\,3^9\,5^4\,7^2\,11\,13\,23$|49|6920642400|
|16|Co2|$2^{18}\,3^6\,5^3\,7\,11\,23$|23|74017680|
|17|Co3|$2^{10}\,3^7\,5^3\,7\,11\,23$|23|74017680|
|18|Fi22|$2^{17}\,3^9\,5^2\,7\,11\,13$|25|122070000|
|19|Fi23|$2^{18}\,3^{13}\,5^2\,7\,11\,13\,17\,23$|25|122070000|
|20|Fi24'|$2^{21}\,3^{16}\,5^2\,7^3\,11\,13\,17\,23\,29$|49|6920642400|
|21|HN|$2^{14}\,3^6\,5^6\,7\,11\,19$|9|265680|
|22|Ly|$2^8\,3^7\,5^6\,7\,11\,31\,37\,67$|31|443751360|
|23|Th|$2^{15}\,3^{10}\,5^3\,7^2\,13\,19\,31$|49|6920642400|
|24|B|$2^{41}\,3^{13}\,5^6\,7^2\,11\,13\,17\,19\,23\,31\,47$|49|6920642400|
|25|M|$2^{46}\,3^{20}\,5^9\,7^6\,11^2\,13^3\,17\,19\,23\,29\,31\,41\,47\,59\,71$|169|11649042546960|

The complete arithmetic check is to take each odd factor $p^a$ printed in the third column, start at $r=1$, and repeat $r\gets pr$ exactly $a$ times. After each multiplication retain $r$ if $r\ge5$, $r\bmod8\in\{1,7\}$ and the remainder in (1) is zero. Keep the maximum. Even the last row has only 49 trial powers. The fifth column is $B(R)$ where used. Monotonicity of $B$ proves the exclusion if $|J|$ exceeds this bound.

Here are the unconditional order inputs.

1. [SmallImages §1](../balance/SmallImages.md) proves $|J|=N$ for indices $0$–$6$, $9$, $10$. It uses the images of the literal generators and simplicity. The presentation upper bounds in [V.21](../../Double/21-ly-words.tex) are compatible with these computations.
2. [JankoThree](../transfer/JankoThree.md) and [V.21](../../Double/21-ly-words.tex) give equality for indices $7,22$. For index $8$ use only [J4 §§2–3](../quasithin/J4.md). A subgroup of order $501397585920$ has index dividing $173067389$. Their product is exactly the displayed $N$.
3. [Held §§1–2](../../B6/Held.md) and [BinaryActors §1](../../B6/BinaryActors.md) prove $|J|=N$ on indices $11,12$.

For the remaining indices this test is an implication from $|J|\mid N$ and the indicated lower bound. Their conjunction is weaker than equality. In particular the occurrence of the same name in an abstract character table does not establish either premise for a signed word witness.

## 3. The first three residual rows

For $0,1,3$ the retained $r$ with $B(r)\ge N$ are respectively $9,9,23$. Their simple sections have orders $360,360,6072$. [SmallImages §1](../balance/SmallImages.md) bounds inner involution centralizers by $48,240,2688$ respectively. It also excludes outer automorphisms at $0,3$.

At index $1$ use [SmallImages §3](../balance/SmallImages.md) on its zero-based permutations. For clarity use $a,b,e$ in place of its generating triple $x,y,z$. The following is a fourth permutation $w$ in its four-element comparison set.
$$
\begin{array}{c|rrrrrrrrrrrr}
 a&11&3&2&1&4&8&10&7&5&9&6&0\\
 b&0&7&6&5&4&3&2&1&8&9&11&10\\
 e&7&11&10&8&6&9&4&0&3&5&2&1\\
 w&4&11&8&5&0&3&10&9&2&7&6&1
\end{array}
$$
Suppose an outer automorphism exists. We may compose with an inner automorphism to fix $a,b$ individually. The two inner choices fixing this pair and the two outer choices obtained by composition have distinct values on $e$, since the triple generates. Hence they exhaust the four comparison positions. The two inner images of $e$ are $e$ and
$$
             (10,9,8,7,11,6,5,3,2,1,0,4)
$$
in image-list notation. Thus some outer automorphism sends $e$ to $w$ fixing $a,b$. But $(ae)^2$ and $(aw)^2$ have cycle shapes $2^2 4^2$ and $1^4 4^2$ respectively. Their two conjugacy classes each have $2970$ members, exhausting the $5940$ elements of order four. Every outer automorphism exchanges the two classes by the bound two on the outer group. It therefore fixes no element of order four. A section $\operatorname{PSL}_2(9)$ in its fixed group is impossible, since the split torus gives an element of order four in the section, and a power of any lift has order four in the fixed group.

For the small additional counts start with the identity and append right multiples by the two literal generator images, suppressing repeats by exact comparison, through the $95040$ entries. Compare $ga=ag,gb=bg$ to find the two inner images. Check the product orders of $w$ by the same tests as the triple. Count entries $g$ with $g^4=1\ne g^2$, and for each of the two displayed squares collect the distinct conjugates by these $95040$ entries.

## 4. Index eleven

Here $r=49$ is the only possibility with $B(r)\ge N$. The nonsplit torus of $\operatorname{PSL}_2(49)$ has order $25$. As $N_5=25$, a lift of a generator forces a cyclic Sylow five-subgroup in $J$.

Take the $8330$ points and generator permutations $A,B$ of [Held §1](../../B6/Held.md), in the specified queue order starting at zero. With products of functions acting from right to left, put
$$
                 a=ABABB,\qquad u=a^3.
$$
The order of $a$ is $15$. The points fixed by $u$ and their images under $a$ are
$$
\begin{array}{c|rrrrr}
 j&1237&4292&4857&4985&7298\\
 a(j)&4292&4857&1237&4985&7298.
\end{array}
$$
These are five-letter and fifteen-letter evaluations on each of the $8330$ labels. Testing $a^{15}=1$ as well as $a^5\ne1$ verifies the remaining order assertion.

Choose a Sylow five-subgroup $P$ through $u$. It is cyclic by the preceding argument, so $P\le C=C_J(u)$. Its normalizer in $C$ centralizes $P$. Indeed its action on $P$ fixes the subgroup of order five pointwise, so has five-power image. The Sylow subgroup $P$ already acts trivially. By the normal complement criterion of [I.2](../../OddOrder/02-solvable.tex), $C$ has a normal five-complement.

On the five displayed points a generator of $P$ acts without fixed points, since the full transitive point stabilizer has order $N/8330$ with five-part only five. Hence the image of $C$ contains a five-cycle and a three-cycle. Its intersection with $A_5$ has order divisible by fifteen, hence is $A_5$ since a proper such subgroup would give a faithful action on at most four letters. The image of the normal five-complement would have to contain this perfect group, as its quotient is a five-group. This is impossible. The contradiction uses no information about automorphisms of $J$ in this row.

## 5. A section bound that also applies to quotient actions

There is a way to avoid any order multiple for several more rows. We give the general lemma since the passage from a section to a linear action has a possible central kernel.

**Lemma.** Let $r=p^f>9$ be odd and $\ell\ne p$ a prime. If a finite subgroup of $\operatorname{GL}_n(k)$, $k$ a finite field of characteristic $\ell$, has a section $\Delta=\operatorname{PSL}_2(r)$, then
$$
                              n\ge h=(r-1)/2.                       \tag{2}
$$

First, the same bound for a faithful ordinary linear action in any field characteristic different from $p$ follows from the translations. Over a finite splitting extension for the translations, there is a nonprincipal weight. The torus of square multipliers on the translations acts freely on every such weight, since each nonidentity multiplier minus one is invertible. This proves (2) for the action. In particular a nontrivial permutation action of $\Delta$ has degree at least $h$, by simplicity and the permutation matrices.

Choose $D$ of least order in the given section preimage still mapping onto $\Delta$, and let $K$ be its kernel. Every proper subgroup of $D$ has proper image. Hence $K$ lies in every maximal subgroup, and $D$ is perfect. Each Sylow subgroup $P$ of $K$ is normal in $D$, since $D=K N_D(P)$ by Sylow conjugacy. Thus $K$ is nilpotent.

We may suppose $\ell\nmid |K|$. Indeed pass to the direct sum of simple factors of a $D$-invariant composition series of the space. The kernel of this action is soluble by the upper unitriangular form, hence contained in $K$. The Sylow $\ell$-subgroup of $K$ fixes each simple factor pointwise, by existence and invariance of a nonzero fixed space. Replacing $D,K$ by their images preserves the quotient and the least-lift property, has the same dimension, and removes that Sylow subgroup.

Suppose $n<h$. Every abelian normal subgroup $A$ of $D$ is central. It lies in $K$, so its weights separate its elements. The group $D$ permutes at most $n$ weights. If an orbit is nontrivial, $K$ cannot be transitive there, since then the point stabilizer maps onto $\Delta$. But the $K$-orbits in this orbit then give a nontrivial permutation action of $\Delta$ of degree less than $h$. Thus $D$ fixes every weight and centralizes $A$.

Suppose a Sylow $s$-subgroup $P$ of $K$ is noncentral. Then $Z(P)\le Z(D)$. Let $\gamma_i(P)$ be the last lower central term not contained in $Z(D)$. If $i\ge2$ then $\gamma_{i+2}(P)=1$, and $[\gamma_i(P),\gamma_i(P)]\le\gamma_{2i}(P)=1$. This abelian normal subgroup contradicts the preceding paragraph. Thus $P$ has class two. If $s^b$ is the exponent of $P/Z(P)$, all commutators have exponent dividing $s^b$. For $b\ge2$ the subgroup generated by all $s^{b-1}$-st powers is abelian by the class-two identities and is characteristic in $P$, yet is noncentral. Hence $P/Z(P)$ is elementary abelian and the action of $D$ on it factors through $\Delta$. This action is nontrivial. Otherwise it would act trivially on both $Z(P)$ and the quotient by $Z(P)$, so its action on $P$ would factor through the abelian group of central corrections, contrary to perfectness and the choice of $P$.

For any weight $\lambda$ of $Z(P)$ occurring on the space, use
$$
                          (a,b)\longmapsto\lambda([a,b])
$$
as an alternating form on $P/Z(P)$, identifying the $s$-th roots with the additive prime field of size $s$. The radicals have trivial intersection on $P/Z(P)$ since the weights separate central elements. They are invariant under $D$, and on at least one quotient by a radical the group $\Delta$ acts faithfully. Write $2j>0$ for its dimension, so $\Delta\le\operatorname{Sp}_{2j}(s)$. The $\lambda$-space has dimension at least $s^j$. For the inverse image in $P$ of a maximal isotropic subspace of this quotient acts there by commuting semisimple operators. Conjugating a simultaneous eigenvector by representatives of the $s^j$ cosets gives distinct simultaneous weights, by nondegeneracy.

If $s\ne p$, the first paragraph gives $2j\ge h$ and $s^j\ge 2j$. If $s=p$, the nonsplit torus of $\Delta$ supplies a semisimple element of order $(p^f+1)/2$ in the symplectic group. Its order is at most $p^j+1$ as in [LineBounds §2](../outer/LineBounds.md). Indeed the eigenvalues pair with their reciprocals, supplying orders dividing factors $p^a\pm1$ with sum of the $a$ at most $j$. Their least common multiple is bounded by $p^j+1$ by combining two at a time and using their common factor two. Hence again $s^j\ge h$. This contradicts $n<h$.

It remains that $K$ is central. In the inverse image of the translations take a Sylow $p$-subgroup $P$; it is unique there, as this preimage is $P K$. The commutator on $P$ is a torus-invariant alternating form on the translations with values in $\Omega_1(K_p)$. It is zero. Over a splitting field of characteristic $p$, a generator $\lambda$ of the square multipliers has eigenvalues $\lambda^{p^i}$ for $0\le i<f$. A nonzero invariant alternating pairing requires $h\mid p^i+p^j$ for $0\le i<j<f$. For $f=1$ there is no pair. Otherwise
$$
                        p^i+p^j\le p^{f-2}(1+p)<(p^f-1)/2
$$
for $r>9$. Thus $P$ is abelian. Let $a$ lift that multiplier. For $0<d<h$, the subgroup $[P,a^d]$ covers the translations and $P=K_p[P,a^d]$, so $[P,a]=[P,a^d]$ by centrality and $a$-invariance. Any weight of $P$ nontrivial on $[P,a]$ therefore has $h$ distinct images under the first $h$ powers of $a$. This last contradiction proves the lemma.

All uses of splitting in this proof require only roots of unity of order prime to the field characteristic. For order $b$ one can use extension degree $\varphi(b)$ over the given finite field. Subgroup selection, composition series and the elementary dimensions are bounded by the input orders and module sizes. The proof does not require general classification of linear groups or of central covers.

## 6. Indices fifteen through seventeen

The three indices $15,16,17$ also satisfy the unconditional exclusion. The literal nontrivial matrix assignments of [BinaryCentral §§2–3](../balance/BinaryCentral.md) give dimensions $24,22,22$ respectively in characteristic two. By (2) every possible $r$ satisfies $r\le49$, including the two smaller exceptions to the premise $r>9$. Thus $|J|\le6920642400$.

Here are direct strict lower bounds using those matrices. Take the generator lists exactly as decoded there, with columns read in binary, coordinate zero the least significant bit. For an ordered list of matrices and a seed $u$, start a queue at $u$ with representative $R_u=1$. Visit the queue in order, using generators $g$ in order for each entry $v$. For $w=gv$ new, append it and set $R_w=gR_v$. Otherwise retain $R_w^{-1}gR_v$ if nonidentity and distinct from all previously retained matrices. These matrices lie in the stabilizer of $u$. Stop retaining once the requested number has been found. Continue the orbit if necessary until the requested number of points has been seen.

Use the first seed below, then column $1$ with the first $24$ retained matrices, then column $2$ with the first $8$ matrices retained in this second calculation. In each row the numbers of points requested are the indicated first orbit size, $5000$ and $64$. The two middle pairs give the queue entry and generator at which the last requested stabilizer matrix is obtained, numbering from zero. No matrix is requested in the third calculation.

|Index|First seed|First orbit|First pair|Second pair|Lower bound|
|---:|---:|---:|---|---|---:|
|15|10863535|98280|191, 7|95, 18|31449600000|
|16|2600400|46575|994, 1|41, 20|14904000000|
|17|297813|37950|517, 2|7, 13|12144000000|

The last column is the product of the three point counts, a lower bound by successive orbit-stabilizer. Neither stabilizer list needs to generate a full stabilizer. This gives the contradiction in all three rows, with no requirement on their orders or on how their automorphisms act on the indicated modules.

## 7. Index twenty-three

Here the dimension alone gives $r\le 497$. Use the signed eight matrices in [B7 §1](../../B7/Sporadic.md) on binary rows of length $248$, and the three successive sets of words there in [the same data](../../B7/data/sporadic.json). We count the original matrices $A_0,\ldots,A_7$ from zero. The first two word sets supply $a,b$ and $c,d$ in that note, the last set $p_0,\ldots,p_9$. All these matrices belong to the image of $J$ by the direct relator check there. The following calculation gives a large divisor of $|J|$.

Put $X=ab$, $Y=ab^2$. Reading strings of digits as products of the original matrices with those subscripts in order, one obtains
$$
\begin{array}{c|ccccc}
\text{word}& A_5&XY&X^4YX^3Y&X&532171364764043\\ \hline
\text{order}&7&10&13&19&31 .
\end{array}
$$
The orbit of the basis **row** $(1,0,\ldots,0)$ under the ten $p_i$ has length $59049=3^{10}$. For a second orbit put $z=A_0$ and use these three words $w_i$, with the indicated powers $e_i$.
$$
\begin{array}{c|r|c}
 i&w_i&e_i\\\hline
 1&460152557137300413&3\\
 2&101274460615527236&3\\
 3&030610515231612164&2
\end{array}
$$
Set $z_i=(z w_i^{-1} z w_i)^{e_i}$. The orbit of the same basis row under $z,z_1,z_2,z_3$ has length $1024$. To check both counts start with the basis row. For each entry and each indicated matrix, append the right product if absent. Reject on exceeding the displayed length or stopping short of it. Multiplication uses the exclusive-or of the rows selected by the current bits. The orders in the table can be checked by successive full matrix powers through the displayed integer, and the inverses by binary elimination. In particular the words used to find the orbits need not be known to generate Sylow subgroups. The closed orbits suffice.

Consequently
$$
     M=2^{10}3^{10}\cdot5\cdot7\cdot13\cdot19\cdot31
       =16204632837120\mid |J|.
$$
Together with $d=r(r^2-1)/2\mid |J|$ and $B(r)=d\,r(r^2+1)$ this forces
$$
                     M/\gcd(M,d)\ \le\ r(r^2+1).                 \tag{3}
$$
There is no solution. The full test runs over odd integers from $7$ to $497$ with last three binary digits $001$ or $111$. Strip all copies of the least divisor greater than one and retain if the remainder is one. For these $54$ integers the left side of (3) is always **greater** than twice the right side. The largest ratio of right side to left side occurs at $433$. Thus this index too is eliminated using only the literal matrix image.

In summary the assumptions in §2 remain to be supplied only at $13,14,18,19,20,21,24,25$ by this route. The dimension and divisor arguments used here pertain to a proper section of the original group, so no size bound on a word witnessing the ambient group was used.

## 8. Arithmetic replay and subsequent exclusions

From the workspace root run

~~~text
python -B -X utf8 outputs/HighRank/projective/projective_orders.py
~~~

The [replay](projective_orders.py) checks the factor table against independent decimal integers, the four short residual tests, the additional permutation counts and the binary calculations. It uses NumPy and the input functions in [rotation](../balance/rotation.py), [small_images](../balance/small_images.py), [binary_ap](../balance/binary_ap.py) and [four_conjugates](../balance/four_conjugates.py). It tests the new literal assignments used here against the relators. It does not reprove prior group order results of §2. The negative checks include a singular binary matrix, false relators, a false element order and an undersized orbit. For dimension $248$ a multiplication table for eight consecutive rows has $256$ entries, each the exclusive-or combination specified by its eight-bit index. Reading $31$ consecutive bytes of the input row and summing the corresponding entries gives its full product.

The additional [line and conjugation actions](47-lines.md) remove the assumptions for $13,14,18,21$. The two new replay files have the following SHA-256 values.

~~~text
78163A5D62DE80076D4FDFEFD45AC17E17656061C57D6F8D774999E4A87946BE  projective_orders.py
17C715E337B534C789FEEB57A9E880765CAFF88BCA03C789B5C3427820262D67  line_orbits.py
~~~





