# A common orbit and chart argument

Use [ExceptionalPoints](ExceptionalPoints.md). In each of the four rows give a nonzero parameter $d\in D=D_v$ rank one if $d^\#=0$, rank two if $d^\#\ne0$ and $f(d)=0$, rank three if $f(d)=1$. Here $\#$ is the formal derivative of the cubic, in dual coordinates. In the two determinant cases it is the adjugate under the trace pairing, by the cofactor expansion. The Hermitian pairing is nonsingular over the binary field by the field trace on off-diagonal pairs. In the alternating case $\#$ is the four-index Pfaffian map on bivectors with values in the fourth exterior power, identified with dual bivectors by the volume element. Thus these ranks are ordinary matrix rank for determinants and half the alternating rank for the Pfaffian. In the last row the 45 triples of [Cayley §4](../../HighRank/large/Cayley.md) specify the formal polynomial. Euler's identity gives $\langle d,d^\#\rangle=f(d)$ in each case. Polarizing $\#$ gives the trilinear contraction $T$. The same conventions apply in the dual coordinates.

## 1. Ranks and tangent residues

Write $E=X_v/\langle v\rangle$, dual to $D$. In either space the linear subgroup from [ExceptionalPoints §4](ExceptionalPoints.md) acts transitively at each rank. For the three matrix rows use reduction to diagonal or paired form, correcting determinant on an orthogonal line or within the radical in the Hermitian row. For the last row see [CubicOrbit §1](../../HighRank/large/CubicOrbit.md). If a derivative coordinate is nonzero, move it to the first one by weight permutations, giving $Q(p)=1$ in $(x,\xi,p)$ coordinates. Then (3) of ExceptionalPoints clears $\xi$ and the block even isometries move $p$ to a fixed norm-one vector. The bit $x$ is $f$. If the derivative vanishes, first move a nonzero coordinate into the ten-space, now singular. The spin derivative gives $C_p\xi=0$ so (3) again clears $\xi$, and the remaining derivative forces $x=0$. The block lifts preserve $\tau$ by Clifford covariance and hence belong to $H$ by the stabilizer proof. The dual group is the same matrix group since opposite letters are transposes.

The ranks $r_i$ of the contractions at the three parameters and the numbers of the first two ranks in the image $T(t,D)$ at a marked $t$ are

| Cubic | $r_1,r_2,r_3$ | Rank one, two in the image | Nonzero class residues there |
|---|---|---|---|
| determinant | 4, 6, 8 | 9, 6 | 9 |
| Hermitian determinant | 4, 6, 8 | 5, 10 | 5 |
| Pfaffian | 6, 10, 14 | 35, 28 | 35 |
| 45 triples | 10, 18, 26 | 527, 496 | 527 |

For the determinant a diagonal representative gives rank two on the diagonal and two per active index on off-diagonal pairs. For the Pfaffian the contraction is wedge multiplication, with image of dimension six at a single pair, dimensions $1+8+1$ from internal, mixed and external pairs at two pairs, and $12+2$ from mixed and active pairs at three. For the last row the first rank follows from the marked condition, and the other two from a nonsingular spin block and residual contribution two or ten according to the top bit. At a coordinate $t$ the contraction images are the complementary two-by-two or four-index block, or the ten-space. The class residue counts hold since $T(t,D)=(W_t\cap X_v)/\langle v\rangle$ by [Tensor (2)](../../HighRank/large/Tensor.md), and the second form determines exactly the class points there. Each occurring residue has both lifts by the additions at $v$. Thus rank one occurs and rank two does not.

Suppose a rank-three residue $a$ has a class lift $z\in X_v$. The group $P=D_v\cap D_z$ annihilates $a$ and is invariant under the stabilizer of $a$ on the point module, by lifting that stabilizer and correcting the lift of $z$ by $D_v$. It has no marked element since that would put $z$ in a translated block of the preceding table. In each case $P=0$.

