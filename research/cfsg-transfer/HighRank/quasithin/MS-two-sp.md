# Distance two on symplectic four-space

Use PUHyp and (334) at $q=2^k\ge4$ with $D=LQ/Q=\mathrm{Sp}_4(q)$. Suppose $d=2$. Then
$$
                          V=[Q,L]=U\le X.                          \tag{336}
$$
The main issue is to exclude a second moving section when the projected critical groups are transvections on a single direction. We give a two-sided argument. The commutator pairing on the proposed second section will have vanishing diagonal against every element of a large elementary group. Such vanishing is impossible even on the graph twist.

## 1. Two point stabilizers

Take a critical pair $a,b$ as in (322)–(323), the incidence subgroup $T$ common to both, with $Q_i,U_i,V_i,X_i$ transported from $Q,U,V,X$. Write
$$
    C_i=C_{U_i}(L_i),\quad W_i=U_i/C_i,\quad
    \pi_i:M_i\to M_i/Q_i,\quad
    E_i=\pi_i U_j,\quad P_i=\pi_i Q_j,\quad R=[U_a,U_b]
$$
for $\{i,j\}=\{a,b\}$. Use the coordinates on $W_i$ in (334). The semilinearity in [MS-symplectic §2](MS-symplectic.md) also follows directly from (335). An operator implementing a field map composed with a symplectic change of basis differs from that semilinear transformation by a scalar. Indeed the centralizer on the binary space of the symplectic group consists of field scalars. An endomorphism commuting with all transvections preserves the image line of each. Comparing at $x,y,x+y$ for independent $x,y$ makes the multipliers the same even on proportional vectors, by an intermediate direction. A scalar multiple of a symplectic linear map in the image of a 2-group has scalar one by odd order.

By [MS-symplectic §§1–2](MS-symplectic.md), which use no minimality or longer-distance assumption, the following hold.

* The groups $E_i$ are nontrivial, linear and quadratic on the natural spaces. Their displacement spaces $D_i$ have the same field dimension $r$, either one or two, and $|E_i|=q^r$. Their common fixed spaces are $D_i^\perp$.
* For every linear element of $T$ on $W_i$, all lifts of its fixed vectors are fixed on $U_i$. In making this assertion the element belongs to $L_i Q_i$ by (335). The preimage in $U_i$ of $D_i^\perp$ is $A_i=U_i\cap Q_j$, by (310).
* The subgroup $R$ contains both $C_i$ and is the full preimage of $D_i$ at either end.

Also $|C_i|\le q$. Extend a binary linear functional of $C_i$ to $U_i$. Its displacements give a cocycle in the binary dual of $W_i$, modulo coboundaries independent of the extension. The resulting map is injective since an invariant functional on $U_i$ vanishes by $[U_i,L_i]=U_i$. The trace identification and formula (2) of MS-symplectic show there are at most $q$ classes. Indeed take a fixed quadratic form with the required polarization. The difference from any other is a linear functional squared, which in (2) gives a coboundary.

If $r=2$ then $D_i=D_i^\perp$, so $A_i=R$ and $[Q_j,U_i]\le R\le X_j$. This gives (336) by (322). Assume henceforth that (336) fails, at both ends by transport. Therefore $r=1$, and $E_i$ comprises all transvections of a single direction $D_i=F x_i$, together with the identity.

The group $P_i$ centralizes $E_i$ since $U_j\le Z(Q_j)$. It acts linearly on $W_i$. In fact a field component centralizing the full parameter group of transvections must fix every parameter, by writing the transformations on the one-dimensional space of their displacements in the endomorphism algebra. Equivalently every member of $Q_j$ fixes $R\le U_j$ pointwise and therefore fixes $F x_i$ pointwise. Hence $P_i$ is symplectic and fixes $x_i$. We claim
$$
                         C_{W_i}(P_i)=F x_i .                     \tag{337}
