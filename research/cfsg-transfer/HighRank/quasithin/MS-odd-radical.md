# An odd normalizer index in the symplectic row

We begin the extra clause of MS93Case3. Use PUHyp at $D=LQ/Q=\mathrm{Sp}_4(F)$, $q=|F|=2^k\ge4$ and $d=2$. The module $W=U/C$, $C=C_U(L)$, is the natural symplectic column by (334), and
$$
                [Q,L]=U\le X=\Omega_1 Z(Q)
$$
by (336). Suppose in addition that
$$
                 T=O_2(N_M(T)),\qquad [M:N_M(T)]\text{ is odd}.  \tag{344}
$$
We reduce the claim $k=2$ to two calculations with automorphisms of a single 2-group. In particular the automorphisms used after the reduction need not extend to $T$.

## 1. Linear part and its three possible images

Write
$$
    \pi:M\to M/Q,\qquad T_* = T\cap(LQ),\quad
    K=L\cap T,\quad D^*=C_Q(L),\qquad B=\pi T_*.
$$
Then $T_*=KQ$, and $T_*$ is the full inverse image of $B$ in $M$. The action on $W$ of $T_*$ is by $B$. The action of $T$ is semilinear with kernel $Q$ and linear part exactly $T_*$ by (335) and MS-two-sp §1.

Fix a critical pair with common $T$ and copies indexed by $i,j$. Write $E_i=\pi_i U_j$ and $R=[U_i,U_j]$. The initial calculation of [MS-two-sp §1](MS-two-sp.md) gives $E_i\le B_i$ of order $q^r$ for $r\in\{1,2\}$, the same $r$ at both ends. In particular $B\ne1$.

In the quotient by $Q$ put $N=N_{M/Q}(T/Q)\cap D$. Then $B=O_2(N)$, since $N$ is normal in the full normalizer and (344) passes to that normalizer modulo $Q$. The odd index puts a Sylow group of $D$ in $N$. Choose coordinates placing the upper unitriangular symplectic group $S$ there, as in EvenFour §1. The possible groups $B$ are
$$
   S,\qquad H=\{u(a,b,0,d)\},\qquad G_0=\{u(0,b,c,d)\}.            \tag{345}
$$
Here $H$ fixes the point $F x$ for $x=e_1$ and acts trivially on $x^\perp/Fx$. The group $G_0$ fixes the Lagrangian $\ell=\langle e_1,e_2\rangle$ pointwise. Both are elementary of order $q^3$.

Indeed $C_W(B)$ is a proper nonzero $N$-invariant subspace. The only proper nonzero $S$-invariant spaces are the three steps of the standard flag. To see this choose a vector with last nonzero coordinate as far to the right as possible. Applying differences for the upper simple roots gives vectors ending successively one place earlier, using the entries $(1,2),(2,3),(3,4)$. Thus the space is the full initial segment. Taking a perpendicular if needed, $N$ stabilizes the standard point or plane. In its stabilizer the action on the point and the middle symplectic plane, or the action on the Lagrangian, has kernel respectively $H$ or $G_0$, by block matrices. These kernels are already in $S$. The possible 2-core of the image is determined by its two-dimensional action since any further point scalar has odd order. The image contains the full upper shear. If it stabilizes its fixed line, $N$ is upper triangular and $O_2(N)=S$. Otherwise a nontrivial normal 2-subgroup in that two-dimensional image would have an invariant fixed line, necessarily the line of the upper shear, a contradiction. This proves (345).

## 2. Replacing the incidence subgroup by its linear part

Put $D_i^{\rm mov}=[W_i,E_i]$, of field dimension $r$. We have
$$
             R=\widetilde{D_i^{\rm mov}},\quad
             U_i\cap Q_j=\widetilde{(D_i^{\rm mov})^\perp},
   \qquad E_i\simeq W_j/(D_j^{\rm mov})^\perp                      \tag{346}
$$
where a tilde denotes inverse image in the corresponding $U$. The isomorphism is $T$-equivariant with conjugation action on $E_i$. These are consequences of fixed-vector lifting, applied at both ends, and the last assertion about $R$ in MS-two-sp §1. In particular an element of $T$ centralizing $E_i$ acts trivially on a nonzero field quotient at $j$ and hence is in $T_{*j}$. This uses semilinearity and the equality of the field components on a space and its nonzero quotient.

If $B$ is abelian, this test gives $T_{*i}=T_{*j}$ by containment and order. If $r=1$ then $E_i$ consists of all transvections on a direction and the identity. That direction is fixed by $B_i$ since $E_i$ is normal in $\pi_i T$ and the scalars have odd order. Again $T_{*i}=T_{*j}$.

At $r=2$, the group $E_i$ fixes a Lagrangian pointwise. When $B=H$, equality of the linear parts forces $B_j$ to act trivially on the quotient in (346). This fails since $[W_j,H]$ has dimension three. To see it, vary the fourth column of $u(a,b,0,d)$. Thus $H$ gives only $r=1$.

When $B=S$, the fixed Lagrangian at $i$ is standard by the invariant flag proof in §1. The group $E_i$ is now an additive subgroup of order $q^2$ of the symmetric matrices
$$
                        \begin{pmatrix}b&c\\c&e\end{pmatrix}