* Use [TenOrbit §1.1](../../HighRank/large/TenOrbit.md) at the identity matrix. The trace-zero hyperplane is simple under the linear stabilizer. In binary coordinates the upper unitriangular group fixes a nonzero member of any nonzero submodule, necessarily a multiple of $e_{13}$ by commuting with the two adjacent elementary matrices. Its conjugates span. In Hermitian coordinates the norm-one projective matrices span by testing the three coordinate vectors and all $(1,r,s)$ with $rs\ne0$, summing over one unit parameter at a time to recover each trace coefficient. A nonzero submodule therefore has a member with nonzero diagonal after special unitary transport, and averaging over determinant-one phases gives a diagonal with two ones. Its conjugates $1+aa^*$ for all norm-one $a$ span the trace-zero space by the same test. This hyperplane contains a rank-one vector in both cases.
* Use [HalfSpin §1](../../HighRank/large/HalfSpin.md). A transvection of the symplectic form $a$ at $p$ gives difference $p\wedge d(a(p,-))$ on $d\in P$. A nonzero difference is marked. Otherwise $d\circ a$ is scalar since it preserves every line, and the inverse symplectic bivector evaluates to one on $a$ by the three active pairs.
* Use [CubicOrbit §2.1](../../HighRank/large/CubicOrbit.md) at $a=t+j+k$ in dual coordinates, $j,k$ one hyperbolic pair in the ten-space. On $D$ the block group on the other four pairs has the trivial three-space and three inequivalent simple eight-spaces, the natural and two spin modules. Simplicity follows by spanning of each natural orbit and the matrix units on each spin parity. Fixed dimensions under the insertion-plane shears are $4,1,4$, becoming $4,4,1$ after one pair interchange. Any submodule projecting nontrivially to one eight-space contains it by the direct sum of simple modules and inequivalence. Each contains a coordinate vector. On the remaining three-space the stabilizer induces every permutation by interchanging two indices and reflecting at $\theta$, and by swapping two hyperbolic pairs internally. A nonzero invariant subspace in the annihilator would contain $t+j$. For singular $r\ne0$ on the four remaining pairs, the symmetries at $j+k$ and $j+k+r$ together send $j$ to $j+r$ while fixing the dual sum. This gives the forbidden marked $r$.

Hence $X_v=X_z$ by the incidence identity [SharedSelection (1)](SharedSelection.md). In the determinant rows a second full-rank residue with leading entry one and lower block $\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ differs from the identity by rank two. In the other rows a rank-one summand of the diagonal triple differs from the triple by rank two. The sum of its class lift with $z$ is a class vector by the additions at $z$, impossible. Thus the nonzero class residues are precisely the rank-one vectors of $E$.

## 2. A common integer test

Write $h_i$ for the number of rank $i$ parameters and $j_i$ for those evaluating to one on the distinguished rank-one dual coordinate. Under $v^\perp\to D$ given by pairing with $E$, a fiber over a nonzero parameter has $2^{w-1}$ singular members by toggling the norm. Write $N_i$ for the number of class vectors there. The $D$-differences modulo $v$ have rank $r_i$ by the contraction formula. At rank three only the parameter itself can additionally stabilize a point, but at a singular vector its difference is $f(d)v=v$ by the norm equation. At the marked parameter $t$, the $2^{m-1}$ members in $W_t$ have second pairing one with $v$, and exactly half belong to the class. Consequently

$$
 N_1=2^{r_1}a,\quad N_2=2^{r_2}b,\quad N_3=2^{w-1}c,
 \qquad 1\le a<2^{w-1-r_1},\quad
 0\le b\le2^{w-1-r_2},\quad c=0,1 .
 \tag{1}
$$

In the Hermitian case $a=1$ by [TenOrbit §2](../../HighRank/large/TenOrbit.md). Indeed a class vector $p$ above $t$ is fixed by $t$ since $f(t)=0$. In $U$ its projection $z$ comes from $X_v\cap W_t^\perp$ by subtracting the known solution in $W_t$, so $A_v z=0$. The space $S=X_p\cap W_t$ contains its second perpendicular since $t$ fixes $p$, hence contains a symplectic maximal isotropic three-space. Its second-norm kernel is a plane by minus type. Its nonzero members $u$ are class points in $X_p$, so $p\in X_u$ and $A_u z=0$. If $z\ne0$ its annihilator is totally singular by the Clifford identity and has dimension at most two, putting $v$ on the plane and $p$ in $X_v$, impossible.

