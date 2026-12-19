# Primitive quotients in the proof of Theorem B

Use [ClauseB, §3](ClauseB.md) and the additional data proved there for I–III. We exclude the three cases, using the existing internal catalogue tests for the primitive factors. The argument is carried out on the same $X\le G$ that realizes the respective case. Throughout $\ell$ denotes a prime associated to a section, $p$ the exceptional prime with root group of order $p^2$, $N_p=(p^2-1)/2$ the quantity called $N$ in ClauseB, and $N$ below the primitive socle.

## 1. The odd kernel and the primitive group

In $Y_*=X/C$ the subgroup $M_*$ is solvable, core-free and the unique maximal subgroup containing $W$. Every nontrivial normal subgroup $N$ of $Y_*$ therefore satisfies $Y_*=NW$. In II and III the stronger equality $Y_*=NW_0$ holds. Take $N$ minimal normal. In the abelian case it is elementary abelian and $N\cap M_*=1$, by normality of this intersection in $N$ and $M_*$. Hence $M_*=W$, and in II and III $W_0=W$. Conjugation on $N$ gives a faithful irreducible $W$-action. Its kernel is normal in $NW$ and lies in $M_*$, and any invariant subspace is normal in $NW$. Thus $N$ has odd prime exponent $\ell$ by the fixed point property of 2-groups and $W\ne1$. Its centralizer is $N$, so there is just one minimal normal subgroup.

Otherwise $N=\prod_{i=1}^b N_i$ is a direct product of nonabelian simple factors permuted transitively by $W$. Indeed conjugates of a minimal normal subgroup of $N$ generate $N$, distinct ones commute and none can be abelian. Their centres are trivial by minimality, so the product is direct and normal subgroups of each factor are normal in $N$. If $C_{Y_*}(N)\ne1$ then $Y_*=C_{Y_*}(N)W$ would induce just a 2-group of automorphisms on $N$, impossible. This proves uniqueness of $N$ here too, and $Y_*\le\operatorname{Aut}(N)$.

In all cases $W_0$ is normal in $M_0/R$ and centralizes the normal odd subgroup $D_0$ there. Its normal closure in $Y$ thus centralizes $D_0$ and has image containing $N$. Intersect this closure with the inverse image of $N$ to get a central preimage with odd kernel in $D_0$. In the nonabelian case take terminal derived subgroups over the $N_i$ inside this preimage. They are perfect central extensions $L_i$, commute pairwise by centrality of cross commutators and perfection, and are permuted by $Y$. In particular the inverse image of $N$ in $Y$ is $(\prod L_i)D_0$ with $D_0$ centralizing each $L_i$. Every 2-element of $N$ has a unique lift of 2-power order there, by Sylow surjectivity in the commuting product and oddness of $D_0$. This is valid even if $D_0$ is nonabelian. An elementary subgroup at three in $Y$ lifts over the 2-group $R$ to one in $X$ by taking a Sylow 3-subgroup of the inverse image. Thus $r_3(Y)\le3$. If $3\mid |N_i|$, lifts of elements of order three from the respective $N_i$ to 3-elements of $L_i$ give an abelian 3-group surjecting onto a group of rank $b$, so $b\le3$ and hence $b\le2$ as it is a power of two.

Let $S_i=W\cap N_i$, Sylow at two in $N_i$, and let $W(i)$ stabilize the factor. If $S_i\le D_i<N_i$ is $W(i)$-stable then $D_i\le M_*$. Indeed transport $D_i$ to the factors by $W$, and multiply their product by $W$. Its intersection with $N$ is the product because $N\cap W=\prod S_i$, so this is a proper overgroup of $W$. Moreover in II and III with $b>1$ necessarily $D_i=S_i$. For $w\in W_0$ moving the factor and an odd-order $g\in D_i$, $g^{-1}g^w$ has odd order by disjoint support and lies in $W_0$ by normality there in $M_*$. This forces $g=1$, proving the assertion. These are the tests of [Actors, §2](../../HighRank/large/Actors.md). They require no classification of $G$.

## 2. No elementary abelian socle

