# Excluding the partner with free action

The last count in the noncoherence argument needs only **one element of the induced lattice**, the induced regular character with its principal summand removed before induction. This gives a bound $e/(h-1)$ directly. The bound suffices with room to spare. It avoids an analysis of the inverse of the Dade map.

The precise application is the [free-action case, lines 561–569][target] in the proof of noncoherence. The character identity used below is isolated in §2 so that a proof of that identity can be checked separately. The statement here is conditional on the specified local structure and the identity.

## 1. The two local groups

Write $X^\#=X\setminus\{1\}$. In a group $G$ of odd order take subgroups
$$
 M=K\rtimes A,\qquad N=(H\rtimes E)\rtimes B,\qquad
 e=|A|,\quad p=|B|,\quad h=|K|,\quad u=|E|.
$$
In the application $K=M'$, $H$ is the Hall core of $N$, $A=W_1$, $B=W_2$ and the factors switch roles in the configuration for $N$. Assume the following.

* $A,B$ are nontrivial cyclic groups, $K$ is solvable, $(e,h)=1$, and $C_K(a)=B\le K'$ for $a\in A^\#$.
* $H$ is a Hall subgroup of **$G$**. It is normal in $N$, $A\le H$, and $H\cap H^g=1$ for $g\notin N$.
* $HE$ is solvable, $E\ne1$, $B$ normalizes $E$, $(|HE|,p)=1$, and $C_{HE}(b)=A$ for $b\in B^\#$. The partner has free action, meaning $C_H(x)=1$ for every $x\in E^\#$.

In particular $A$ and $B$ commute and $A\cap B=1$. The counting argument works for composite $p$ too. The character calculation furnishing the identity will use primality.

**Size bounds.** We have
$$
 h\ge p(2e+1),\qquad u\ge 2p+1\ge7.                     \tag{1}
$$
Indeed $K/K'$ is nontrivial by solvability and $B\le K'$. Every $a\in A^\#$ acts freely on its nonidentity elements. To see this, an $a$-invariant coset of $K'$ contains an $a$-fixed representative by coprime lifting. This representative belongs to $B\le K'$. Thus $e$ divides $|K/K'|-1$, a positive even integer, so that $2e$ divides it. Also $C_E(b)=1$ for $b\in B^\#$, giving the second inequality by the same orbit count.

Here is the lifting argument used in this paper. For a solvable group $L$ and a cyclic operator $t$ of order $s$ coprime to $|L|$, every $yt\in Lt$ of order $s$ is $L$-conjugate to $t$. Take a nontrivial elementary abelian characteristic subgroup $V$ in the last nontrivial derived term, for instance all elements killed by a fixed prime divisor of that term. After using the assertion modulo $V$ we have $y\in V$. Now $(1+t+\cdots+t^{s-1})y=0$ in additive notation, and $y\in(t-1)V$ since $s$ is invertible on $V$ and $s-(1+\cdots+t^{s-1})$ is divisible by $t-1$. This conjugates away $y$. The case $L=1$ starts the induction. If $xL$ is fixed in an overgroup with $t$-stable normal subgroup $L$, apply this result to $x^{-1}tx\in Lt$ in the semidirect product. It gives a representative $xv$ commuting with $t$. For (1) take $L=K'$.

A nonprincipal linear character $\gamma$ of $K/K'$ has free orbit under $A$. Indeed $a-1$ on the quotient is injective and hence onto for $a\in A^\#$, so that an $a$-fixed linear character is trivial. Such $\gamma$ exists by taking a cyclic quotient of prime order. Put $\zeta=\operatorname{Ind}_K^M\gamma$. Restriction to $K$ gives its $e$ distinct conjugates. Reciprocity gives $\langle\zeta,\zeta\rangle_M=1$ and $\zeta(1)=e$.

## 2. The exact character input