Put $n=|\mathcal O|$, $B$ the number of opposites of $v$, $r=n-2B$, $n_0=1+2h_1$. Sum $\sum_{p\in\mathcal O}(-1)^{(p,z)}$ over each of the two class lifts $z,z+v$ of a distinguished dual coordinate and average. Each sum is $r$ by transitivity, and the average counts only $p\in v^\perp$. Sum the squares of the original sums over all arguments and use orthogonality to get $2^{2w}n$, with class arguments contributing $nr^2$. Count the incidences of $t^\Gamma$ with $\mathcal O$. These give

$$
 r=n_0+\sum_i(h_i-2j_i)N_i,\qquad
 n=n_0+\sum_i(h_i+2j_i)N_i,\qquad |r|\le2^w,
 \qquad |I_t|\mid h_1 n .
 \tag{2}
$$

For the matrix rows use the complementary block counts and a pivot at the distinguished entry. The last row uses [CubicOrbit §1.1](../../HighRank/large/CubicOrbit.md). Over a nonzero singular ten-coordinate, the 256 rank-one lifts have 120 first bits one by the four hyperbolic pairs in the lift quadratic, and over zero there are 2296 such first bits. For the rank-three count the 496 nonsingular parameters contribute one bit per spinor with 32896 ones by eight hyperbolic pairs, and each of the 527 nonzero singular parameters contributes both bits at $120\cdot256$ spinors. This gives the following inputs and answers.

| Row | $h_i$ | $j_i$ | $\# I_t$ | $n$ |
|---|---|---|---:|---:|
| binary | 49, 294, 168 | 16, 144, 96 | 35 | 1395 |
| Hermitian | 21, 210, 280 | 16, 80, 160 | 27 | 891 |
| alternating | 651, 18228, 13888 | 256, 8960, 7168 | 135 | 75735 |
| 45 triples | 139503, 69193488, 64884736 | 65536, 34537472, 32505856 | 2079 | 277347807 |

For precision a finite derivation of uniqueness in (1)–(2) is the following loop, independently executed in [C6](Replay.md). For each of the two $c$ and each $b$ in (1), substitute $a=0$ in the expression for $r$ to get $r_0$. Put $u=(h_1-2j_1)2^{r_1}$. For $u>0$ intersect the interval of (1) with

$$
 \left[\left\lceil\frac{-2^w-r_0}{u}\right\rceil,
       \left\lfloor\frac{2^w-r_0}{u}\right\rfloor\right].
$$

For the Hermitian row use just $a=1$ and test the absolute value. At each remaining integer substitute into the plus-sign expression and retain a multiple of $|I_t|$ after multiplication by $h_1$. In each row exactly $(a,b,c)=(1,0,0)$ remains. Hand reductions are [TenOrbit §3](../../HighRank/large/TenOrbit.md), [HalfSpin §2](../../HighRank/large/HalfSpin.md) and [CubicOrbit §3](../../HighRank/large/CubicOrbit.md). This gives $B=2^{w-1}$ in every row. Thus $D_v$ is regular on opposites, and on every nonzero occupied perpendicular fiber it is transitive with no two points differing by $v$. In particular two distinct class vectors sum to a class vector precisely when they are incident.

## 3. Two charts and generation

Take opposite $v,u$. Use $E=X_v\cap u^\perp$, $D=X_u\cap v^\perp$, giving actual complementary representatives in $V=\langle u\rangle\oplus D\oplus E\oplus\langle v\rangle$. Their perfect pairing identifies $D=D_v$ and $E=D_u$ by the additions. For $t\in D$, the corresponding $h_t$ satisfies

$$
 \begin{aligned}
 h_tu&=u+t+t^\#+f(t)v,& h_tv&=v,\\
 h_td&=d+T(t,d)+\langle t^\#,d\rangle v,&
 h_te&=e+\langle t,e\rangle v .
 \end{aligned}
 \tag{3}
$$

