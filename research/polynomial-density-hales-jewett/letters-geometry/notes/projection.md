# Projection of a pure orbit and deletion of reservoir sites

LG-N01 · 17 December 2026. Original tests for the passage to the effective field. The full proof with general exponent is in [the orbit chapter](../../letters-orbit/orbit.tex), `cp:reduce`. The applications are in [profile](../profile.tex), [shear](../shear.tex) and [freezing](../freeze.tex).

## Which order of operations is safe?

Let $H_0$ have exponent $e$, $p\mid e$ prime, $\tau=e/p$ and $H=\tau H_0$. Use the perfect pairing $B_0$ and $B(\tau x,\tau y)=\tau B_0(x,y)$. It factors in both variables, and for $\tau x\ne0$ there is $y$ with $B_0(\tau x,y)\ne0$. The additive groups $H$ and values of $B$ are killed by $p$. Let
\[
 X_0=H_0^{(O)},\qquad Y_0=H_0^O,
 \qquad R^0=\{(x,y):x\in S^0,\ [y,z]_0=b^0(x,z)\ (z\in S^0)\}
\]
where $S^0$ has index $D$ and $b^0$ is a symmetric biadditive form. Write $R=(\tau,\tau)R^0$. Then $S=\tau S^0$ is the horizontal projection and $U=\{y:(0,y)\in R\}\subseteq S^\circ$. Indeed the split pairing on two elements is $\tau$ times its original value. In particular
\[
                   |U|\le p^{\operatorname{codim} S}\le D.
\]
The left inequality can be strict. For $H_0=\mathbb Z/4$, $S^0=2H_0$ and $b^0=0$ at one site, both coordinates project to zero, yet the effective annihilator is $H$. Exact equality in the support count would be too strong. For the upper moment comparison the actual $D$ dominates this vertical, and for the lower bound on counts of the simple factors the codimension and vertical errors are charged separately.

To freeze positions $I$ write $c_I R$ for imposing horizontal zeros on $I$ and erasing $I$ in both coordinates. Restriction of a supported slice of a full pure relation gives $c_I R^0$ because all characters on the restricted domain extend. In general
\[
                  (\tau,\tau)c_I R^0\subseteq c_I R.
\]
For equality it suffices that every horizontal lift whose projection vanishes on $I$ can be made zero on $I$ without changing the projected pair. Let $K=H_0[\tau]$. The necessary correction is supplied by
\[
 L=\{x\in K^{(O)}:(x,y)\in R^0\text{ for some }y\in K^O\}.
\]
The index in $K^{(O)}$ is at most $D^2$. First intersect with $S^0$ at cost at most $D$. For any such $x$, $\tau y$ belongs to the vertical of $R^0$ and is determined modulo $\tau(S^0)^\circ$. The kernel of the resulting homomorphism into the quotient of the vertical is $L$, giving the second factor $D$.

This is important because the polar need not extend to the ambient group. In the earlier special case $H_0[p]=pH_0$ of exponent $p^2$, to correct a lift on a finite list it suffices to choose a preimage on that list and lift it in $S^0$, then multiply the corresponding pair by $p$. That shortcut uses $H_0[p]=pH_0$. More generally, if $b^0$ extends to the ambient group, a lift of $x$ in $S^0\cap K^{(O)}$ with vertical killed by $\tau$ is obtained by applying the ambient linear map, so $L=S^0\cap K^{(O)}$. Neither simplification is needed in the argument with $L$.

## Two failed weaker tests

* Even with an extendible polar, surjectivity of $S^0$ onto $I$ can fail to give commutation. Take $H_0=\mathbb Z/4\oplus\mathbb Z/2$ and $\tau=2$. Write a pair of sites as $(a,b;c,d)$. On $S^0=\{b=0,\ a\equiv d\bmod2\}$ with zero polar, the second coordinate is unrestricted. Its vanishing before projection forces $a$ even. Vanishing only after projection sets $c$ even and imposes no condition on $d$, leaving projected horizontal values on site one that include its nonzero element.
* For the same $H_0$ use the diagonal pairing $aa'/4+bb'/2$ on each site and require just $a$ even. The quadratic on $S^0$ is $ad/4$. Its polar is $(ad'+a'd)/4$. Here $S^0\cap K^2$ projects onto the whole $K$ at site two. For $x=(0,0;0,1)$ the projected horizontal vanishes but the derivative in the first coordinate requires an odd first vertical entry, projecting to $2$. Freezing the second site before projection gives zero quadratic and only even first vertical entries. Thus $c_{\{2\}}R$ has a nonzero vertical while $(\tau,\tau)c_{\{2\}}R^0$ is zero. There cannot be an ambient bilinear extension. In $L$ the second-site $d$ is forced to zero. A [direct finite calculation](../checks/nonextendible.py) gives the [two fibers](../checks/nonextendible.txt).

## Why the hypotheses restore equality

A permutation-natural finite-index subgroup of $K^{(O)}$ on the exchangeable reservoir projects onto every finite coordinate list almost surely. Its annihilator is finite. The union of the supports of its finitely supported members is an equivariant finite set, which is almost surely empty by comparison on the first $n$ sites and then $n\to\infty$. A nonsurjective projection would admit a nontrivial character supported on the list. Apply this to $L$. On freezing a finite list, subtract the element of $L$ matching the incorrect entries together with a lift killed vertically by $\tau$. Apply the same argument independently to $S^0$ to see that the slice meets the original support coset. For keeping a sufficiently large initial list, use instead representatives of all cosets of $L$ supported on that list. Subtracting the representative from the omitted horizontal tail gives an element of $L$ with precisely that tail. This works simultaneously for each fixed finite chart. The order of choices does not require a common threshold over all chart dimensions.

On an arbitrary shorter finite restriction the full conclusion is unnecessary. On $S_A=\tau(S^0\cap H_0^A)$ both the principal submatrix of a global section and a section of the projected finite orbit give the polar of the restricted lift, modulo $S_A^\circ$. As the codimension here is at most $\log_p D$, they differ by rank at most $2\log_p D$. This is the weaker assertion in `lp:rank`. The annihilator exclusion in `cp:ann` uses the stronger exact initial-list assertion in `cp:reduce`.

## Controls

The [first program](../checks/freeze.py) works with two sites over $\mathbb Z/4$ and $\mathbb Z/9$, all horizontal subgroups and ambient symmetric matrices, including a matching shear. It also enumerates all nested subspaces of $\mathbb F_p^4$ for $p=2,3$ and checks the commutations in `lp:freeze` when the hypotheses apply. See [results](../checks/freeze.txt). The [mixed-order program](../checks/mixed.py) enumerates two-site subgroups for the listed groups and takes the ambient swap as polar, verifying the extension case only. Of 249 subgroups of $(\mathbb Z/4\oplus\mathbb Z/2)^2$, there are 34 compression failures, ten even with $S^0$ onto the omitted site, and none in 105 cases with the tested kernel onto. See [results](../checks/mixed.txt). This motivated testing the actual distinction between the two kernel criteria in the second example above. These are illustrations. The proofs do not assume any exhaustion by the tested groups.
