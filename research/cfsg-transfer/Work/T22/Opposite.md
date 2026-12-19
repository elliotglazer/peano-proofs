# 22.12. A single natural plane cannot have a noncommuting translate

Use [22.7](Kernel.md), [22.4](Inactive.md) and [I](../T26/Cubic.md). In particular $p\ge5$, the $p$-group $P$ of elementary rank three normalizes $U$, $T=UT_1$, $T_1$ normalizes $P$, $S=T/U$ acts faithfully on $P$, and $P_0=C_P(A)$ contains a plane for $A=\Omega_1Z(U)$. For a minimal escape over $T$ write
$$
       X,\quad M=X\cap H,\quad R=O_2(X),\quad
              C=\operatorname{core}_X(M),\qquad
       E=\langle(\Omega_1 Z(T))^X\rangle\le U.
$$
Then $C_T(E)=R$, $E\le\Omega_1 Z(R)$, $C/R$ is odd and every nonidentity member of $A$ is controlled.

Assume the following single-plane option. The action of $X$ on $E$ is
$$
        X/C=\mathrm{SL}_2(q)\rtimes\Gamma,\qquad q=2^f ,
$$
in its natural semilinear action over $k=\mathbf F_q$, where $\Gamma$ is a $2$-group of field automorphisms. The point stabilizer is $M/C$ and $T/R$ is the full translation group extended by $\Gamma$. This includes $q=2$. Write $\Delta$ for the fixed $k$-line of the translations. All this concerns the **image**, allowing an odd kernel $C/R$ on the actual quotient $X/R$.

**Proposition 22.12.** We have $[E,E^a]=1$ for every $a\in P$.

The proof uses elementary arguments along the lines of [T23.R §§3,5](../T23/Return.md), but allows a nonabelian Sylow image $S$, field automorphisms, and extra central elements above the natural plane.

## 1. Opposite groups at the original point

Suppose $B=E^a$ does not commute with $E$. Each normalizes the other since both are normal in $U$. The elementary projections to the opposite Sylow quotients have fixed codimensions at least their ranks by M1, so both have equality by the reciprocal comparison. By the single-plane equality input, both projections are the full translations. Here is the check. An elementary group with nontrivial field part has rank at most $1+f/2$, since it commutes with its translation kernel and its field image has order two. If it contains a nonzero translation, its fixed space lies in $\Delta$ and has dimension at most $f/2$, giving cost at least $3f/2>1+f/2$ for $f\ge2$. If it contains none, its rank is one and its field involution has cost $f\ge2$, since the translation part is removable by conjugation by a translation using the trace-zero equation. A nonzero translation group has cost $f$, proving the assertion. Thus
$$
          [E,B]=\Delta=\Delta^a,\qquad E\cap B=\Delta .
$$
Indeed the commutator gives the fixed line on each side, and the intersection centralizes both groups.

Let $R_0=R\cap U=C_U(E)$. Since $R_0^a$ centralizes $B$, its action on $E$ centralizes the full translations, hence itself consists of translations. In the displayed Sylow group the centralizer of the translations consists just of translations, by their faithful field action. Reversing gives
$$
              F=R_0 B=R_0^a E=R_0 R_0^a .
$$
This is the preimage of the translations on either plane inside $U$. In particular $F^a=F$, since $E^{a^2}$ projects onto the full translations at $E^a$. We have $[R_0,B]\le\Delta$.

**Claim.** $R_0$ cannot be elementary. Otherwise $R_0^a$ is elementary as well and $K_0=R_0\cap R_0^a$ is central in $F$. The quotient $F/K_0$ has two axes $R_0/K_0$ and $R_0^a/K_0$ supplied by $E/\Delta$ and $B/\Delta$, respectively. In their field coordinates the square of a lift of $(x,t)$ is the commutator $xt\in\Delta$, since the lifts from the axes and all members of $K_0$ are involutions or identity. Hence the only maximal elementary subgroups of $F$ are the two axes with $K_0$. The odd element $a$ cannot exchange them.

## 2. At all the points

