# Distance two in the projective linear row

Take PUHyp and $D_0\simeq{\rm PSL}_3(q)$, $q=2^k$, in the notation of [MS-offenders](MS-offenders.md), with critical distance $d=2$. We prove MS93ConclAS in this case. The possibilities are the single or double column, or the exceptional binary extension described in Case8. In particular if $V\ne U$ then $X=Z\oplus U$, $U$ is one natural column, $V$ is elementary abelian, and $V/U$ is another natural column for the same projection.

Fix a critical pair $a,b$ with common incidence group $T$. Use the supplied coordinates of [MS-offenders-linear](MS-offenders-linear.md), writing $Q_i,X_i,Z_i,U_i,V_i$ for the two transported sets of groups and $\pi_i:M_i\to M_i/Q_i$ for the projections. The reference to $Z_i$ here is to $C_{X_i}(L_i)$. In particular
$$
        [X_i,L_i]=U_i,\qquad C_T(U_i)=Q_i,\qquad [V_i,L_i]=V_i .
$$
For the last equality one can work modulo $[V_i,L_i]$ and apply the three-subgroups identity to $Q_i,L_i,L_i$, since $L_i$ is perfect and normal in $M_i$. Both $U_i$ and $Q_i$ are normal in $T$. Put
$$
                        E_i=\pi_i(U_j)\quad(\{i,j\}=\{a,b\}).
$$
These groups are nontrivial by (311)–(312).

## 1. A test for equality with the central module

We use the implication
$$
             [Q_a,U_b]\le X_a\quad\Longrightarrow\quad V_a=U_a .   \tag{322}
$$
Indeed the normal closure of $U_b$ in $M_a$ contains $L_a$. Its image in $M_a/Q_a$ contains the perfect group $D_a=L_aQ_a/Q_a$, since $E_a$ is nontrivial and centralizes neither $D_a$ nor its simple quotient by (310) and its proof. More explicitly the commutators with $D_a$ have nontrivial image in the simple quotient, so their normal closure there is full. Quasisimplicity gives containment of $D_a$. The remaining image of $L_a$ modulo the normal closure is then a perfect 2-group, hence trivial. Since $Q_a$ and $X_a$ are normal, the hypothesis now gives $V_a\le X_a$ and hence $V_a=[V_a,L_a]\le U_a$. The reverse containment follows by definition.

The following bound uses $d=2$:
$$
                [Q_a,U_b]\le Q_a\cap U_b=C_{U_b}(U_a).             \tag{323}
$$
Normality in the common $T$ gives the inclusion and (310) gives the equality. The same argument with any subgroup of $X_a$ in place of $U_a$ on the right still gives containment in its centralizer.

Consider first the two binary extensions in §4 of MS-offenders-linear.

* In the case $|U_b\cap Z_b|=2$, a nonidentity element of $E_b$ is a transvection by (321). On $U_b$ it has fixed space equal to its displacement space. Thus the right hand side of (323) lies in $[U_b,U_a]\le U_a$. We get (322).
* In the case $|X_b:Z_b U_b|=2$, a transvection on $X_b$ has rank two and no fixed vector outside $Z_b U_b$. For a lift in $U_a$ its displacement on $X_b$ belongs to $U_a$ by normalization, and belongs to $U_b$ since $M_b=L_b Q_b$ and $[X_b,L_b]=U_b$. It equals its fixed plane **on $U_b$**, since it has dimension two and the lift induces an involution. Thus $C_{U_b}(U_a)\le U_a$ again.

The first of these cases gives MS93Case8 by (321) and the second gives MS93Case4. In both the group tested in the conclusion is the actual $V_a=U_a$.

## 2. The two natural orientations of an elementary group

It remains to consider $X_i=Z_i\oplus U_i$ with $U_i$ the sum of $m=1$ or $2$ natural columns by (317)–(320). The groups $E_i$ act linearly on the columns, as follows. Their elements act semilinearly by (316) and the matrix-algebra argument of (320). A member with nontrivial field action has displacement spanning the full space over $F$. Otherwise a nonzero linear functional $\ell$ annihilating the displacement would satisfy $\ell(gv)=\ell(v)$ for all $v$, contradicted on scaling a vector on which $\ell$ does not vanish. All linear members of the same $E_i$ fix that displacement pointwise by (312), hence are trivial. Thus $E_i$ would inject into the cyclic field group and have order two. But $k\ge2$ in this case. On the opposite space a nonidentity linear element has rank at least $k$, and a field involution has rank at least $3mk/2$ by the fixed-vector bound of [Modules §2](../../B6/Modules.md). This contradicts (312). Hence the actions are linear, and the projection into the simple automorphism group used in (316) puts $E_i$ inside the inner group by the odd diagonal index. Thus $E_i$ acts by the same matrices on the $m$ columns.

On one column at $i$ let $s_i$ be the fixed codimension over $F$ and $w_i$ the displacement dimension. Quadraticity implies $1\le w_i\le 3-s_i$. The group $[U_a,U_b]$ has order $q^{m w_i}$ at either end, so $w_a=w_b=w$. Since the differences of $E_i$ map from the quotient by the common fixed space to the common displacement space, (312) gives
$$
                          q^{m s_j}=|E_i|\le q^{s_i w}.             \tag{324}
$$
For $m=2$ this forces $w=2$, $s_i=1$. For $m=1$ either $w=2$, $s_i=1$, or $w=1$ and $s_a=s_b$. Whenever $s_i+w=3$, the displacement space is the whole fixed space. Thus (323) puts $[Q_a,U_b]$ inside $[U_a,U_b]$ and (322) applies.

The only case left if $V_a\ne U_a$ is
$$
          m=s_a=s_b=w=1,\qquad E_a,E_b\text{ full root groups}.
