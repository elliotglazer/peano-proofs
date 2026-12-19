# The remaining plane and the odd-normalizer clause

Assume (344)–(347) of [MS-odd-radical](MS-odd-radical.md). Suppose $q=2^k\ge8$. By [MS-odd-point](MS-odd-point.md) no noncommuting pair of the transported copies in $T_*$ can have $r=1$. The original pair is noncommuting, so $B=G_0$ is the Lagrangian radical and $r=2$. We eliminate this last possibility, obtaining $k=2$ in (344) when $q\ge4$.

## 1. Two expressions for a single commutator

Use indices $i,j$ for a noncommuting pair in $T_*$. Recall $U_i/C_i=W_i$ and $E_i=\pi_i U_j$. Choose coordinates $W_i=F^2\oplus F^2$ with $\ell_i=F^2\oplus0$ and symplectic pairing the polarization of $P(v,x)=x^t v$. Thus the image $B_i$ of $T_*$ consists of
$$
              (v,x)\longmapsto (v+A x,x),\qquad A=A^t.
$$
By (346), $E_i$ has order $q^2$, with fixed space $\ell_i$ since $B_i$ fixes this plane. We have
$$
  R=[U_i,U_j]=\widetilde{\ell_i}=\widetilde{\ell_j}
       =U_i\cap Q_j=U_j\cap Q_i,\qquad [R,T_*]=1
$$
by fixed-vector lifting. Identify $U_i/R$ with the coordinate $x$ above and $U_j/R$ with $y$ in the analogous coordinates. The projections of $U_j$ at $i$ and of $U_i$ at $j$ give binary additive injections
$$
                    y\mapsto A_y,\qquad x\mapsto B_x
$$
to the respective symmetric matrices. Write $n(A)$ for the column of square roots of the diagonal entries of $A$.

We need the actual commutator in $R$. There are binary coordinates $R\simeq F^2\oplus C_i$ at $i$ and $R\simeq F^2\oplus C_j$ at $j$, and binary linear surjections $\lambda_i:F\to C_i,\lambda_j:F\to C_j$, in which the same commutator $b(x,y)$ of lifts is written
$$
        (A_y x,\ \lambda_i(n(A_y)^t x)),\qquad
        (B_x y,\ \lambda_j(n(B_x)^t y)).                           \tag{360}
$$
Indeed choose binary functionals on $U_i$ extending a basis of the dual of $C_i$. By [MS-symplectic (2)](MS-symplectic.md), after changing each functional by a pullback from $W_i$ its displacement under $g\in L_i$ at a lift of $w$ is
$$
            \operatorname{Tr}_{F/\mathbb F_2}
                  \bigl(\kappa\sqrt{P(gw)-P(w)}\bigr)
$$
for a scalar $\kappa$ depending on the functional. This uses the freedom to replace any polarization by $P$, whose difference is a linear functional squared, and includes the zero class. These adjusted functionals give the coordinates on $C_i$ and extend their use to $R$. The scalars are binary independent by the injectivity in MS-two-sp §1. Hence the map with these trace coordinates is onto $C_i$. The difference of $P$ at the displayed shear is $x^t A x=(n(A)^t x)^2$. This proves (360), since all lifts with that linear image act identically on $U_i$.

The first component in either expression is zero exactly when the commutator is zero. Indeed $A x=0$ implies $n(A)^t x=0$ by squaring, and similarly at $j$. Also the values of $b$ generate $R$ by definition.

Call a nonzero $x$ regular here if $B_x$ is invertible, equivalently if $y\mapsto A_y x$ is onto by the kernel observation and the orders. At most two projective directions of $x$ fail this test. In fact failure at $x$ means exactly $q$ choices of $y$ give $A_y x=0$ since $B_x$ then has rank one. The symmetric matrices killing $x$ form an $F$-line of rank-one matrices with zero included. Hence $E_i$ contains that whole line. Three such distinct lines would span the three-dimensional symmetric space, since after a plane change the first two are the two diagonal lines and the third has a nonzero off-diagonal entry. This contradicts $|E_i|=q^2$. In particular there exist two independent regular vectors. The same proof works for $y$.