In I, use [InactiveSolvable, §§1–3](../../HighRank/large/InactiveSolvable.md) on the odd central preimage of $N$ found in §1, with $J,V$. Its kernel on $V$ lies over the identity of $N$, and $J$ acts faithfully on $N$. The isotypic orbit bound in §1 of that note gives $d_V(J)\ge j$, with equality forcing an element of displacement one. Equality must hold in I. This contradicts the stronger lower bound $k\ge3$ for **every** nonidentity element of $J$ proved in [ClauseB, §6](ClauseB.md). Only the displacement assertion of that note is needed.

In II and III use the centrality of $D_0$ in $Y$. In the elementary $\ell$-space $N$, choose eigenvectors for $j$ independent signs of $J$, possible by faithfulness. These yield $j$ independent commuting elements of order $\ell$ in $Y$ transformed by those signs. Indeed the inverse image of each line under $Y\to Y_*$ is abelian of odd order. Average a lift with the given sign over $J$, dividing by $|J|$ modulo its exponent. Its $\ell$-th power belongs to $D_0$ and is both fixed and inverted, hence trivial. Pairwise commutators of the adjusted lifts are central and can likewise be inverted by a choice of one negative and one positive sign. This is [Actors, §1](../../HighRank/large/Actors.md).

If $\ell\ge5$, the lifts act faithfully together on $V$ since the kernel lies in $D_0$. On their nonzero weights, a support of size $u$ gives a sign orbit of length $2^u$, costing at least $2^u-1$ fixed dimensions by projecting a fixed vector to one summand. Frobenius provides at least two such orbits per joint orbit, since $2\not\equiv\pm1\bmod\ell$. The supports cover the $j$ positions. This gives $d_V(J)\ge 2j$, impossible.

At $\ell=3$ we have $j=3$ by $r_3(Y)\le3$. Write $m=\dim_{\mathbf F_3}N\ge3$. Equality $m=3$ would give a fixed line for $W$ on the thirteen lines, contrary to irreducibility. Thus $m\ge4$. Let $T$ be the Sylow 3-subgroup of the inverse image of $N$ in $Y$ and $K=T\cap D_0$. This preimage is a product of $T$ and the central $D_0$, so $T$ is characteristic. Then $T/K=N$, with $1\le v=r_3(K)\le3$. In fact $T$ cannot be abelian because its quotient has rank $m$. The cube map to $K/K^3$ is a homomorphism on $N$, by class two and commutators killed by three. It is zero by $W$-irreducibility and $v<m$. Commutators give a nonzero $W$-invariant alternating pairing into $\Omega_1 K$. A totally isotropic subspace of dimension $s$ yields rank $s+v$ in $T$ by adjusting the powers of its commuting lifts. This rules out $v=3$ with a line and $v=2$ with a plane (the perpendicular of a vector has dimension at least $m-2$). For $v=1$ the pairing is nondegenerate by irreducibility, so $m/2+1\le3$ and $m=4$. But $J$ acts symplectically since $D_0$ is central. Its distinct sign spaces are mutually orthogonal, each nonzero one nondegenerate of dimension at least two. Faithfulness requires three independent signs. This contradiction includes the possibility of a nontrivial central three in the lift.

## 3. The catalogue interface and numerical margins

Each $N_i$ in §1 is explicitly a simple section of a proper subgroup. Take its preimage in $X$, with kernel $C$. Since $X$ lies in a full proper 2-local, $K_C(G)$ supplies an accepting indexed answer. Use the tag-1 alternating, tag-2 matrix and tag-3 signed-presentation tests of the [v2 specification](../../../../releases/cfsg-v2.0.0/cfsg.tex). The cyclic tag cannot occur. We give the application checks for the existing factor exclusions. No high-rank theorem with its original numerical hypotheses is applied to a lower-rank case.

The needed inputs to [InactiveLinear, §1](../../HighRank/large/InactiveLinear.md) have been proved in §1 and [ClauseB](ClauseB.md). They are the actions and lifts there, the solvable unique maximal over $W$, the proper invariant overgroup test, $j\ge3$, and
$$
 \begin{array}{ll}
 \mathrm{I}: & d_V(J)\le j,\qquad r_2(J\cap W_0)\ge j-2,\\
 \mathrm{II,III}: & d_V(J)\le8j/7,\qquad J\le W_0 .
 \end{array} \tag{10}