Use the $q+1$ points of the projective line as labels $i$ and put $R_i=R\cap K_i$, where $K_i$ is the transported $O_{p'}(H_i)$. This agrees with $R\cap U_i$ at each choice of edge group $T_i$ over that point, and is independent of the choice since $M$ normalizes $K=O_{p'}(H)$. Thus all $R_i$ are normal in $R$ and conjugate under $X$. Let $\Delta_i$ be the line at $i$. Use all transported choices $B_i$ of $B$, each mapping onto the translations at $i$, so that
$$
      [R_i,B_i]\le\Delta_i,\quad [R,B_i]\le R_i,\quad
      J=\bigcap_i R_i\ge E,\quad O=\langle B^X\rangle .
$$
The second containment uses $B_i\le K_i$ and $R\le H_i$. We have $X=OT$ by the core and uniqueness over $T$, and $O$ maps precisely onto $\mathrm{SL}_2(q)$ by the translation groups. No nonidentity subgroup of $R$ normal in $T$ can be centralized by $O$. Otherwise it contains a nonidentity element of $Z(T)$ of order two, and control gives $O\le H$, impossible.

Put $D_i=R_i/J$ and $R^+=\langle R_i:i\rangle$. Distinct $D_i,D_j$ meet trivially. An element in their intersection is fixed by both translation lifts, so is in every $D_\ell$ since these lifts generate a group transitive on the points. As the $D_i$ are normal in $R/J$, they commute in pairs. They are elementary. Indeed the differences of $D_i$ by a member of $B_j$, $j\ne i$, lie in $D_j$, fixed by that member of order at most two. Thus the differences have square one, and they commute with $D_i$. So squares in $D_i$ are fixed both by $B_i$ and by $B_j$ and vanish by the same transitivity. This also proves commutativity within each $D_i$, without assuming $T/U$ abelian.

Moreover $J$ is elementary. All $B_i$ centralize $\Phi(J)$ since they change elements of $J$ only by central involutions in $E$. This group is normal in $X$, so the last observation of the preceding paragraph on normal subgroups in $R$ forces $\Phi(J)=1$.

## 3. Field coordinates without assuming a split action upstairs

The group $R^+/J$ is generated by any two $D_i,D_j$, since their sum is invariant under the two corresponding translation groups, transitive together. The action of any lift of a translation among the $B_i$ on this sum is determined by the translation. Indeed two such lifts have quotient inducing a shear with differences into $D_i$ and preserving every other $D_j$, hence fixing every $D_j$. The same applies to products at the same point. In particular the lifted translation parameters act additively.

For completeness, use opposite labels $\infty,0$ and column vectors. The lifted upper and lower translations act by block shears with additive parameter maps $U(t):D_0\to D_\infty$, $L(t):D_\infty\to D_0$, respectively. For $c\ne0$ the product
$$
                    w(c)=u(c)l(c^{-1})u(c)
$$
exchanges the two axes. Multiplication of the block matrices gives $U(c)L(c^{-1})=1$ and $L(c^{-1})U(c)=1$. Identify the axes by $U(1)$, and use the same letters after this identification. The lift $h(c)=w(c)w(1)$ acts diagonally by $U(c),U(c)^{-1}$. Conjugation of $u(t)$ by $h(c)$ gives
$$
                       U(c^2t)=U(c)U(t)U(c).
$$
The translated lift still has the stated action by the shear uniqueness above. Iterating shows $U(c^j)=U(c)^j$ from $j=0,1$, so taking a generator of $k^\times$ gives multiplicativity. Additivity now proves that each axis is a $k$-space. This proof also applies to zero axes and at $q=2$.

It follows that $R^+/J$ is a sum of natural modules for the action of $O$ through $\mathrm{SL}_2(q)$, since the upper and lower translations generate and their conjugates have the same shear matrices. In particular, writing $d=\dim_{\mathbf F_2}D_i$, we have
$$
             f\mid d,\qquad R^+=[R,O]J,\qquad d\le3 .                \tag{1}