## 2. The two scalar actions

For $c\in F$ we study the rule on commutators
$$
                      b(x,y)\longmapsto b(x,cy).
$$
In $j$-coordinates it is induced by ordinary scalar multiplication on both entries before applying $\lambda_j$. We distinguish two cases to ensure that we use it on a space where it is defined.

### A proper central kernel, $|C_i|=|C_j|<q$

First $C_i=C_j$ as subgroups of $R$. To see this, every element of $R$ outside $C_i$ is a single commutator value. Indeed in (360) prescribe its first coordinate $v\ne0$ and write its central coordinate as $\lambda_i(s)$ with $s\ne0$, possible since $\ker\lambda_i\ne0$. Choose a regular $x$ with $x^t v=s^2$. The affine line of $q$ choices misses zero and loses at most two choices to the excluded directions. Surjectivity gives $y$ with $A_y x=v$, so the second coordinate is correct by squaring. A nonidentity member of $C_j$ cannot be a commutator value by the kernel observation. Thus $C_j\le C_i$, giving equality by order.

Use the rule on $R/C_i=R/C_j$. Denote its operator by $T_c$ in $i$-coordinates. It is binary linear, and $F$-linear too since
$$
                        T_c A_y x=A_{cy} x                         \tag{361}
$$
and the images for varying $y$ span the space. In detail the right side commutes with scaling $x$, and the formula then extends by sums. For $c\ne0,1$, the operator $T_c$ has no eigenvalue zero or one even on the binary space, by its description on the other side. It is diagonalizable over $F$, since $T_c^{q-1}=1$. After a basis change of the plane, which changes $A_y$ by congruence, assume $T_c$ diagonal. The column $n(A)$ transforms by the same basis change as the output vector, by taking square roots of the transformed diagonal. Thus if the diagonal entries of $T_c$ are $t_1,t_2$, we have
$$
           n(A_{cy})_h=\sqrt{t_h}\ n(A_y)_h
                       \quad(h=1,2),\qquad t_h\ne0,1.              \tag{362}
$$

### A full central kernel, $|C_i|=|C_j|=q$

Identify both kernels with $F$ by their own $\lambda$. Use the rule now on the whole $R$, writing $T_c$ again in $i$-coordinates. It is ordinary scalar multiplication at $j$ by (360), and $F$-linear at $i$ as well, since the first expression of (360) before applying $\lambda_i$ is linear in $x$ and the values generate $R$. For each regular $x$, the set of values of $b(x,y)$ for varying $y$ at $i$ is exactly the graph
$$
                         \{(v,t):t^2=x^t v\}.
$$
Thus $T_c$ preserves this graph. Fix $c\ne0,1$ and write
$$
               T_c(v,t)=(P_0 v+w t,\ u^t v+s t).
$$
Preservation says
$$
       (u^t v)^2+s^2 x^t v=x^t P_0 v+x^t w\sqrt{x^t v}
                            \qquad(v\in F^2).
$$
Replace $v$ by $a v$ for all $a\in F$. The functions $a^2,a,\sqrt a$ are independent since $q\ge8$, by polynomial degrees. Thus $u=0$, $x^t w=0$ and $x^t P_0=s^2 x^t$. Two independent regular choices of $x$ give
$$
              T_c(v,t)=(s^2 v,s t),\qquad s\ne0,1.                 \tag{363}
$$
The restrictions on $s$ follow from the original scalar multiplication at $j$. In particular $A_{cy}=s^2 A_y$ and $n(A_{cy})=s n(A_y)$. Formulas (361)–(362) hold on the first coordinate with $t_1=t_2=s^2$, without requiring the central kernels to agree.

## 3. The opposite image of the core

