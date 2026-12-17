# Numerical records, local norms and the ordered factorization

This note examines the numerical statement and the use of finite choices in the proof of the extended Riemann hypothesis with $\Sigma_1$ induction. The comparison is with §3.2 and §§N1–N4 of *The extended Riemann hypothesis in Peano arithmetic*. The checks below are local to the indicated arguments. They assume the tensor plane theorem.

## The two predicates

The argument of $\operatorname{Bad}$ is the nine-entry record $w=(f,T,a,r,J,k,L,U,V)$. The PA paper allows ordinary finite sequence coding. To compare predicates on individual inputs, fix the same coding on both sides, allowing unreduced fractions with positive denominators. Failed format or preliminary tests return zero. For valid $f$ the discriminant used here is the absolute **field** discriminant $D$. In particular the discriminant of the power basis bounds the lattice search, but need not equal $D$. The index $n$ ideals are counted once each by the subsets of $\mathcal O_K/n\mathcal O_K$ forming additive subgroups of index $n$ stable under the integral basis.

The two tests use identical finite sums through $L^4$, the same $U$ logarithm terms and $V$ exponential terms starting at zero, and $0^0=1$. In the notation of §4.3, with $c=2+iT$, $y=a+iT$, the recentering is

$$
 p_j=\sum_{\ell=j}^{J}\binom{\ell}{j}
       ((c-1)w_\ell+w_{\ell-1})(a-2)^{\ell-j}.
$$

The geometric remainder is $9D3^d(7+|T|)^{d+1}(8/9)^{J+1}$. Add the errors $2^j((1+|T|)d_j+d_{j-1})$ for $0\le j\le J$, with $w_{-1}=d_{-1}=0$. The strict test uses the coordinate maximum on the designated monomial and the coordinate sum on every other one. All these choices matter for pointwise agreement of the two verifiers.

A trace has its own argument in the bounded formula $\operatorname{Acc}(w,t)$. Concatenation of computation rows by primitive recursion and determinism give

$$
  \operatorname{Bad}(w)\iff\exists t\ \operatorname{Acc}(w,t).
$$

Thus $\forall w\,\forall t\,\neg\operatorname{Acc}(w,t)$ is the ordinary arithmetic presentation of the universal exclusion. Packing a trace into the input of $\operatorname{Bad}$ itself would change the decoding of arbitrary integers.

For the grid reduction the preliminary guards must precede the reciprocal. The record

$$
     f=X,\quad T=0,\quad a=1/3,\quad r=1/6,\quad J=k=L=U=V=1
$$

has the correct types, but $\min(a-r,1-a-r,|a-1/2|-r)=0$. The record fails the strict radius test and may use the dummy grid index five. Early inversion is undefined.

## The local norm comparison

For a cyclic decomposition group $D=\langle t\rangle$ let $F=L^D$, let $u$ be the place below $w$ in $F$, and take uniformizers $\pi,\Pi$ at $u,w$ respectively. Write $e,f$ for ramification index and residue degree. In the regular lattice construction of §3.3 put $I=\pi^{\ell+1}P$ and $V_j=1+\pi^j I$. In $V_j/V_{j+1}$ every vector of coordinate sum zero is a successive difference, including in residue characteristic dividing $|D|$. Thus whenever $t(y)/y\in V_0$, successive corrections by elements of $V_j$ for $0\le j<h=\operatorname{ord}_u(|D|)$ give $z\in yV_0$ with $g(z)/z\in 1+|D|I$ for all $g\in D$. Now $\operatorname{Tr}_{L/F}(z)/(|D|z)\in V_0$, proving $y\in F^\times V_0$. Residue depth $e(2\ell+1+h)$ suffices.

In $W=\mathcal O_{L,w}^\times/V_0$ the ratios $t(\Pi^i)/\Pi^i$ for $0\le i<e$ give $e$ distinct classes in the kernel of the norm modulo $(t-1)W$. Equality for $i,j$ would imply $\Pi^{i-j}/x\in F^\times V_0$ for some unit $x$, hence $e\mid i-j$. Counting kernels and images gives $[W^D:NW]\ge e$. Together with the valuation index $f$ this gives a quotient of order at least $ef$, with carry $\pi^f/N_{L/F}(\Pi)$ at exponent $f$.

For a finite list of cyclic subgroups, compute each modulus from its field and lattice tables. Factoring one representative of each ray class gives a numerical table of products of Frobenius elements. Induct on the existence of these computation traces. Agreement with Frobenius at every unexcluded prime is then proved one extension and one prime at a time.

## Changing the cuts

In §25 the two uses of the ordered factorization require different properties. At a test prime the bit operator is idempotent. Once the test is given the two horizontal offsets for each window are strict searches in $\sigma^{-1}\mathbb Q$. Cutting a designated letter changes its algebra element, while the cell maps remain fixed. The operators $T_a=\mathbf D M_a\Sigma$ still commute since $\Sigma\mathbf D=1$.

At the residue prime, after all auxiliary splits, ask the derivation questions for the entire finite ring of label functions simultaneously. The shifted maps on the level modules commute. Idempotence of a shifted bit can fail and is unnecessary. One pad whose blocks all have absolute displacement below $v_0$ annihilates the selected coefficient by one-sided cancellation. For replication in §26 transfer the positive derivations by projection of labels. New copies can enlarge the submodule of known functions, so comparing quotient tables across contexts would require additional justification.

## Finite controls

With Python 3.10 or later, from the directory containing the module, run

```sh
python -B -X utf8 erh_clock.py
```

The module uses individual square-zero slots and disjoint submask convolutions on five cells of times $0,1,4,9,16$. It checks the two-factor recursion, inversion, window support, the idempotent formula, symmetry and both one-sided cancellations. For each of $\mathbb Z/4,\mathbb Z/9,\mathbb F_{23}$ and $k=2,3$ it runs 50 deterministic cases. The output on Python 3.14.7 was

```text
300 labelled-slot examples passed
Reversing the W sign failed in 285 examples
Moving the restricted letter to the other end failed in 300 examples
```

In the second control the slot is moved **after** deleting blocks. Commutation is available before deletion and need not survive it. These examples test the finite identities. They do not realize the virtual algebras, the quotient of label functions or the full family of tensors.