$$
A second independent fixed vector would be perpendicular to $x_i$ since $E_i\le P_i$. Their span would be a Lagrangian fixed pointwise. All displacements of $P_i$ would belong to this same plane, by taking perpendiculars. The plane lifts to an elementary abelian group centralized by $Q_j$ by the lifting rule, and contained in $A_i\le Q_j$. Thus $[Q_j,U_i]\le X_j$, impossible by (322).

## 2. A plane with central commutators

For either choice of $i$ select a Lagrangian $\ell_i$ on $x_i$ preserved by $T$. This is possible since $T$ normalizes $E_i$ and there are $q+1$ such planes. Write $B_i$ for its preimage in $U_i$. Thus
$$
                        R\le B_i\le A_i\le Q_j .
$$
Use symplectic coordinates adapted to the flag $F x_i<\ell_i$. The group $P_i$ is upper unitriangular, since its diagonal entries have odd order. With the notation $u(a,b,c,d)$ of [EvenFour §1](../../B6/EvenFour.md) its action on $x_i^\perp/Fx_i$ is the upper shear with parameter $c$. The coordinate $a$ is nonzero somewhere on $P_i$ by (337). The entire upper unitriangular group has class at most two, since multiplication adds the simple parameters $a,c$ and their common kernel is central. The group $c=0$ is elementary abelian. In particular
$$
                          [B_i,Q_j]\le R.
$$
Its projection to $D_i$ is onto, by varying a lift of the second basis vector over all field multiples for a fixed member with nonzero $a$.

Any $M_j$-normal subgroup of $Q_j$ lying in $Q_i$ is centralized by $L_j$. Indeed $U_i$ centralizes it, and the normal closure of $U_i$ contains $L_j$, as proved for (322). We show this test applies to a subgroup containing $[B_i,Q_j]$.

* If $c=0$ throughout $P_i$, then $Q_j'\le Q_i$ and one takes $Q_j'$.
* Otherwise the displacements of $P_i$ on $x_i^\perp/F x_i$ fill $\ell_i/F x_i$. Thus $B_i\le R[A_i,Q_j]\le RQ_j'$. Since $Q_j$ centralizes $R$, we have $[B_i,Q_j]\le\gamma_3 Q_j$. The latter lies in $Q_i$ by the class bound.

Consequently $[B_i,Q_j]\le C_j$, using $R\le U_j$. The onto projection and the bound on $|C_j|$ now give, in both orientations,
$$
    [B_i,Q_j]=C_j,\qquad |C_j|=q,\qquad
              C_a\cap C_b=1,\qquad R=C_a\times C_b .             \tag{338}
$$
In particular disjointness follows from the projection, not just the size of each subgroup.

## 3. Two normal closures

Use the $T$-stable plane chosen at the opposite end and form
$$
               N_j=\langle B_i^{M_j}\rangle U_j,\qquad
               J_j=\langle A_i^{M_j}\rangle U_j .
$$
Both are normal in $M_j$ and lie in $Q_j$. We have
$$
       [N_j,Q_j]\le C_j,\qquad n^2\in C_j\ (n\in N_j),
                 \qquad [N_j,L_j]\not\le U_j .                   \tag{339}
$$
The first two claims follow from (338) by normality and generation by involutions. To see the last, first note $V_j\le J_j$ by (323) and normal generation. If $[N_j,L_j]\le U_j$, then $N_j=B_i U_j$ since $B_i$ is $T$-stable and $M_j=L_j T$. Thus $A_i$ centralizes $N_j$ and so does $J_j$. Project to $W_i$. The group $\pi_i J_j\le P_i$ fixes $\ell_i$ pointwise. By orthogonality $[J_j,U_i]\le B_i\le N_j$. Normal generation gives $[J_j,L_j]\le N_j$ and hence $V_j=[V_j,L_j]\le N_j$. This gives $V_j\le U_j$, contrary to the assumption.

Set $H_i=\pi_i N_j$ and $s_i=\log_2|H_i|$. These groups contain $E_i$, and are elementary since $C_j\le U_i\le Q_i$ and (339) holds. Thus $k\le s_i\le3k$. Let $Y_i=N_i/U_i$, an elementary abelian $M_i/Q_i$-module with nontrivial $L_i$-action by (339). Then
$$
                         s_j\ge k+d_{Y_i}(H_i).                   \tag{340}
