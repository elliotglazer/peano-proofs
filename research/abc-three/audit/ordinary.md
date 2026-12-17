# What would suffice at the level of ordinary polynomials?

17 December 2026. This note gives a finite alternative to the matrix obstruction, using the [cyclotomic construction](../attempt/arrays/checks/cyclotomic.tex). It records a proposed sufficient projection and the reason it fails on one full family. The following implication needs neither the comparison of tensor prices nor a uniform choice of a characteristic-zero polynomial before reduction.

## AX3-1. Data and conclusion

Use the [parameters and records](../attempt/arrays/cyclotomic/gluing.tex), [two matrices](../attempt/arrays/cyclotomic/probes.tex) and [Laurent map](../attempt/arrays/cyclotomic/records.tex) of the cyclotomic construction. In particular take $N\ge2$, $s=2^{4N}$, $L=2^{s^2}$, $R=2^{140}s^{20}$, $B=2^{24}R^6$, $Q=64s^2$, $n=Q^{60}$, $X=nB$, $k=3^{RB}$ and **fix $T=L^{60}$**. Denote $\log c_0$ by $H$. Suppose a coprime positive triple violates the claimed maximum with $T_3(2100N+4000)$. This gives $H>2^{X^2}>e^{100X}$, $Q\log k<X/10$ and $k>L^{1000}$. The ordinary number of rows is $r$, the number of label coordinates $f\le Q$, and $z(\theta)$ has Laurent degree at most $2k$. Let $D(\theta)$ be the restricted difference of the two ordinary Taylor matrices. The specialization at $\theta_*$ is $S_1-S_2$. The weight of each label coordinate is at least $s^{-10}$ and
$$
          \log^+|z_{*,i}|_v\le \omega_i H/k
$$
at every infinite place. In this construction the second coordinates at the target are zero. Here $v$ denotes a place, independently of the record indices.

**Claim.** Outside a fixed finite set of primes, for each split prime and each chosen reduction,
$$
   h(z(\theta))D(\theta)=0 \ \Longrightarrow\ h(z_*)S_1=0
$$
for every polynomial row $h$ over the residue field, in the ordinary label variables, of componentwise weighted degree at most $kT/16$. The first equality is a Laurent identity. It suffices to check it on all tuples of $m$th roots of unity for one $m>4k^4T$ prime to the residue characteristic in a splitting field. The row may be chosen anew at each prime.

## AX3-2. Proof by a small integer kernel

Use scalar coefficient unknowns for each row component at the allowed monomials. The ordinary degree of each monomial is at most $s^{10}kT/16\le k^2T$. In the Laurent identity the number of unknowns $u$ satisfies
$$
 u\le 2(k^2T+1)^{2Q}\le k^{8Q}<e^X .
$$
Comparison of coefficients gives an integer matrix $A$. The bound on the Laurent degree of a component of the product is $2k^3T+k^4T\le 2k^4 T$. Clear the negative powers separately in each variable. The resulting individual degrees are at most $4k^4T$, proving the grid assertion by successive univariate division. The entries of $A$ have positive log part at most
$$
          k^2 T L^3+k^4 T\le2 k^4 T .
$$
Indeed a column is a fixed monomial in the components of $z$ times a single row of $D$. Use coefficient sum before taking the particular coefficient. This bound includes the products in the expression for the residual coordinates.

Let the rational rank be $b$ and choose a nonzero $b$-rowed minor of determinant $d_0$, using determinant one at rank zero. Exclude the prime divisors of $d_0$. Assign $d_0$ to each free column in turn, assign zero to the other free columns, and solve the pivot equations by determinants. Each resulting integer vector $v$ belongs to the full kernel. Their reductions span the kernel at every remaining prime, since the pivot minor stays invertible and all larger minors vanish over the integers. In case $b=u$ the claim already holds. Entries of each vector have log absolute value, with negative part discarded, at most
$$
              u\big(\log u+2k^4 T\big)<e^{3X}.
$$
For example $k^4T<k^5$ and $5\log k<X$ here.

For any such $v$ use $h_v$ for its polynomial row. Evaluate the exact Laurent identity in characteristic zero at $\theta_*$. Every parameter is nonzero. Thus the common row
$$
             w=h_v(z_*)S_1=h_v(z_*)S_2