To justify the choice of $\#$, [Tensor (2)](../../HighRank/large/Tensor.md) initially gives some $c(t)$ with the same polarization. The pair stabilizer induces the entire point quotient by regularity and acts dually on $D,E$. In each case the stabilizer of the distinguished rank-one parameter has no fixed vector in $E$.

* In the binary tensor row the first-factor stabilizer has no fixed covector by additions and the complementary linear group. In the Hermitian row the additions put the first line in the radical of a fixed form, and the remaining $\mathrm{SL}_2(4)$ admits no nonzero invariant Hermitian form, by transitivity and the sum of two orthonormal vectors. See [TenLayer §1](../../HighRank/large/TenLayer.md).
* For bivectors the additions put the first plane in the radical of an invariant alternating form. The linear group on the remaining four coordinates forces zero by a shear at a third index, as in [HalfSpin §3](../../HighRank/large/HalfSpin.md).
* For the last row the fixed functional vanishes first on the top and spin summands by [ExceptionalPoints (3)](ExceptionalPoints.md) and invertibility at a norm-one parameter, then on the ten-space by the block even isometries, as in [Freudenthal §1](../../HighRank/large/Freudenthal.md).

Thus $c$ and $\#$ both vanish on a spanning set, and their linear difference is zero. At rank one $h_tu=u+t$ implies $t$ too is a class vector by the additions at $u$. This accounts for every nonzero class residue in the other chart. The number of rank-one vectors evaluating to one on a fixed nonzero dual of each rank is respectively

| Row | Rank one | Rank two | Rank three |
|---|---:|---:|---:|
| binary | 16 | 24 | 28 |
| Hermitian | 16 | 8 | 12 |
| alternating | 256 | 320 | 336 |
| 45 triples | 65536 | 69632 | 69888 |

For the first three rows count the nonkernel first column with a second column evaluating to one, the norm-one columns modulo three unit phases, or the ordered basis pairs evaluating to one divided by six. In the last row 272 of the singular nonzero parameters evaluate to one on the representative pair sum by the 136 zeros on the remaining four pairs. Thus the last two entries are $272\cdot256$ and $2296+255\cdot120+272\cdot136$. Distinctness proves that native and transported ranks at $u$ agree, hence so do the cubics. The polarizations and vanishing on rank one give the reverse formulas for $k_s\in D_u$.

Here one can prove generation and primitivity simultaneously for all four rows, without counting Grassmannian or spinor orbits. In the two determinant rows take the three diagonal coordinates, in the bivector row three disjoint pairs, and in the last row any one of the 45 triples. Write $d_i$ for these three coordinates in $D$, $e_i$ for their duals. Each has rank one, and in either chart the derivative of the sum of the three is the opposite sum and the cubic is one. Also $T(d_i,d_j)=e_k$ for distinct indices. These identities follow directly from the displayed cubics, since each pair in the chosen triple has only the indicated completion. Hence $h_{\sum d_i}u=k_{\sum e_i}v$. The group $\langle D_v,D_u\rangle$ takes $v$ to $u$ and then reaches all opposites by regularity. For every rank-one $s$ in $E$ it reaches $v+s$ by $k_s$, then $s$ by the addition at $v$. Exchanging the two points gives all rank-one vectors in $D$ and $D_v$ fills their fibers by §2. Thus the group is transitive, contains every point group by equivariance and is normal in $\Gamma$. It lies in $L$ and therefore equals $L$ by simplicity.

The three nontrivial orbits at $v$ are the other incident points, the nonzero occupied perpendicular fibers taken together, and the opposites. Each contains adjacent members for the adjacency given by class sums. Use $e_k,v+e_k$ in the first, $d_i,d_i+e_k=h_{d_j}d_i$ in the second and $u,u+d_i$ in the third. The path $v,e_k,d_i,u$ meets all four orbits, so the graph is connected. Any nontrivial invariant equivalence relation identifies an entire nontrivial stabilizer orbit with $v$, hence identifies adjacent members. Transitivity on ordered adjacent pairs proves primitivity. This argument works already for $L$, since $L_v/D_v$ contains the linear subgroups used for rank transitivity. For the last row it is the argument of [Freudenthal §2](../../HighRank/large/Freudenthal.md).