$$
Here is an index proof which does not require that $N_i$ be abelian. The elements of $N_i\cap Q_j$ commute with $N_j$ modulo $C_j$, by (339) at $j$. Thus the index of the fixed group of $N_j$ on $N_i/C_j$ is at most $2^{s_j}$. On the subgroup $U_i/C_j$ this fixed-group index is at least $q$. In fact even the commutator with $U_j$ fills $R$ before quotienting. Modulo $C_j$ its image has order $q$ by (338). More explicitly, every nonidentity transvection in $E_i$ on $W_i$ has rank $k$ over the binary field on $U_i$, by fixed-vector lifting. The joint movement modulo $C_j$ has index at least $q$ as follows.

An element $u\in U_i$ has $[u,U_j]\le C_j$ exactly when it acts trivially on $W_j$, hence when $u\in A_i$. The index $|U_i:A_i|$ is $q$. Projecting the fixed group on $N_i/C_j$ to $Y_i$ gives at most $C_{Y_i}(H_i)$ since $Q_i$ acts trivially there. Multiplication of the two indices proves (340).

Every nonidentity member of $H_i$ has rank at least $k$ on $Y_i$ by the tensor test in [MS-offenders-sp §1](MS-offenders-sp.md). This gives $s_j\ge2k$ for both choices of $j$. Also $d_{Y_i}(H_i)\le 2k$. Since the tensor lower bound is $3k$ for two or more slots, every nontrivial simple binary $S$-factor of $Y_i$ is natural up to a graph change. Here and below $S=L_iQ_i/Q_i$ in the indicated coordinates. On **each** such factor the fixed-space codimension of $H_i$ is at least $2k$. Indeed a group of order greater than $q$ cannot consist solely of transvections and the identity, in either choice of coordinates. Thus there is exactly one nontrivial simple factor and
$$
                s_a=s_b=3k,\qquad d_{Y_i}(H_i)=2k.               \tag{341}
$$

## 4. The incompatible commutator forms

In the coordinates of §2, $H_i$ is one of the two elementary groups $a=0$ or $c=0$ by its order. Since $[N_j,Q_j]\le C_j\le U_j$, we have $[H_i,P_i]\le E_i$, where $E_i$ is given by $a=b=c=0$. The $b$-coordinate of the commutator of two upper group elements is $a c'+a'c$, by multiplication. Since $a$ is nonzero somewhere on $P_i$, this forces
$$
                      H_i=\{u(a,b,0,d):a,b,d\in F\}.
$$
The displacements on $W_i$ fill $x_i^\perp$, as is seen on the fourth basis vector. Their lifts $[U_i,N_j]$ contain $R$ since $U_j\le N_j$. Thus
$$
              [Q_j,U_i]\le A_i=[U_i,N_j]\le N_j,\qquad
                             V_j\le N_j.                          \tag{342}
$$
The final inclusion follows by normal generation. It gives $[V_j,Q_j]\le C_j$ and $[N_j,L_j]=V_j$, since $V_j=[V_j,L_j]$.

Now $V_j$ cannot be abelian. If it were, the three-subgroups identity on $V_j,L_j,Q_j$ would yield $[V_j,Q_j]=1$, using $[Q_j,L_j]=V_j$ and $[V_j,Q_j,L_j]=1$. Also the square on $V_j$ would be a homomorphism into the fixed group $C_j$, so would vanish. Then $V_j\le X_j$ and (334) would give $V_j=U_j$.

Fix the index $i$ again and choose a binary functional on $C_i$ nonzero on $V_i'$. Commutation on $V_i$ followed by this functional gives a nonzero invariant alternating form on $V_i/U_i$, by (339) and $U_i\le Z(Q_i)$. This module has precisely the one nontrivial simple $S$-factor found in (341), since it is a submodule of $Y_i$ and $[V_i,L_i]=V_i\ne U_i$. It has no trivial quotient. Therefore it has a simple quotient $B$ of the indicated type, with fixed kernel by perfection of $S$. The kernel is in the radical of the alternating form since pairing with any fixed vector gives an invariant functional. We obtain a nonzero invariant alternating form $f$ on $B$.

