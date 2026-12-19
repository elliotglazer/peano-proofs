# Recovering the Mathieu quotient and its module

**Theorem.** In the surviving width-four case, choose the elementary $J$ of [FourSpace](FourSpace.md) and put $N=N_G(J)$. Then $N/J$ is isomorphic to the specific permutation group [NativeSporadic.M24](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean). Its action by conjugation on $J$ is the 11-dimensional binary module obtained from the extended binary Golay code by dividing by the constant word. The 759 elements of $\mathcal X\cap J$ correspond to the weight-eight words modulo that line.

This is a local quotient and module identification. We make no assumption on whether the extension $N$ splits.

## 1. A pair of binary character sums

Use additive notation in $J$, writing $x$ for the base involution. Put $H=N/J$, $\mathcal O=\mathcal X\cap J$. By [Geometry §§3–4](Geometry.md) we have $|H|=244823040$ acting faithfully on $J$ and transitively on $\mathcal O$. Recall the filtration $\langle x\rangle\le A\le J$, where $W=A/\langle x\rangle$ is the chosen maximal singular four-space and $J/A=\Lambda^2 W$ the space of alternating shears. The stabilizer $H_x$ induces all of $\mathrm{GL}(W)$, with kernel $Q_x J/J\simeq Q_x/A\simeq W^*$. The last identification is the polar pairing. Indeed $Q_x\cap J=A$ and the kernel has order sixteen by the order calculation in Geometry.

Over the zero shear the class consists of $A-\{0\}$. Over a rank-two shear $s$ with image plane $P$ the eight class points form a coset of the inverse image of $P$ in $A$, by the zero-functional lift calculation of Geometry §2. Over a rank-four shear the sixteen class points form one $Q_x$-orbit meeting every pair of lifts differing by $x$ once. The differences from one such lift project onto all of $W$, since $s$ has rank four. In particular
$$
                 |\mathcal O\cap(\mathcal O+x)|=30+35\cdot8=310 .
$$
All 1,288 nonzero points outside $\mathcal O$ form one $H$-orbit. The nonclass lifts over rank four form one $H_x$-orbit, using transitivity on shears of that rank and the other $Q_x$-orbit over each. They are the translates by $x$ of the rank-four class lifts. Any nonclass lift over rank two is likewise a sum of a class lift there and a nonzero member of $A$. By transitivity move the latter to $x$. The only class elements whose translate by $x$ is nonzero outside the class are the rank-four lifts. This proves transitivity. Counting all ordered pairs from $\mathcal O$ gives
$$
   |\mathcal O\cap(\mathcal O+v)|=
   \begin{cases}
      759&v=0,\\
      310&v\in\mathcal O,\\
      264&\text{otherwise},
   \end{cases}
   \qquad 264=759\cdot448/1288.
$$

For $\phi\in J^*$ put $S(\phi)=\sum_{v\in\mathcal O}(-1)^{\phi(v)}$. On nonzero $\phi$ the square of this sum is $495+46S(\phi)$ by the count, using cancellation of the sum over $J$. Thus $S$ has values $55,-9$ away from zero. Put
$$
                     \mathcal T=\{\phi:S(\phi)=55\}.
$$
Summing over $\phi$ gives zero since $0\notin\mathcal O$, hence $|\mathcal T|=276$. Multiplying by $(-1)^{\phi(v)}$ before summing gives $2048$ for $v\in\mathcal O$ and zero otherwise. We conclude
$$
      \sum_{\phi\in\mathcal T}(-1)^{\phi(v)}=
       \begin{cases}
         276&v=0,\\
         20&v\in\mathcal O,\\
         -12&\text{otherwise}.
       \end{cases}                                                       \tag{1}
$$
Only sums of signs on binary spaces were used here.

## 2. Labeling the 276 functionals by pairs

We prove that there are 24 labels $p_i\in J^*$ such that their 276 distinct pair sums give exactly $\mathcal T$.

Restrict the members of $\mathcal T$ to $A$. Each fiber $\mathcal T_\rho$ for $\rho\in A^*$ can be counted by summing (1) over $v\in A$ with sign $(-1)^{\rho(v)}$ and dividing by 32. The zero fiber has 28 elements and each of the 31 others has eight. Identify the annihilator $A^\perp$ in the dual with $(\Lambda^2 W)^*$. The zero fiber consists of the 28 nonsingular alternating forms, since it is invariant under $\mathrm{GL}(W)$ and the other nonzero orbit has size 35.

The 16 restrictions with $\rho(x)=1$ form an affine space under $W^*$. Choose one as origin $\rho_0$. The subgroup $Q_x J/J=W^*$ acts regularly on these restrictions by translation. Indeed conjugation changes a lift in $A$ by its pairing with the acting vector times $x$. It acts trivially on $A^\perp$ because the image shear in $J/A$ does not change. For $a\in W^*$ write $\rho_a=\rho_0+a$. Then the stabilizer of $\rho_0$ in $H_x$ induces all of $\mathrm{GL}(W)$, by the regular translation action of the kernel.

