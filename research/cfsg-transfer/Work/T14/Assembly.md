# Assembling the singleton in the common quotient

## 1. Consistent extra coordinates

We are in $Y=N/Q$ of [Local §5](Local.md). Use the image notation there. The paired case was excluded in [Pairs](Pairs.md). The singleton supplies an actual normal quasisimple $L_r$ in $C_Y(r)$ at each old prescribed sign $r$ on $R$, with projective space

$$
                 W_r=V_R\oplus D,\qquad 1\le c=\dim D\le4.
$$

Put $\widehat V=V\oplus D$, $m=n+c$. The type of the extra summand $D$ is constant, since all prescribed signs are conjugate by the old special group and the old complementary block is identified in (7) of Local. Equivalently choose coordinates at one sign and transport by $K$ to all others, keeping the prescribed identification on $V$. The projective action of $t$ on $L_r$ is the sign on $D$.

For disjoint signs $r,s$ put $W_{rs}=W_r\cap W_s$ and $P=W_{rs}\cap V$. The sign $s$ belongs to $K_{V_R}$ as a prescribed sign and therefore also to $L_r$, with matching coordinates. The perfect lifts

$$
                      (L_r)_{W_{rs}}=(L_s)_{W_{rs}}            \tag{1}
$$

are equal. Indeed both are components in $C_Y(r,s)$ by subnormality of the complementary block in the centralizer of a sign. Each contains the nonabelian old $K_P$, so they do not commute.

As in [ClassicalAssembly §1](../../HighRank/outer/ClassicalAssembly.md), the two projective coordinate maps on (1) differ by a unique matrix

$$
                           I_P\oplus h,\qquad h\in I(D),       \tag{2}
$$

where $I$ denotes all isometries, or the full linear group when there is no form. Here are the details. The transition fixes the image of the old special group pointwise. A semilinear similitude, or in linear type a possible duality, describes it by [Blocks §4](Blocks.md). It fixes the old matrix operations exactly since scalar displacement vanishes on that perfect group. Their moving space is $P$, and their common fixed space is $D$, by the elementary generators. In linear type a duality would identify the old action with its contragredient up to a field change. The elementary additions with fixed image line and distinct kernels would then have the same image line on the dual, which they do not. The restriction to $P$ is scalar. For example, in alternating and quadratic type it fixes all transvection lines or all singular lines, respectively. The lines of a totally isotropic plane detect every field change. Hyperbolic coordinate operations and the operations through residual vectors of [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md) then force scalars. The linear and unitary versions follow by the same elementary operations as in [TypeACharts §5](../../HighRank/outer/TypeACharts.md). Dividing by that scalar gives (2).

For three disjoint signs restrict further to their common complementary block. Perfect restriction is transitive, and the normalizing identity on its old part, of dimension at least $n-12$, is unique. Thus the three transitions in (2) compose to identity. By the disjoint-sign argument in [Pairs §1](Pairs.md), isometries of $D$ can be transported from a base sign by way of a common disjoint sign, independently of the choice, with agreement on every edge. Change extra coordinates accordingly. Every projective transition in (1) is now identity. This applies even to two possible labels of one support via the auxiliary signs.

For any proper block $B$ in $W_{rs}$ with perfect special group, the perfect lifts on $B$ now agree as actual subgroups and with their maps onto the **ordinary** special group $T(B)$. Indeed their images on the common projective block determine the ordinary representative by its identity on the complement. Alternatively any remaining block scalar discrepancy vanishes on the perfect lift. Smaller blocks will only be used with that ordinary map.

## 2. Relations in small dimensions

We sharpen [ClassicalAssembly §2](../../HighRank/outer/ClassicalAssembly.md). Work with an ordinary special group $T(Z)$ on a space of dimension $a$. Use letters labelled by a block of dimension $b_0$, and use only the indicated matrices there and their inverses. A block includes its complementary space in linear type. The dimension $L$ suffices for **all** local relations in each case.

| Family | $b_0$ | Letters | $L$ |
|---|---:|---|---:|
| Linear or Hermitian | 3 | all special matrices | 13 |
| Alternating | 4 | transvections | 16 |
| Quadratic | 7 | line radical operations $T_e(v)$ | 21 |

At $a\ge b_0$ these generate, as in Pairs §1. For the quadratic letters choose an axis $e$ and a partner $f$ forming a hyperbolic pair, and take $v$ perpendicular to this pair in the labelled block. The actual operation is supported on a nonsingular subspace of dimension at most four, by adding a partner for $v$ if needed. It is in the special group of every such supporting space by odd order and the reflection quotient. The letter groups on entire $b_0$-blocks are perfect. In the alternating case the operation needs only its direction vector.

Suppose letters are mapped into a finite group so that every identity relation inside a single block of dimension at most $L$ holds there. In a block the complements as well as the acting subspaces must be compatible. We prove that this gives a homomorphism on $T(Z)$. It suffices to test the local relations of length at most $4A+4$, where $A=q^{2L^2}$. Indeed the ordinary local groups have size at most $A$. Choose a word of length at most $A$ for each element, using the empty word for the identity, and test multiplication by one letter on these words.