Let $z\in Q_i$. Subtracting a coboundary by multiplication by a member of $U_i$, we may arrange that its projected cocycle of (348) is given by the fixed polarization $P$ and coefficient $\kappa$ in MS-symplectic (2). This modification keeps $z$ inside $Q_i$. For any $y$ and its lift $u_j(y)\in U_j$,
$$
     [z,u_j(y)]\in U_j\cap Q_i=R,\qquad
          [z,u_j(y)]\bmod C_i=\kappa n(A_y)                       \tag{364}
$$
in the first coordinate at $i$. This follows by pairing the cocycle with $(v,x)$ and evaluating the change of $P$. The commutator is also the displacement on $U_j$ by the fixed symmetric matrix $\pi_j z$. Thus replacing $y$ by $cy$ has the effect $T_c$ in §2, on the common quotient in the proper case and on $R$ in the full case. By (362) and (364) this gives
$$
              \kappa(t_h+\sqrt{t_h})n(A_y)_h=0
                                      \quad(h=1,2,\ y\in F^2).
$$
Some diagonal entry is nonzero, since the alternating symmetric subspace has just $q$ elements. Hence $\kappa=0$. We conclude $Q_i=U_i D_i^*$ by (348).

Now for $z\in D_i^*$ the commutators in (364) lie in $C_i$. A nonzero $\pi_j z$ has displacement of order at least $q$ on $W_j$. This is already impossible in the proper case. In the full case $\pi_j z$ would have rank one, and its displacements on $U_j$ would give all of $C_i$. In $j$-coordinates this is the $F$-line
$$
           \{(A y,n(A)^t y):y\in F^2\},\qquad A=\pi_j z
$$
with nonzero projections to both coordinates. Indeed a rank-one nonzero symmetric matrix has nonzero diagonal and the two coordinate maps have the same kernel. But scalar multiplication on the two coordinates at $i$ preserves $C_i$. At $j$ this multiplication has the two distinct weights in (363), now applied with indices reversed. It cannot preserve a line of this kind. Hence $\pi_j D_i^*=1$ in both cases. Exchanging ends yields
$$
        \pi_i Q_j=E_i,\qquad Q_i=U_i D_i^*,\qquad
                        Q_i\cap Q_j=R D_i^* .                      \tag{365}
$$
For the last equality, $D_i^*\le Q_j$ and $U_i\cap Q_j=R$.

## 4. A plane change producing a point pair

We need a matrix $g\in\mathrm{GL}_2(F)$ whose congruence action fixes one invertible $A\in E_i$ and sends some member of $E_i$ outside it.

If there is a nonzero alternating matrix in $E_i$, it is invertible and fixed by all of $\mathrm{SL}_2(F)$. The group $E_i$ cannot be stable under this whole group. Indeed $n(E_i)$, the image under the diagonal square-root map, would be a nonzero invariant additive subgroup of the natural plane and therefore the full plane by transitivity. The nontrivial kernel makes this impossible by order.

Otherwise $n:E_i\to F^2$ is bijective as an additive map. There is an invertible $A\in E_i$ by the regular-vector test in §1 in the reverse orientation. Change basis so $n(A)$ is on the first coordinate. Then $A$ has lower diagonal entry zero and is fixed by every upper shear. If all upper shears stabilized $E_i$, the differences $(t^2 e,t e,0)$ in the coordinates of MS-odd-radical §2 would lie there for every $t,e\in F$, since every lower diagonal entry $e$ occurs. The two subgroups with distinct nonzero $e$ already give $q^2$ elements with lower diagonal zero, impossible. This gives the required $g$.

Lift the block symplectic change $\operatorname{diag}(g,g^{-t})$ to $L_i$. It normalizes $T_*$ since $B_i$ is the plane radical. Denote the resulting automorphism by $\sigma$. Take $u\in U_j$ projecting to the chosen invertible $A$. Then $u$ and $\sigma(u)$ are involutions above the same element at $i$. Their difference belongs to $Q_i$ and is inverted by $u$. In the elementary quotient $Q_i/D_i^*=W_i$ it is therefore fixed by $A$, so it projects to $\ell_i$ by invertibility. By (365) the difference lies in $Q_j$. Hence $\sigma(u)\in Q_j$.