On the other hand take $v\in V_i\le N_i$ and $h\in N_j$. Their commutator $w$ belongs to $N_i\cap N_j$ by normality in $T$, so $w^2\in C_i\cap C_j=1$. Also $v^2\in C_i\le U_j$ commutes with $h\in Q_j$. Thus conjugation by $v$ inverts $w$, whence $[v,w]=1$. Passing to $B$ gives
$$
                 f(z,(g-1)z)=0\qquad(z\in B,\ g\in H_i).          \tag{343}
$$
In the natural coordinates of $B$, possibly after the graph change, $f$ must be the trace of a nonzero scalar times the symplectic pairing. This follows by the nondegenerate trace identification and the endomorphism calculation of §1. The group $H_i$ contains a member of the large involution class. One choice has $a=c=0$, $bd\ne0$. It remains of that class after the graph change, by [EvenFour §2](../../B6/EvenFour.md). Its rank-two displacement is nonalternating, so the symplectic pairing of $z$ with $(g-1)z$ is nonzero for some $z$. Scaling $z$ realizes every field value by surjectivity of squaring, contradicting (343). This proves (336).

## 5. Verification and boundaries

* Formula (337) uses linearity only on the image of $Q_j$. The full group $T$ can still act semilinearly. For the choice of its invariant plane the count $q+1$ suffices.
* The class-two test in §2 is applied to an image. In the second case it puts $\gamma_3 Q_j$ inside $Q_i$, without requiring $Q_j$ to have class two.
* The commutator of $U_i$ and $U_j$ having order $q$ after quotient by $C_j$ does not alone bound the index of joint fixed points. The kernel on $W_j$ in the proof of (340) is needed.
* The two groups $N_i$ need not be transported copies of a single choice. Their definitions are paired at one incidence, and (340) is used in both directions. The argument neither assumes transitivity on critical ordered pairs nor compares the sizes of the two normal closures.
* At $q=4$ the bound on invariant polarizations used from MS-symplectic is strict. No such step is being taken at $q=2$. All module tests refer to the bounded operations in (334). Two planes, normal closures inside the two finite tables, and quotients of these groups suffice for the new calculation.

The claim gives S36 in the present row, including the alternative IsSp4DerSec for the kernel in $U$. The odd-normalizer clause S37 is separate. The proof uses the same two normal closures idea as the following [pinned source files](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). The index (340) and the direct nonalternating-class test replace the general module lemma used at that stage.

| File | Git blob |
| --- | --- |

| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |
| S36Sp | 3264f8898bb46febce00f41fafe9c7a0c2455822 |
| S36SpPair | 16c58eea7a75a1fb4d7a5d08dd956a2f42cbd8f4 |
| S36SpLine | 72498a141ab64f484b7083c42c2bb754ea67764c |
| S36SpY | 5b72cd7e5407dea185ef63857e158c5cfd09f499 |
| S36Sp5c | b624908851198e938586616679b8c89c54d5948c |
| S36SpECore | b51eb7a7c174d9f8fb9eddc823c907c45a5c9ad0 |
| S36SpE | d28c2c469228d64453768fc64706466583f6ad05 |

Local inputs by SHA-256 follow.

```
MS-symplectic.md 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0
MS-offenders-sp.md FE68B7135B9EAD0D8ADFF59223F0F21CB0EEC5C194DCFAFD834852E84FD54459
MS-two-linear.md 9C58D55D2627E183392A172CABE77DDB23A21E7E6BCC374D5B0A5FC575C083A9
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
EvenFour.md 02B7CB00232CF07071F2E9DD03DEBF0247FE96786760AA7633EACC93D615535F
Critical.md B574B416B204A372C6521D3D3ACA5F1E33AC7590780C8CA93B4B14F6DDDCA800
```