$$
giving displacements from the dual plane to the Lagrangian. The full upper shear of parameter $t$ on the plane acts by congruence, adding $(t^2 e,t e,0)$ to $(b,c,e)$. If two distinct nonzero values of $e$ occur, the two additive subgroups of these differences, each of order $q$, intersect trivially. They would exhaust $E_i$ and force $e=0$. If only one nonzero value occurs, a nonidentity shear acts with binary rank one. Its lift acts by (346) on a two-dimensional field quotient at $j$, either linearly of binary rank at least $k$ or semilinearly with fixed-space dimension at most $k$ over the binary field. For this last bound, binary fixed vectors independent over the fixed field are independent over $F$, by applying the field change to a shortest normalized dependence and subtracting. Thus neither is possible. Finally if $e=0$ throughout, $S$ centralizes $E_i$, for the remaining elements of the Lagrangian radical commute with it. This forces equality of the linear parts and the same impossible three-dimensional displacement as for $H\le S$.

We have proved
$$
      T_{*a}=T_{*b},\qquad r=1\ \text{or}\ (r=2,\ B=G_0).          \tag{347}
$$
Henceforth use the common group $T_*$. It is also legitimate to replace a pair there by any two transported copies under $\operatorname{Aut}(T_*)$ for which the two $U$-groups do not commute. Indeed the kernel of each action on $U_i$ in $T_*$ is $Q_i$, and the opposite images are linear and nontrivial. The arguments of MS-symplectic §§1–2 giving (346) use just this mutual containment, the two normal abelian groups with quadratic action, and the known natural module. The order and perpendicular computations give the same $r$ on both sides. Statements about $M_i,L_i$ for these copies can equivalently be read in separate original tables transported only on $T_*$. No amalgam with these extra automorphisms is required.

## 3. Projected commutators without a multiplier hypothesis

Put $m=|Q:UD^*|$. We need the following facts.
$$
   Q'\le D^*,\qquad Q/D^*\text{ is elementary abelian},\qquad
              UD^*/D^*=W,\qquad m\le q.                            \tag{348}
$$
Since $[Q,L]\le Z(Q)$, the commutators of pairs in $Q$ are fixed by $L$. For any $z\in Q$, the map $g\mapsto gzg^{-1}z^{-1}$ on $L$ is a cocycle with values in $U$. It descends after projection to $W$ to a cocycle on $LQ/Q$, since at $L\cap Q$ its values lie in $U\cap Q'\le C$. The resulting map on $Q$ is a homomorphism by $[Q,U]=1$. A zero projected cocycle would give a homomorphism from the perfect $L$ to the fixed group $C$, hence precisely $z\in D^*$. On $U$ the image consists of all coboundaries, and $U\cap D^*=C$. Formula (2) of MS-symplectic and the scalar comparison in MS-two-sp §1 now give (348).

Conjugation by an element of $T_*$ on $Q/D^*$ adds to a class the coboundary represented by the value of this class as a cocycle at the corresponding element of $B$. This follows by writing the element as a product in $KQ$. In particular, for any pair in §2 with $E_i$ of order $q^r$, one has
$$
        Q_i\cap Q_j\le \widetilde{(D_i^{\rm mov})^\perp}D_i^* .   \tag{349}
$$
Indeed an element of this intersection commutes with $U_j$, so its cocycle vanishes on $E_i$. The no-invariant-polarization test (3) of MS-symplectic rules out every nonprincipal cocycle class: formula (2) for such a class would give a preserved polarization. For a coboundary its vector must be fixed, giving (349).

When $r=1$ we also have
$$
                     [U_j,Q_i]\le R D_i^*.                        \tag{350}
$$
In (2) a cocycle on a symplectic transvection $t$ takes values on the direction line of $t$, by the formula on transvections or orthogonality to the fixed hyperplane. Hence (348) gives (350) by (346). This discussion does not require the equality $L\cap Q=U$.

## 4. Checks

The [pinned source directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93) has the following comparison points.

| File | Git blob |
| --- | --- |

| SkItems | e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 |
| SkHyp | d0eb16adf6d32944150024779deaf5fc86cca1e7 |
| S37Main | 0390773e938adcbd202b131de46ab85d01370b37 |
| S37T1 | 65e0c1a16e5e0501a13ef965304db3bf8a05502f |
| S37Type | c013a882a9133cda3c2242a4648a7bad51969c42 |
| S37Ex | 5333714039b4ee2e905f644a71c859394376255c |
| S37Loc | 5769f462f78b450afa37cfd8c48f7ead5c0610e9 |
| S37LQ | 02663ec3f11565e5ae644f0914555757642db8fe |
| S37SQ | 27ace28ae3091b9b0e6dce4aa137cd77d572bb36 |

* Condition (344) is used for the full image list. A 2-subgroup of an upper group without the normalizer assumption need not be any of the three groups in (345).
* No field automorphism outside $T_*$ has been discarded from the original data. Equation (346) first compares the two linear parts in the full common group. Only after (347) do we allow new automorphisms on $T_*$.
* The upper-group description, fixed-space test and cocycles are finite-field computations. A quotient between the two four-dimensional natural modules in (346) is treated as binary unless semilinearity has been justified independently. For (348) the full cocycle space embeds in the list of functions from $\mathrm{Sp}_4(F)$ to $W$, and no search outside a primitive recursive bound is used.

Local inputs by SHA-256 follow.

```
MS-symplectic.md 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0
MS-offenders-sp.md FE68B7135B9EAD0D8ADFF59223F0F21CB0EEC5C194DCFAFD834852E84FD54459
MS-two-sp.md 5F176EF209456084E1C811EF92A9FCFE654617283F4895D516D75734EB06BB71
MS-offenders.md A6DF3EA16BD090A77A380F4BB58B1F33DFB935B19B1550323872A379929F7BB6
EvenFour.md 02B7CB00232CF07071F2E9DD03DEBF0247FE96786760AA7633EACC93D615535F
Critical.md B574B416B204A372C6521D3D3ACA5F1E33AC7590780C8CA93B4B14F6DDDCA800
```
