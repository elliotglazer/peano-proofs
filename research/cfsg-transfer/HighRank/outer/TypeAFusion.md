# Fusion at a large linear or unitary component

## 1. Statement

Use $A_n^\epsilon(q)$ and signs as in [TypeAFactors](TypeAFactors.md). Write $q=p^f$ odd and $n\ge 2052$. Let $G$ be finite nonabelian simple. For any involution $a$ write $H_a=C_G(a)$, $O_a=O_{2'}(H_a)$ and $X_a=H_a/O_a$. At one involution $t$ assume
$$
       M_t\triangleleft X_t,\quad M_t\text{ quasisimple},\quad
       M_t/Z(M_t)=S_t=A_n^\epsilon(q),\quad
       r_2(Q_t)=1,\qquad Q_t=C_{X_t}(M_t).                 \tag{1}
$$
Transport this notation by conjugation to the other members of $t^G$. It is unambiguous by normality. In (1) the center of $M_t$ is a 2-group since $O(X_t)=1$. The image of $t$ belongs to $Q_t$. We do not assume that the original component has lifted through $O_t$, or that $X_t$ splits. No catalogue or size hypothesis on other sections occurs here.

For $x\in (t^G\cap H_t)-\{t\}$ consider its action on $S_t$. Such an $x$ exists by [III.1](../../RankTwo/01-isolation.tex), and the action is nontrivial. Indeed a trivial action centralizes the perfect central extension and would give a four in $Q_t$, since the kernel of $H_t\to X_t$ is odd.

We prove the following alternative.

* Every such $x$ acts on $S_t$ as a linear sign of support one or two.
* For each canonical sign $v$ of support four in $M_t$, lifted as an involution in $H_t$, there is an element of $H_v$ conjugating $t$ to $tv$. If $w$ is another such sign on four disjoint coordinates in a common basis and the two lifts commute, then the conjugation at $v$ can be chosen to centralize $w$. In particular
$$
              t\ \sim_{C_G(v,w)}\ tw                         \tag{2}
$$
by interchanging the roles of $v$ and $w$.

The terminology of canonical signs is justified next. All projections through odd kernels below use the following two facts. A subgroup of 2-power order lifts isomorphically by Sylow, and lifts of a fixed 2-subgroup are conjugate by the kernel, by taking Sylow conjugacy in its preimage. In particular the centralizer of a lifted involution maps onto the centralizer of its image. When using the same letter for an element and its image, only the indicated odd kernel is suppressed.

## 2. The actual signs in a cover

Take the projective action on a space with a chosen basis, orthonormal in the unitary case. Use $M=M_t$. On a prescribed coordinate pair the special two-dimensional group in $S_t$ is a faithful copy of $\operatorname{SL}_2(q)$, also in the unitary case by the hyperbolic coordinates of [Generators §5](../../B5/Generators.md). Lift it by generating with the unique $p$-elements over the $p$-elements. This gives an **isomorphic** copy by [FourAxes §1](FourAxes.md), whose quaternion Sylow calculation and central transfer use only that the group below is $\operatorname{SL}_2(q)$. This includes $q=3$. Disjoint copies commute by uniqueness of the $p$-lifts.

Write $z_{ij}$ for the central involution of this copy on coordinates $i,j$. All these involutions commute since each normalizes every copy. For distinct $i,j,k$ the signed exchange $s$ of $i,j$ with two-by-two matrix
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ in the lifted group satisfies
$$
         s^2=z_{ij},\qquad s^{z_{jk}}=s^{-1},\qquad
         z_{jk}^s=z_{ik}.
$$
The middle equality follows by computation inside the faithfully lifted group. Thus $z_{ij}z_{jk}=z_{ik}$. Products belonging to even subsets of coordinates are therefore independent of pairings and multiply by symmetric difference. These are the canonical signs. We make no assertion at this stage about the image of the whole set of coordinates.

More generally a canonical sign on an even-dimensional block is independent of coordinates within the block and within its specified complement. Indeed it centralizes the lifted special groups on both blocks by uniqueness on $p$-elements. The two-coordinate groups generate the special groups by elimination and [FixedGeneration §6](FixedGeneration.md). A change of basis within each block can be made special by rescaling one basis vector and such rescaling does not change any pair subgroup. The same argument permits conjugacy of signs on arbitrary decompositions of a fixed size, using perpendicular complements for unitary groups. The actions induced by semilinear maps and dualities take pair groups to pair groups in the transported or dual basis. They preserve the canonical signs as well. We will only use this last assertion for automorphisms which occur on the cover, or for comparisons by the commutator calculation of §4.

## 3. A common group at commuting conjugates

Fix $x$ as in §1. In $F=H_x\cap H_t$ we compare the two surjections onto $C_{X_t}(x)$ and $C_{X_x}(t)$. The matrix types in [TypeAFactors §3](TypeAFactors.md) are available on both sides. Call a nonabelian simple factor relevant here if it contains both a quaternion group of order eight and a four. This test separates the natural large blocks from any possible centralizer at (1).

Indeed the Sylow 2-subgroups of $Q_t$ are cyclic or generalized quaternion by [II.1](../../Embedding/01-reduction.tex). Their sections are cyclic, dihedral or generalized quaternion, as follows directly from the rotation subgroup of index two and the inverter, whose square is central of order at most two. None contains both a four and a quaternion group. The same applies to subgroups and sections of $Q_t$ by lifting Sylow subgroups. Quotients of $X_t/(M_tQ_t)$ are solvable by the projective automorphism descriptions in [Linear](../balance/Linear.md) and [Unitary](../balance/Unitary.md). The kernel on the simple quotient of $M_t$ is exactly $Q_t$ by perfectness.

Thus all relevant factors of $F$ occur inside the preimage of $C_{M_t}(x)$. Its image in $S_t$ contains the derived group of $C_{S_t}(x)$ by the central displacement calculation of [FixedGeneration §1](FixedGeneration.md). In particular all fixed $p$-elements admit unique fixed $p$-lifts in $M_t$. In the table for a linear or unitary ambient group, the relevant factors are precisely the following.

* For a split action take all special blocks of dimension at least three. These contain an actual special two-coordinate group and a four of signs, even for dimension three. Two-dimensional factors have at most the projective linear simple quotient with dihedral Sylow 2-subgroups.
* For any other action take the one large displayed block. The linear and unitary assertion is as above. In symplectic and orthogonal groups here the special linear operations on at least four hyperbolic pairs and their duals, with unused coordinates, already give both subgroups.

Let $D_t$ be the product of the terminal derived groups over these blocks inside $C_{M_t}(x)$, taking their full inverse images through the central projection first. Thus $D_t$ is perfect, maps onto the product of the projective simple blocks and has central kernel for that map. To see the latter assertion in the presence of several blocks, the natural commuting special groups have direct product after quotient by their individual scalar centers. Their lifted product is generated by $p$-elements, which lift uniquely and commute across the blocks. Elements mapping to block scalars centralize these generators. A perfect central extension of a perfect block is obtained by taking the terminal derived group in its preimage, which contains the unique $p$-lifts since its quotient in that preimage is central abelian of 2-power order. The relevant special groups are generated by $p$-elements as in [TypeAFactors §2](TypeAFactors.md). The product used for $D_t$ is normal in $C_{X_t}(x)$ by the matrix descriptions, allowing a permutation of equal blocks. Equivalently its simple labels form the relevant factors of the terminal derived product in the fixed group modulo its solvable radical.

In $F$ take the terminal derived group $D$ of the preimage of $D_t$. This is a perfect normal subgroup mapping onto $D_t$ with odd kernel. It has only relevant nonabelian factors and $F/D$ has none. Constructing it from $x$ instead gives exactly the same group. Indeed the image of either perfect subgroup modulo the other would have only solvable factors and therefore vanish. Thus $D$ maps onto $D_x$ with odd kernel as well. On either side division by its largest solvable normal subgroup identifies $D$ with the product of the projective simple blocks just listed. The identifications on the two sides agree up to factor permutation and isomorphisms of factors, since the simple direct factors are the minimal normal subgroups.

## 4. Comparing the two actions

If the split support and its complement are both at least three, the two relevant factors force the same situation at the opposite endpoint. Their dimensions agree up to exchange by the defining-prime parts in [TypeAFactors (2)](TypeAFactors.md). The split action of support one or two has just one relevant factor with $v_p$ of its order greater than $fn^2/3$. In all other cases there is one relevant factor, with $v_p$ divided by $f$ as follows.

| Fixed natural simple quotient | $v_p/f$ |
|---|---|
| $\operatorname{PSL}_{n/2}(q^2)$ | $n(n-2)/4$ |
| $\operatorname{PSL}_n(s)$ or $\operatorname{PSU}_n(s)$, $q=s^2$ | $n(n-1)/4$ |
| $\operatorname{PSp}_n(q)$ | $n^2/4$ |
| $\operatorname{P}\Omega_n^\pm(q)$, $n$ even | $n(n-2)/4$ |
| $\operatorname{P}\Omega_n(q)$, $n$ odd | $(n-1)^2/4$ |

The first and fourth rows are separated by the orders $q^2,q$ of the respective Sylow $p$ centers. The two signs within the second and fourth rows are distinguished by the order formulas and estimates of [TypeAFactors §§2,5](TypeAFactors.md). Consequently there is a common matrix type across the edge. In the table a natural sign of support four over $q^2$ in the first row, or eight over the displayed parameter in all other rows, is transported to a sign of the same support. This follows from the natural semilinear and dual automorphism descriptions cited in [FixedGeneration §1](FixedGeneration.md). In the first row the ambient support is eight at both endpoints, by scalar restriction or the paired dual action.

In split blocks of size at least three we need the **exact** transport of canonical signs on a pair of coordinates. Choose generators of a quaternion subgroup in the two-coordinate group. Their commutator is $z_{ij}$. Lift the two generators into $D$ using its surjection onto $D_t$. At the other endpoint they project, on the matching simple block, to the two images under a semilinear or dual change of coordinates. Thus they can be represented by two elements in the corresponding lifted two-coordinate group there. Their actual images in $D_x$ differ from those representatives only by central elements, since their other simple coordinates are trivial and the kernel on the product is central. Their commutator is exactly the canonical pair sign there. This proof works even for the block of dimension three at $q=3$. For a product of pair signs make the calculation with a common transported basis. Taking a 2-part after lifting any such product into $D$ does not change the two involutory images. It gives an actual involution whenever one of them is nonidentity because the kernel to $D_t$ is odd.

## 5. Getting support four from a split pair

Suppose both split dimensions are at least three. Choose two negative and two positive coordinates. Let $d$ in $D$ be an involution obtained as in §4 from the product of the negative pair sign and the positive pair sign. It is a canonical sign of support four at **both** endpoints.

At $t$ the element $x$ inverts the signed exchange on a mixed pair, by its action on the lifted two-coordinate group. The product of signed exchanges on the two disjoint mixed pairs therefore conjugates $x$ to $xd$ in $X_t$. The assertion lifts to conjugacy in $H_t$ by the odd kernel. Hence $xd$ is a conjugate of $x$, with $d$ a canonical sign of support four at $x$. Transporting back to $t$, and applying conjugacy of all such signs in §2 and conjugacy of lifts, gives
$$
               tv\sim_G t\qquad\text{for every }v
                    \text{ as in §1}.                          \tag{3}
$$

## 6. Reducing the other rows to split pairs

Here the single relevant factor belongs to the table in §4. We construct a displacement in $M_t$ on four coordinates, repeat it on a disjoint isometric copy, and use the product. This last step ensures membership in $D_t$ without making any assumption about a multiplier of the fixed group.

For each case we exhibit an element $g$ of the lifted group supported on a four-space $U$ with
$$
              d=(g^x)^{-1}g
$$
the canonical sign on $U$. Thus $x^g=xd$ in $X_t$. The decomposition $U\oplus U'$ used with this sign is respected by the defining action (using perpendicularity for a polarity). The sign is fixed by $x$ either directly or by the displayed formula, since the displacement is an involution.

* For the nonsplit linear action, take two lines over the quadratic extension in the fixed group. On each choose a basis $e,Ae$ over the ground field, where $A$ gives the action and $A^2$ is scalar. The two lines of this basis are exchanged. For the unitary action with two totally singular dual eigenspaces take two paired hyperbolic planes. A dual pair $e,f$ with $h(e,f)=1$ gives perpendicular nonsingular lines on $e+f,e-f$ exchanged by the action; rescale to unit vectors. In either case take $g$ the canonical sign on the first line in each pair. Its conjugate is the complementary pair sign within $U$.
* For a linear field involution over $q=s^2$ take a fixed basis. On each of two coordinate planes use $g_i=\operatorname{diag}(c,c^{-1})$ with $c^s=-c\ne0$. Use the product of their lifts for $g$. On either plane the action sends $g_i$ to $-g_i$. For a linear graph-field involution take the form orthonormal and instead use $c^{s+1}=-1$, giving the same result by inverse conjugate transpose.
* For a linear polarity from a symmetric form take two hyperbolic pairs. On each take a similitude of multiplier $-1$ and determinant one, for example exchange followed by scaling one entry by $-1$. Inverse adjoint sends this element to its negative. For unitary conjugation with symmetric fixed form take the two hyperbolic pairs over the fixed field. Write $\bar c=-c\ne0$ in the quadratic field and $\lambda=1/(c\bar c)=-1/c^2$. On each plane take a real similitude $r$ of multiplier $\lambda$ and determinant $-\lambda$ by scaling and exchange. Then $cr$ is special unitary and goes to its negative. Throughout these cases use the exact lifts on the two planes. In a unitary plane take any orthonormal basis when reading its central involution.
* For a linear polarity from an alternating form choose two symplectic pairs. The polarity takes the sign on the first coordinates of these pairs to the sign on their partners, since the dual basis with respect to the form exchanges the lines up to scalars. For unitary conjugation with alternating fixed matrix up to scalar, use two symplectic pairs $e,f$ over the fixed field. The lines on $e+\lambda f,e-\lambda f$ for $\bar\lambda=-\lambda\ne0$ are nonsingular and perpendicular for the Hermitian form and exchanged by conjugation. This follows by inserting them into the plane matrix $a\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ with $\bar a=-a\ne0$. Normalize the two lines separately and proceed as for the dual eigenspaces.

Take a second such four-space $U_1$ in the remaining coordinates. There is a $y\in D_t$ carrying the decomposition to that for $U_1$. Indeed the fixed large block is transitive on the indicated subspaces with complement. Use the special linear group to exchange the two quadratic two-spaces or the two ordinary four-spaces. In the formed cases exchange the two isometric summands, correcting determinant on unused coordinates if needed. For the orthogonal derived group the determinant and spinor sign can both be corrected there by the two norm classes of reflections from [TypeAFactors §2](TypeAFactors.md). These transformations belong to the displayed blocks and lift to $D_t$ by §3.

Now $g$ and $g^y$, and likewise their $x$-images across the disjoint spaces, commute by §2. Thus
$$
          x^{gg^y}=x d d^y,\qquad d d^y=[d,y]\in D_t.
$$
Here $d\in C_{M_t}(x)$ normalizes $D_t$. The product has support four on the quadratic extension space of the first row in §4, and eight on the natural fixed group space in the other rows. Lift $dd^y$ to an involution $u\in D$ through the odd kernel. The conjugacy $xu\sim x$ lifts in $H_t$ and the action of $xu$ on $S_x$ is a split linear sign of support eight by §4. Therefore the pair $x,xu$ satisfies the hypothesis of §5. This proves (3) also in the nonsplit and non-linear cases.

## 7. Fixing a second sign

Let $a=tv$ in (3). The pair $t,a$ has split supports $4,n-4$. The comparison of §4 applied inside the four-block shows that $v$ at the endpoint $a$ is again canonical of support four. To be explicit, the product of two disjoint pair signs in the four-block has image $v$ at $t$. The commutator calculation lifts this product to an involution in $D$ with that image and with the corresponding product at $a$. It equals $v$ after conjugacy by the odd kernel in $F$ of the projection at $t$, which preserves the canonical class at $a$. Conjugate $t$ to $a$ in $G$. The transported $v$ can now be brought to $v$ by $H_a$, giving the required interchanger in $H_v$.

This interchanger normalizes $F=C_G(t,v)=C_G(a,v)$. A sign $w$ as in §1 comes from the large complementary block in §4. The same comparison, including the odd-kernel conjugacy in $F$, shows that $w$ is a canonical sign on that block also at $a$. The transported $w$ has this description there as well. The special group on the block is transitive on these signs and its lifts are supplied by $F$. Correcting by an element of $F$ and by the odd kernel there brings the transported $w$ to $w$. This proves (2).

All the steps use subgroups, quotients, derived series and conjugator tests in the initial group or the stated matrix models. Each descending series stabilizes within the order of the finite table. Coordinates are chosen by finite basis and scalar searches over the fields of [TypeAFactors §6](TypeAFactors.md). No induction on an assertion about all simple groups occurs.