$$
is integral and at every finite place is divisible by $m_0(z_*)^{T-3J}$, with $J=\lfloor L^{-50} T\rfloor$. The value $m_0(z_*)$ is a positive rational integer. At every infinite place the first expression for $w$ gives
$$
 \log\|w\|_v\le \log u+e^{3X}+ TH/16 + T(d_a+1/k)H ,
 \qquad d_a=D_0-1/8 .
$$
If $w\ne0$, apply the product formula to one nonzero coordinate. In the finite-place contribution use $\log m_0(z_*)\ge D_0 H-\log 2$. The resulting upper bound on zero, divided by $TH$, is at most
$$
 \frac{\log u+e^{3X}}{TH}
    -\frac1{16}+\frac1k+3L^{-50}D_0+\frac{\log 2}H<0 .
$$
The strict inequality follows from $D_0<L$, $H>e^{100X}$ and $k>L^{1000}$. Hence every $w$ is zero. Reduce each equality and use the spanning assertion to conclude. All eliminations are on finite arrays. The exclusion and the bounds were given before the choice of the residue-field solution. In PA, the finite list of pivot determinants is computed with arithmetic rank tests. A common exception over the finitely many possible choices of the linear factor can be obtained by taking their product.

## AX3-3. The needed reverse implication

By the [Witt certificate](../attempt/arrays/cyclotomic/certificate.tex) there is instead a matrix $G$ on **all** Witt slots which kills the difference on the helper labels and is a left inverse of $S_1$ at a chosen target lift. Obtaining even **one** ordinary row as in the claim, killing the same differences but nonzero on $S_1$ at the target, for an unbounded set of primes would therefore rule out the counterexample. Full rank and vanishing on higher jets are unnecessary in that projected conclusion. This reduces the problem to less than a new four-site argument if a sufficiently cheap projection can be found.

Two issues affect that idea.

1. Substituting zero in every positive slot of every **label** is invalid. For example $p=3$ in length two, the Teichmüller lifts satisfy $[1]+[1]=2$ whereas $[2]=-1$ in $\mathbb Z/9\mathbb Z$. Evaluating expressions on lifted parameters instead respects the equations. Their positive slots are then functions of those parameters and cannot be discarded.
2. In the marked relation $M(x)=g^e y$, solving for $y$ using the free parameters makes the dependence on their bases expensive. Even for a simple power $x=X^k$ the coefficient of the top increment is $k X_0^{(k-1)p^{s-1}}$ on the top slot. On prime-field bases the coefficient reduces to $k X_0^{k-1}$. An estimate on the energy of the positive slots alone does not bound the degree in the base after making this substitution. Similarly, one can raise each monomial in a free Laurent parameter by a fixed amount to clear negative powers only at the expense of increasing degree or the height after evaluation. The claim charges the **whole** support at the target.

There is also a simple obstruction to deducing an ordinary separating row merely from a choice of polynomial tags. For a parameter $x$, set $S_1=(1,0)^\mathsf t$, $S_2=(0,c)^\mathsf t$ with $c=x_*^d$ and $D(x)=(1,-x^d)^\mathsf t$. A polynomial row $(a,b)$ annihilates $D$ exactly when $a=x^d b$. Hence a nonzero such row costs at least degree $d$. A triangular change to the basis $1,(x-x_*)x^i$ reduces the value of the nonconstant tags to zero at the target, but puts $x_*$ in the coefficients. This example concerns the proposed interpolation shortcut alone. It is not a counterexample to any of the numerical statements.

## AX3-7. Later obstruction on the full family

The [subsequent graded calculation](../attempt/arrays/cyclotomic/projection.tex) rules out this particular construction for a permitted choice of shifted representatives. It gives a stronger conclusion for that choice. Under the assumptions of the construction, a row with the required degree which kills the full Laurent difference must kill every restricted first block identically over the field. To see the numerical conflict, a nonzero entry would be divisible on the full family by $m_0^{T-3J}$, where $J\le L^{-50}T$. Its lower degree bound $k(T-3J)(\lambda_2+D_g)$ then exceeds the upper bound $kT(D_0-1/20)$. The proof uses the coefficients of the identities in the free parameters. It cannot be applied without further work to a set of points whose vanishing ideal contains new relations in the permitted degree range.

Thus the integer-kernel proof above remains a sufficient test, but the proposed simple projection is unavailable in that setting. Any argument using a sparser family must show how the height estimate or the interpolation step survives that restriction. [AR3-Y06–08](../attempt/arrays/checks/cyclotomic.md) specifies the changes in the representatives and the extent of this obstruction.
