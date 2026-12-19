# The symplectic MS93 implication at arbitrary class

Use the group, critical distance and minimality assumptions (1) of [MS-linear](MS-linear.md) §1, without its linear hypothesis (2). Keep $X=\Omega_1 Z(Q)$, $Z_0=\langle\Omega_1 Z(T)^M\rangle$ and $U=[Z_0,L]$. Thus $U$ is elementary abelian in $X$, and $[U,L]=U$ since $L$ is perfect. Indeed in $Z_0/[U,L]$ the displacements of each element by $L$ are fixed by $L$ and give a homomorphism from $L$ into an abelian group.

Assume the supplied quotient and image are

$$
 C=C_U(L),\qquad V=U/C=F^4,\qquad L^V=\mathrm{Sp}_4(F),\qquad q=|F|=2^k\ge4. \tag{1}
$$

**Theorem S.** The action of $M$ on $V$ in the same coordinates has image $\mathrm{Sp}_4(F)$.

This gives the second natural implication of [EndConcl](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S34DAsm.lean#L79-L84). The other disjunct in [IsSp4U](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkItems.lean) already gives IsSp4Full with $k=1$. No splitting of $U$ over $C$ or condition on $X/U$ is assumed.

## 1. A cocycle and a fixed-vector lifting rule

Write $S=\mathrm{Sp}(V)$ and use its alternating pairing $\langle\ ,\ \rangle$. For any cocycle $b:S\to V$ with $b(gh)=b(g)+g b(h)$, either $b$ is a coboundary, or for some $\kappa\in F^\times$ and quadratic form $P$ with this polarization,

$$
 \langle z,b(g)\rangle=\kappa\sqrt{P(g^{-1}z)-P(z)}
                  \qquad(z\in V,\ g\in S).                          \tag{2}
$$

In particular $\langle z,b(g)\rangle=0$ whenever $gz=z$, also in the coboundary case.

Here is a proof. For $v\ne0$ put $t_v x=x+\langle x,v\rangle v$. These transvections generate $S$. Indeed nonorthogonal nonzero $x,y$ can be matched by the transvection with vector $(x+y)/\sqrt{\langle x,y\rangle}$. Other pairs can be matched through a vector nonorthogonal to both. After fixing a first vector $e$ the same argument matches partners in $\{x:\langle x,e\rangle=1\}$ using differences perpendicular to $e$. The intermediate vector when needed is chosen in this affine space outside two proper affine hyperplanes, possible since $q>2$. Fixing this pair reduces the dimension by two.

For independent perpendicular $v,w$, comparing the cocycle on $t_v t_w=t_w t_v$ gives $(t_v-1)b(t_w)=(t_w-1)b(t_v)=0$ by independence. Along with $t_v^2=1$ this gives $b(t_v)=f(v)v$. From $t_v t_w t_v=t_{w+c v}$ for $c=\langle v,w\rangle$ we obtain
$$
                  f(w+c v)=f(w)+c f(v).
$$
In particular for $\langle x,y\rangle=c^2\ne0$ one has
$$
           f(x+y)=f(x)+c f(y/c)=f(y)+c f(x/c).
$$
Consequently $f(x)+c f(x/c)$ is a constant $a(c)$ on $V^\#$. Any independent pair of nonzero vectors has a common partner pairing to $c^2$ with both, and dependent vectors can be compared through a third direction. We have $f(cx)=c f(x)+a(c)$ and $a(cd)=c a(d)+a(c)$. Commuting $c,d$ with one of them different from one gives $a(c)=\kappa(1+c)$ for a fixed scalar $\kappa$.

Define $h(v)=f(v)+\kappa$ on $V^\#$ and $h(0)=0$. Then $h$ is homogeneous and
$$
            h(x+y)=h(x)+h(y)+\kappa\sqrt{\langle x,y\rangle}.
$$
For nonorthogonal vectors this follows from the formula for $f(x+y)$. For orthogonal independent vectors compare $h((x+y)+z)$ with $h(x+(y+z))$ using $z$ having distinct nonzero pairings with $x,y$. For dependent vectors use homogeneity. If $\kappa=0$, $h$ is linear and the cocycle is the coboundary of its representing vector by the values on transvections. Otherwise $P=(h/\kappa)^2$ is a quadratic form with the required polarization. The right side of (2) is linear in $z$ since the polar terms cancel, and defines a cocycle by substitution. Its values on $t_v$ are $\kappa(\sqrt{P(v)}+1)v=f(v)v$. Generation proves (2).

**Lifting rule.** For $g\in LQ$, every lift to $U$ of a vector of $V$ fixed by $g$ is fixed by $g$.

In fact let $h$ be any binary linear functional on $U$. The difference $g h-h$ for the contragredient action vanishes on $C$ and defines a cocycle with values in the binary dual of $V$. Identify that dual equivariantly with $V$ by the trace of the symplectic pairing. The trace is nonzero since its polynomial $\sum_{j=0}^{k-1}x^{2^j}$ has degree less than $q$, and the pairing is therefore nondegenerate over the binary field. The cocycle factors through $LQ/Q$, since $Q$ centralizes $U$, and then through $S$. Indeed the kernel of $LQ/Q\to S$ is central by quasisimplicity, and the cocycle value on each central element of the kernel must be fixed by $S$ by commuting it with every element. Only zero is fixed. Applying the last assertion of (2) and taking trace shows that $h$ detects no displacement of any lift of a fixed vector. This proves the rule.

## 2. The critical commutator contains the kernel

Use [Modules](../../B6/Modules.md) §1 and [Critical](../../B6/Critical.md) §§1–2. The action of $M$ on $V$ is semilinear with field image cyclic of order $s$ a power of two dividing $k$. Its linear subgroup is $LQ$, by the symplectic multiplier argument and the odd kernel modulo $Q$. The kernel of the action of $T$ is $Q$. Nonidentity images in $T^V$ have binary displacement rank at least $k$, using the fixed-space estimate $4k/2$ if a field automorphism occurs.

At a critical pair $a,b$, the opposite groups $U_a,U_b$ belong to both directed edge groups. Their images on the opposite natural quotients are nontrivial, linear and quadratic. In particular $U_a\le L_bQ_b$ and conversely. Put $R=[U_a,U_b]$. At the $b$ end write $\Delta$ for the image of $U_a$ on $V_b$, $D$ for the projection of $R$ to $V_b$, and $B=C_{U_b}(U_a)=U_b\cap Q_a$. Each $g-1$ for $g\in\Delta$ is self-adjoint since $g^2=1$, so the common fixed space is $D^\perp$. Moreover $D\le D^\perp$ by quadraticity, and by the lifting rule $B$ is the full preimage of $D^\perp$.

The dimensions of the two projected displacement spaces agree and equal some $r\in\{1,2\}$. Indeed if they are $r_a,r_b$, the lifting rule gives $|\Delta|=q^{r_a}$ by computing the kernel in $U_a$ at the other end. The self-adjoint displacements at $b$ are symmetric maps $D^*\to D$, of which there are $q^{r_b(r_b+1)/2}$. Thus either dimension equal to one forces the other equal to one. Consequently $|\Delta|=q^r$.

**No quadratic form polarizing to the symplectic pairing is $\Delta$-invariant.** Choose a basis of $D$ and dual isotropic partners and complete to a symplectic basis. Each $g\in\Delta$ acts on these coordinates by $(x,y)\mapsto(x+S y,y)$ for a symmetric $r$-by-$r$ matrix $S$, and fixes the remaining coordinates. A proposed form restricts on $D$ to $(\ell^t x)^2$ for some $\ell$. Its invariance means $y^t S y+(\ell^t S y)^2=0$ for all $y$, or
$$
                       {\rm diag}(S)=(S\ell)^{[2]},                   \tag{3}
$$
where the square is componentwise. For $\ell=0$ this leaves at most one matrix if $r=1$ and $q$ if $r=2$. For $\ell\ne0$ take coordinates with $\ell$ the first unit vector. Then $S_{11}=S_{11}^2$, and for $r=2$ additionally $S_{22}=S_{12}^2$. These leave at most two or $2q$ matrices. All bounds are smaller than $q^r$ since $q\ge4$.

**It follows that $C_b\le R$.** Take any binary functional $h$ on $U_b$ vanishing on $R$. Its cocycle from §1 vanishes on $\Delta$ since $U_a$ fixes $h$. By (2) and (3) that cocycle must be a coboundary. Hence subtracting a functional pulled back from $V_b$ makes $h$ invariant under $L_b$. The resulting functional is zero since $[U_b,L_b]=U_b$. Therefore every such $h$ vanishes on $C_b$, as asserted. In particular $R$ is the full preimage of $D$. This conclusion and its proof apply at either end.

## 3. A characteristic subgroup and its normal closure

Suppose $s>1$. Choose a nonzero $T$-fixed vector $v$ in $V$ by the orbit count. The preimage of $Fv$ in $U$ is $T$-stable. On this preimage $T\cap LQ$ acts trivially by the lifting rule, and $T$ acts nontrivially since it twists the field. Take $t$ projecting to a generator of the cyclic field group. Then $t-1$ is nilpotent and nonzero on the preimage, so choose $w_0$ there with $(t-1)w_0\ne0$ and $(t-1)^2w_0=0$. Hence $[w_0,T]$ has order two and is contained in $\Omega_1 Z(T)$.

As in the linear argument take
$$
 J=\langle\theta(w_0):\theta\in{\rm Aut}(T)\rangle,\qquad
 W=\langle J^M\rangle .
$$
Here every generator $w=\theta(w_0)$ belongs to $Q$ since $U\le\theta^{-1}(Q)$ for $d>2$. It has $[w,T]$ of order two in $X$. Thus $W\le Q$, and $W$ fixes the radius-$d$ ball about its own vertex. To check the latter statement take any generator $w^m$ with $m\in M$. For each successive $M$-vertex $c$ at distance at most $d-2$ on a path from this vertex $a$, the preceding core puts $w^m$ in the directed edge group at $c$. Since $U_c\le Q_a$, we have $|[w^m,U_c]|\le2$. The displacement bound on $V_c$ forces $w^m\in Q_c$. This proves the ball bound by induction, including the first step from $Q_a$.

At a critical pair $a,b$ use the notation of §2. The group $W_a$ belongs to the directed edge group at $b$ and centralizes $R$ since $R\le U_a$. It acts linearly on $V_b$ since $D$ is a nonzero $F$-space fixed pointwise. For each generator $w^m$ its displacements on $B\le Q_a$ have order at most two. Project to $D^\perp$. Any nonzero linear displacement there would have at least $q$ values. Thus $W_a$ fixes $D^\perp$ pointwise. It acts symplectically, so its displacement space on $V_b$ is contained in $(D^\perp)^\perp=D$. As $C_b\le R$, this yields
$$
                            [W_a,U_b]\le R\le U_a.                    \tag{4}
$$

The normal closure of $U_b$ in $M_a$ contains $L_a$ by generation in [MS-linear](MS-linear.md) §2. The proof only uses $U_b\le L_aQ_a$, its nontrivial 2-image modulo $Q_a$, quasisimplicity with odd center, and perfection. Both $W_a$ and $U_a$ are $M_a$-normal. Hence
$$
                              [W,L]\le U.                            \tag{5}
$$

## 4. Killing the remaining cocycle

For a generator $w=\theta(w_0)$ of $J$, the map $f_w:Q\to X$ given by commutation with $w$ has image of order at most two and is $L$-equivariant by (5), since $U$ centralizes $Q$. Therefore $[w,Q]\le C_X(L)$. By (5) the displacements of $w$ by $L$ define a cocycle modulo $C$ with values in $V$. It is zero on $O_2(L)=L\cap Q$, and hence factors through $S$ by the central-kernel argument of §1.

Choose a critical pair through the original directed edge at $a$ with $E=U_b\le T$. Such a pair exists by transitivity on incident edges. Now $[w,E]$ has order at most two and $w$ acts linearly on $V_b$ by §3. It acts trivially there by the rank bound and centralizes $E$ by the kernel statement at $b$. For any $e=\ell x\in E$ with $\ell\in L$, $x\in Q$, the displacement of $w$ by $\ell$ therefore belongs to $U\cap C_X(L)=C$, since $[w,Q]\le C_X(L)$. The cocycle on $S$ vanishes on the image of $E$. By §2 this image preserves no quadratic form of the prescribed polarization. By §1 the cocycle is a coboundary.

It follows that for some $u\in U$ the displacements of $w u^{-1}$ by $L$ belong to $C$. They give a homomorphism from the perfect group $L$ to the abelian group $C$, so vanish. Thus $J\le U D_0$ with $D_0=C_Q(L)$.

Finally put $I=C_T(J)$, characteristic in $T$. For $x=\ell i\in LI\cap Q$ and $u d_0\in J$ with $\ell\in L$, $i\in I$, $u\in U$, $d_0\in D_0$, the displacement by $x$ is the displacement of $u$ by $\ell$ and lies in $U$ using the left conjugation action. It lies in $D_0$ as well, since $x$ fixes $u$ and normalizes $D_0$. Hence $\ell$ fixes the image of $u$ on $V$, and by the lifting rule fixes $u$. Thus $LI\cap Q\le I$. Minimality gives $I=T$, contradicting $[w_0,T]\ne1$. This proves Theorem S.

## 5. Transfer and source checks

The additional calculations use the field in (1), of order at most $|U|$, the specified quotient, matrices of size four and binary duals of finite vector spaces. The cocycle proof is an identity on finite arrays. The only basis-completion steps choose a symplectic partner and pass to the orthogonal complement, and the hyperplane counts require $q>2$. All paths use the same $d\le2\log_2|Q|$ as in v2. Normal closures use finite subgroup tables, and $\operatorname{Aut}(T)$ uses at most $|T|!$ permutations. These are primitive recursive bounds as in v2 §2. There is no essential computer calculation.

Source contracts for PUHyp, PUMin, SkItems and S34DAsm and the two earlier arithmetic arguments are recorded in [MS-linear](MS-linear.md) §7. The following additional source comparisons are at [the pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93).

| File | Git blob | Comparison |
| --- | --- | --- |
| S33SpLin.lean | 9023e26e80b5b3553db30f9b3ef742d1efbd6d9e | linearity at a critical pair |
| Burnside/Sp4ARig.lean | af2b218aa4a0b2b465871631837662c7d21bc61b | rigidity on the critical subgroup, here proved by (2)–(3) |
| Burnside/Sp4AG2.lean | 37c23d90a3144f15f057f3fbdf189d377f3b1e41 | final centralizer using the lift, and reduction from a commutator inclusion |
| Burnside/Sp4HMain.lean | 2a602688f99784642d6f32db3489d24fcbfb2af7 | both symplectic distances, here covered by (4) |

The proof bypasses the source auxiliary enlarged subgroup by taking a length-two Jordan chain and its characteristic closure. There is no appeal to a published cohomology computation. Failure modes checked include the following.

* Equality in the order of the opposite image depends on the lifting rule. The quotient action alone only gives a lower bound. We first prove the lifting rule for the actual module using its binary dual.
* A noninner cocycle is allowed in (2). It is eliminated only on restriction to the particular critical image. At $q=4$ the plane bound in (3) is $8<16$. At $q=2$ the strict inequality can fail, and that parameter is absent from (1).
* The fixed displacement dimension is estimated on individual rank-one generators, without assuming all elements of their normal closure have rank one. Passing from $D$ to $R$ in (4) uses the separately proved $C_b\le R$.
* The final characteristic-subgroup step uses $U\cap D_0=C$, which can be nontrivial. The direct-product argument in the linear case would not suffice.

Together with Theorem L this supplies both natural implications in the minimal distance-greater-than-two alternative. The separate descent to that alternative and other parts of the pushing-up and several-local arguments are not assumed to follow from these implications.
