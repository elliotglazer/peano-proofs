# Arbitrary rank in the strict label comparison

The rank-three argument of [T22, 22.8](../T22/OneMore.md) uses a bound of three on the elementary rank of an operator group when the odd group has cyclic nontrivial action on the center. We remove that bound. The ingredient is a restriction on quadratic operators in characteristic two.

## 1. A single sign on one orbit

**Lemma Z.** Let $P$ be an odd $p$-group, $S$ an elementary 2-group of automorphisms, and $W$ a binary module for $P\rtimes S$ with
$$
                               [W,S,S]=0 .
$$
Extend scalars to a finite splitting field for $P$. Partition the simple $P$-types occurring on $W$ into $S$-orbits, and let $W'$ be the sum of isotypic components in one orbit. Then
$$
                        r_2(S/C_S(P/C_P(W')))\le1 .
\tag{1}
$$
In particular, suppose $a,b\in P$ each transform under $S$ by a nontrivial sign, i.e. by inversion on the negative coset and trivially on its kernel. If their signs are distinct, $b$ acts trivially on every such $W'$ on which $a$ acts nontrivially.

Here is the proof, using only finite linear algebra and coprime fixed points. Since quadratic differences vanish, every $S$-orbit on a permuted direct decomposition of $W'$ has size one or two: two independent translations on such an orbit would send a nonzero vector on one summand under the successive differences to a vector with four nonzero components. For an orbit of two types, the stabilizer acts trivially on both isotypic spaces, since its differences on either space must have zero difference under an interchange. This proves (1) in that case.

In the remaining case pass to $P'=P/C_P(W')$, acting faithfully and with a single simple type. In $P'$ choose a maximal abelian normal subgroup $F$ invariant under $S$, maximal among subgroups having these properties. Then $C_{P'}(F)=F$. Otherwise $C_{P'}(F)/F$ meets the center of $P'/F$ nontrivially. Its central intersection contains an $S$-invariant line of order $p$ by simultaneous signs on the elementary part. The preimage would be abelian and normal, contrary to maximality. Also $C_S(F)=C_S(P')$. Indeed an element fixing $F$ pointwise acts trivially on $P'/F$ by its faithful action on $F$. Each coset of odd size then has a fixed representative for this involution, so all elements are fixed.

The $F$-weights on $W'$ form one $P'$-orbit. This follows by decomposing a simple $P'$-module for $F$ and taking the sum over any orbit. Equal simple types give the same weight set. This set has odd cardinality and hence contains an $S$-fixed point $\lambda$. If $H$ is its stabilizer in $P'$, the weight set is identified equivariantly for $S$ with the cosets of $H$. Its permutation kernel in $S$ equals $C_S(F)$ since the occurring weights separate $F$.

We give a detail about the cosets, as $H$ need not be normal. Use an $S$-invariant series $1=P_0<P_1<\cdots<P_n=P'$ with central steps of order $p$, by choosing central lines with a sign at each quotient. The subgroups $H P_i$ are $S$-invariant. Each strict step from $H P_{i-1}$ to $H P_i$ has index $p$ and the smaller group is normal in the larger, since $[P_i,P']\le P_{i-1}$. A sign generator of $P_i/P_{i-1}$ can be lifted to an element of $P_i$ transforming by this same sign under $S$. For the trivial sign take a fixed element in an odd coset. Otherwise lift fixed by the positive kernel, then take the difference under a negative element. This is inverted there and its image still generates by oddness. The powers with exponents $0,\ldots,p-1$ of such a lift provide coset coordinates. For a negative sign one must use exponents symmetric about zero, namely $-(p-1)/2,\ldots,(p-1)/2$, so inversion is literally a permutation of the chosen representatives, including when the lift has order greater than $p$. Use these symmetric representatives at every step. Ordered products in increasing step order give unique representatives for the right cosets $H x$ by the successive transversals. No reordering under $S$ is necessary.

Thus a coset with every strict-step exponent equal to one has stabilizer the intersection of all those signs' kernels, which is the permutation kernel. This gives an orbit of size $|S:C_S(P')|$ on the weight spaces. Its size is at most two by quadraticity. This proves (1). Finally a nontrivial sign lift acting nontrivially on $W'$ forces $C_S(P')$ inside the kernel of its sign by oddness. Two distinct signs cannot both occur by (1). $\square$