## 4. The linear models

1. At width ten use [TenLayer §§2–3](../../HighRank/large/TenLayer.md). Take two three-spaces with bases $a_i,b_i$ over the binary or four-element field, paired hyperbolically in the Hermitian case. In exterior degree three $v,u$ correspond to the two volume vectors. The middle coordinates are $\sum t_{ij}a_i b_{\hat j}$ and $\sum s_{ji}a_{\hat i}b_j$, with hats omitting that letter from its volume product. In the Hermitian case keep the binary subspace of Hermitian coefficient matrices, spanning the full cube by taking two independent phases on each off-diagonal pair. The upper and lower block additions act by (3) and its reverse by expansion of minors. The binary cross-block additions generate all elementary matrices by commutators. For Hermitian blocks, the product of upper, lower inverse and upper at an invertible Hermitian matrix interchanges the blocks with these scalings. Composing with the ordinary interchange gives the two diagonal blocks with inverse adjoints. Every elementary matrix is a product of two invertible Hermitian matrices by taking the off-diagonal block with the chosen entry and its conjugate, and multiplying it by the elementary matrix to obtain another Hermitian matrix. Thus the full stabilizer of the first block occurs, its linear factor having determinant one by the special unitary condition. A totally isotropic three-space is moved to coordinate position by aligning its intersection with the first block, removing the remaining Hermitian graph and swapping individual pairs. This gives the full special unitary group. The exterior kernel fixes every three-space by annihilators and hence every line, so is exactly scalar. Thus $L$ acts as $\mathrm{PSL}_6(2)$ or $\mathrm{PSU}_6(2)$ with the stated binary cube. Its points correspond to three-spaces, totally isotropic in the latter case, since the stabilizer of the first block fixes its volume vector.
2. At width sixteen identify the four summands of (3) with even exterior degrees on six positions. A single pair acts by $1+c(e_i)c(e_j)$ and the opposite pair by the corresponding two deletions. Their commutators using a third index give the mixed shears. On the full exterior space their conjugation action is the entire $\Omega^+_{12}(2)$ by [SpinModels §§3–4](../../HighRank/large/SpinModels.md) with scalar kernel, trivial in the binary field. Restriction to the even space is faithful. The kernel there of Clifford multiplication at a singular vector determines that line, by testing all monomials $e_1e_j$ at the first vector and transporting. Thus $\Gamma=L$ is the even half-spin action. Its points correspond by annihilators to the family of maximal singular spaces of the six insertion positions. The common kernel of those six insertions is the volume line. Conjugating this fact and removing alternating graphs as in [HalfSpin §§4–5](../../HighRank/large/HalfSpin.md) gives intersection dimensions $6,4,2,0$ for the four orbits in order.
3. At width twenty-eight [Freudenthal §3](../../HighRank/large/Freudenthal.md) uses the 27-weight list $\mathcal B$ of Cayley and a perpendicular $\omega$ of norm squared $3/2$. Add the roots $\pm(b+2\omega/3)$ to the old 72. The letter with $b=P_6^-$ supplies node six, and the 56 weights are $\pm\omega,\pm(b-\omega/3)$. These lists are closed by the pairing test. For distinct old weights their pairing is $1/3$ for root differences and $-2/3$ for members of a triple. Match $v,u$ with $\omega,-\omega$ and middle coordinates with $b-\omega/3$ and its negative. Thus the new positive and negative root letters give precisely (3) and its reverse at each coordinate, and the old letters are the point-pair action on the middle two lists. This gives exactly the 56-dimensional binary root-generated matrix group. At each weight $a$, $X_a$ is spanned by that position and the weights pairing to $1/2$ with it, by transport from $\omega$. In particular the marked parameters are root involutions, by transitivity of the 27-dimensional action.

The loops in §§1–2 involve only fixed finite integer ranges, row reduction and counting. The dual coordinates and changes of basis in §§3–4 use bounded tables, with split field of at most four elements. This identifies $L$ inside the local quotient. The ambient 2-group lifts and indexed fixed-group computation still have to be matched.