$$
Here each $E_i$ realizes every addition from a one-dimensional quotient to a fixed line, by equality in (324). The fixed plane $C_{U_b}(U_a)$ has order $q^2$ and contains $[U_a,U_b]$ of order $q$. Hence (323) yields
$$
                     |[Q_a,U_b] U_a:U_a|\le q .                     \tag{325}
$$

## 3. The remaining layer of $V$

Omit $a$ from the notation. We have $V>U$ and put
$$
                          W=U\Phi(V)[V,Q] .
$$
This is a proper normal subgroup of $V$, normal in $M$. Indeed the Frattini quotient of $V/U$ is nonzero, and a 2-group acting on a nonzero binary space has nonzero coinvariants by applying the fixed-vector count to its dual. Thus $B=V/W$ is a nonzero binary $M/Q$-module. It satisfies $[B,L]=B$. The displacement bound (325) on $B$ is for a **whole root group**, so (115) of [MS-linear-root](MS-linear-root.md) on the action of $D$ gives $B$ natural or dual, with displacement order exactly $q$.

Since the action on $B$ can be calculated using $U_b$, equality gives
$$
                  [V,U_b]U\cap W=U,\qquad [W,U_b]\le U .
$$
Normal closure as in (322) implies $[W,L]\le U$. In particular $W/U$ is central in $V/U$, since $V\le L$. The commutator on $V/U$ is therefore an invariant bilinear pairing of a single natural or dual column $B$ to a fixed group. Such a pairing vanishes, by applying a determinant-one addition fixing $v$ and sending $z$ to $z+u$ for any $u,v$ and $z$ outside their span. In detail the addition fixes $u,v$, so the values on $(z,v)$ and $(z+u,v)$ coincide. The argument holds also in dual coordinates. Thus $V/U$ is abelian. The square homomorphism from it to the fixed group $W/U$ vanishes by $[V,L]=V$.

For each $y\in Q$ the commutator with $y$ on $V/U$ is a homomorphism into $W/U$ because $V/U$ is abelian. Conjugation by $L$ changes $y$ by elements of $V$, so this homomorphism is invariant and zero. We have proved $[V,Q]\le U$ as well, hence $W=U$ and $V/U=B$.

Squares on $V$ now map the elements of $V/U$ to $U$, independent of representative since $U\le Z(Q)$ has exponent two. There is a nonzero coset represented by an involution in $[V,U_b]$: the image has order $q$, and $[V,U_b]\le U_b$ by normality in $T$. Since $L$ is transitive on the nonzero vectors of either possible $B$, all squares vanish. It follows that $V$ is elementary abelian.

If the column $B$ were dual, then every commutator with a given $y\in Q$ would now define an $L$-map from $B$ to the natural $U$. Indeed $U$ centralizes $Q$ and $L$ changes $y$ by members of the abelian $V$. Such a map is zero by the same bilinear pairing argument. Then $V\le X$, contradicting $V>U$ and $[X,L]=U$. Thus $B$ is the natural column for the given projection, proving IsDoubleSL3Ext. The splitting result of [MS-self-extension](MS-self-extension.md) gives two natural copies on $V$ itself, exactly MS93Case5 with $X=ZU$.

## 4. Checks and comparison

For $V=U$ in the split natural cases the answer is MS93Case4 or MS93Case5 by the given action, including $X=ZU$ in the second case. This accounts for all possibilities from MS-offenders-linear. The present deduction uses the endpoint of S36 rather than the more general auxiliary statement S33w. Files compared at the pinned [MS93 source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93) include

| File | Git blob |
| --- | --- |
| S36 | 1e63faa16a303579ec9eaf3c05af8e6d8ec5a6ca |
| S36Ext4 | 68b89aa294cbbd3c205e07f960aba37f669d5745 |
| S36Inputs | dcde4d86dc96a5757b6fb049ed09eca85b86c0ca |
| S18Holds | b5779a8b09831fdb79d66c402e52e2f809969ca7 |
| SkConcl | e6693ca16d6f6ae6b06664de2b0bf87f637b2b0e |
| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |

* The groups $Q_a$ and $U_b$ are both subgroups of the **same** $T$ only because the distance is two. For a longer critical path one cannot simply transport either group to the other end in (323).
* In the binary nontrivial quotient case the test uses the displacement of $X_b$ by a lift in $U_a$, even though $X_b$ itself was not assumed to be generated by $K$ under $M_b$.
* The bound on $B$ is a displacement bound, not a fixed-codimension bound. To pass to $[W,U_b]\le U$ we use equality of orders under projection and the inclusion $[W,U_b]\le W$. The central-layer argument first factors the commutator through $B$ and only then asserts that $V/U$ is abelian.
* Squaring representatives in $V$ need not be additive at the start of the last paragraph. Transitivity and the presence of a nonidentity involutory lift suffice. The subsequent dual-column exclusion uses that $V$ is now abelian.
* The parameter $q$ is bounded by the member order of $U$ via the supplied projection. The other operations are projections, finite field and subgroup arithmetic, and Frattini and module calculations bounded by the ambient groups.

Local SHA-256 inputs follow.

```
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
MS-offenders-linear.md 336A429B446F11AEF555C10ADF7211F9475B8F28B524701846C0E1D22BE499DE
MS-self-extension.md 474F350F59ECF9A9A949ECEB64CE4978C3B2F325181DC02AECFEE21D19743A3B
MS-linear-root.md DF3E73E1EC0C7C45613C5AE501883BCCC084D2E72EB2772053303A091AB02054
Modules.md 06D678A98CDEB1030B92AE2D655868850E206E17C079E834DDEB8F9DA0577929
```
