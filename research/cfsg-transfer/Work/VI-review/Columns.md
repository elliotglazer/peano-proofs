# Ordinary columns, reduction at eleven and the Janko witness

**Scope.** This checks [VI.11](../../Abelian/11-columns.tex) through [VI.16](../../Abelian/16-janko.tex) at `381ed33ddafde66a22efba2ce460897e4464b24b`. I found no missing hypothesis in the passage from Proposition VI.1.3 to the principal eight-row alternative and the identification at $q=5$. I checked the applications below against the cited statements and proofs, replayed the integer, matrix and presentation calculations, and separately computed the restrictions and paths using local multiplicities.

This conclusion uses [the preceding reduction](../../Abelian/01-reduction.tex#L103). It is conditional on that reduction, including the removal of the odd centralizer core. The elimination of nonprincipal seven-row twists in other parameters, and recognition at $q>5$, are outside this check. A finite derivation generator suffices for the witness claim. I did not expand the list of signed transition derivations.

## 1. The field maps and transfer

In VI.11 the hypotheses give the **full** centralizer $H=C_G(t)=\langle t\rangle\times(L\rtimes\Gamma)$, with $L=\operatorname{PSL}_2(q)$, $q=p^f\ge5$, $q\equiv3,5\bmod8$, and $\Gamma$ cyclic of order $g\mid f$. In the local version [VI.2](../../Abelian/02-eight.tex#L10) first gives ascent of the Sylow eight $P$. Since an odd square is $1\bmod8$, the field degree $f$ is odd. For $A=\epsilon q$, $B=-(A+1)/2$, $d=(q-\epsilon)/4$, $n=(q+\epsilon)/2$ and $m=qn$, we have $A\equiv5\bmod8$, $\gcd(A,B)=1$ and $|AB|=m$. The order $4d$ of $C_L(a)$ at an involution $a$ and its index $m$ follow from [III.8.1](../../RankTwo/08-four-recognition.tex#L23). The index $r=[G:H]$ is odd since $H$ contains $P$.

Transport to $i\in P^\#$ is well-defined because $L$ is the terminal derived subgroup and inner automorphisms induce the identity on the abelian field quotient. In the prime-field coordinates of [VI.2](../../Abelian/02-eight.tex#L120), the pure field group fixes the four $P\cap L_i$. The four is self-centralizing in $L_i$. Thus the field group is the unique odd factor $R$ of $C_G(P)=P\times R$, independent of $i$. There is no tacit choice of an identification of two arbitrary cyclic quotients here. The image of $N_G(P)$ on $R$ factors through the nonabelian group of order $21$. Its derived seven acts trivially since $\operatorname{Aut}(R)$ is abelian. A prime-field rotation of order three fixes $R$, including the case of the four in $\operatorname{PSL}_2(3)$. Hence transitivity on $P^\#$ identifies the transported maps on $R$.

For commuting distinct $i,j$ in $P$, write $F=\langle i,j\rangle$, $D=C_G(F)$. The odd cyclic part $T$ of the torus of order $2d$ in the corresponding involution centralizer of $L_i$ is normalized by $R$, and a reflection in the four inverts $T$. Thus $D=TPR$ and $T=[P,D]$ since $P$ is central modulo $T$. Both field maps kill $TP$ and agree on $R$. Conjugacy into $P$ proves this for every commuting pair. For a product of odd order, a dihedral conjugator centralizes the common centralizer. For a product of even order the involution power commutes with both points and its centralizer contains their intersection. This proves the required equality on **all** intersections.

Only the coset-product construction in [I.2.18](../../OddOrder/02-solvable.tex#L878) is used. For representatives $Hs_i$, multiplying the factors $\gamma_t(s_ixs_{i\cdot x}^{-1})$ gives a homomorphism to $\Gamma$ by reindexing. At $h\in H$ a cycle of length $b$ has $s_ih^bs_i^{-1}\in H$. Hence $h^b\in H_t\cap H_{t^{s_i}}$ in the right conjugation convention. Its contribution is $\gamma_{t^{s_i}}(h^b)=\gamma_t(h)^b$. Summation of the lengths gives $r$. Perfectness kills the homomorphism, giving $g\mid r$ by surjectivity. The Sylow and fusion assumptions of the full transfer theorem have no role in this calculation.

## 2. Selection, twists and columns

Use [I.3.26–27](../../OddOrder/03-characters.tex#L1589) with order parameter $|G|$ throughout. Root order $4|G|$ includes the field twists. The two groups $L$ and $Y=L\rtimes\Gamma$ have a Sylow four and one class of involutions, since the extension has odd index and all involutions of $L$ are conjugate. These are the hypotheses for [III.5.1](../../RankTwo/05-four.tex#L20) and the first part of [III.5.7](../../RankTwo/05-four.tex#L363). The stronger inequalities in the simple case are unused.

* At an involution $a$ the normal odd complement $K$ in the centralizer gives the average test [III.1.9](../../RankTwo/01-isolation.tex#L423). If a selected row vanished at $a$, all its averages on the sections conjugate to $aK$ would vanish. These sections partition the even elements. The row is nonprincipal, so its odd sum would also be zero. The four signed rows of III.5.7 have average one and exhaust the squared average sum $|C_X(a)|/|K|=4$ in each $X=L,Y$.
* In $L$ the odd factor in the involution centralizer is inverted by a reflection, so the local parameter called $m$ in III.5.7 is $d$ here, and its index parameter is $m$. The augmentation character has degree $q$ and even value $\epsilon$ by the fixed point count on eigenlines. The odd part of an even element preserves both fixed points individually when they exist. The signed sum and reciprocal sum with $8d^2/m$ then force the last two degrees to be $B,B$. In [IV.2.3](../../FinalRank/02-projections.tex#L138) take $L\triangleleft Y$ of odd index, $Y=L C_Y(a)$ by fusion in $L$, $C_Y(a)$ with its normal odd complement, and the four rows with nonzero value at $a$. Thus each has a unique selected extension, even for $\gcd(g,|L|)>1$.
* The signed Gram matrix restricted to odd elements is $I-J/4$ since the even proportion is $1/4$. Thus the four restrictions sum to zero. For the two rows of degree $n$ the nonprincipal translation weights form orbits of size $(q-1)/2$ under square scalars. Simplicity gives at least one orbit for each, and $n<q-1$ gives at most one with multiplicity one. Restriction of the signed sum to translations forces different orbits. An exponent nonsquare modulo $p$ and one modulo the other prime powers in the common root order interchanges the orbits, since $f$ is odd. [I.3.17](../../OddOrder/03-characters.tex#L1101) and uniqueness of extension promote this to an interchange in $Y$. Inversion interchanges the orbits precisely for $\epsilon=-1$.

The crucial projection input is the general [IV.2.4](../../FinalRank/02-projections.tex#L211). Here is the compatibility check.

1. In $H_i$ the selected rows are the two extensions by the central involution of each selected row of $Y$, by the odd sum test. Multiplication of coefficients at $x$ by $\theta(\gamma_i(x))^{-1}$ is an automorphism of the group ring over the local ring at two. Evaluation on a row then tests the inverse twist of that row against the old idempotent. This selects exactly the **positive** twists. The family is equivariant under conjugation.
2. For commuting $i,j$, the reduction identity in the proof of [IV.2.1](../../FinalRank/02-projections.tex#L56), at $j$ in $H_i$ and at $i$ in $H_j$, identifies the untwisted reductions with the same selection on $H_i\cap H_j$. The extra factors agree by §1. This verifies the coefficient hypothesis of IV.2.4 on the odd elements of the intersection.
3. The functions $(1-\rho)\theta(\lambda_i-\lambda_j)$ are supported on $\Omega_t$. The first factor kills $Y$ and the difference kills the even part of $Y$ in $tY$. The global projector therefore fixes their inductions isometrically and gives the projected section restriction for each constituent. In the adjunction formula the factor $2$ cancels $[H:Y]$. Thus $p_\chi$ lies in the span of the four twisted odd restrictions, and its three pairings against the differences determine it by the Gram matrix.
4. A nonprincipal field twist does not preserve a selected extension. The underlying restriction to $L$ remains irreducible, so any intertwiner would be scalar there. Uniqueness in IV.2.3 then puts the twisted extension outside the selection. The local lists for different twists are orthogonal on all of $Y$ and remain so on odd elements by support preservation in IV.2.1. A common constituent would give $p_\chi=0$, contradicting its nonzero pairing.

The induced differences have degree zero and Gram diagonal $4$, off-diagonal $2$. A coefficient $\pm2$ alone would violate degree zero. Two supports therefore meet in two positions with equal signs, since a single sign change on identical supports would give a nonzero degree difference. If no common position existed, the signed degree sums on the three pairwise intersections would all vanish. Yet each such sum is $2(1+d_i)\equiv4\bmod8$ by the nonprincipal weight multiplicities on $P$. The cases of one and two common positions give precisely the seven and eight rows. The cyclotomic interchange preserves the signs fixed by these positions.

For $u$ odd in $Y$, two involutions with product $tu$ both invert it and so centralize $t$. Their $Y$-coordinates are in $L$ by odd index, are nontrivial by the order of $u$, and their $t$-coordinates are opposite. The two placements therefore give $2a_L(u)$ on $L$ and zero off it. Substituting the class-square trace formula and $|G|=2r|Y|$ gives the coefficient $4m^2/r$ in both arrays. The rational class scalars $rd_i/x_i,rd_i/y_i$ are integers by the monic integral regular matrix equation. The eight-row equations then give $A,B\mid rk$, hence $m\mid rk$, and $m\mid r+r/y$ at the principal twist.

For seven principal rows, $X=x_1$, $\Delta=(A-1)/4$, $Z=(X-A)/8$ give

$$
 r=\frac{A n^2\Delta X(2Z+\Delta)}{Z^2}.
$$

The first square equation excludes $X=A$, and $X-1$ is twice a nonzero signed degree. The numerator is odd, so $Z$ is odd. For a prime of $Z$, use $X=A+8Z$ and the pairwise coprimality of $A,n,\Delta$. A prime outside those three factors cannot divide the numerator. At a prime of $n$ only $n^2$ contributes. At primes of $A$ or $\Delta$, if the valuation of $Z$ exceeded the corresponding valuation, $X$ or $2Z+\Delta$ would contribute exactly that same smaller valuation again. Thus $Z\mid qnd$.

## 3. Lines, signs and the principal alternative

In [VI.12](../../Abelian/12-short.tex) retain the full test on $\ell^a\parallel n$. The condition $p^{f/b}\not\equiv\pm1\bmod\ell$ for every prime $b\mid g$ implies $\ell\nmid g$ by taking $b=\ell$ if possible. It also excludes a nontrivial field component in the centralizer of a line. A suitable power would act as $p^{f/b}$ on the field, yet preserve the unordered eigenvalue ratio and its inverse of order $\ell$. The latter exclusion needs the stronger test.

The odd torus of order $n$ and the other torus of order $2d$ are coprime by III.8.1. Each line determines its odd torus. A fixed inverting involution has centralizer of size $4d$ in the local simple group, with stabilizer of the torus of size two, by regularity of squaring on the odd torus. This gives $2d$ lines through each point. The plane stabilizer from VI.2 cycles the three lists.

In $C=C_G(A_t)$, the subgroup $\langle t\rangle$ is Sylow at two by $C_C(t)=\langle t\rangle\times V(A_t)$ and the normalizer condition. [I.2.19](../../OddOrder/02-solvable.tex#L941) gives the normal odd complement. The four $F$ acts coprimely there with trivial common fixed subgroup. [I.2.14(i)](../../OddOrder/02-solvable.tex#L599) applies already because $F$ is solvable, giving existence, containment and conjugacy by the trivial centralizer. At each point the fixed $\ell$-subgroup lies in $L_i$ since $\ell\nmid2g$, hence is cyclic of order at most $\ell^a$. This yields uniqueness of each possible neighbor. Transitivity on each list and cycling of the lists turn a single edge into pairwise perfect matchings.

I checked both uses of order four in a section.

* If adjacent lines have different third neighbors, in $R_t$ the centralizer $M$ of their plane $B_0$ has trivial fixed subgroup at the third point. It is abelian by inversion. Its $\ell$-torsion is exactly $B_0$ by the two remaining sign spaces. The third neighbor at $t$ lies outside $M$, so $N_{R_t}(M)>M$. An element outside $M$ acts nontrivially on $B_0$ and fixes the $t$-axis pointwise. Reversing the two roles supplies the opposite shear. Powers supply all parameters since the field is prime. Their three-factor product squares to $-I$, violating elementary Sylow two in a section.
* For a triangle, $E$ has three independent axes and $K=C_G(E)$ is odd because no involution centralizer has a noncyclic Sylow $\ell$-subgroup. In $J=N_G(E)$, centralization of $\bar t$ modulo $K$ lifts to centralization of $t$ by Sylow conjugacy in $\langle t\rangle K$. The normalizer of the $t$-line inside $H_t$ has a normal cyclic Sylow $\ell$-subgroup from its torus. Thus so does the image of $C_J(t)$, allowing the trivial case. If nontrivial, its characteristic subgroup of order $\ell$ fixes the $t$-axis and is nontrivial unipotent on the other two axes. Its unique fixed line in that plane is $F$-invariant, hence an axis. A cyclic point transporter can be adjusted on one line by $C_G(F)$, and then matches the other two by uniqueness. Cycling and taking a commutator consequently give two opposed shears again.

It follows that $C_{J/K}(\bar i)$ has order prime to $\ell$ at all three points. For $M=C_{R_t}(E)$ the central $\ell$-torsion is exactly $E$ by the sign bounds, so $N_{R_t}(M)$ acts on $E$. The image is an $F$-invariant $\ell$-group with all three point centralizers trivial. Apply [I.2.16](../../OddOrder/02-solvable.tex#L748) to this image. The normalizer condition now gives $M=R_t$. Uniqueness at each point identifies all three $R_i$. The order formula of I.2.16 directly gives $\ell^{3a}$, also following from the characteristic layers in VI.12 and [I.2.13](../../OddOrder/02-solvable.tex#L555). The transporter gives the extra factor of three in the quotient by $K$. With no edges, the two free involutions both invert $R_t$, which is then cyclic. A larger $\ell$-subgroup normalizing it would centralize the characteristic line by $\ell\nmid\ell-1$, impossible. Hence $v_\ell(r)=0$ or $v_\ell(r)\ge2a+[\ell=3]$.

For [VI.13](../../Abelian/13-seven.tex), the interchange trace on the averaged tensor square computes the indicator in characteristic zero. Odd dimension excludes a nonsingular alternating form. The unique $X_1$ position is fixed by conjugation, while the two $Y$ positions are interchanged for $\epsilon=-1$ and fixed for $\epsilon=1$. All squares have odd order by exponent two of $P$. Thus $0=\nu(F_1)=1-\operatorname{sgn} X+2\nu(Y_2)$ forces $X=-\epsilon h$. The unsigned value at the seven involutions is $-q$, giving $h\ge7q$. The bound on $Z$ gives $h\le q^3-2q$.

I recomputed the subtraction at indices $2,1$. For $T,S,W$ of VI.13 it gives $TW^2-(TS+3B^2)W-B^2S=0$, hence $(TS+B^2)(TS+9B^2)\ge0$ without division by $T$. Substituting the ratio for $r$ gives

$$
 TS+B^2=\frac{(X-A)^2((3A+1)X+A(A+3))}{2X(X-1)(A^2-1)}.
$$

Its negative is positive and strictly bounded above by $(3q+\epsilon)(h+q)^2/(2(q^2-1)(h+\epsilon))$. The successive difference of $(h+q)^2/(h+\epsilon)$ is $1-(q-\epsilon)^2/((h+\epsilon)(h+1+\epsilon))>0$ on this range. At the upper endpoint the comparison with $8B^2$ reduces to $(q-\epsilon)(q^2(q+7\epsilon)-4\epsilon)>0$, using $q\ge5$ for $\epsilon=1$ and $q\ge11$ for $\epsilon=-1$. Thus the two factors have opposite signs. This exclusion uses $x_0=1$ and concerns only the principal twist.

## 4. The ordinary calculation at five

At $q=5$ we have $g=1$, $m=15$, $d=1$, $n=3$. In [VI.14](../../Abelian/14-five.tex) a signed nonprincipal degree $u$ of trace $j$ satisfies $u(u-j)>0$ by faithfulness and $u(u+7j)\ge0$ by the trivial weight. For the principal pair $y\ge9$ or $y\le-7$. Thus $s=r(1+1/y)=(1+y)z$ is positive and divisible by $30$, using $15\mid r+z$ and $1+y\equiv2\bmod8$. For $j=-3$, each positive entry is at least $21$. When $s>1200$ the reciprocal sum is positive and bounded above by $2/21$, or by $1/21$ if $y<0$, giving $s\le8400$, respectively $s\le2400$. The exhaustive $280$ multiples and signed divisors with the two integral quadratic tests give indices $1575,1463$. The empty field test at $\ell=3$ permits VI.12, excluding $v_3(1575)=2$. The remaining order is $120\cdot1463=175560$.

Every odd prime occurs once. The normalizer tests use symmetry of commuting Sylow pairs and the Sylow congruences. At seven the complement of order $21$ in $N_G(P)$ acts nontrivially on its normal seven. The four surviving tuples separate into two binary choices. If the centralizer at three has order $570$, its odd complement of order $285$ is cyclic modulo a central three by the Sylow congruences for $95$, hence abelian. This would give a commuting pair at five and nineteen. The alternative of order $330$ at five similarly gives an impossible commuting pair at three and eleven via the quotient of order $33$. Therefore the centralizers at three and five are $C_3\times D_{10}$ and $C_5\times D_6$, where the subscript is the order. Their characteristic odd parts coincide for a commuting pair. Independent inversions there, and the automizers of orders $6,10,6$ at $7,11,19$, give inverse conjugacy for odd elements. Even elements fuse according to the centralizer of their involution power.

After the first eight rows the remaining squared involution entries sum to $32$. Orthogonality to the differences leaves the local degree-four row as the only possible direction. The multiplier is rational at the identity and integral over $\mathbb Z$ by evaluation at order three, where this row takes value one. Thus there are exactly two nonzero multipliers, each a unit, and opposite signs and equal degrees follow by orthogonality to the identity column. In the remaining square sum $61024$, the two equal degrees are $4\bmod8$ and the other five $0\bmod8$. The $34$ divisor lists reduce to one by the centered residues at seven and eleven. The full automizers force integrality there and the column bounds $\sqrt{\ell}<\ell/2$ justify centering. Section 7 below gives a separate check from these data through the path calculation.

## 5. The single prime in the order

I checked [VI.15](../../Abelian/15-defect.tex) with $N=|X|=pm$, $p$ odd, $p\nmid m$, $m\mid M$, $p\nmid M$. Its hypothesis concerns **matrix models** over $K=\mathbb Q(\zeta_M)$. The following points are needed before using it at eleven.

**Obtaining the models.** For the sufficient test $C_X(P_0)=P_0$ and full automizer, every singular element is in a conjugate of $P_0$, since it centralizes the subgroup of order $p$ in its cyclic subgroup. There is one singular class. [I.3.24–25](../../OddOrder/03-characters.tex#L1359) give signed inductions of linear sources inside elementary subgroups. Any such elementary group involving $p$ is $P_0$ up to conjugacy, since its other primary factors would centralize $P_0$. All remaining sources have orders dividing $m$. At $P_0$ a nonprincipal linear source induces to the rational affine augmentation on $N_X(P_0)=P_0\rtimes B$. Here [I.2.11](../../OddOrder/02-solvable.tex#L438) applies to the normal Hall subgroup and $B$ acts as the full group of $p-1$ scalars. The two characters agree by values $p-1,-1,0$ on the identity, nonidentity translations and nontranslations. Transitivity therefore gives actual positive and negative modules over $K$ with $M=m$. For their difference, an injection of the negative module into the positive one exists over the ordinary splitting field. The intertwiner equations have a basis over $K$ unchanged by extension. A nonzero full-column minor has degree at most the dimension of the negative module, so the integer grid in [I.3.25](../../OddOrder/03-characters.tex#L1509) gives an injection over $K$. Averaging its complement is in characteristic zero.

**Local bases.** The power basis and distinct-root tests of [I.3.11–13](../../OddOrder/03-characters.tex#L747) apply to the $M$-th roots. The larger common order $4NM$ is for ordinary comparisons. At the chosen factor $k$ of $A/pA$ for $A=\mathbb Z[\zeta_M]$, the square-free reduction of $\Phi_M$ follows from $p\nmid M$. A lift of the CRT idempotent for that factor clears any other components in a numerator of zero residue and is a unit of the localization $R$. Consequently the kernel is $pR$. The determinant $D_a$ of multiplication by $0\ne a\in A$ belongs to $aA$ by the adjugate. If $ba\in p^j A$ with $b$ of nonzero residue, a coordinate of $b$ is prime to $p$ and $bD_a\in p^j A$ implies $p^j\mid D_a$. Thus the valuation is bounded, with the test using residue vectors modulo $p^j$. Choosing a nonzero basis minor of least valuation among the $Nd$ orbit vectors gives integral coordinates for all those vectors by Cramer's rule. The resulting free lattice is stable. This argument needs no global classification of ideals.

**Pairing.** For $L=\operatorname{im}(RX)\subseteq\Lambda=\prod_i M_{d_i}(R)$, the ordinary sum of squares and split regular decomposition give a full matrix product over $K$. The identity coefficient of a product is $B(x,y)=\sum_i(d_i/N)\operatorname{tr}(x_i y_i)$. The inverse group basis gives $L=L^*$, and each matrix factor of $\Lambda^*$ is scaled by $N/d_i$. [I.3.16](../../OddOrder/03-characters.tex#L1077) gives $d_i\mid N$. Since $p$ occurs once, each factor with $p\mid d_i$ is already contained individually in $L$, by $\Lambda^*\subseteq L$. It splits off with its full matrix algebra and its own simple. For a subgroup of order prime to $p$, all source orders divide $m$ and all the analogous factors are full. Its modular modules thus lift to sums of ordinary characters with matching roots on every element. This proves the required restriction result.

On the remaining factors $p\Lambda\subseteq L\subseteq\Lambda$ and $L=L^*$ with the same denominator $N$. The simultaneous image on the reductions is $A_0=L/p\Lambda$. Passing instead to $L/pL$ would give a different dimension. The reduction of $pB$ is nondegenerate on $\Lambda/p\Lambda$, and the orthogonal complement of $A_0$ consists of residues of $x$ with $B(x,L)\subseteq R$, exactly $A_0$. Thus $\dim A_0=\frac12\sum_i d_i^2$.

**Rank and incidence.** [I.3.5](../../OddOrder/03-characters.tex#L417) supplies a finite extension $k'$ with an absolutely simple flag of the regular module, including in characteristic dividing $N$. Every simple occurs by the quotient map from the regular module. The matrix-span argument for a simple with scalar commutant and the distinct maximal two-sided kernels give simultaneous full matrix action on the pairwise distinct simples. This makes the traces independent by a trace-one matrix unit. On an arbitrary element the trace equals the trace of its regular part, since the commuting $p$-part acts unipotently on the eigenspaces. This bounds the number of modular simples above by the number of regular classes. In the other direction the ordinary rows span all functions restricted to regular classes and the eigenvalues of each regular element retain multiplicities under reduction. Their restrictions are sums of lifted characters of the factors. Equality of the two counts gives independence of these lifts in characteristic zero and full column rank of the decomposition matrix. It also gives independence of the counts from the stable bases and flags.

Pair the simultaneous image of a single trace-one matrix unit with the identity under the reduction of $pB$. Multiplication by $m=N/p$ gives $\sum_i d_i m_{ij}\equiv0\bmod p$. No remaining column can be empty by rank or a singleton by this equation. For $b_j=\dim S_j$ and $m_j=\sum_i m_{ij}$, the upper triangular image with diagonal blocks identified on repeated labels has dimension at most

$$
 \frac12\sum_i d_i^2-\frac12\sum_j(m_j-2)b_j^2 .
$$

Equality with the pairing dimension forces $m_j=2$ and equality of the entire image with that space. Both occurrences in one row would require $2d_i\equiv0\bmod p$, impossible for odd $p$. Each edge joins opposite nonzero residues, giving a bipartition. Full column rank in characteristic zero excludes parallel edges and bounds edges by vertices minus one on each connected component by the signed sum of rows. Connectivity gives equality. Deleting the separate pairs preserved the difference of row and column counts, so the number of trees is the number of singular classes.

**Duality.** Under inverse conjugacy, ordinary modules are selfdual over $K$ by the intertwiner equations and modular simples are selfdual by trace independence. Distinct labels in a row and equality in the triangular bound supply every upper block triangular matrix on that row. In particular the invariant subspaces are exactly the prefixes of the flag. Scale the transported dual lattice $T'$ into $T$ with a unit coordinate. The individual $p$-matrix units in $L$ give $pT\subseteq T'$. In the reduction, $T'/pT$ is a prefix and $pT/pT'\simeq T/T'$ by multiplication by $p$. The flag of $T'/pT'$ is therefore a cyclic shift of the original one. Dual bases and annihilators give the reverse order on its unique flag. A cyclic shift can reverse distinct labels only for lengths at most two, so the trees are paths. The principal row has degree one and is an endpoint.

All valuation bounds use the chosen basis and the transported dual. The searches are over finite matrices, bounded residue vectors, finite extensions as in I.3.5 and at most $N$ rows or columns. With supplied ordinary models or the sufficient construction above, these give the asserted primitive recursive bounds. No assumption of complete reducibility of the modular regular representation enters the argument.

## 6. From the path to the exact presentation

In [VI.16](../../Abelian/16-janko.tex), $p=11$ occurs once and $M=m=15960$ is legitimate by $c_{11}=11$, $a_{11}=10$. Inverse conjugacy was established for all orders. Removing $209$ and the three $77$ rows leaves eleven vertices on one path. Since $11\nmid120$, the modular restriction to $H$ is an ordinary character by the fourth assertion of Theorem VI.15.1. Each nontrivial simple is faithful, and the seven nonprincipal weights of $P$ form one orbit, giving dimension at least seven. The independent calculation in §7 confirms the six paths, all giving the seventh edge of dimension seven, trace $-1$ at involutions and order-five lifts $X,X'$. In characteristic eleven these are $3,7$ and the two five-classes are interchanged by squaring.

There are two applications of I.2.11 to normal Hall subgroups. First $N_G(P)=P\rtimes\langle c,\tau\rangle$ with orders seven and three and $\tau c\tau^{-1}=c^2$. Second $N_G(\langle c\rangle)$ has order $42$ with a complement cyclic of order six because its action on the seven is faithful. Conjugate the complement to contain $\tau$ by Sylow conjugacy there. Its involution $y$ inverts $c$ and centralizes $\tau$. The unique nonidentity $s\in C_P(\tau)$ cannot normalize $\langle c\rangle$ since it would centralize it. Hence $s,y$ are distinct involutions in $C_3\times D_{10}$ and $sy$ has order five. The subgroup generated by $N_G(P)$ and $y$ contains all of $N_G(\langle c\rangle)$, has index dividing $209$ and that index is $1\bmod7$ by comparison of Sylow counts. The three proper possibilities $11,19,209$ fail this congruence.

The seven weight lines are cyclically permuted by $c$. Choosing the $\tau$-stable line first makes the scalar of $\tau$ constant on the basis. Its cube and seventh power are one by the order and the determinant, hence it is one. Replacing $c$ by a suitable generating power puts the positive signs of $D$ on $\{1,2,4\}$. For $Y_{ij}=B_{i+j}$ with $B=(a,b,b,e,b,e,e)$, I get $\operatorname{tr}(DY)=1+6b$, $\operatorname{tr}((DY)^2)=-5+b^2+2e^2$ after the diagonal test for $Y^2$. Interchanging the two traces at order five gives $e^2=9$ for $b=4,1$. At $b=4$ the second diagonal equation forces $e=6$, impossible. At $b=1$ it gives $e=3$, $a=9$. These equations hold over any residue extension. Hence the resulting matrices are already over $\mathbb F_{11}$.

The presentation uses $a=D$, $b=YD c^{-1}\tau cDY$ with right conjugation and **signed** letters $0,1,2,3$ evaluated by $a,a,b,b^2$. The generated matrix list of size $175560$ contains $c,\tau,Y$ at zero-based positions $88363,73475,95613$, so it equals the four-generator group $K$. For occurrence, the seven conjugates of $D$ and identity form an elementary Sylow subgroup. Inside the centralizer of size $120$ the subgroup generated at positions $75200,78341$ has order $60$ and omits $D$. Its class sizes $1,12,12,15,20$ rule out a proper nontrivial normal subgroup by the divisor test. Its Sylow four is elementary by containment in a conjugate of the eight. [III.8.10](../../RankTwo/08-four-recognition.tex#L646) applies and gives $\operatorname{PSL}_2(5)$ by order. Killing $a$ forces $b=1$ by $b^3=(ab)^7=1$. Thus any proper normal subgroup of $K$ is odd by involution fusion. Its fixed subgroup at each involution is in the trivial odd core of that centralizer. Two distinct commuting involutions then invert the subgroup and their product centralizes it, forcing triviality.

**Upper bound and witness.** [V.11.2](../../Double/11-mcl-words.tex#L164) uses the literal relation $(ab)^7=1$ at row five and $U=\langle ab\rangle$. Its right-coset search begins with the loop $ab$ at $U$, blocks modulo $b^3$ and reversible $a$ edges by $a^2$. Merges express consequences of these relations and the scanned relators. Fresh labels need not be distinct cosets. Closure under the two generators gives at most $25080$ cosets by word induction. The upper bound $7\cdot25080=175560$ and the surjection onto the generated matrices of this size together give the required isomorphism.

The [indexed predicate](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573) uses tag $3$ and zero-based index $5$. [V.1.6](../../Double/01-transfer.tex#L216) applies to the actual presentation isomorphism. Choose images, then a word of least length for each matrix with the identity represented by the empty word. For every signed letter and every row there is a derivation from the appended word to the representative of the product, by insertion or deletion of inverse pairs, relators or inverse relators in context. Increasing depth in the finitely branching move tree terminates on each required equality by the isomorphism just proved. Transport images by the table bijection, pull back element indices by its inverse and restore lexicographic order on element-letter pairs. Words and derivations stay unchanged and evaluation commutes by induction on length.

For [V.1.5](../../Double/01-transfer.tex#L155), simplicity is in the input and the **full** centralizer has order $120$ already from the $q=5$ hypothesis and reduction, independently of matrix recognition. The small-class bound gives at most $(120^2)!$ in arithmetic. Marks are bounded table and subgroup lists. Order, isomorphism and the three witness lists have the indicated finite tests with label transport. The ordinary argument on that fixed finite range thus gives the closed-instance proof. This uses no assertion of soundness or termination for a general word problem. The smaller-parameter input for later chapters, VI.14's order, preceded the reduction at eleven and both presentation bounds.

## 7. Independent path check and replay record

The [retained integer search](../../HighRank/balance/janko_one.py) enumerates three unknown character values in a box. I instead enumerated ten nonnegative local multiplicities. This removes all auxiliary residue filters on those three unknowns. Use local types $1,3_a,3_b,4,5$ in the order of VI.14, with values $(D,i,j,l+mX)$ at the four indicated classes. For a prescribed $(d,t_0,h,w,u)$, write $n_i$ for total multiplicities on the two eigenspaces of $t$ and $\delta_i$ for positive minus negative multiplicities. The virtual difference on $L$ has values $(t_0,t_0,h,w+uX)$, since $t$ times an involution in $L$ is an involution in $G$. Orthogonality gives

$$
 60\delta_i=Dt_0+15it_0+20jh+12T(w,u;l,m),\qquad
 T(a,b;c,e)=2ac-ae-bc+3be.
$$

For $S=n_{3_a}+n_{3_b}$, the total values at identity and an involution give $n_1-S+n_5=t_0$ and $S+n_4+n_5=(d-t_0)/4=L_0$. Thus $0\le S\le L_0$, $0\le n_{3_a}\le S$, $0\le n_4\le L_0-S$ exhaust the possible totals. Require $(n_i\pm\delta_i)/2$ integral and nonnegative, and use the norm inequality of VI.14 on the resulting row. This gives exactly the nine restriction vectors. Path recursion is now componentwise subtraction of multiplicities. In every surviving word the seventh edge restricts to $3_a^++4^-$ or $3_b^++4^-$.

To replay this independent calculation, save the following JavaScript block alone and run it with Node.js. The eight input prescriptions combine the indistinguishable ordinary rows before the search. Label $5$ is repeated three times in the permutation input. The two negative controls change the order-six trace of the positive-trace row of degree $76$ and add a positive trivial constituent to label $1$. The first has no allowed restriction and the second no surviving path. The largest $L_0$ is $34$. The local entries are bounded by $5$, with at most ten multiplicities each below $80$ in the ordinary enumeration. Even the resulting loose bounds in the norm calculation are below $2^{53}$ and all integer divisions are tested for divisibility first.

~~~js
const type=[[1,1,1,1,0],[3,-1,0,0,-1],[3,-1,0,1,1],[4,0,1,-1,0],[5,1,-1,0,0]]
const prescribed=[[1,1,1,1,0],[56,0,0,0,0],[76,4,1,-1,0],[76,-4,-1,1,0],[120,0,0,0,0],[133,5,-1,0,0],[133,-3,0,0,1],[133,-3,0,-1,-1]]
const degree = v=>v.reduce((n,x,i)=>n+x*type[i%5][0],0)
const chi=(v,j)=>v.reduce((n,x,i)=>n+x*type[i%5][j],0)
const diff=(v,j)=>v.reduce((n,x,i)=>n+x*type[i%5][j]*(i<5?1:-1),0)
const row=v=>[degree(v),diff(v,0),diff(v,2),diff(v,3),diff(v,4),chi(v,2),chi(v,3),chi(v,4)]
const T=(a,b,c=a,e=b)=>2*a*c-a*e-b*c+3*b*e
const rep=(d,p)=>(d+(p-1)/2)%p-(p-1)/2
function restrictions([d,t,h,w,u]){
 const numer=type.map(([D,i,j,l,m])=>D*t+15*i*t+20*j*h+12*T(w,u,l,m))
 if(numer.some(x=>x%60!==0)||(d-t)%4!==0)return []
 const delta=numer.map(x=>x/60)
 let out=[],L=(d-t)/4
 for(let S=0;S<=L;S++)for(let j=0;j<=S;j++)for(let f=0;f<=L-S;f++){
   const g=L-S-f, n=[t+S-g,j,S-j,f,g]
   const twice=[1,-1].flatMap(s=>n.map((x,i)=>x+s*delta[i]))
   if(twice.some(x=>x<0||x%2!==0))continue
   const v=twice.map(x=>x/2)
   const z=chi(v,2),a=chi(v,3),b=chi(v,4)
   const budget=d*d+1463*t*t+29260*h*h+17556*T(w,u)+25080*rep(d,7)**2+15960*rep(d,11)**2
   if(budget+5852*(z*z+T(a,b))<=175560)out.push(v)
 }
 return out.sort((x,y)=>chi(x,4)-chi(y,4))
}
const vs=prescribed.flatMap(restrictions)
function permute(v){
 if(v.length===0)return [[]]
 return Array.from(new Set(v)).flatMap(x=>permute(v.filter((_,i)=>i!==v.indexOf(x))).map(rest=>[x,...rest]))
}
function evaluate(vs){
 let trials=0,good=[]
 for(const a of permute([3,4,5,5,5])) for(const b of permute([1,2,6,7,8])){
  const labels=[0,...a.flatMap((j,i)=>[j,b[i]])], edges=[vs[0]]
  trials++
  for(const j of labels.slice(1,10)){
   const v=vs[j].map((x,i)=>x-edges.at(-1)[i])
   if(v.some(x=>x<0)||degree(v)<7)break
   edges.push(v)
  }
  if(edges.length===10 && edges[9].every((x,i)=>x===vs[labels[10]][i]))
   good.push([labels.join(''),edges.map(degree),row(edges[6]),edges[6]])
 }
 return [trials,good]
}
const [trials,good]=evaluate(vs)
const badRows=restrictions([76,4,-1,-1,0])
const altered=vs.map(v=>v.slice())
altered[1][0]++
const badPaths=evaluate(altered)[1]
console.log(JSON.stringify(vs.map(row)))
console.log(trials,good.length)
for(const [labels,degrees,edge,weights] of good)
 console.log(labels,degrees.join(','),edge.join(','),weights.join(','))
console.log("negative controls",badRows.length,badPaths.length)
~~~

The output lists the vectors, number of trials and survivors, then path labels, edge degrees, seventh edge vector and seventh edge multiplicities in the two local lists.

~~~text
[[1,1,1,1,0,1,1,0],[56,0,0,0,0,2,0,-2],[56,0,0,0,0,2,2,2],[76,4,1,-1,0,1,1,0],[76,-4,-1,1,0,1,1,0],[120,0,0,0,0,0,0,0],[133,5,-1,0,0,1,-2,0],[133,-3,0,0,1,-2,0,-1],[133,-3,0,-1,-1,-2,1,1]]
2400 6
03657524851 1,75,58,62,71,49,7,69,64,56 7,-1,-1,2,1,1,0,1 0,0,1,0,0,0,0,0,1,0
03658514752 1,75,58,62,71,49,7,69,64,56 7,-1,-1,1,-1,1,-1,-1 0,1,0,0,0,0,0,0,1,0
05736524851 1,119,14,62,71,49,7,69,64,56 7,-1,-1,2,1,1,0,1 0,0,1,0,0,0,0,0,1,0
05836514752 1,119,14,62,71,49,7,69,64,56 7,-1,-1,1,-1,1,-1,-1 0,1,0,0,0,0,0,0,1,0
05756324851 1,119,14,106,27,49,7,69,64,56 7,-1,-1,2,1,1,0,1 0,0,1,0,0,0,0,0,1,0
05856314752 1,119,14,106,27,49,7,69,64,56 7,-1,-1,1,-1,1,-1,-1 0,1,0,0,0,0,0,0,1,0
negative controls 0 0
~~~

### Replays of the integrated input

From [Abelian](../../Abelian/README.md), with CPython 3.12.16 and Node.js 24.24.0, I used

~~~text
python -B -X utf8 ../HighRank/balance/janko_one.py
python -B -X utf8 seven.py ../Shared/catalogue_data/words.json
node ../HighRank/transfer/cosets.mjs ../Shared/catalogue_data/words.json 5
~~~

The [signed data](../../Shared/catalogue_data/words.json) at the integrated commit and the historical `research/cfsg-mm0/catalogue/words.json` at `31167aac21883919ecc7704c963f2bea4633ff94` have the same Git blob `8dc145b265aa4067c1d2eb3750293a5c09ed4f3b` as specified in [V.11](../../Double/11-mcl-words.tex#L10). I compared the historical blob identifier separately. The [matrix verifier](../../Abelian/seven.py) also checks the file's SHA-256 `49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198`.

Both Python outputs matched the preserved logs after CRLF to LF normalization. The counts below include the final LF.

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| [Integer search](../../Abelian/janko-one.txt) | 1193 | `0f51169b74133630281272f72012483a5f8b211a7a61d536144e7f44e8ccd909` |
| [Matrix closure](../../Abelian/seven.txt) | 166 | `af5bdf161fad7d4844315e5df4ada78f7c9d921be7d6931fca11fa6b81b23df1` |

These runs include the embedded invalid product, zero denominator, altered coordinate and altered trace tests, and rejections of a changed relation, alternative generator, two incorrect centralizer positions and a too-small closure bound. The [coset verifier](../../HighRank/transfer/cosets.mjs) returned the following row, whose last entry is the live count.

~~~text
5 J1 3 1 50 25866 8620 25546 25080
~~~

This record checks the arithmetic calculations and the presentation upper bound separately from the proof of existence of the witness lists.