$$
For $j\le6$ the upper bound in (10) implies $d_V(J)\le j$ by integrality. The extra label and fixed-space information on $Z$ is used only in I and II. The $V$ for III is the actual graded module with the kernel check in [ClauseB, §4](ClauseB.md). The common-input tests below do not require it to contain $A$.

### Even characteristic other than projective lines

Use [InactiveEven](../../HighRank/large/InactiveEven.md), with the following checks on every occurrence of a numerical restriction.

* Its initial exclusions by [EvenActors, §§4–5](../../HighRank/large/EvenActors.md) use only two proper $W(i)$-stable overgroups of $S_i$ generating $N_i$. This covers linear dimension at least four, unitary dimension at least four, symplectic rank at least three including the binary $B$ chart, both orthogonal families and the exceptional rows there, including the half and derived rows. The argument uses the actual matrix, cell and automorphism results linked in those sections. The order-168 linear three-space is passed to the odd projective line by [EvenThree, opening](../../B6/EvenThree.md).
* For Suzuki the displayed bound (1) in InactiveEven is at least $2r_2(J\cap W_0)$ and at least $2f$, $f\ge3$. This contradicts (10), using $J\le W_0$ in II and III, and in I comparing $2(j-2)>j$ at $j\ge5$ and $2f>j$ below five.
* For single factors at $t=2^f\ge4$ the inner involution bounds are $2f$ for the unitary and linear three-spaces and $3f$ for the symplectic four-space. The unitary rank is at most $f+1$, and $2f>8(f+1)/7$. With an outside direction, the linear rank is at most $f+1$ and the symplectic rank at most $2f+1$, with $3f>8(2f+1)/7$ even at $f=2$. These bounds use [EvenThree, §§1–4](../../B6/EvenThree.md), [ThreeModules, §4](../../B6/ThreeModules.md) and [EvenFour, §§1–4](../../B6/EvenFour.md), including the interchange forced by the two flag stabilizers. There is an inner involution since the outer ranks are at most two.
* In the two inner alternatives remaining put $m=2f,3f$ respectively. We have $j\le m$, $j\ge7m/8$ and $2(j-f)>m-f$. Thus $J$ and its interchange translate have a common nonidentity central involution and noncommuting members outside the centre. The two products of differences argument in InactiveEven §2 gives $d_V(J)\ge5m/4>8j/7$. It uses only the lower bound $m$ on inner involution displacements and the common involution.
* For these three families with $b>1$ only I can occur, by the nontrivial odd torus in the Sylow normalizer and §1. There are at most two factors. The two symplectic factors give four commuting threes in the lifts by EvenFour §1. For two three-space factors [InactiveEven, §3](../../HighRank/large/InactiveEven.md) applies at its original bound $d_V(J)\le j$. This uses the containment $W_0\le N$ established there, including at $t=4$ where the graph interchange inverts the possible central three. The input that $W_0$ centralizes $D_0$ is from §1. No independent lifting of shared centres is assumed.

### Odd characteristic and alternating indices

[InactiveOddLine, §§1–4](../../HighRank/large/InactiveOddLine.md) uses only $j\le6$ for the remaining odd projective factors, by the rank bounds for semilinear automorphisms and $b\le2$. Thus (10) gives exactly the inequality needed. Its proof handles odd central lifts of the order-360 group, the order-168 overlap and the invariant-overgroup tests at eleven and thirteen. Degrees five and six go to the line calculations, degrees seven through eleven to the invariant-overgroup test, and higher alternating degrees supply four commuting threes with commuting lifts.

[InactiveOdd, §§1–4](../../HighRank/large/InactiveOdd.md) uses proper invariant overgroups or four independent commuting threes in central preimages for all the other odd-field rows, except for the linear three-space and split $G_2$ at three. There $j\le3,5$ respectively and the lower bounds $4,6$ contradict (10). The exceptional tests include the half row via the nonsolvable centralizer and triality via the two commuting rank-one groups. The input in the decomposition test is precisely solvability of $M_*$, not solvability of every local of $G$.

