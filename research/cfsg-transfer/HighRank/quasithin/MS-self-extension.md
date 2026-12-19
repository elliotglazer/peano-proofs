# Two natural columns in an extension

Let $F$ have order $q=2^k$, $k\ge1$, put $G=\mathrm{SL}_3(F)$ and write $N=F^3$ for the natural column viewed as a binary module. We prove the following two assertions.

* Every extension of $N$ by $N$ in binary $G$-modules splits.
* More generally let $L$ be perfect, $\pi:L\to G$ surjective, and $U\le V$ binary $L$-modules with $U,V/U$ both $N$ via $\pi$. If the image of $\ker\pi$ in its action on $V$ centralizes the image of $L$, then $V$ is the sum of two natural modules via $\pi$.

The centralizing hypothesis in the second assertion follows in the application to IsDoubleSL3Ext. This gives S18 of the pushing-up problem.

## 1. Separating the kernel

Choose a binary vector space splitting of $V$. The actions, in blocks with $U$ first, have the form
$$
                    \begin{pmatrix}1&c(l)\\0&1\end{pmatrix}
                     \begin{pmatrix}\pi(l)&0\\0&\pi(l)\end{pmatrix}.
$$
Thus $c$ is an additive cocycle with values in $\operatorname{End}_2(N)$ under conjugation, satisfying $c(gh)=c(g)+{}^g c(h)$. A change of splitting removes any coboundary.

Every binary-linear endomorphism has a unique expression
$$
                     x\longmapsto\sum_{j=0}^{k-1} A_j x^{[2^j]},
                              \quad A_j\in M_3(F).
$$
Indeed uniqueness follows by testing single coordinates and applying the polynomial root bound, and counting gives existence. Each summand is stable under $G$. The map $c(l)\mapsto\operatorname{tr}(A_0)$ is the restriction of a $G$-invariant additive functional and hence gives an additive homomorphism on $L$, necessarily zero.

For $l\in\ker\pi$ acting centrally, $c(l)$ commutes with $G$. The algebra of elementary matrices contains every scalar and matrix unit, so the commutant is exactly the scalars. On scalars the displayed trace is injective since three is odd. Therefore $c$ vanishes on the kernel and descends to $G$. It remains to prove that each of the $k$ component cocycles is inner.

## 2. Fields of size at least four

Fix one component and write $\sigma=2^j$ for its power. The action on $M_3(F)$ is
$$
                    A\longmapsto g A(g^{[\sigma]})^{-1}.
$$
After translating the origin of the affine action, the cocycle vanishes on the diagonal torus, by averaging the orbit of the origin under this odd-order group. For a root element $x_{ij}(a)=1+a e_{ij}$, its cocycle value is fixed by all diagonal elements centralizing that root. Here and below the root indices $i,j,\ell$ are distinct when used together, independent of the earlier component index. The diagonal with entries $s,s,s^{-2}$ in those three places centralizes it.

If $\sigma\ne1$, a surviving matrix entry would require $u-\sigma v\equiv0\bmod(q-1)$ with $u,v$ each $1$ or $-2$. For equal exponents this is impossible. For unequal exponents it implies that a power of two is congruent to $-1$ modulo $2^k-1$, impossible for $k>2$ by reducing the exponent modulo $k$. For $k=2$ the diagonal scalar of order three acts on this component by a nonidentity scalar. Thus no entry survives in the twisted components. The elementary matrices generate $G$, so these cocycles vanish.

Now $\sigma=1$. Since $x=x_{ij}(a)$ has square one, $c(x)$ commutes with $x$. For $a\ne0$ the possible entries are the diagonal, with equal entries in positions $i,j$, and $e_{ij}, e_{i\ell},e_{\ell j}$. The last two are zero by the commuting diagonal unless $q=4$. Conjugating by the diagonal with entries $a,1,a^{-1}$ shows that the diagonal terms are constant on nonzero parameters, the coefficient of $e_{ij}$ is $c_{ij} a$, and when $q=4$ the two extra terms are
$$
                       s_{ij} a^2 e_{i\ell}
                          +t_{ij} a^2 e_{\ell j}.
$$
All values on this root commute with the whole root group, so additivity in $a$ eliminates the constant diagonal terms. For $q=4$ the commuting roots $x_{ij}(a),x_{i\ell}(b)$ give
$$
           ({}^{x_{ij}(a)}-1)c(x_{i\ell}(b))
               =({}^{x_{i\ell}(b)}-1)c(x_{ij}(a)),