Use the eight elements of $\mathcal T_{\rho_0}$ as labels $p_i$ of an eight-element index set $I$. Their distinct-index pair sums form a nonempty invariant subset of $A^\perp-\{0\}$ under $\mathrm{GL}(W)$ of size at most 28. They must therefore give exactly the 28 nonsingular forms, each once. For $a\in W^*$ let $\phi_{a,i}$ be the translate of $p_i$ under the corresponding member of $Q_x J/J$. Their pair sums for each fixed $a$ do not depend on $a$, since $A^\perp$ is fixed. Thus
$$
                     d_{ab}=\phi_{a,i}+\phi_{b,i}
$$
does not depend on $i$. We claim that for $a\ne b$ these sums give precisely the eight members of $\mathcal T_u$ for each nonzero $u=a+b\in W^*$.

First $d_{ab}|_A=u$. In $S(d_{ab})$ the zero shear contributes $-1$. Each rank-four shear contributes zero since $d_{ab}$ factors on $A$ through the nonzero functional $u$ on $W$, and all sixteen differences project bijectively to $W$. A rank-two shear with image $P$ likewise contributes zero unless $P\le\ker u$. There are seven planes in that three-space. For each such plane the contribution is $+8$. Indeed take a lift of the translation $u$ in $Q_x$. Its vector in $V_x$ is perpendicular to $P$, so it centralizes all these class lifts by their zero sign functional. The two characters $\phi_{a,i}$ and $\phi_{b,i}$ therefore agree on them. Hence $S(d_{ab})=-1+7\cdot8=55$.

For distinctness, translating both $a,b$ by $c\in W^*$ changes $d_{ab}$ by the functional on $J/A$ given by
$$
                             s\longmapsto u(s c).                         \tag{2}
$$
In fact a member of $J$ over the shear $s:W^*\to W$ changes by a member of $A$ projecting to $s c$ under conjugation by a lift of $c$ in $Q_x$. This is the commutator in $Q_x$ read modulo $x$. The sign from $d_{ab}$ is evaluation by $u$, as claimed. The functional in (2) is nonzero when $u,c$ are independent, by taking a bivector on their dual basis vectors. Thus the eight unordered pairs with difference $u$ give eight distinct functionals.

Take the other sixteen labels indexed by $a\in W^*$ to be $p_a=d_{0a}$, including zero for $a=0$. Then $p_i+p_a=\phi_{a,i}$ and $p_a+p_b=d_{ab}$. Together with the 28 sums internal to $I$ these give, without repetition, the required 276 pair sums.

## 3. The code and its automorphism group

Let $P$ be the 24 indices. Form the binary linear code
$$
          \mathcal C=\{(c+p_i(v))_{i\in P}:c\in\mathbf F_2,\ v\in J\}.
$$
The pair sums span $J^*$ by (1), since no nonzero $v$ makes all 276 signs positive. Thus $\mathcal C$ has dimension twelve. If the word for $(0,v)$ has weight $k$, then (1) is the sum over all unordered pairs and equals
$$
                          \frac{(24-2k)^2-24}{2}.
$$
The nonconstant weights are $8,16$ for $v\in\mathcal O$ and 12 otherwise. In particular the code is doubly even. It is self-orthogonal since the weights of two words and their sum are all divisible by four, forcing even size of their common support. Dimension twelve gives self-duality. The 759 words of weight eight, called octads here, correspond to $\mathcal O$, one per complementary pair. The word of $x$ with $c=0$ has support exactly $I$ by the restrictions in §2.

The linear map from the even-weight subspace of $\mathbf F_2^P$ to $J^*$ sending a pair to its label sum has kernel $\mathcal C$. Indeed vanishing of the label sum is orthogonality to all evaluation words, and the even-weight condition imposes orthogonality to the constant word. Self-duality proves the claim. Thus two different pairs have their sum again a pair modulo $\mathcal C$ exactly when they share a point. In the disjoint case equality would give a nonzero codeword of weight at most six, impossible.

The action of $H$ on $\mathcal T$ therefore permutes the pairs preserving intersection. It induces permutations of the 24 indices. The largest sets of pairwise intersecting pairs are exactly the 23-element stars through a common point, since three intersecting pairs without a common point are the edges of a triangle and admit no fourth. These permutations preserve the kernel and hence $\mathcal C$. The action is faithful since the pair sums span the dual. Passing to the dual of the pair-sum quotient gives $J\simeq\mathcal C/\langle\mathbf1\rangle$ equivariantly, also seen by taking the evaluation words modulo the constant word.

To bound the full code automorphism group, stabilize the octad $I$. Its inner pair sums span $A^\perp$, since the nonsingular alternating forms span this six-space. For example in a basis every elementary wedge is the sum of two nonsingular forms, taking the other two disjoint cross terms as a nonsingular form and adding the given elementary wedge. The stabilizer preserves this subspace in the pair-sum quotient. On the outside sixteen points, the sums of two labels modulo $A^\perp$ record precisely the differences $a+b$. A permutation preserving equality of such differences is affine over $\mathbf F_2$. After subtracting its value at zero, compare the pairs $(a,b)$ and $(0,a+b)$ to obtain additivity for $a\ne b$, with equality for $a=b$ automatic. The kernel on the sixteen points fixes all the outside pair sums. It fixes $A^\perp$ pointwise since their differences (2) span the alternating dual space, by taking pairs of basis covectors. It therefore fixes all pairs within $I$ and hence every point of $I$. Thus
$$
                  |\operatorname{Aut}(\mathcal C)|
                     \le 759\cdot16\cdot|\mathrm{GL}_4(2)|
                     =244823040=|H|.