### Signed presentations

Use only the direct tests of [SporadicActors, §§1–2](../../HighRank/large/SporadicActors.md) with the replacement for 0 and 5 from [ExceptionalClosure, §2](../../HighRank/large/ExceptionalClosure.md). For clarity, the following table gives the entire application. The indices start at zero.

| Indices | Contradiction |
| --- | --- |
| 1, 2, 3, 4, 6, 8, 9, 11, 12 | The two invariant normalizers generate the simple factor. |
| 7, 10, 14, 22 | An involution fixed by $W(i)$ has nonsolvable centralizer. |
| 19, 20, 24, 25 | [DiagramActors](../../HighRank/large/DiagramActors.md) gives rank four at three in the central preimage. |
| 13, 15, 16, 17, 18, 21, 23 | [SporadicLifts](../../HighRank/large/SporadicLifts.md) gives rank four at three in the central preimage. |
| 0, 5 | The elementary ranks in the literal images and their automorphism tests give $j\le4,6$, respectively, so (10) implies $d_V(J)\le j$. Use the order-eleven and order-nineteen displacements in ExceptionalClosure §2, including the extra fixed-space cost at 0 when $j=4$. |

These are tests **on input certificates** as in [Fixed, F2](../../HighRank/transfer/Fixed.md). Evaluating the supplied representative words in the verified nonidentity assignment respects each signed transition by induction on its derivation. It is a surjective homomorphism to the generated image, injective by simplicity. Its inverse is obtained on the two tables. For a central extension of a factor, compose its surjection to the factor with this same map to transfer a central-preimage assertion. None of this requires a uniform search for presentation proofs. The source-comparison alternatives in SporadicActors §§3–4 and any recognition theorem going back from an assignment to an ambient catalogue answer are unused.

## 4. The projective line in even characteristic

It remains to consider $N_i=\mathrm{SL}_2(t)$ with $t=2^f\ge4$. We give the return to the original local group explicitly. Each perfect lift $L_i\to N_i$ is an isomorphism, since odd Sylows in the simple factor are cyclic by the two torus orders. For any odd prime a Sylow of the central preimage would thus be abelian. A nonidentity central element of that prime order would transfer nontrivially to this Sylow by the index power formula, impossible in a perfect group. See [Socle, §4](../../B6/Socle.md). By §1 the lifts and $W$ therefore give a copy of $Y_*$ acting faithfully on $V$. This uses $N\cap W\le\prod L_i$ in $Y$ under the projection identification. The odd kernel need not be discarded from all of $Y$ in I.

Use the upper translations and their split torus of order $t-1$ in each factor. Their normalizer belongs to $M_*$ by §1. The torus also lies in an opposite translation normalizer. For each factor the involution taking the first normalizer to the opposite is outside $M_*$, since the two generate the factor and $M_*$ cannot contain one factor by transitivity and core-freeness. Thus this torus fixes two distinct points of $Y_*/M_*$, interpreted as right cosets of $M_*$. Their labels in $F$ commute. By (3) of [ClauseB](ClauseB.md),
$$
                            p\nmid 2^f-1 . \tag{11}
$$
The full inverse image of the joint stabilizer fixes both labels, which justifies passing the prime test to the quotient.

As in [InactiveLinear, §2](../../HighRank/large/InactiveLinear.md), $W_0=\prod S_i$. Indeed it acts trivially on the torus quotient of the product of the translation normalizers, because its commutators with that product belong to $W_0\cap N\le\prod S_i$. Under the semilinear description of the normalizer of a Sylow 2-subgroup this rules out permutation of factors and nonidentity field action. The field action on $t-1$ has order $f$ since $0<2^a-1<t-1$ for $0<a<f$. Nontriviality and invariance under the independent tori and transitive $W$ now give all translations.