Use descent on $a$, the assertion already holding when $a\le L$. Some label changes are allowed directly by the local tests. Equal ordinary transvections in distinct four-blocks are equal under the map by containing the two blocks in a block of dimension at most $2(4+4)-4=12$. For the same ordinary quadratic operation with two seven-blocks use $2(7+7)-7=21$. Here and below use [Pairs §1](Pairs.md), including its linear pairing estimate.

Take a base state $o$ and consider its transforms $y$. The states are a vector and covector paired to one in linear type, a unit vector in Hermitian type, an ordered hyperbolic pair in alternating type and a vector of a prescribed nonzero norm in quadratic type. The dimensions of their state blocks are $1,1,2,1$. Choose $s_y$ taking $o$ to $y$ inside a block containing both states of dimension $3,3,6,5$ respectively. The two-state estimate is at most three times the state dimension, and we can pad as indicated. Extend the adapted bases and adjust the determinant on the spare space. In quadratic type take a reflection matching the vectors or two reflections through their sum and the destination. Their difference and sum cannot both be singular. Both determinant and spinor corrections are available perpendicular to the destination vector, by the two norm classes of reflections in a binary nonsingular space. Choose $s_o=1$.

Fix word representatives for these transports inside the chosen blocks, in quadratic type padding the five-block to a seven-block. A different padding in quadratic type represents the same transport under the map, by the bound 21 on a block containing both seven-blocks.

With right actions consider

$$
                          s_y\,g\,s_{yg}^{-1}                   \tag{3}
$$

for a letter $g$. We can compute this product inside a block of dimension at most $L$.

* In linear and Hermitian type both transport blocks contain the base state. Thus the sum of the three blocks has dimension at most $3+3+3-1=8$ and has nonsingular rank at least three. The linear dual sum satisfies the same estimate since the state includes its covector. Completing gives dimension at most $2\cdot8-3=13$.
* In alternating type use the direction of $g$ and the two six-blocks, both containing the base pair. Their span has dimension at most $6+6+1-2=11$ and nonsingular rank at least six. Complete in dimension at most 16, and label the transvection afresh by a four-block there.
* In quadratic type use the actual five-blocks of the transports and a supporting space of dimension at most four for $g$. Their span has dimension at most $5+5+4-1=13$ and nonsingular rank at least five. Complete in dimension at most 21. Pad the transports to seven-blocks there and relabel $g$ as above.

Enlarge the containing space up to at least $b_0+\dim(o)$ when necessary, where $\dim(o)$ denotes the state block dimension. In each case (3) fixes the base state. Its stabilizer in this local group is the ordinary special group on the complement of the base state block. The linear covector eliminates the shear part. The quadratic restriction has the original determinant and spinor sign by decomposing into reflections in that complement. Express (3) by letters there using the local relations. For a word equal to identity the inserted transports cancel by tracking the successive states. We are left with an identity word on the complement of the base state, with all the required local tests inherited by restriction. This proves the descent.

For a bound in arithmetic, start with the representative and one-letter tests for the whole matrix group, with word lengths at most $2q^{2a^2}+1$. Each local replacement can use at most $A$ letters on the complement. Thus $(2q^{2a^2}+1)(4A+4)^a$ bounds the lengths during all levels of descent. This proves the assertion without quantifying over arbitrary presentations.

## 3. Two complementary charts suffice for a relation

Write $J=\langle L_r:r\rangle$. For two disjoint old signs,

$$
                             J=\langle L_r,L_s\rangle .        \tag{4}
$$

Indeed the old $K_{V_R},K_{V_S}$ generate $K$. In linear and unitary type use elementary and special plane operations and move a missing pair through a spare coordinate by signed exchanges. In symplectic type use hyperbolic bases with exchanges through a spare pair, obtaining the operations of [B5, Generators §4](../../B5/Generators.md). In quadratic type take a hyperbolic pair in the common complement. The two groups supply the line radical operations on either axis of the pair with residual parameters in the two complementary spaces. These parameters add to all residual vectors, giving generation by FixedGeneration §3. In each case generation modulo a central kernel gives equality by perfectness. Finally $K$ permutes all old signs transitively and transports the intrinsic $L_r$ to one another, proving (4).

Every block $B$ of dimension $l\le L$ in $\widehat V$ is contained in $W_r,W_s$ for **two disjoint old signs**. Indeed the complement of $B$ intersects $V$ in dimension at least $n-l$. In the formed case that intersection has radical of dimension at most $c$ since it has codimension at most $c$ in the nonsingular complement. In linear type use the common annihilator in $V$ of the $l$ defining covectors. Its intersection with the projection of $B$ along $D$ has dimension at most $c$. To see this, the part of $B$ projecting there maps injectively to $D$ by taking the other projection, since a vector of $B$ already in this annihilator is zero. Thus we can choose in $V$ at least $n-l-c$ dimensions disjoint from the projection of $B$ and in its specified complement. Take complementary spaces containing that projection. In either calculation $n-l-c\ge8$ in the first two rows and at least 12 in the third, where nine suffice for four hyperbolic pairs.