$$
The middle equality uses $[R,B_i]\le R_i$ and generation by translation differences on the module. For the bound embed $D_i$ for $i\ne j$ into $R/R_j\le T_j/U_j$, since its intersection with $D_j$ is trivial. Apply the elementary subgroup bound of [22.1](Sectional.md) to $S$ and the rank-three $P$ at label $j$. This is a subgroup bound, not a bound on all elementary quotients of $S$.

If $d=0$ then $R_i=J$ elementary, contrary to §1. Thus $1\le f\le3$. Also $U/R_0$ cannot have a nontrivial field projection in the action on $E$. Otherwise choose $u\in U$ acting as a pure nontrivial field operator at $\infty$, by adjusting by a translation from $B$. For a torus member $h(c)\in O$ as above with $c$ moved by the field operator, the commutator $[u,h(c)]$ lies in $O\cap K_\infty$, since both entries belong to $H_\infty$ and $K_\infty$ is normal there. Its action fixes both axes and is a nonidentity scalar on $D_0$, by §3. But $K_\infty$ acts trivially on $R/R_\infty$ whenever the acting element normalizes $R$, and $D_0$ embeds in that quotient. This contradiction proves
$$
                              U=R_0 B.
$$
Here and below $R_0$ in the original subgroup notation denotes $R\cap U$ at the chosen point, as in §1. At every transported label $U_i=R_i B_i$.

## 4. The size of the central module

We have $[J,O]\le E$ by the differences under the $B_i$. Since $J$ is elementary and $R$ centralizes $E$, (1) gives $[J,R^+]\le E$. The commutator on $R^+/J$ with values in $J/E$ is now well defined, alternating bilinear and invariant under $O$. Its restriction to a single axis is zero. Indeed pairing a first-axis vector with a second-axis vector and applying an upper translation of parameter one adds an arbitrary first-axis vector to the second input without changing the first input. Thus $R_i'\le E$. Also $[R_i,B_i]\le\Delta_i\le Z(R)$, so $B_i$ centralizes $R_i'$. Since $C_E(B_i)=\Delta_i$, we have
$$
                         R_i'\le\Delta_i,\qquad U_i'=\Delta_i,       \tag{2}
$$
the equality using $[E,B_i]=\Delta_i$.

Put $J_0=C_J(R^+)$. The commutator embeds $J/J_0$ into $\operatorname{Hom}_{\mathrm{SL}_2(q)}(R^+/J,E)$ since $O$ acts trivially on $J/E$. This last space has binary dimension $d$ by the natural-module description. A map from a single copy preserves the fixed lines of the two root groups, commutes with their interchange and commutes with every scalar parameter, hence acts by one field scalar. Thus $\dim J/J_0\le d$.

In addition $R$ centralizes $J_0$. On $J_0$, $R$ and $O$ commute since $[R,O]\le R^+$. As $[J_0,O]\le E$, centralized by $R$, it follows that $[J_0,R]$ is centralized by $O$. This subgroup is normal in $T$, hence trivial by §2. The $O$-action on $J_0$ now factors through $\mathrm{SL}_2(q)$, since the part in $C$ acts trivially on $E$ and $J_0/E$, hence by a $2$-group, but $C/R$ is odd.

We need only the bound
$$
                         \dim J_0/E\le f .
$$
For $q>2$ every coset of $E$ has a unique representative fixed by the diagonal torus, by coprime averaging and absence of a fixed vector on $E$. Its differences by $u(t)$ are in $\Delta_\infty$ by the $B_\infty$ lifts. These differences define an additive function $g:k\to k$ with $g(c^2 t)=c g(t)$ by torus conjugation. Such a function is determined by $g(1)$. If all differences vanish, the representative is fixed by the point stabilizer. Sum its translates over the odd number $q+1$ of points. The result gives the same coset and is fixed by $O$, whose fixed vectors in $J_0$ are zero by §2. This proves the bound by injectivity into $k$. For $q=2$ use instead the normal cyclic three in $\mathrm{SL}_2(2)$, which has a unique fixed representative of every coset by its fixed-point-free action on $E$. This representative is fixed by the whole group by uniqueness, giving $J_0=E$.