In I use [InactiveLinear, §3](../../HighRank/large/InactiveLinear.md) at the original displacement bound. With one factor, [LinearProduction, §§1–2](../../B6/LinearProduction.md) forces $J=S_1$, $j=f$ and the natural quotient modulo fixed vectors. The image of $Z$ injects into its translation-fixed line because a nonzero $z\in Z$ has centralizer in $M_0$, and the simple factor escapes. This image is the full line by torus invariance. Hence $f\le k\le j=f$, contrary to $P_0$ free and (11). With two factors the [PairedProduction, §§1–3](../../B6/PairedProduction.md) bounds give equality. The transposition of the deleted action has displacement one in $J$, contradicting the equality assertion in ClauseB §6. For the natural actions, $Z$ injects into the sum of the two translation-fixed lines. Every nonzero image must have both components nonzero by the same centralizer containment, impossible by taking a difference under the first torus. These reductions do not use (11) on a quotient containing field automorphisms in place of the inner torus.

In II and III we have $Y_*=NW_0=N$, $b=1$ by §1, and $Y=N$ since the translations already lie in the perfect lift and generate $Y$ by conjugation. In particular $D_0=1$, $j\le f$ and $f\ge3$. The torus generator can be lifted in $M_0$ to order **exactly** $t-1$ by removing the 2-part of an arbitrary lift, since its kernel is $R$. Denote its cyclic group by $T$. Its image in $M/Q=B$ also has order $t-1$.

## 5. The two torus arguments

### II. A small invariant space

The module $V=\langle Z^X\rangle$ has no nonzero $Y$-fixed vector. Such a vector would centralize $Q$, so belong to $A$, and have centralizer contained in $M$, impossible. By [LinearProduction, §1](../../B6/LinearProduction.md), each nonidentity translation has displacement at least $f$ on $V$, so
$$
                 7f/8<j\le f,\qquad k<8f/7 . \tag{12}
$$
We check the module part of [InactiveLinear, §4](../../HighRank/large/InactiveLinear.md) at this margin. By [Gap, §§3–4](../../HighRank/three/Gap.md), after extending scalars to the field of size $2^f$ the simple modules are tensors of twists of the natural module indexed by digit sets. The polynomial proof there uses interpolation of degrees below $2^f$ and applies also at even $f$. A nonempty digit set of size $u$ and orbit length $a$ under Frobenius contributes at least $a2^{u-1}$ to the displacement at any nonidentity translation, and $l=f/a$ divides $u$. For $u\ge2$ this is at least $4f/3$ except for $u=l=2$. In the latter case the two digits are opposite. Since $|J|>2^{f/2}$, an equation $c x+e x^{2^{f/2}}=0$ for all its translation parameters forces $c=e=0$ by the root bound. In the tensor shear basis this leaves a fixed line, so the orbit costs $3f/2$ under $J$. These costs and the $2f$ cost of a repeated natural orbit exceed $8j/7$.

Thus just one orbit of natural twists occurs among the nontrivial constituents. A simple binary submodule is nontrivial and exhausts it by Frobenius descent. The quotient is trivial by perfection and triangularity. If nonzero, averaging a vector of $Z$ with nonzero projection under the odd torus gives a vector fixed by the point stabilizer with that projection. The resulting map from the line permutation module cannot have nonzero composite into the trivial quotient. Indeed constants map to zero by the absence of fixed vectors in $V$ and the nontrivial simple augmentation admits no map to a trivial module. This is the argument of Gap §4. Consequently $C_V(W_0)$ has dimension $f$ and $T$ acts there with the natural scalar characters and their Frobenius twists. The nonzero $T$-invariant $Z$ is this full space.

Let $a=\operatorname{rad}(2^f-1)$, the product of its distinct prime divisors. The subgroup $T_0\le T$ of order $a$ acts irreducibly on $Z$. In fact $\operatorname{ord}_a(2)=f$. Otherwise for some prime $l\mid f$ all primes of $2^f-1$ divide $w-1$ with $w=2^{f/l}$. The integer $1+w+\cdots+w^{l-1}>l$ would have only the prime divisor $l$, by reduction modulo each such prime. This is impossible for $l=2$ by oddness, and for $l$ odd by expanding at $w=1\bmod l$ to see that the sum is $l\bmod l^2$. This proves the order assertion and hence irreducibility by the scalar characters.