Every $b_0$-block $B$ therefore has a well-defined perfect lift $J_B$ mapping onto $T(B)$. Use any chart containing $B$. For two possible choices take a third old sign disjoint from the first two and $B$. In $\widehat V$ apply the estimate of Pairs §1 to the two old supports, $B$ and $D$. It has $j=8+b_0+c$ and $u\ge4+b_0$, leaving at least $n-12-b_0-c$ dimensions, enough in each row. Disjointness from $D$ ensures that the new sign can be taken in $V$. Agreement then follows by (1) and the ordinary coordinate comparison in §1. These lifts generate $J$ by generation on each chart and perfectness.

Choose any preimage of each labelled letter in its $J_B$. The choices on a $b_0$-block generate its perfect lift since its kernel is central and they generate the ordinary group there. Every identity relation on a block of dimension at most $L$ represents an element central in both $L_r,L_s$ from the preceding two-chart construction. Indeed all letter images there have their ordinary block matrices and so their product has trivial projective image on each chart. By (4) this element is central in $J$. This argument also deals with different representative choices. Section 2 now gives a surjection

$$
                        T(\widehat V)\longrightarrow J/Z(J).
$$

The target is nontrivial and centerless by perfectness of $J$. Since $T(\widehat V)$ is perfect with simple projective quotient, the kernel is the full scalar center. Hence

$$
                              J/Z(J)=S(\widehat V).             \tag{5}
$$

Each $L_r$ maps onto the **ordinary** special subgroup on $W_r$ in (5), with the specified further projective coordinates. These assertions hold on the generating letters and hence on the group. Also $K\le J$ by (4), with the corresponding coordinates on $V$.

## 4. Whole centralizers and ambient fusion

The group $C_Y(t)$ normalizes $J$ by the intrinsic characterization of $L_r$ and invariance of the sign class. The action of $t$ on (5) is the sign on $D$. This holds on the projective charts and hence on their ordinary special groups by vanishing of scalar displacement. In particular $t$ does not centralize $J$. If $C_Y(J)$ were even, it would have an involution fixed by $t$ by parity. Its image in $X_t$ would be the unique involution centralizing $M_t$ by (1) of Local. The unique involution in the odd fiber of the central $t$ in $C_Y(t)$ is $t$ itself, a contradiction. Thus

$$
                       |C_Y(J)|,\ |Z(J)|\ \text{are odd},
             \qquad N_Y(J)/J\ \text{is solvable}.              \tag{6}
$$

For solvability use Part I and the solvable outer group in the natural semilinear descriptions. An automorphism of $J$ trivial on (5) is trivial by perfectness.

The old prescribed signs have the ordinary support-four images in (5) by [Signs §1](Signs.md), computing their commutators on perfect containing old blocks. All ordinary or hyperbolic support-four signs in (5) are conjugate by special basis changes. Their unique involution lifts through the odd center form one class in $J$, called the signs of $J$. At any such sign $r$ the conjugate of the original $L_r$ is intrinsic in $C_Y(r)$ and normal there. It is the perfect lift in $J$ of the ordinary special group on the complement of the sign, by (5). Any disjoint sign belongs to this subgroup by the odd central kernel.

For disjoint signs $r,s$ of $J$ the equality (4) still holds. Apply the overlapping-block generation in its proof on $\widehat V$ and use perfectness. If $g\in C_Y(r)$, the image $s^g$ in $L_r$ is again a disjoint sign of $J$. Indeed compare the ordinary special representation of $L_r$ after conjugation with the semilinear or dual lift of the induced projective automorphism of $L_r/Z(L_r)$. Scalar discrepancy vanishes by perfectness. The image thus preserves the class of ordinary signs, and its involution lift in $J$ is unique. Consequently $g$ transports the two intrinsic groups in (4) to another such generating pair and normalizes $J$.

Return to $G$. Write

$$
               T/Q=N_Y(J),\qquad Q\le T\le N=N_G(W).
$$

Call an involution of $N$ good if its projection to $Y$ is a sign of $J$. They form a single $T$-class, by odd Sylow lifting along $Q$ and conjugacy inside $J$. For an original old sign $r$ we have $H_r\le N$ by Local §5, and now $C_Y(rQ)\le N_Y(J)$. Conjugating this inclusion and using the single class gives

$$
 \begin{gathered}
            H_t\le T,\qquad H_r\le T\quad(r\ \text{good}),\\
            r,\ r^g\ \text{good},\quad g\in G
                      \quad\Longrightarrow\quad g\in T .        \tag{7}
 \end{gathered}
$$

This uses the original whole centralizers, including their odd kernels. None of (4)–(7) requires simplicity of $Y$.

All constructions use finite tables, blocks and matrix spaces of size bounded by $q^{2m^2}$ for the enlarged special group, and the word bounds in §2. The transition consistency test uses only triples and one auxiliary sign. The passage from $Y$ to $G$ uses full subgroup preimages inside the given table.