Let $\Lambda$ be the integer span of $\operatorname{Ind}_K^M\theta$ for $\theta\in\operatorname{Irr}(K)\setminus\{1_K\}$. A candidate coherent map $\nu$ is an additive isometry of $\Lambda$ into the virtual characters of $G$ agreeing on degree-zero elements with the specified Dade map $\tau$.

Let $\Delta$ be the union of the Dade packets over $K^\#$, with all conjugates in $G$ included. The Dade map copies each class value to its packet. It is an isometry on supported class functions. In particular
$$
 \frac{|\Delta|}{|G|}=\|\tau(1_{K^\#})\|_G^2
 =\|1_{K^\#}\|_M^2=\frac{h-1}{he}<\frac1e .             \tag{2}
$$
Here $1_{K^\#}$ is an indicator function. This step uses the Dade isometry on the full space of supported functions. It makes no assertion that the indicator is in $\Lambda$.

The additional input is the **principal column identity** for the mixed cyclic array. Write $\eta_{ij}$ for the signed irreducibles indexed by the characters of $A,B$, with $0$ denoting the principal index, $\eta_{00}=1_G$ and power changes acting on the indices. Set $C_0=\sum_i\eta_{i0}$. We need
$$
             \nu\zeta(g)=C_0(g)\qquad(g\notin\Delta).                 \tag{3}
$$
It suffices to have $\tau(\operatorname{Ind}_K^M1_K-\zeta)=C_0-\nu\zeta$. The argument of $\tau$ is supported on $K^\#$, and $\operatorname{Ind}_K^M1_K$ itself lies outside the indicated family. Thus (3) needs a separate character argument.

If $(|g|,e)=1$, then $C_0(g)$ is an odd rational integer. In a common cyclotomic field of conductor a multiple of $|G|$, a power change of exponent $a$ sends $\eta_{i0}(g)$ to $\eta_{ai,0}(g)$. The sum is fixed, hence rational. Each summand is itself rational here. For any $a$ choose a unit congruent to $a$ modulo $e$ and to $1$ modulo $|g|$, using the Chinese remainder theorem and choosing units at the remaining primes. That change fixes values at $g$ and has the same effect on the index. These rational cyclotomic integers are integers by the integral power basis. The indices $i,-i$ are distinct for $i\ne0$ and contribute equal values, while the principal term contributes $1$.

## 3. A single norm computation

Let $r_K$ denote the regular character and take
$$
                R=\operatorname{Ind}_K^M(r_K-1_K)\in\Lambda.
$$
Since $K$ is normal, $R$ has value $e(h-1)$ at $1$, value $-e$ on $K^\#$ and value $0$ elsewhere. Consequently
$$
 \|R\|_M^2=\frac{e^2(h-1)^2+e^2(h-1)}{eh}=e(h-1).
$$
Now $R-(h-1)\zeta$ has degree zero and belongs to $\Lambda$. Its image is supported on $\Delta$ by coherence. Hence $\nu R=(h-1)C_0$ off $\Delta$, by (3). For
$$
               S=\{g\in G\setminus\Delta:(|g|,e)=1\}
$$
every value of $\nu R$ on $S$ is an integer of absolute value at least $h-1$. Therefore
$$
          \frac{|S|}{|G|}\le \frac{\|\nu R\|_G^2}{(h-1)^2}
               =\frac{e}{h-1}<\frac1{2p},                            \tag{4}
$$
where (1) gives $h-1\ge 2ep+p-1>2ep$.

All positivity in (4) is rational. In $\mathbb Q[X]/(X^l-1)$ isolate the primitive cyclotomic factor by the idempotent $P$ that is $1$ on $\Phi_l$ and $0$ on the other factors. The involution $X\mapsto X^{-1}$ fixes $P$. For a representative $v$ of a field element define its mean square as the constant coefficient of $(Pv)\overline{(Pv)}$ divided by the constant coefficient of $P$. The numerator is a sum of squares of rational coefficients. The denominator is positive by $P=P\bar P\ne0$. The underlying linear functional on $v\bar v$ fixes rationals. Applying it to the character inner product, whose value is the integer $e(h-1)$, proves (4) exactly.

## 4. The opposite count

Let $D=\{g\in G:(|g|,e)>1\}$. Every element of $D$ is conjugate into $H^\#$ or $A^\# B^\#$. Indeed choose a prime $r$ dividing both orders and take a power of $g$ of order $r$. As $A\le H$ and $H$ is Hall in $G$, a Sylow $r$-subgroup of $H$ is Sylow in $G$. Conjugate the power into $H$. The element $g$ then centralizes a nonidentity element of $H$, forcing $g\in N$ by trivial intersections.

* If $g\in HE\setminus H$, write $g=yx$ with $1\ne x\in E$, $y\in H$. The $H$-conjugacy orbit of $x$ has size $|H|$ by freeness, filling $Hx$. This would give $g$ order prime to $e$ since $(|E|,|H|)=1$.
* If $g\notin HE$, write its projection to $B$ as $b\ne1$. In $\langle g\rangle$ split off the part supported on the primes of $|B|$. This part still projects to $b$ and has order $|b|$ since $(|HE|,p)=1$. It is conjugate to $b$ by $HE$, by coprime lifting with $L=HE$. The residual part commutes with $b$ and belongs to $HE$, hence to $A$. It is nonidentity since $r\mid |g|$ and $r\nmid p$.

There are at most $[G:N]$ conjugates of $H^\#$ and at most $[G:AB]$ conjugates of $A^\# B^\#$, by their respective normalizers. The union bound gives
$$
 \frac{|D|}{|G|}\le\frac1{up}+\frac{(e-1)(p-1)}{ep}.
$$
We need no disjointness between these two unions, or between $D$ and $\Delta$. By (2),
$$
 \frac{|S|}{|G|}\ge 1-\frac{|\Delta|}{|G|}-\frac{|D|}{|G|}
    > \frac{1-1/e-1/u}{p}
    \ge\frac{11}{21p}>\frac1{2p}.
$$
This contradicts (4). The endpoint excludes every coherent map for which (3) has been derived.

## 5. Scope and arithmetic

The inputs on $N$ come from [the free partner construction][partner]. The Hall property in $G$ there uses the identification of the partner's Hall and sigma cores. Trivial intersection descends from the punctured Fitting subgroup, since $H$ is normal in $N$ and contained in the Fitting subgroup. The role of a free partner is precisely to put all of $Hx$ in one conjugacy orbit. The mixed-set count itself only needs its evident normalizer.

With a group table and character tables fixed, all powers, cosets, characters used in $R$, conjugate unions, and subsets in the proof are finite lists. For the lifting induction one can take a smallest failure among the invariant subquotients of the given group with the induced operator, retaining the original cyclic acting group even if its action acquires a kernel. The predicate tests elements, orders and conjugators on those tables. Closure under the further invariant quotient is by inverse image. Finite sums, products and polynomial divisions use induction on existence of a list of the first $j$ entries and the partial result, with bounded checks after arithmetic traces are included. Inequalities between fractions are checked after multiplying by positive denominators. These operations use existential induction. The existence of the character tables, the local pair, the Dade map and (3) are separate premises of this paper.

For comparison see the [source's abelianization bound][size], [cover by two conjugate unions][cover], [principal-column evaluation][column] and [inverse norm estimate][inverse]. The direct estimate (4) replaces the last step for this particular contradiction. It does not entail every intermediate bound in the source.

[target]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L561-L569
[partner]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeThreeFiveFrobeniusPartnerContradiction.lean#L84-L151
[size]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/TypeIIIVCoreAbelianizationBound.lean#L115-L176
[cover]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/PartnerKernelPrimeOverlapCover.lean#L267-L305
[column]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CoherentReferenceImageOddNonzeroOffCore.lean#L88-L112
[inverse]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CoprimeValueBoundInverseDadeNorm.lean#L163-L228