$$
The embedding is an isomorphism.

## 4. Comparing the code with the pinned model

Here is a finite uniqueness argument for the code needed in this comparison. Let a doubly even self-dual binary $[24,12,8]$ code have a word of weight eight with support $I$. It contains the constant word by self-duality. Its only words supported within $I$ are zero and the indicator of $I$ by the minimum weight. By orthogonality the restriction to $I$ is the entire even-weight space there, of dimension seven. The kernel of restriction to the octad, consisting of the words supported on the other sixteen coordinates, has dimension five by the preceding restriction map. It contains their constant word and every other nonzero nonconstant word has weight eight by complementation. Choose a basis modulo the constant word. The four entries read at each of the sixteen points run exactly once through $\mathbf F_2^4$. Every nontrivial binary linear combination is balanced, so summing its signs against a specified vector, including the constant character, gives multiplicity $16/16=1$. Hence this subcode is exactly the affine linear functions on a labeled binary four-space.

Its orthogonal complement on those sixteen points is precisely the functions represented by squarefree polynomials of degree at most two. A product with an affine linear function has degree at most three and sums to zero over the four-space. The displayed squarefree monomials are independent by evaluating successively on supports of sizes zero, one and two, and their number $1+4+6=11$ gives equality. On binary even-weight words use the norm half the weight modulo two. Its polar form is the dot product. On the eight coordinates quotient the even-weight space by the constant word. On the sixteen coordinates quotient these degree-at-most-two functions by the affine functions. The norms descend since each denominator consists of norm-zero elements perpendicular to the whole numerator.

The full code specifies a linear isometry between these two six-spaces. Given the restriction to the first eight coordinates, its companion on the other sixteen is determined modulo the affine functions. The kernel on the eight-space consists exactly of the constant line by the support statement. Total weight divisible by four gives equality of the two norms. Conversely the code is exactly the set of pairs matching under this isometry, by the kernel and dimensions. Any two such isometries differ by an isometry on the first six-space, and **every** such isometry is induced by a permutation of the eight coordinates. Indeed that space is nonsingular of plus type, with 35 nonzero zeros given by the weight-four words up to complements. Its isometry group has order $35\cdot16\cdot9\cdot4\cdot2\cdot1=40320$ by choosing successive ordered singular hyperbolic pairs. In dimension $2m$ each chosen first vector has $2^{2m-2}$ possible singular duals by pairing lifts differing by the first vector. The group $S_8$ acts faithfully since weight-two representatives of their cosets are unique. Thus the two codes are equivalent by coordinate permutation.

For the specified group, [m24_checks.py](m24_checks.py) uses exactly the two disjoint-cycle products of [NativeSporadic.M24](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean) on indices $0,\ldots,23$. The orbit of $\{0,1,2,3,4,10,16,23\}$ under the two generators has 759 members. Their indicator vectors and the constant word span a self-dual code with the following distribution, computed by adding each independent vector to the current list of sums and appending the translated list.

| weight | 0 | 8 | 12 | 16 | 24 |
|---|---:|---:|---:|---:|---:|
| count | 1 | 759 | 2576 | 759 | 1 |

These data satisfy the preceding comparison, and the two permutations preserve the code by construction. For completeness the consecutive point stabilizer computation uses the following small list.

| point | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| orbit size | 24 | 23 | 22 | 21 | 20 | 16 | 3 |
| distinct nonidentity generators for next stabilizer | 8 | 146 | 2862 | 959 | 47 | 2 | 0 |

At a point $i$, start with the identity at $i$ and append the first representative $r_y=s r_x$ reaching a new point $y=s x$ under each current generator $s$. The next generators are $r_{s x}^{-1}s r_x$, discarding repeats and the identity. They fix $i$ and generate the stabilizer, since inserting the inverse representative pairs between letters of a word fixing $i$ expresses it as their product. Positive words suffice in a finite permutation group. Thus the product of the orbit sizes gives $244823040$. By the automorphism bound and equivalence of codes this pinned subgroup is already the entire automorphism group of its code. The comparison also transports the 11-space action and the orbit of octads, proving the theorem.

## 5. Arithmetic status

All character sums are integer sums of signs on spaces of size at most 4096. The model check uses permutations of 24 points with at most $24!$ possible distinct representatives and the indicated short stabilizer calculations. The script verifies both spectra, all unordered pair incidences and two deliberately false inputs in addition to the model data. This gives finite checks for a proposed paper proof under the trace conventions of v2 §2. The theorem identifies a quotient of a proper local subgroup. It is not a certificate for the ambient group.