Also $\sigma(R)=R$ since $R=\widetilde{\ell_i}$. Thus $\sigma(U_j)\cap Q_j$ contains $R$ and $\sigma(u)\notin R$. Yet $\sigma(U_j)$ is not contained in $Q_j$, because its image at $i$ is $g E_i g^t$ and (365) holds. Hence the pair $U_j,\sigma(U_j)$ does not commute and its nontrivial projected image at $j$ has order strictly below $q^2=|U_j:R|$. Formula (346) gives $r=1$ for this new pair, contradicting MS-odd-point. This completes the proof of
$$
           q\ge4,\quad d=2,\quad\text{(344)}\quad\Longrightarrow
                      \quad q=4                                   \tag{366}
$$
in the symplectic row.

## 5. Checks and attribution

The calculations follow the two-kernel distinction in the [pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). The diagonalization in the proper case treats even two distinct scalar eigenvalues. The direct graph comparison in the full case uses two independent directions only. The last plane change uses the common intersection in (365), avoiding a multiplier calculation for $L/U$. In particular $T_*$ and $T$ are kept separate throughout.

| File | Git blob |
| --- | --- |

| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |
| S37RCom | 5777c41a6d3eedc4fe486f36308acaa46092d25b |
| S37RCov | dbfb9264fa0c61fae03c2a2bef4fd1ec24db15c9 |
| S37RRad | 9fd841b70afe1e1d0856051be7750d2115aec4f6 |
| S37RSmall | 1c36c70f8815e4d536aa5a1a9851fa80faef471c |
| S37RBg | aa52f7e2e7964ee48b6b7fc311c700485696e8b5 |
| S37RBig | 61037aa2ba2b2a83fc46a2fd1dae73e49a032843 |
| S37LSym | bca89dc0671777eed825e56746cf7c5118d27bd2 |
| S37LCase2 | 22e9362ffb2595302c9d4de59d298ded9320fcbb |
| S37LMain | 1405b0e65472a58df757847c052dd36e7922e50c |
| S37RMain | 8e8cfe241484feccbd07c8864f786448201da8ef |

* In (360) the central coordinates are defined from two separately chosen systems of functionals. Thus the same $R$ has two coordinate descriptions, and no linearity over $F$ of their identification is initially available.
* In the proper case the scalar operator on the quotient is used only after proving the kernels equal. The choice $s\ne0$ in §2 makes the affine equation meet each excluded direction in at most one vector. In the full case this freedom need not exist and is replaced by the graph comparison.
* The proof works with $q=8$. At $q=4$ the functions $a^2$ and $\sqrt a$ agree, and the conclusion of (363) is not asserted. The parameters $q=2$ and the binary alternating quotient are outside the hypothesis.
* The plane change is an automorphism of $T_*$. The two copies at the new pair use the individual action data already transported in (347). No extension of $\sigma$ to $T$ is needed.
* The calculations require additive maps on two- and three-dimensional field spaces, linear algebra, and subgroup comparisons in the two fixed tables. Choosing $g$ can be bounded by the number of two-by-two matrices. No unbounded iteration or computational exclusion is involved.

Local inputs by SHA-256 follow.

```
MS-odd-radical.md 56D6DA77D8508A367DA674BD8CEDDFF803CDEA313427C77736083EAF31CCAA84
MS-odd-point.md D5120E1A25F50BE531D1D1982D1C220B5E911DC3E35AF71C17F1BAA505CFB63B
MS-symplectic.md 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0
MS-two-sp.md 5F176EF209456084E1C811EF92A9FCFE654617283F4895D516D75734EB06BB71
```