## 2. The strict case at $p\ge5$

Use [V](Visible.md) with $r_p(P)\ge4$, assuming $\Sigma$ acts faithfully on $P$. Retain all the [project](PROJECT.md) hypotheses. In particular $P$ acts faithfully as a subgroup of $D=H/O_{p'}(H)$ before the choice of lifts, and it is normalized by $\Sigma$ there. As in [22.8](../T22/OneMore.md) use $S=T/U=\Sigma$, $P_0=C_P(A)$, $X,R,E$ from [I](Cubic.md), and in this section write $D_0=UR/R$. We have $E\le U$, $C_T(E)=R$, $r_p(P_0)\ge3$ and $P/P_0$ cyclic, possibly trivial. Suppose
$$
             d_E(B)>r_2(B) \qquad(1\ne B\le T/R\text{ elementary}).
\tag{2}
$$

**Theorem Z.** The conclusion of 22.8 including its full label construction holds in this situation, with no elementary-rank bound on $S$. Thus $D_0$ is abelian, by [22.9](../T22/Rotations.md), [Q](QuadraticRows.md) and [22.11](../T22/Ratios.md).

We check the rank dependence. The initial control of $Z=\Omega_1 Z(T)$ uses the plane in $P_0$, and all steps in 22.8 §§1–2 go through with $1\le k$ instead of $1\le k\le3$. In the cost on the graded module one uses [P](Arbitrary.md), or the sign-weight proof on the self-centralizing abelian subgroup of Lemma Z. For clarity, on a faithful binary module for $P$ with compatible action of an elementary $S'\le S$, choose $F$ as in Lemma Z. The action of $S'$ on $F$ is faithful. On an $S'$-orbit of nonzero $F$-weights of size $2^a$ the permutation cost is at least $2^a-1$. If doubling preserves that orbit after $l$ steps, $2^l$ acts on a weight by an element of $S'$ of order at most two, so $2^l\equiv\pm1\bmod p$. Thus at least $m$ distinct orbits occur under doubling, where $m$ is as in Q. Taking one representative of each such family, the sum of the ranks $a$ is at least $r_2(S')$ since the weights separate $F$. This gives the bound $m\,r_2(S')$ of 22.8 (3). As there the graded module is faithful for $P$ by the triangular kernel argument.

In the notation of 22.8, keep $V,\widehat U,C=\Omega_1 Z(\widehat U),L,B_0,S',u,k,\rho,\rho_a$. In particular $L$ is quadratic on $V$, $S'$ is the image of $L$ modulo $\widehat U$, and $[C_2,L]\le B_0$ for $C_2=\{c\in C:[c,L,L]=1\}$. The lifts in $L$ fix $E$ pointwise. Set $S_0=C_{S'}(P/P_0)$. We replace §3 of that proof by the following argument.

Suppose $S_0<S'$, so $S_0$ is a hyperplane. A nonidentity sign on the cyclic quotient gives cost at least $m\ge2$ on $A$, by the cyclic weight pairs. Since $B_0$ centralizes $A$, we have
$$
          u+k\ge d_V(L)\ge d_V(B_0)+m .
\tag{3}
$$
We claim that $B_0$ admits at least $k-1$ successive nonzero kernel drops on labels $E^a$. Since each drop costs at least one more than its rank by (2), this gives $d_V(B_0)\ge u+k-1$, impossible. For $k=1$ this bound follows already from (4) of 22.8.

Use the filtrations $E_h,V_h,C(h)$ of 22.8 §4. Thus $V_h=\sum_{a\in P}E_h^a$, $C(h)=C_C(V_h)$, $V_1\le A$. The group $S_0$ fixes $V_1$ pointwise since it centralizes the action of $P$ on $A$ and fixes $E_1$. On $V_h/V_{h-1}$ the action factors through $P\rtimes S'$ and $S'$ acts quadratically, since the lifts in $L$ do and $\widehat U$ acts trivially there. The equivariant injection
$$
                 C(h-1)/C(h)\ \longrightarrow\
                   \operatorname{Hom}(V_h/V_{h-1},V_1)
\tag{4}
$$
of 22.8 (8) is valid for $P\rtimes S'$. We only know pointwise fixation of its target $V_1$ by $S_0$ at this stage.

Choose sign lifts in $P$ for the **full** group $S'$ as in 22.8 §2. The nontrivial signs of their images in $P/P_0$ are all the same character $\beta$ with kernel $S_0$, and there is a lift $b$ mapping onto a generator of the cyclic quotient, necessarily of sign $\beta$. Indeed the lifts generate $P$ and their images generate that cyclic $p$-group. Use the construction of 22.8 §4 on $K_h=C_{S_0}(C(h))$, with the signs restricted to $S_0$. This starts at $1$ by (6) there and ends at $S_0$. Its spanning assertion uses the signed transversals of the full group, and is unchanged: on $C(h-1)$ an element of $K_h$ fixing every lift moving the map $\rho$ fixes all its translates, hence is in $K_{h-1}$. For this argument the powers of a lift fixing the map can be placed first, and of a lift moving it last, at each step of the normal series. Choose the resulting $k-1$ lifts $a_i$ with signs $\alpha_i$ forming a basis on restriction to $S_0$. In particular $\alpha_i\ne\beta$, $a_i\in P_0$. For the layer $h$ of $a_i$ put $D_i=[C(h-1),a_i]$. As in 22.8, $a_i$ is inverted by an element of $K_h$, so $a_i$ centralizes $C(h)$ and $D_i$ embeds into (4).

We show that **$D_i$ is quadratic for the full $S'$**. Put $W=V_h/V_{h-1}$. In (4) the maps from $D_i$ vanish on $C_W(a_i)$, since $a_i$ fixes $V_1$ pointwise. Every member of $\ker\alpha_i$ centralizes $[W,a_i]$. Indeed on each nontrivial weight of $a_i$ it preserves the weight while a negative operator exchanges it with the opposite one. Quadraticity on $W$ forces the first operator's difference to be zero there.

The image of each such map is fixed by $S'$ as well. To see this, let $W'$ now denote the sum of all the orbits of isotypic components in Lemma Z on which $a_i$ acts nontrivially, using scalar extension there. The map vanishes on the complementary sum. By Lemma Z, $b$ fixes $W'$ pointwise. Hence the projection onto $W'$ of the images of $E_h^g$ for $g\in P_0$ already spans $W'$: the projections for all $g\in P$ span by definition, and one can write $g=g_0 b^j$ with $g_0\in P_0$. On $E_h^{g_0}$ the map has values in $E_1^{g_0}=E_1$, because it is a difference under an element of $C$ and $g_0$ fixes $A$. The target space $E_1$ is fixed pointwise by the lifts in $L$. This proves the image assertion over the splitting field, and therefore over the binary field.

It follows that $\ker\alpha_i$ acts trivially on $D_i$, by its action on the domain and image of each map. In particular $D_i\le C_2$, as required for the **original** subgroup $L$. Choose a dual basis $s_i$ in $S_0$ and put $J_i=[D_i,s_i]\le B_0$. Exactly as in 22.8 (9), $\rho_{a_i}(J_i)\ne1$ since $\rho(J_i)=1$ and $D_i=J_i+J_i^{a_i^{-1}}$, whereas $\rho_{a_j}(J_i)=1$ for $j\ne i$ since $s_i$ fixes $a_j$. This gives the claimed $k-1$ drops and contradicts (3).

Thus $S'=S_0$. With this equality 22.8 §§4–5 hold word for word with arbitrary $k$, giving a simple $E$ and the full label conclusions. In 22.9 the bound of three on elementary rank used in the affine case is for the Sylow three-subgroup of $X$, which is still available from $e_3(G)\le3$ and the escaping 2-local. Its other arguments and those of 22.11 involve only the one chosen sign, the equality of all label gains, and its rank-two central plane when that equality of ranks applies. The normal subgroup required in Q is the image of $M\cap O_{p'}(H)$ as specified in [Quadratic](Quadratic.md). This proves Z. $\square$

## Finiteness

The invariant series and sign choices in this argument use subgroup masks and parity on odd cosets, with at most $|P|$ steps and at most $|P|$ representatives. Decomposition into isotypic components uses the finite splitting fields and bounded linear-algebra algorithms of [ThreeModules §1](../../B6/ThreeModules.md), on an odd group acting on an elementary subgroup of the given table. Equivalently the projections onto isotypic sums can be found by enumerating invariant simple spaces over that field and adding those isomorphic by the finite intertwiner test. There is no induction on a class of groups with unspecified bounds. The new comparisons concern subspaces, quotients and linear maps of the same explicit finite sizes as in 22.8.

## 3. Closing the strict case

Under the hypotheses of Theorem Z, (2) is impossible. Indeed apply [22.10](../T22/Layers.md) to the abelian group $D_0$. We verify the extension to arbitrary rank. Its two hypotheses hold immediately for an abelian group. The two-layer construction in §1 there needs only $C_T(E)=R$, the control giving $p\nmid|C_G(E)|$, and the faithful compatible actions, with its cost (2) proved by the weight calculation above. For $B\le S$ elementary use a $B$-invariant normal elementary subgroup $F$ of largest order in $P$ by [F](Four.md). It has rank at least four and $B$ acts faithfully on it by F §1, fact 2. Now $\Xi=F\cap P_0$ has rank at least three. In §2 of 22.10 every two character restrictions have a common nonzero kernel on $\Xi$, so the first proof of its (3) works without a case split.

For the two labels in §3 there, this gives $[A_i,V_j]=1$ in both orders. Thus $B_i=\pi_i(V_j)$ centralizes $A_i$. It acts trivially on $P_i/P_{0i}$, since that quotient acts faithfully on $A_i$ and the actions are compatible. In particular all nontrivial signs on $F$ at $i$ occur on $\Xi$. If $k_i\ge k_j$, $k_i\ge2$, there are at least two distinct nontrivial signs on $\Xi$ by faithfulness. The two kernels of those signs generate $B_i$. The argument after (4) of 22.10 applies verbatim: on $V_i/A_i$ quadraticity forces every weight with nonzero coefficient on the given sign axis to be fixed pointwise by the positive kernel in the sense that its weight space is fixed there. Thus the differences on $V_i^0$ by the preimage of that kernel are fixed by the axis, first modulo $A_i$ and then in $V_i$ by oddness. By (4) of 22.10 these differences vanish. The two kernels therefore give $[V_i^0,V_j]=1$, contrary to the cost at least $m k_i>k_j$. The case $k_i=1$ uses the unchanged single-weight proof of 22.10. This proves (5) there. The nearest-pair proof of §4 there only uses strictness, control, the two-layer hypotheses and (5), so its contradiction proves the assertion.

Consequently the remaining case for any such normalized $P$ is **equality** $d_E(B)=r_2(B)$ for some nonidentity elementary subgroup $B\le T/R$, by M1. This conclusion is conditional on the faithful action of $\Sigma$ on $P$ and the catalogue inputs stated in V and I.