$$
or $a b^2 t_{i\ell}e_{i\ell}=b a^2 t_{ij}e_{ij}$ by elementary conjugation. The two different matrix units force both coefficients to vanish. The commuting roots $x_{ij}(a),x_{\ell j}(b)$ similarly eliminate the $s$ terms.

We are left with $c(x_{ij}(a))=c_{ij} a e_{ij}$. The relation
$$
              x_{ij}(a)x_{j\ell}(b)
                    =x_{j\ell}(b)x_{ij}(a)x_{i\ell}(ab)
$$
gives $c_{i\ell}=c_{ij}+c_{j\ell}$. These equations imply $c_{ij}=d_i+d_j$ for three constants, by comparing the two paths through a third index. This is the coboundary of $\operatorname{diag}(d_1,d_2,d_3)$ on the generators, as required.

## 3. The binary field

Here there is just one component under ordinary conjugation. The trace of the cocycle vanishes by perfection. The eight-dimensional trace-zero module restricts to the regular module of the lower unitriangular group $R$ of order eight by [MS-linear-factors §2, (158)](MS-linear-factors.md) at $k=1$.

A cocycle $f$ for the left regular action is a coboundary. In function coordinates on $R$, put $b(u)=f(u^{-1})(1)$. Then
$$
                  b(g^{-1}u)=f(u^{-1}g)(1)=b(u)+f(g)(u) .
$$
Thus the affine action on the trace-zero space has a point fixed by $R$. Its orbit under $G$ has odd length, since $R$ is Sylow by the order formula for $G$. Summing this orbit gives a fixed point under the whole affine action, as the coefficients sum to one in characteristic two. This proves the required coboundary assertion.

## 4. Application and checks

For PUHyp and IsDoubleSL3Ext let $V=[Q,L]$ with $Q=O_2(M)$ and take its supplied natural submodule $U$. Triviality of the Frattini subgroup makes $V$ elementary abelian. The normal 2-subgroup $O_2(L)=Q\cap L$ maps trivially under the given $\pi$ since $\mathrm{SL}_3(F)$ has no nontrivial normal 2-subgroup. Indeed any such subgroup has a nonzero common fixed column and its fixed space is invariant, contradicting simplicity of the natural module. The quotient $L/O_2(L)$ is quasisimple, so $\ker\pi/O_2(L)$ is central of odd order. Oddness follows from the absence of normal 2-subgroups in that quotient. The kernel acts by the elementary abelian shear group in §1, so its image equals that of $O_2(L)$. This image commutes with $L$ on $V$ because $[O_2(L),L]\le V$ and $V$ is abelian. Thus §1 applies. The resulting two-column decomposition is MS93Case5 for the original projection. In particular this proves S18, without requiring the distance and inequality antecedents once IsDoubleSL3Ext is known.

The assertion MS18Int of [S36Inputs](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S36Inputs.lean) assumes the kernel action trivial. Sections 2–3 give the corresponding proof independently of the SQTK assumption. Additional source comparisons are in the same pinned directory.

| File | Git blob |
| --- | --- |
| S18Holds | b5779a8b09831fdb79d66c402e52e2f809969ca7 |
| S36S18 | a0e1052150bcf1f3f9a1e9deeab906306b8c9c25 |
| S36Inputs | dcde4d86dc96a5757b6fb049ed09eca85b86c0ca |
| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |

* In §1 the trace is taken on the untwisted $F$-linear component. The binary trace of a scalar could vanish for nonzero elements. The argument uses the individual coefficient $A_0$ and its trace in $F$.
* At $q=4$ the common diagonal of the two equal positions is scalar, so its fixed subspace in the untwisted component supplies no exclusion. The additional root commutations remove precisely the two extra matrix units.
* All polynomial degrees in §1 are at most $q/2$. Section 3 uses eight orbit vectors and a Sylow subgroup of index 21. The only longer operations are finite field constructions, changes of bases, subgroup tables and multiplication checks as in Volume I.

Local input by SHA-256 follows.

```
MS-linear-factors.md 35170DAAE6771481301B575B08387D14586F614B95386E55DE0EA9175E111066
```