On $A$, $T_0$ centralizes $P_0$ since its prime-order generators do so in $B$ by [ClauseB, §1](ClauseB.md). For $u\in P_0$, $Z$ and $Z^u$ are therefore irreducible $T_0$-spaces in $A$, each of dimension $f$. They intersect by (12), so coincide. This gives a $P_0$-invariant $f$-space, violating (11) by its free action. The proof uses the radical at the actual lifted order and does not require a primitive prime divisor.

### III. Short products and the size of a scalar orbit

The generator of the split torus is a product of two conjugates of a fixed nonidentity translation in $J$. The coordinate exchange inverts the torus, and all involutions are conjugate by triangularization and squaring in the scalar field. Lift this product to $X$ using conjugates of members of $B_1$ in [ClauseB, §4](ClauseB.md). On $F$ its displacement is at most $16j/7$ by subadditivity of ranks under multiplication. It lies in $M_0$ since it projects to the point stabilizer. Take an odd-order power still generating the torus image, which cannot increase displacement. Use this lift to choose $T$ in §4.

Its image in $B$ on $U$ is a cyclic group of scalar multiplications of order $h\le p^2-1$. Indeed $T$ has odd order and the semilinear extension has degree two. The kernel in $T$ has order $c=(2^f-1)/h$ and maps into $V_L$ by the prime-to-$p$ order in (11) and (2) of ClauseB. If $c>1$, this gives
$$
                 k\le16j/7,\qquad c\le 2^{k/N_p}-1 . \tag{13}
$$
For the first inequality a nonidentity power acts freely on $A$. For the second, take an eigenvector for the generator of that kernel in a nonzero $U$-weight space on $A$. Its eigenvalue has order $c$ by freeness. The $N_p$ square translates have the same eigenvalue and distinct $U$-weights because $L$ centralizes $V_L$. Squaring gives $\operatorname{ord}_c(2)$ distinct eigenvalues, each still with at least $N_p$ independent vectors. This proves (13), with the second inequality also immediate for $c=1$ since $k\ge dN_p$.

If $h>1$, the generator moves every nonzero $U$-weight, so has displacement at least $dN_p/2$ on $A$. If $h=1$, freeness gives at least as much. In either event
$$
               7dN_p/32\le f,\qquad
               2^f\le p^2\,2^{16f/(7N_p)} .
$$
The latter follows from $2^f=hc+1$ and (13) when $c>1$, and from $h\le p^2-1$ otherwise. But $N_p\ge12$ and $p^2\le2^p$ for $p\ge5$ by induction. Hence $f\le21p/17$, contrary to $7dN_p/32\ge21(p^2-1)/64>21p/17$. This uses only the initial rank-three scalar orbit, with no inference from an order lower bound for $G$.

## 6. End of the proof

The tests in §§1–5 exhaust the four tags for each supplied $N_i$ and eliminate the three cases. This completes the contradiction in [Theorem B](ClauseB.md). The conclusion is independent of any unproved existence of a primitive factor with a specified name. All such factors, if needed, come from §1 and the actual section predicates.

For arithmetic transfer, repeated products and centre tests are on masks of the ambient table or its explicitly formed quotients. The actors and their actions are finite images, and any automorphism test on a group of order $m$ can enumerate permutations of its labels. Dimensions of subgroups and of the orbit modules are at most the input order. Splitting fields and scalar extensions use the bounds in the cited finite-field arguments. In the binary line calculation $2^f\le|N_i|$ by translations. The digit lists, polynomial interpolation and proper-subfield tests are bounded accordingly. In (13) the kernel has order at most $|X|$ and one may split the cyclic and elementary actions by adjoining roots of the corresponding cyclotomic divisors by bounded polynomial search. All logarithmic comparisons can be made by clearing positive denominators and comparing integer powers. The induction for the signed tests is on the supplied transition lengths, with the bounds in [Fixed, F2](../../HighRank/transfer/Fixed.md). This is uniform over the section data in $I\Sigma_1$.
