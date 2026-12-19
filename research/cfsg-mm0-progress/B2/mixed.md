# Ruling out a mixed regular subgroup when $D$ acts freely on its odd part

Continue [root.md](root.md), in particular
$$
G_a=H=Q\rtimes D,\qquad Q=S\times A,\qquad D=K\rtimes V.
$$
Here $S$ is a 2-group, $A$ is odd nilpotent, and $K$ is cyclic of order $k=q-1\ge3$ acting freely on $Q\setminus\{1\}$. Assume that every nonidentity member of $D$ fixes only the identity of $A$. We prove $A=1$.

We give two ordinary-character arguments. For $V\ne1$, the key is to compute the trace of a matrix commuting with a monomial action, then use a central class sum congruence. This avoids proving the full coherence theorem of Feit and Sibley used in [Peterfalvi, Part II, Chapter VI and Appendix XII](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=54). For $V=1$, we give the smaller interpolation argument needed in this Zassenhaus case, related to [Feit's theorem](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-4/issue-2/On-a-class-of-doubly-transitive-permutation-groups/10.1215/ijm/1255455862.pdf). We use ordinary character algebra as in [v2 §§4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

Assume $A\ne1$ throughout the argument. Put $M=|Q|$, so $|\Omega|=M+1$. Each $1\ne x\in Q$ fixes exactly one point, namely $a$. Thus $C_G(x)\le H$ and any conjugator between nonidentity members of $Q$ lies in $H$. The free action gives $|D|\mid |A|-1$. As $D$ is odd, $M$ is coprime to $|D|$ and therefore to $c=[G:Q]=(M+1)|D|$.

## 1. A central class congruence

Take $Z=Z(A)\ne1$, normal in $H$ and central in $Q$. For every $z\in Z\setminus\{1\}$ we have $C_G(z)=Q$, by freeness of the $D$-action and the preceding observations. Suppose $\chi$ is an irreducible character of $G$ of degree $d$ and that its value $\alpha$ is constant on $Z\setminus\{1\}$. Then
$$
\alpha\equiv d\pmod M .
\tag{1}
$$
To see integrality of $\alpha$, take an element of prime order $r$ in $Z$. Averaging over its cyclic group, $(d+(r-1)\alpha)/r$ is the integer dimension of the fixed subspace. Thus $\alpha$ is rational and is an integer since it is a sum of roots of unity.

Fix such $z$ and write $\mathcal C$ for its $G$-class. The class is disjoint from its inverse, since an inverting element would lie in $H$ and its action on $Z$ factors through the odd group $D$. The class sums of $\mathcal C$ and $\mathcal C^{-1}$ act by the same scalar $c\alpha/d$ by centrality and trace. Consequently
$$
\sum_{x,y\in\mathcal C}\chi(xy)
=\sum_{x\in\mathcal C,\ y\in\mathcal C^{-1}}\chi(xy).
$$
Call a pair internal if both its entries belong to $Z$. In either sum $Q$ acts freely by simultaneous conjugation on all other pairs. Indeed if $1\ne w\in Q$ centralizes both entries, both are in $C_G(w)\le H$. A member of either class lying in $H$ has order $r\mid |A|$ prime to $|D|$, so lies in $Q$. Its conjugator from $z$ or $z^{-1}$ belongs to $H$, whence the member belongs to $Z$. Also $Q$ fixes the internal pairs. Hence the contributions from the other pairs are multiples of $M$ in the ring of algebraic integers.

Let $b$ be the number of internal pairs with nonidentity product on the left minus the corresponding number on the right. Identity products occur only on the right and there are $c$ of them in the full sum. For the internal pairs their number is $c$ modulo $M$ by the same free action. The difference of the sums therefore gives
$$
b\alpha-cd\equiv0\pmod M .
$$
All displayed quantities are integers, so the congruence is an ordinary integer congruence, using that a rational algebraic integer is integral. For the principal character the same identity gives $b\equiv c\bmod M$. Since $c$ is coprime to $M$, this proves (1).

In particular no nonprincipal irreducible character of degree $d\le M/2$ can be constant on $Z\setminus\{1\}$. Indeed averaging over the subgroup of order $r$ gives $-d/(r-1)\le\alpha\le d$. As $r$ is odd, $0\le d-\alpha< M$. By (1) equality $\alpha=d$ follows, so a nonidentity element lies in the representation kernel. This contradicts simplicity.

## 2. The case $V\ne1$

Since $V$ is odd and solvable, take a nonprincipal linear character of prime order $p$ on $V$, and inflate to $\lambda$ on $H$ via $H/QK$. Thus $\lambda^t=\lambda$ on $D$. We have $p\nmid M$.

Consider the induced representation $R=\mathrm{Ind}_H^G\lambda$ of degree $M+1$ with one coordinate per point of $\Omega$. Use representatives $g_a=1$ and $g_{x b}=x t$ for $x\in Q$. In the coordinate basis it acts by
$$
R(g)e_i=\omega(g,i)e_{g i},\qquad
\omega(g,i)=\lambda(g_{g i}^{-1}g g_i).
$$
The phases are $p$-th roots of unity. In particular $Q$ acts with all phases one, regularly on the coordinates indexed by its elements and fixing $a$.

The space of matrices commuting with this representation has dimension two. For such a matrix $B$ the condition is
$$
B_{g i,g j}=\omega(g,i)\omega(g,j)^{-1} B_{ij}.
$$
The diagonal is constant and all off-diagonal entries are determined by $B_{ab}$ by double transitivity. Taking $B_{ab}=1$ and diagonal zero gives a well-defined matrix by the phase multiplication rule, since on the stabilizer $D$ the phases at $a,b$ are $\lambda(d)$ and $\lambda(d^t)$ and agree. The element $t$ interchanges these two coordinates with phases one, giving $B_{ba}=1$. Hence $B$ is Hermitian, all off-diagonal entries are $p$-th roots of unity, and the identity and $B$ span the commuting matrices.

It follows that $R$ is the sum of two different irreducible representations, of characters $\chi_1,\chi_2$ and degrees $d_1,d_2$, each with multiplicity one. Indeed the dimension of the commuting algebra is the sum of squared multiplicities, also obtained by averaging the trace on the endomorphism space. Neither is principal by reciprocity with $\lambda$. Write $\beta_1,\beta_2$ for the scalars by which $B$ acts on them. They are distinct since $B$ is not scalar. The diagonal of $B^2$ is $M$, so
$$
B^2=M I+hB,\qquad \beta_1+\beta_2=h,\qquad
d_1\beta_1+d_2\beta_2=0,
$$
where $h=(B^2)_{ab}$ lies in the field of $p$-th roots of unity. As $d_1+d_2=M+1$ is odd, $d_1\ne d_2$, and these two linear equations put both $\beta_i$ in that field.

Write $w(x)=B_{b,x b}$ for $1\ne x\in Q$. The block indexed by $Q$ is translation invariant. Hence for $z\in Z\setminus\{1\}$,
$$
\begin{aligned}
\chi_1(z)+\chi_2(z)&=1,\\
\beta_1\chi_1(z)+\beta_2\chi_2(z)&=\mathrm{tr}(R(z)B)=M w(z).
\end{aligned}
$$
Indeed the summand at $a$ vanishes and the summand indexed by $x b$ is $w(x^{-1}zx)=w(z)$. Thus both $\chi_i(z)$ lie in the field of $p$-th roots. But they are sums of roots of order dividing $|z|$, coprime to $p$. The cyclotomic automorphism fixing $p$-th roots and inverting $|z|$-th roots (by the Chinese remainder theorem) therefore gives $\chi_i(z)=\chi_i(z^{-1})$. Consequently $w(z)=w(z^{-1})=w(z)^{-1}$ by the Hermitian and translation properties of $B$. Since $p$ is odd, $w(z)=1$.

The displayed equations now imply that each $\chi_i$ is constant on $Z\setminus\{1\}$. The smaller degree is at most $M/2$, contradicting §1. This proves the assertion for $V\ne1$.

## 3. The case $V=1$

Here $D=K$ is cyclic of order $k=q-1$ and $H=Q\rtimes K$ acts with a free complement on $Q\setminus\{1\}$. We first establish an induction calculation, then bound the possible irreducible degrees.

### 3.1. Character lists

Each nonidentity member $x$ of $K$ fixes only the principal character among the irreducible characters of $Q$. Indeed it fixes no nonidentity conjugacy class of $Q$. Otherwise $xh$ would centralize a nonidentity member of $Q$ for some $h\in Q$. But every member of $xQ$ is conjugate to $x$ by $Q$, since its orbit under $Q$ has length $|Q|$. On the class-function space the class indicators and the irreducible characters are two bases permuted by $x$. Equal traces give equal fixed counts.

Choose one representative $\phi_i$ per $K$-orbit of nonprincipal irreducible characters of $Q$, set $d_i=\phi_i(1)$ and
$$
\eta_i=\mathrm{Ind}_Q^H\phi_i,\qquad
T_i=\mathrm{Ind}_H^G\eta_i .
$$
The $\eta_i$ restrict to their orbit sums on $Q$, hence are distinct irreducibles by reciprocity. Their degrees are $k d_i$, with
$$
\sum_i d_i^2=(M-1)/k .
\tag{2}
$$
Together with the $k$ linear characters of $H/Q$ they exhaust the irreducibles of $H$ by the sum of squared degrees. We label the list so that $\phi_1$ is a nonprincipal linear character of $S$ extended trivially on $A$.

For characters $\lambda,\mu$ of $K$ of degree one, let $\Theta_\lambda=\mathrm{Ind}_H^G\lambda$ using inflation. The double cosets $H,HtH$ give
$$
\begin{aligned}
\langle\Theta_\lambda,\Theta_\mu\rangle&=\delta_{\lambda\mu}+\delta_{\lambda,\mu^{-1}},\\
\langle T_i,\Theta_\lambda\rangle&=d_i,\\
\langle T_i,T_j\rangle&=\delta_{ij}+k d_i d_j .
\end{aligned}
\tag{3}
$$
For a direct check, the restriction of $\mathrm{Ind}_H^G\gamma$ to $H$ consists of the piece at $a$, affording $\gamma$, and the piece on the other points, induced from the representation of $D$ at $b$ with character $\gamma^t|_D$. Apply reciprocity, using inversion by $t$ on $D=K$ and $\eta_i|_K=d_i$ times the regular character of $K$. In particular nonprincipal $\Theta_\lambda$ are irreducible, while $\Theta_1$ is principal plus one irreducible. These account for every irreducible with a $Q$-fixed vector since $\mathrm{Ind}_Q^G 1=\sum_\lambda\Theta_\lambda$.

For $i>1$ define $v_i=T_i-d_i T_1$. These degree-zero virtual characters have
$$
\langle v_i,v_j\rangle=\delta_{ij}+d_i d_j\qquad(i,j>1).
\tag{4}
$$
Each is orthogonal to every constituent of every $\Theta_\lambda$ by (3), since also $T_i$ have zero principal multiplicity.

### 3.2. Extending a common list of constituents

We will construct distinct irreducible characters $\xi_i$ of $G$ and a common sign $\varepsilon$ such that
$$
v_i=\varepsilon(\xi_i-d_i\xi_1)\quad(i>1),\qquad
\xi_i(1)=d_i b,\quad b=\xi_1(1).
\tag{5}
$$
Begin with all $d_i=1$. Each $v_i$ in this range has squared norm two and degree zero, hence is the difference of two distinct irreducibles of equal degree. By (4) each pair shares exactly one irreducible with the same sign. A common one with the same sign occurs throughout. Indeed if two share the positive term and have different negative terms, a third must share the positive term since otherwise it must have both different negative terms. The negative case is identical. The counts below ensure at least three indices of degree one. This establishes (5) for them.

Suppose the formula holds for an index set $I$ including $1$ and put $B=\sum_{j\in I}d_j^2$. We may add any new index $i$ satisfying
$$
B>2d_i.
\tag{6}
$$
To prove this write $a_j=\langle v_i,\varepsilon\xi_j\rangle$ for $j\in I$. By (4) and (5) we have $a_1=h-d_i$ and $a_j=h d_j$ for $j\in I\setminus\{1\}$ with an integer $h$. The squared norm already used is
$$
d_i^2-2h d_i+B h^2\le d_i^2+1 .
$$
If $h\ne0$, the integer $B h^2-2h d_i$ is positive by (6), so equals one. The listed terms then exhaust the norm, impossible since their total degree is $\varepsilon b(hB-d_i)\ne0$. Thus $h=0$ and the remaining squared norm is one. It gives a new signed irreducible and the zero degree forces the sign and degree in (5).

### 3.3. Checking the size inequality

Use central series in the nilpotent groups $A,S$, starting from $A',S'$ and ending at one, with each successive quotient central in the corresponding larger group modulo the next subgroup. For example, continue the lower central series. These series are characteristic. For any invariant quotient of $Q$ the free action of each nonidentity member of $K$ persists. To verify this, take a prime-order power of that member and use fixed-coset lifting since $|K|$ is prime to $|Q|$. Therefore
$$
|S/S'|\ge k+1,\qquad |A/A'|\ge2k+1,\qquad |Z(A)|\ge2k+1 .
$$
Indeed the nontrivial groups in question have order one modulo $k$ and the latter two are odd, as is $k$. The initial indices have count $(|S/S'||A/A'|-1)/k$, more than three.

First keep $S'$ in the kernel of $\phi_i$ and enlarge the list by lowering the required kernel on $A$ from $Y$ to the next subgroup $Y_1$ along its series. For the previous indices, namely all nonprincipal orbits factoring through $(S/S')\times(A/Y)$, (2) on this quotient gives
$$
B=(|S/S'|\,t-1)/k\ge t,\qquad t=|A/Y|\ge2k+1 .
$$
Each new $d_i$ has $d_i^2\le t$, since $(S/S')\times(Y/Y_1)$ is central in the new quotient. Here we use the elementary degree bound $d^2\le |B_0:Z(B_0)|$ on an irreducible character of a finite group $B_0$, by restricting the norm sum to the center where the matrices are scalar. Thus $B>2d_i$ as $t>4$. All these indices can be added by (6).

Now keep all of $A$ available and lower the required kernel on $S$ from $Y$ to $Y_1$. Put $v=|S/Y|$ and $m=v |A|$. We have
$$
B=(m-1)/k,\qquad d_i^2\le m/|Z(A)|
$$
by the central subgroup $(Y/Y_1)\times Z(A)$. Since $v\ge k+1$, $|A|,|Z(A)|\ge2k+1$, we have $(m-2)|Z(A)|>4k^2$. Consequently $(m-1)^2>4 k^2m/|Z(A)|$, giving (6). This proves (5) throughout the list.

### 3.4. Degree contradiction

The irreducible $\xi_1$ is orthogonal to every irreducible with a $Q$-fixed vector by §3.1 and the first nontrivial difference in (5). In particular its restriction to $H$ has no constituents inflated from $H/Q$. Write $m_i=\langle \xi_1,T_i\rangle$. Formula (5) gives $m_i=d_i(m_1-\varepsilon)$ for $i>1$. Put $a_0=m_1-\varepsilon\ge0$. The degree computed on $H$ from (2) is
$$
b=a_0(M-1)+\varepsilon k.
$$
If $a_0=0$ then $\varepsilon=1$ and $\xi_1|_H=\eta_1$ is trivial on $A$ by our choice of $\phi_1$. This contradicts simplicity and the nontriviality of $\xi_1$. Thus $b\ge M-1-k$.

On the other hand the sum of the squared degrees of the distinct $\xi_i$ is $b^2(M-1)/k$ by (2). Bounding it by $|G|=M(M+1)k$ yields
$$
b^2\le k^2 M\,(M+1)/(M-1).
$$
But $M\ge(k+1)(2k+1)\ge28$, so $k^2<M/2$ and $b\ge M-1-k\ge6M/7$. This would imply $36/49<29/54$, a contradiction. It completes the case $V=1$, hence the proof under the free-action assumption.

## 4. Arithmetic details

All ordinary inner products reduce to finite sums of character values as specified in v2. For the monomial construction one may work on matrices of dimension at most $|G|$ with entries in a finite cyclotomic extension. The two projections are obtained directly as $(B-\beta_j I)/(\beta_i-\beta_j)$ for $i\ne j$. Their traces on the group elements give the two irreducible characters, by the commuting-algebra dimension calculation.

For clarity, the cyclotomic symmetry used in §2 needs only the following polynomial argument. For $N=p|z|$ let $\zeta$ be a primitive $N$-th root. If a monic irreducible factor $f$ over the rationals of $T^N-1$ contains $\zeta$ and $s$ is a prime not dividing $N$, the same factor contains $\zeta^s$. Otherwise a different monic factor $g$ contains $\zeta^s$, and $f(T)$ divides $g(T^s)$. The factors have integer coefficients by monic factorization. Reducing modulo $s$, the second polynomial becomes $g(T)^s$. This gives a common factor of the two reductions, contradicting square-freeness of $T^N-1$ there. Iterating over the prime divisors of any positive unit representative modulo $N$ proves the symmetry. The particular unit is one modulo $p$ and minus one modulo $|z|$.

In §3, $|G|$ bounds the number and degrees of characters in each irreducible list. The series and quotients are on subgroup masks in $Q$ and have length at most $|Q|$. The induction extending (5) can keep a finite list of signed indices and their tested inner products. Thus the character steps use bounded traces, with no need for a general theorem about coherent sets of characters.
