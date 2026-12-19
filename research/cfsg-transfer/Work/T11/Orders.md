# Divisibility tests for projective-line sections

## O1. The statement

Let $J$ be any nonabelian simple table with an accepting tag-3 answer at one of the zero-based positions $19,20,23,24,25$ of the [v2 catalogue](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573). Write $B(r)=r^2(r^4-1)/2$. In $I\Sigma_1$, if a section of $J$ is $\operatorname{PSL}_2(r)$ with $r$ an odd prime power at least five and $r\equiv\pm1\pmod8$, then

$$
                         |J|>B(r).
$$

Here a section is any $U/V$ with $V\triangleleft U\le J$. This includes a section of a subgroup fixed by an automorphism. The proof at 19, 20 and 23 is direct. The numerical proof at 24 and 25 uses the published fixed-presentation input below. The independent rank route in [T10](../T10/Covers.md) needs only the [common subgroup](Diagrams.md) from this row. Its additional field-action hypotheses must be kept when using that route.

## O2. The large diagrams

Use A. A. Ivanov, [*Y-groups via Transitive Extension*](https://doi.org/10.1006/jabr.1999.7882), Journal of Algebra **218** (1999), 412–435, the definition on p. 413, Table I on p. 414, Lemma 3.2 and the preceding definition on p. 419, and §§3.8–3.9, particularly pp. 429–431. The [journal text consulted](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf) identifies the *universal* groups and specifies the two central quotients. The input here concerns only these fixed presentations. There is no application of an assertion classifying arbitrary simple groups.

The tree with central vertex $a_0$ and arms beginning $b_s,c_s,d_s,\ldots$ has each pair of adjacent generators of product cubing to one, the other pairs commuting and all generators involutions. Ivanov's $Y_{pqr}$ adds only the spider $(a_0b_1c_1a_0b_2c_2a_0b_3c_3)^{10}$. Use

$$
 f_{ijk}=(a_0 b_i c_i d_i b_j c_j b_k)^9.
$$

The [full-list comparison](../../HighRank/projective/diagram_words.py) and [commuting swaps](check.py) give these assignments.

|Row|Center|Ordered arms|Other relators after the spider|
|---:|---|---|---|
|24|$e$|$dcba,fgh,ijk$|$(edcfghi)^9=f_{213}$, $(edcfijk)^9=f_{312}$|
|25|$a$|$bcde,fghi,jkl$|$(ajklbcf)^9=f_{312}$|

At 24 move $dc$ before $fgh$ in the first word and move $dc,f$ before $ijk$ in the second. Only letters in distinct arms are interchanged. At 25 the identity is literal. The comparison is on the positive involutory alphabet, with all squares included and one power for every pair. Counts of relators are 69 and 80, respectively.

On p. 429 the displayed map $Y_{433}/\langle f_{213},f_{312}\rangle\to B$ is proved an isomorphism. On p. 431 the displayed map $Y_{443}/\langle f_{312}\rangle\to M$ is proved an isomorphism. Table I gives $Y_{433}\cong 2\times 2\cdot B$ and $Y_{443}\cong 2\times M$. The local vertex stabilizer on p. 430 comes from $Y_{433}/\langle f_{213}\rangle$. The global diagram after adjoining a generator is $Y_{443}$. The parity factor alone would not account for both central factors at 24.

For the orders let $n=4089470473293004800$ as in [D1–D4](Diagrams.md). The direct upper computation there is an equality since the map to $F\times C_2$ is onto. Hence every index in its chain and every intermediate subgroup order is also sharp, in particular $|Y_{332}|=2n/31671$. The indices on passing to $Y_{333},Y_{433},Y_{443}$ in Table I are respectively

$$
 2370830336,\qquad27143910000,\qquad97239461142009186000 .
$$

The first step lengthens the short arm and the last lengthens one of the two equal shorter arms. Any needed arm permutation preserves the presentation by the reversal argument in D5. Multiplying and dividing by the orders of the central kernels yields

$$
\begin{aligned}
 N_{24}&=4154781481226426191177580544000000,\\
 N_{25}&=808017424794512875886459904961710757005754368000000000 .
\end{aligned}
$$

Thus these are exact orders of the presented groups. This conclusion does not require a lower bound from identifying an abstract group by its order. For the weaker upper multiples alone, already a surjection from the corresponding universal group to a centerless simple table kills its center.

For clarity on the arithmetic use, on each fixed quotient above choose a table, the generator images and all transition derivations, whose existence follows from the published isomorphism of the *specified quotient* and the definition by finite relator moves. Shortest representatives and increasing-length search for each derivation supply a terminating description on these fixed data. Verify these fixed finite lists on numerals as in [D6](Diagrams.md). The variable witness verifies one map by evaluating its words on that table. The fixed lists verify the reverse map. Both composites fix the marked generators, which generate by the two sets of representatives. The orders and all finite group tests are therefore transported. Conversely a supplied table isomorphism from that quotient transports a full output certificate. These are fixed existence results, with no claim to have expanded the enormous transition lists.

## O3. The small numerical sieve

Put $d=r(r^2-1)/2$. Choosing a nonzero first column and then a second column of determinant one gives $r(r^2-1)$ choices, with scalar kernel $\{I,-I\}$ on lines. Hence $d$ is the section order and divides $|J|$. The complete divisibility checks are in [check.py](check.py). With $N_i=|J|$ as in D1, O2 and [T1–T8](Thompson.md) the possible $r$ are as follows.

|Index|Possible $r$|Maximum $B(r)$|
|---:|---|---:|
|19|7, 9, 17, 23, 25|122070000|
|20|7, 9, 17, 23, 25, 49|6920642400|
|23|7, 9, 25, 31, 49|6920642400|
|24|7, 9, 17, 23, 25, 31, 47, 49|6920642400|
|25|7, 9, 17, 23, 25, 31, 41, 47, 49, 71, 81, 169|11649042546960|

Indeed $r=p^a$ divides $N_i$, since $p$ is odd. Try every positive power up to its multiplicity in the factorization of $N_i$, test the residue and the divisibility $r(r^2-1)\mid2N_i$. The factorizations used by the script are verified by primality and multiplication, and agree with [45 §2](../../HighRank/projective/45-orders.md). In all four diagram cases $n$ divides $|J|$ already by D1 and strictly exceeds the last column. At 23 the divisor $90745943887872000$ from T1 suffices for the same comparison. Monotonicity gives O1. The proof in O4–O5 for 23 avoids T1–T8 entirely.

## O4. A dimension bound with a section kernel

We give the argument for the form of [45 §5](../../HighRank/projective/45-orders.md) needed here. Suppose $r=p^f>9$ is odd and $\operatorname{PSL}_2(r)=\Delta$ is a section of a subgroup of $\operatorname{GL}_n(2)$. Then $h=(r-1)/2\le n$.

The translations $V=(\mathbb F_r,+)$ and their group of square multipliers of order $h$ occur inside $\Delta$ by the upper triangular matrices. In a faithful linear action in any characteristic different from $p$ there is a nontrivial weight of $V$ over a splitting field. Each nonidentity square multiplier minus the identity is invertible on $V$, so that weight has orbit length $h$. This proves the lower bound for faithful actions and therefore for nontrivial permutation actions, by simplicity. For the latter fact about $\Delta$, its faithful action on lines is doubly transitive, and the translations are normal in a point stabilizer, with conjugates generating by upper and lower row elimination. A nontrivial normal subgroup is transitive, so the images of all conjugates of the translations coincide in the quotient. The quotient is abelian. Commuting with a nonidentity square multiplier produces all translations, so $\Delta$ is perfect and the quotient trivial.

Take a subgroup $D$ minimal in the section preimage still surjecting onto $\Delta$ and let $K$ be its kernel. Then $D$ is perfect. For each Sylow subgroup $P$ of $K$ the normalizer in $D$ maps onto $\Delta$ by Sylow conjugacy within $K$, hence equals $D$. Thus $K$ is nilpotent. Pass to the direct sum of composition factors of the space. The discarded kernel is a 2-group by block triangular form and is contained in $K$. The normal Sylow 2-subgroup of $K$ fixes all these factors by the nonzero fixed-space property for a 2-group in characteristic two, so the new $K$ has odd order. The dimension and minimal surjection property persist.

Assume $n<h$. Any abelian normal subgroup lies in $K$ and is central in $D$. Indeed the weights separate its elements and there are at most $n$ of them. A nontrivial orbit of $D$ on weights cannot be transitive under $K$, since the stabilizer would map onto $\Delta$. Its $K$-orbits would then give a nontrivial permutation action of $\Delta$ of degree less than $h$.

If a Sylow $s$-subgroup $P$ of $K$ is noncentral, take its last lower central term $\gamma_i$ not central in $D$. For $i\ge2$, $[\gamma_i,P]$ is central, so each commutator map with an element of $\gamma_i$ is a homomorphism on $P$ and kills $P'$. Thus $\gamma_i$ is abelian, impossible. Hence $P$ has class two. If the exponent of $P/Z(P)$ is $s^b$ with $b\ge2$, the $s^{b-1}$-th powers generate a noncentral characteristic abelian subgroup, since the commutators have exponent dividing $s^b$. Consequently $P/Z(P)$ is elementary abelian. The action on it factors through $\Delta$ and is nontrivial. Otherwise the action on $P$ would be by central corrections with $Z(P)$ fixed, hence abelian and trivial by perfectness.

Each occurring central weight $\lambda$ of $P$ gives the alternating form $\lambda([x,y])$ on $P/Z(P)$ over $\mathbb F_s$, by identifying the $s$-th roots of unity with its additive group. These forms are invariant and their radicals intersect trivially. On some nondegenerate quotient of dimension $2j$ the action of $\Delta$ is faithful. The $\lambda$-space has dimension at least $s^j$. Indeed the inverse image of a maximal totally isotropic subspace acts there by commuting diagonalizable operators. Translates of a simultaneous eigenvector over the $s^j$ cosets have distinct weights, by the form.

If $s\ne p$ the earlier weight argument gives $s^j\ge2j\ge h$. For $s=p$ use the norm-one multipliers on the quadratic extension of $\mathbb F_r$, giving an element of order $(r+1)/2$ in $\Delta$. An element of this prime-to-$p$ order in $\operatorname{Sp}_{2j}(p)$ has order at most $p^j+1$. Indeed eigenvalues occur in Frobenius orbits and reciprocal pairs. Distinct reciprocal orbits of degree $a$ supply orders dividing $p^a-1$. A self-reciprocal orbit other than $\pm1$ has even degree $2a$ and supplies an order dividing $p^a+1$, since inversion acts as the order-two Frobenius power. The $\pm1$ spaces are nondegenerate and of even dimension. Thus the half-dimensions used sum to at most $j$. In combining two of these even factors take the common divisor two into account, using $(p^a+1)(p^b+1)/2\le p^{a+b}+1$. This proves the stated bound and $p^j\ge h$, again impossible.

It follows that $K$ is central. The inverse image of $V$ has a unique Sylow $p$-subgroup $P$ since it equals $PK$. Its commutator induces an alternating form on $V$ with values in $K[p]$, invariant under a lift of a generating square multiplier $\lambda$. The multiplier has eigenvalues $\lambda^{p^i}$, $0\le i<f$, over a splitting field in characteristic $p$. This follows by the $f$ embeddings of $\mathbb F_r$, or by decomposing multiplication by a primitive field element and taking its power. A nonzero form requires $h\mid p^i+p^j$ for two distinct indices. For $f=1$ there is no pair, and otherwise $p^{f-2}(1+p)<h$ for $r>9$. Thus $P$ is abelian. If $a$ lifts that multiplier, for $0<k<h$ the group $[P,a^k]$ projects onto $V$ and is contained in $[P,a]$. Since $P=(P\cap K)[P,a^k]$ and $P\cap K$ is central, also $[P,a]\le[P,a^k]$. Any weight of $P$ nontrivial on this common subgroup has at least $h$ distinct translates. This final contradiction proves the bound.

The use here is at the single fixed binary degree 248. A section has size bounded by $2^{248^2}$ and $r$ by the same number. All multiplication tables of subgroups, quotients, fields of these sizes and possible section maps can be listed by their cells, up to relabeling. The proof above verifies the tested implication over this whole fixed list, so [F1](../../HighRank/transfer/Fixed.md) suffices. Equivalently the subgroups and series here are found by finite subset searches on the original data and for roots of unity of order $b$ prime to the characteristic one may take extension degree $\varphi(b)$. The input certificate lengths do not occur in the fixed list.

## O5. Index 23 by the literal binary representation

The independent [standard-library calculation](check.py) uses [ThImages](../../B7/data/ThImages.txt) and the word lists at the key Th of [sporadic.json](../../B7/data/sporadic.json). The binary matrix encoding, checks and orbit seeds are recorded in [Checks](Checks.md). All eight inverses and all 39 words pass and one generator has order seven. The input map by D6 is therefore an isomorphism onto the generated binary group. By O4 every candidate $r$ is at most 497, also including the cases $r\le9$.

The five tested word orders are $7,10,13,19,31$. Two closed orbits of subgroups in the representation have sizes $1024$ and $59049$. By orbit-stabilizer and Lagrange, taking the least common multiple gives

$$
             M=16204632837120\mid |J|.
$$

No claim that those subgroups are Sylow subgroups is used. Since $d\mid |J|$ and $B(r)=d\,r(r^2+1)$, the adverse inequality $|J|\le B(r)$ requires

$$
                    M/\gcd(M,d)\le r(r^2+1).
$$

The script tests all 54 prime powers in the stated range and congruence. The smallest ratio of the left to the right side is $172860480/81183170$ at 433, greater than two. This completes O1 without using an order theorem for row 23.

## O6. Consequences for the classical comparisons

The numerical input for [SingleDisplacement §4](../../HighRank/outer/SingleDisplacement.md) at 19, 20, 24 and 25 is now available. The 3-exponents are $13,16,13,20$ respectively and the 5-exponents $2,2,6,9$. Every exponent at primes at least seven is at most six. Here is a direct strengthening of the test at 25 using the defining-characteristic valuations and dimensions of [OddBinary §1](../../HighRank/outer/OddBinary.md).

Suppose $P\le J$ is perfect, $I=O(P)$, and $P/I$ is quasisimple with simple quotient $R$ in those dimension ranges. The available exponents leave only $q=9$ with linear or unitary dimension five or symplectic dimension six, and $q=5$ with symplectic dimension six. Indeed the defining exponents over $q$ are $h(h-1)/2$, $(h/2)^2$, $s^2$ or $s(s-1)$ in the corresponding linear or unitary, symplectic, odd orthogonal $2s+1$ or even orthogonal $2s$ dimensions. At $q=3$ all exponents are at least 25. Higher powers of three above nine require at least 27. In the three $q=9$ cases the respective group orders contain factors $61\mid 9^5-1$, $1181\mid9^5+1$, and $73\mid9^6-1$. These are coprime to $N_{25}$ and unaffected by the scalar divisors, ruling out all three.

For $R=\operatorname{PSp}_6(5)$,

$$
 \begin{aligned}
 |R|&=228501000000000,\\
 |\operatorname{PSp}_{10}(5)|&=133004733151172695312500000000000000000<N_{25}.
 \end{aligned}
$$

The symplectic orders here are $5^{s^2}\prod_{j=1}^s(5^{2j}-1)/2$ in dimension $2s$, by choosing hyperbolic pairs successively and dividing by the two scalars. In particular a maximum simple order at most the second number rules out row 25 altogether.

Even without such a maximum, $I$ is central. Use the odd-order solubility input as in SingleDisplacement and choose a chief series inside $I$ invariant under $P$. A nontrivial action on a factor would have $R$ as a section. Indeed if its kernel projected onto $R$, then the image would be soluble by the remaining central and odd soluble kernel, hence trivial by perfectness. Otherwise normality makes that projection trivial. For a chief factor of order $\ell^b$, $b\le v_\ell(N_{25}/|R|)$, yet $31\mid |R|$ does not divide $|\operatorname{GL}_b(\ell)|$. The quotient has no 5 or 31 left, the orders of 3 and 7 modulo 31 are 30 and 15, the exponents at 11 and 13 are at most two and three with no corresponding power one modulo 31, and all remaining odd primes have exponent at most one and are not one modulo 31. The finite check tests every allowed power. Thus all actions on factors are trivial. Automorphisms acting trivially throughout that series form a soluble group, by induction on its length since the kernel acting trivially on both the first elementary subgroup and the quotient embeds by displacements into an abelian group of functions. Hence the perfect group $P$ centralizes $I$.

This paragraph uses the given classical dimension and chief-factor hypotheses. It makes no assertion that a particular selected lift meets them. In the projective application, if $J$ is a component quotient in $C_G(c)/O(C_G(c))$ for an involution $c$ of the original nonabelian simple $G$, its full preimage lies in $C_G(c)<G$. It is therefore eligible for the proper-section hypothesis. Only a separate maximum assumption supplies $|J|\le B(r)$ there. The argument does not turn a component of a quotient into a quasisimple subgroup of the original centralizer.