Since $|U:R_0|=2^f$, $|R_0:J|=2^d$, and $\Delta\le Z(U)$ has dimension $f$, we conclude
$$
                  \log_2|U:Z(U)|\le 2d+3f\le15 .                   \tag{3}
$$

## 5. The action of the odd group

The group $P$ fixes $\Delta=U'$ pointwise. For $f=1,2$ this follows from $p\ge5$ and the orders of the small general linear groups. For $f=3$ the only potential prime is seven, which divides the common torus of two point stabilizers. Their intersection in $X$ lies in two distinct $H$-labels, impossible at $p=7$ by strong embedding. Thus $P$ fixes $Z=\Omega_1 Z(T)\le\Delta$ as well. It follows that $P$ fixes all of $A$. Otherwise $[A,P]$ is nonzero and normalized by $T_1$, so has a nonzero fixed vector there, lying in $Z$ and contradicting coprime decomposition. By the power layers $P$ fixes $Z(U)$ pointwise.

The group $V=U/Z(U)$ is elementary by (2) and class two. The $P$-action on $V$ is faithful since $C_G(U)\le U$ and a kernel element can only act by a homomorphism into $Z(U)$ of $2$-power order. Commutation gives a $P$-invariant alternating map into $\Delta$ of zero radical. For an elementary triple $P_3\le P$, distinct weights on scalar extension pair to zero unless opposite. The weights span the dual of $P_3$ by faithfulness. Each nonzero weight brings its whole orbit under doubling and negation of size $2m$, where $m=\min\{j>0:2^j\equiv\pm1\bmod p\}$. Therefore
$$
                         6m\le\dim V\le 2d+3f .
$$
As $m\ge2$ and $f\mid d\le3$, this forces $m=2$, $p=5$, $f=d=3$.

Here $\dim V\le15$, and the $5$-part of the full general linear order has exponent at most three. The contributing factors $2^i-1$ have $i=4,8,12$ and each has valuation one. Thus $P=P_3$ is elementary of rank three. There are precisely three nontrivial Frobenius orbits of weights, each of length four, multiplicity one, with independent representative weights. This gives three binary four-spaces $V_i$ and a possible fixed space. The image $L$ of $E$ in $V$ has dimension three since $E\cap Z(U)=C_E(U)=\Delta$. Every nonzero vector of $L$ has trivial stabilizer in $P$. Indeed a stabilizing member of $P$ fixes a representative in $E$ by odd order as it fixes $Z(U)$. But each vector in $E\setminus\Delta$ belongs to a line $\Delta_j$ of a different label, hence its centralizer lies in $H_j$ since $\Delta_j\le A_j$. No $p$-element in $H$ can centralize it. Consequently projection of $L$ to each $V_i$ is injective, since the other two representative weights have a nontrivial common kernel.

Now $f=3$ leaves no field $2$-group. Thus $T$ fixes $L$ pointwise by the shear action. On $V$, $T_1$ induces the $S$-action since $U$ acts trivially. It permutes the three four-spaces. A member fixing all three is the identity there. Indeed it fixes the projected three-space on each one and is semilinear on a one-dimensional space over $\mathbf F_{16}$, by normalizing the cyclic order-five action which generates that field algebra. A nonidentity such semilinear operator has fixed dimension at most two, by dividing fixed vectors by one nonzero fixed vector to obtain the fixed subfield. It follows that the member centralizes $P$, hence is trivial in $S$ by faithfulness. Thus $S$ embeds in the permutation group on three letters. This contradicts (1), where $D_i$ of rank three embeds in $S$. The proof is complete.

## Checks

No normality of $R$ in $H$ or of $U$ in $H$ is required. The use of $C/R$ in §4 is after showing $R$ centralizes $J_0$. Every label group $R_i$ was instead defined by the normal $p'$-core of its own $H_i$. The field sizes in §§2–4 are bounded by $|E|$ and after (1) by eight. The last linear-group test and all commutator maps are on the original $2$-groups or their elementary quotients. Apart from the primitive inputs, the constructions are bounded finite enumerations and linear operations as in 22.4.
