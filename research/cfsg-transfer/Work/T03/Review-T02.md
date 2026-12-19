# Independent review of T02, fusion and ordered pairs

I checked [04-fusion.tex](../T02/04-fusion.tex) and [05-orbit.tex](../T02/05-orbit.tex), including the [subfield](../T02/02-subfield.tex) and [normalizer](../T02/03-normalizers.tex) arguments used there, and the statements cited below. The chapter hashes at review were

~~~text
81906b81324d9bbe607c9e01e51f63dc5d536a2aec048b160de0aee914067d82  04-fusion.tex
1982b67b4a27337916a023dde3e1966a47277a466eca910e23e5d5f753e39fbb  05-orbit.tex
~~~

**Conclusion.** The two arguments establish the claimed field-image exclusion on the displayed inputs. I found no gap. The ordered-pair obstruction is independent of the T03 arithmetic and of existence or identification of the T04 model. This is a review of the implications in the indicated chapters. I used the split torus result of [01-torus.tex](../T02/01-torus.tex) and did not independently audit that entire chapter.

## Fusion before the orbit calculation

1. The minimal choice is among sections of the original marked table with a nontrivial actual field image at a power of three. This is a bounded property. In [T01, `t01:descent`](../T01/01-rotation.tex), the centralizer $D=C_G(B)$ is divided by its central subgroup $B$ of prime order $b$. For composite $f$, the resulting simple $K$ really is a section of smaller order with the full projective factor at $q_0=3^{f/b}$. The intersection of $K$ with the residual field group vanishes by minimality. The trivial-field order and action results apply to $K$ at $q_0\ge27$. The cube bound also follows from [T01, `t01:cubes`](../T01/05-law.tex) if the group law is available, without any exponent determination. In `t02:composite` the shorter alternate derivation works because a commutator outside $Z_0$ would force its first input into $M_0$, where all commutators lie in $Z_0$.
2. For $3\mid g$ one must retain the factor $(g/3)_3$ in $D/B$ when bounding elementary abelian subgroups. The inequality $q_0^2(f/3)<q$ applies at every composite degree here. At $f=3$ the normal-eight row would force $b=7$, so the second row of `t02:small` applies. The quotient has three-part 27 and contains a cyclic nine, ruling out an elementary abelian subgroup of order 27. The larger three-part 81 of $D$ alone would be insufficient. In both cases if a conjugate $B^h\le U$, it lies in $M$, hence commutes with $X$. Its nonidentity elements centralize a Sylow eight, whereas $C_G(x)$ has two-part two for $x\in X^\#$. Thus $X\cap B^h=1$ and the quotient contains the forbidden elementary abelian subgroup.
3. In `t02:sylow` the fixed-point bound for an element projecting to order three is an upper bound obtained by multiplying the two layer counts. The use of the trace kernel in `t02:semilinear` allows the field map itself to have order divisible by three. The existence of a fixed basis follows from distinct Frobenius exponents of degree below $q$, so division by the order of the field subgroup is unnecessary. In the case $U=M$, the displacement count for a moved $X_1$ uses normality of $X_1$ and commutativity of $X_1$ to land in $C_M(y)$. In the other case any elementary abelian subgroup projecting nontrivially has size at most $3q^{2/3}<q^2$. In each case $M$ is characteristic in the proposed Sylow group $S$, so the normalizer condition applies in $G$.
4. The projection of each returning power of a generator of $\Gamma_3$ has its full order by step 2. The conjugacy assertion in `t02:semilinear` applies to the coset of its **actual projection**, since the full order is known. Two such conjugate elements in the cyclic $\Gamma_3$ generate the same subgroup. Its normalizer centralizes it by matching Sylow eights inside its centralizer and using [`t01:common`](../T01/01-rotation.tex#L53-L59). Thus the projection of a conjugate of $\sigma^i$ in $S$ is exactly $\sigma^i$. On a cycle of cosets the factors telescope in the abelian target. The transferred value $\sigma^{[G:S]}$ is nonidentity, a contradiction. This step establishes $3\nmid g$ before using [`t01:outside`](../T01/02-characteristic.tex#L196-L202). Its exceptional pair $(27,3)$ has therefore already been dealt with.
5. For $a\in M^\#$ the proof first obtains $P_a=C_U(a)$ Sylow in $C=C_G(a)$. Indeed $\Omega(P_a)=M$ and the normalizer of $P_a$ inside $C$ lies in $N_C(M)$, where $P_a$ is Sylow. The comparison with an element of $X$ in the even case takes place only to prove $O_{3'}(O(C))=1$. The placement of $M$ is then proved back in the original $C$. In that comparison $C_J(t)=X\rtimes D_x$ for $J=O(C_G(x))$ by [I.2.19](../../OddOrder/02-solvable.tex#L941). The faithful $D_x$-action and the coprime normal subgroup imply $C_{R_*}(t)=1$. Inversion on $R_*$ forces the action of each $z\in Z$ to equal its inverse, hence to be trivial. Now $R_*$ lies in $N_G(Z)=N$ and mutual normalization with $M$ gives triviality. For odd $C$ a plane in $X$ suffices by [I.2.16](../../OddOrder/02-solvable.tex#L748). In either case [I.2.9](../../OddOrder/02-solvable.tex#L362) and [I.4.4](../../OddOrder/04-uniqueness.tex#L241) apply to the soluble odd $J$, $Q=O_3(J)$ and the abelian $M$ normalized by $Q\le P_a\le U$. In particular the inverse image of the indicated three-core is $Q$, since its kernel $C_J(Q)$ is a three-group in $Q$. This justifies the characteristic-subgroup conclusion.
6. With $N=N_G(M)=N_G(U)$ and $U$ normal Sylow in $N$, a common element of order three in two conjugates of $U$ puts both corresponding copies of $M$ in $N$. Both then lie in $U$ and agree by $\Omega(U)=M$. Thus $U$ acts freely away from its base point. The index is $1+jq^3=r(q+1)/q^2$. From $q^2\mid r$ one obtains $j\equiv1\bmod(q+1)$. Squaring the single degree $gr(q-1)/q^2$ and using the strict ordinary degree bound gives $gr(q-1)<q^5(q+1)$, so $0<j<q$ for $g\ge3$. Hence $j=1$. The chosen $s$ centralizes the pure field group because it is the prime-field interchange. The order of $T\rtimes\Gamma$ now matches the ordered pair stabilizer. No larger group is silently assumed to act as scalars.

## The commuting matrix

The transported matrix unit is well defined because the ordered-pair stabilizer acts by the same scalar on the two lines. The interchange has square one and interchanges the chosen basis vectors exactly. Thus reversed coefficients are reciprocal, yielding $q^3$ on the diagonal of $A^2$. An arbitrary commuting matrix is determined by its two entries on representatives of the diagonal and off-diagonal orbits. As $I,A$ are independent this gives $A^2=q^3 I+cA$ without an irreducible splitting theorem. The group $U$ makes the first row and column one off the diagonal, since $\theta(U)=1$. The group $V$ has trivial phase on both base vectors and its conjugation action on $U^\#$ is free, giving $c/n\in\mathbf Z[\zeta]$.

By [I.3.11](../../OddOrder/03-characters.tex#L747) the prime cyclotomic polynomial is the minimum polynomial. Its value at one is $\ell$, so the residue sends $c$ to $q^3-1=-2$, nonzero as $\ell\ne2,3$. The two-dimensional cyclic span argument can be iterated on successive quotients. On every two-dimensional span the matrix has trace $c$. If all spans had dimension two, trace additivity would contradict $\operatorname{tr}A=0$. A one-dimensional span therefore supplies a root in the same field. Repetition of the root would give a square-zero shift, also contradicting the trace. The two eigenspace dimensions $x,y$ are both positive since $A$ is nonscalar. Trace and product give

$$
 c^2=3^{3f}\frac{(y-x)^2}{xy},\qquad c^2/n^2\in\mathbf Z .
$$

Dividing the dimensions by their gcd forces the smaller reduced dimension to be one, since their product is a power of three and they differ. Hence $y=3^j x$, $1\le j\le3f$. The divisibility $n\mid 3^j-1$ implies $f\mid j$ from $3^{f-1}-1<n$. The case $j=f$ gives $c^2\equiv1\bmod\ell$ in conflict with $4$, the case $j=2f$ violates $1+3^j\mid q^3+1$, and $j=3f$ gives a one-dimensional invariant space. Perfectness would make it pointwise fixed, contrary to the nontrivial stabilizer phase and transitivity. Finally [VI.11, `a11:field`](../../Abelian/11-columns.tex#L37-L43) gives $g\mid r$. Together with $r=q^2(q^2-q+1)$ and $3\nmid g$ this places each chosen prime in $q^2-q+1$, exactly the hypothesis on $\ell$.

**Additional arithmetic check.** Every cyclotomic substitution sends $c$ to $c$ or $-c$, since $c^2$ is rational. Each substitution reduces to the same $-2$ as $c$ in the residue field. Thus the negative sign is impossible for $\ell>3$. The common fixed-field assertion of I.3.11 shows $c$ is rational and therefore an integer. The formula $c^2=3^{3f-j}(3^j-1)^2$ then requires $3f-j$ even. This independently excludes $j=2f$ for odd $f$. The manuscript's divisibility argument already suffices.

All products, fixed subgroups, transfers and matrices here are on finite lists. The descending marking is tested over at most the section list from [VI.1](../../Abelian/01-reduction.tex), with coset maps via inverse images. The polynomial computations use $\ell-1$ rational coordinates and at most $q^3+1$ quotient steps. The proof requires neither an oracle for minimal counterexamples nor an assumption that a program works at arbitrary sizes.

## Replay

I read [the finite test](../T02/check.py) and ran `python -B -X utf8 check.py` from T02 with CPython 3.12.16. The output was

~~~text
fixed quotients 168/7/6 1512/63/18
outer elements of order three 168 each centralizer 18
q=27 additive kernel=image 9 fixed 27 fixed killed 9 twisted lifts 729
orbital square coefficients 7 (two bases) and 0 (prime two)
odd f from 3 through 101, tested field-prime pairs 6
T02 checks passed, including invalid inputs
~~~

The orbital examples test transport and change of basis in actions outside the obstruction hypotheses. In particular the prime-two example is outside the residue argument. The six arithmetic pairs are illustrative. The preceding proof is uniform in the odd degree.
