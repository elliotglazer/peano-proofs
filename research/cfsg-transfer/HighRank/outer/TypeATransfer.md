# Recovering the odd subgroup at every conjugate in its normalizer

## 1. Hypotheses and the characteristic subgroups at signs

Retain the hypotheses of [TypeANormalizer](TypeANormalizer.md) on the simple group and its sections, with the second alternative of TypeAFusion. Write $W=W(t)$ for the odd group of [TypeAGluing](TypeAGluing.md), and $K_r=C_W(r)$ for each support-four sign $r$ at $t$. For each such $r$ let
$$
       \Lambda_r=\big(\pi_r^{-1}(A_r B_r)\big)^{(\infty)},\qquad
       R_r=[O_r,\Lambda_r],\qquad
       D(t)=\langle R_r:r\text{ a sign at }t\rangle .          \tag{1}
$$
Here $A_r,B_r$ are the two component products of [TypeABlocks](TypeABlocks.md). They consist of **all** components in $X_r$ with the respective simple quotients, by §§2–4 there. Hence $\Lambda_r,R_r\triangleleft H_r$ and the definitions of these two groups are independent of which conjugate of $t$ was used, whenever $r$ is a sign also at that conjugate. The definitions of $D(t)$ and $W(t)$ are transported by conjugation.

We prove
$$
                     D(t)=1,\qquad [O_t,K_t]=1,                \tag{2}
$$
where $K_t$ in the second assertion means the canonical terminal derived lift of $M_t$ in $H_t$. We use the notation $K_r$ only for the filtered odd groups at signs and $K_t$ only for the perfect lift at $t$. The image of a sign at $t$ is noncentral, so $t$ itself is not among those signs.

We record some elementary commutator details used several times. For an odd group $U$ and a perfect subgroup $P$ normalizing $U$ one has
$$
              [U,P]=[[U,P],P],\qquad
              (UP)^{(\infty)}=P[U,P].                         \tag{3}
$$
Indeed $[U,P]$ is normalized by $U,P$, and similarly $[[U,P],P]$ is normal in $[U,P]P$. For fixed $u\in U$ the displacement of $P$ on $u$, taken modulo the latter commutator, gives a homomorphism into the solvable quotient of $[U,P]$. This follows by multiplying two displacements, since $P$ acts trivially there. Hence it vanishes by perfectness. Now the group on the right of the second formula is perfect and the residual quotient solvable. Also $[U,P[U,P]]=[U,P]$. More generally, if $J_0$ is normalized by $P$, $[J_0,P]\le U$ and $P$ is perfect, then
$$
                         [J_0,P]\le[U,P] .                    \tag{4}
$$
Use exactly the same displacement calculation with a member of $J_0$ and target $U/[U,P]$. All these facts use only solvability of the odd groups by I.

## 2. Action of the full pair above a sign

We first prove
$$
        \Lambda_r\le N_G(K_r),\qquad R_r\le K_r,
          \qquad [K_r,\Lambda_r]\le R_r.                      \tag{5}
$$
Recall $W_r=O_r C_{O_t}(r)$ and $K_r\triangleleft W_r$ from TypeAGluing. The image of $W_r$ in $X_r$ centralizes $A_rB_r$, so $W_r$ is normalized by $\Lambda_r$. The latter is generated modulo $O_r$ by the two-coordinate special groups in the four components, in the bases transported by the two diagonals. This follows by elementary generation on the simple quotients and perfectness of the central extensions.

For one such generator choose a frame in the complement of $r$ on seven positions outside its coordinates. If it belongs to the small pair the whole complement is available. Its action centralizes the frame image in $X_r$. One way to verify exact commutation is that the frame signs in a large member are the canonical signs on the unused positions there, and centralize the unique $p$-lifts of the two-coordinate operations. The generation argument may use just these $p$-elements. A generator can therefore be represented in $H_r$ by an element centralizing the whole frame, after adjustment by $O_r$. It preserves every kernel in [TypeAGluing (3)](TypeAGluing.md) since each $A_u$ there is normal in $X_u$. This proves normalization of $K_r$ also for the original lift, because $O_r$ normalizes $K_r$.

Fix a frame and take a sign $w$ of support four meeting $r$ in two positions, with the other two outside the seven frame positions. Then $\pi_r(w)$ acts nontrivially on **all four** simple coordinates by TypeABlocks §5. For each member $s$ of the chosen frame the action of $w$ at $s$ is in the large pair and its support meets $r$ in two positions. The relevant even signs on the $r$-block and on the common complementary block lie in the respective special groups there by the same two-coordinate argument. Both are centralized by $\pi_s(C_{O_r}(s))$ by the component calculation for disjoint $s,r$, and by $\pi_s(C_{O_t}(r,s))$. Thus $[C_{W_r}(s),w]\le K_r$, so $[W_r,w]\le K_r$ by four-group generation and normality of $K_r$ in $W_r$. The element $w$ normalizes $K_r$ and lies in $\Lambda_r$, since its image lies in the perfect product and the preimage modulo $\Lambda_r$ is odd.

It follows already from this last $w$ that $\Lambda_r$ acts trivially on $W_r/K_r$. Its conjugates under $\Lambda_r$ act trivially there by the normalization proved above. Their normal closure covers all four simple coordinates independently by commutation and hence the whole component product by perfectness. The remaining quotient is perfect and odd. Thus $R_r\le K_r$. The last assertion in (5) follows from (4) since $\pi_r(K_r)$ centralizes $A_rB_r$.

For a four $V$ of signs meeting pairwise in two coordinates the values are the fixed subgroups $C_W(u)=K_u$, $u\in V^\#$. If $r,u$ are distinct members then $r\in\Lambda_u$ by TypeABlocks (6) and the odd preimage argument. From (5) and four-group generation we get
$$
      [W,r]\le\langle R_u,R_{ru}\rangle\le D(t)\le W .         \tag{6}
$$
For example use the exact involution commutator formula [Cross §3 (6)](../lifting/Cross.md) with $r,u$ acting on $W$, which gives generation by the two commutator subgroups from $C_W(u)$ and $C_W(ru)$. In particular $D(t)$ is normal in $W$. Indeed for each $R_r$, the subgroup $C_W(r)$ normalizes it and $W=[W,r]C_W(r)$ by coprime fixed lifting. This puts every $W$-conjugate of $R_r$ inside $D(t)$ by (6).

## 3. The first normalizer

Suppose $D=D(t)\ne1$. Then $N_0=N_G(W)$ is proper, and satisfies (1) of TypeANormalizer by TypeAGluing. Put $O_0=O(N_0)$, let $E_0$ be the normal product of the two simple factors in $N_0/O_0$, and let $\mathcal E_0$ be the terminal derived group of its preimage. We claim
$$
                       D=[W,\mathcal E_0].                    \tag{7}
$$

For a sign $r$ at $t$, use $\mathcal P_r$ in [TypeANormalizer (5)](TypeANormalizer.md) inside $N_0$. It is perfect, lies in $\mathcal E_0$, centralizes $r$ and maps in $X_r$ onto $A_rB_r$. Thus
$$
              \Lambda_r=(O_r\mathcal P_r)^{(\infty)},\qquad
              R_r=[O_r,\mathcal P_r]=[R_r,\mathcal P_r]          \tag{8}
$$
by (3). In particular $D\le[W,\mathcal E_0]$ by (5). Conversely
$$
                        [W,\mathcal P_r]\le D .               \tag{9}
$$
Indeed decompose $W=[W,r]K_r$. The first factor is contained in $D$ and is normalized by $\mathcal P_r$ since that group normalizes $W$ and centralizes $r$. The second has commutators in $R_r$ by (5) as $\mathcal P_r\le\Lambda_r$.

Here is the passage to the whole lift. The group $\mathcal E_0$ centralizes $O_0/W$. That quotient has no nontrivial $\bar t$-fixed element, by odd lifting and $C_{O_0}(t)=O_t\le W$. It is therefore abelian with $t$ acting by inversion. Indeed $x\mapsto x^{-1}x^t$ is injective in a fixed-point-free action, and every such displacement is inverted. The inversion action commutes with all automorphisms, so $[t,\mathcal E_0]$ acts trivially. The normal closure in $\mathcal E_0$ of these commutators covers the two simple factors, by interchange and independent commutation, and has solvable perfect quotient, giving the assertion.

The groups $\mathcal P_r$ together generate a subgroup surjecting onto $E_0$. The upper and lower simple coordinates may be generated separately by their respective blocks, since any two-coordinate operation lies in a block complementary to a four-support and the matching signs run through all such supports by TypeANormalizer §5. Thus these groups together with $W$ generate $\mathcal E_0 W$. Indeed modulo $W$ the image of the perfect group $\mathcal E_0$ has central kernel to $E_0$ by the preceding paragraph. A subgroup covering the quotient of such a perfect central extension is the whole group. Now (9) and $D\triangleleft W$ show that $\mathcal E_0$ normalizes $D$ and acts on $W/D$ by inner automorphisms. This image is solvable and perfect, hence trivial. This proves (7).

Consequently $N_0\le N=N_G(D)$. Again $N$ is proper by simplicity. It satisfies the same normalizer hypotheses.

## 4. The second normalizer and simultaneous matching signs

Take $Y=N/O$, $O=O(N)$ and $E=E(Y)$ as in TypeANormalizer, now for this second normalizer. Let $\mathcal E$ be the terminal derived group of the preimage of $E$. We have
$$
                  D\le O,\qquad [D,\mathcal E]=D,\qquad
                  [O,\mathcal E]\le D.                       \tag{10}
$$
The first assertion follows from oddness and normality, the second by (8) in this new normalizer on all the original signs, since $D$ is generated by $R_r$. To see the third assertion use any original sign $r$ and apply [Cross §3](../lifting/Cross.md) to $t,r$ on $O$. By TypeANormalizer, $C_O(t)=O_t$. A conjugation $t\mapsto tr$ in $N_0$ shows $C_O(tr)=O_{tr}$. Both fixed groups lie in $W(t)$, so $[O,r]\le [W(t),r]\le D$ by (6). Thus $r$ acts trivially on $O/D$. Here $r\in\mathcal E$ since its image is in $E$ and the quotient of that preimage by $\mathcal E$ is odd. Its normal closure in $\mathcal E$ projects onto both simple factors independently, by commutators with the individual factors, so the remaining quotient is solvable and perfect. This proves (10).

Let $a\in N\cap t^G$. We claim
$$
                             D(a)=D.                          \tag{11}
$$
Use (2) of TypeANormalizer. In $E$ the fixed group of $\bar a$ is a diagonal, identifying the two factors by an automorphism of $S$. It maps through the perfect preimage in $H_a\cap N$ to $M_a$ as in TypeANormalizer §5. For each sign in this diagonal select a lift $r$ there, simultaneously with another sign $s$ meeting it in two positions, so $V=\langle r,s\rangle$ is a four with all members signs at $a$. These are genuine commuting involutions in $N$, and **simultaneously** signs at a conjugate $t'$ of $t$ by $N$. Indeed in the two simple coordinates of $E$ an ordered pair of signs with this configuration is conjugate to any other such pair by the special group on each coordinate. Change basis on the three two-spaces and on the common complement, correcting determinant by scaling an individual coordinate. The semilinear or dual identifications preserve the configuration. Thus $\bar V$ is conjugate under $E$ to the corresponding four in the original diagonal at $\bar t$. Lift the conjugation to $N$ and adjust by $O$ using Sylow conjugacy in the preimage of the resulting four to get the specified lifts. This gives $t'$ as asserted.

In particular $D(t')=D$ by definition of $N$. Use the group $\mathcal P_r$ in (5) of TypeANormalizer, transported by this conjugation in $N$. Its image in $E$ consists of the four natural special blocks at $\bar r$, and it maps onto $A_rB_r$ at $X_r$. These are the same prescribed products for the two descriptions of $r$, since the factors of each size are unique. All such $\mathcal P_r$ lie in $\mathcal E$. We have
$$
                 [D,\mathcal P_r]\le D(a).                    \tag{12}
$$
Indeed $D\le W(t')$ and (6) applied at $t'$ gives
$$
                [D,r]\le\langle R_s,R_{sr}\rangle\le D(a).
$$
This subgroup $[D,r]$ is normalized by $\mathcal P_r$ since it centralizes $r$ and normalizes $D$. The other factor in $D=[D,r]C_D(r)$ lies in $C_{W(t')}(r)$ and has commutators with $\mathcal P_r$ in $R_r\le D(a)$ by (5) at $t'$. This proves (12).

For clarity put $D_*=\langle[D,\mathcal P_r]\rangle$ over the selected signs. It is normal in $D$, and each $\mathcal P_r$ acts trivially on $D/D_*$. The selected groups generate onto $E$ using the full set of signs on the diagonal of $\bar a$, by the same independent-coordinate generation as in §3. Modulo $D$ the image of $\mathcal E$ is perfect central over $E$ by (10). Thus the selected groups together with $D$ generate $\mathcal E D$. The action of $\mathcal E$ on $D/D_*$ is inner and hence solvable, so is trivial. By (10),
$$
                       D=D_*\le D(a).
$$
Equality follows by conjugacy in $G$, proving (11). We have not assumed that all members of $O_a$ or $H_a$ were originally in the normalizer.

## 5. Transfer and the canonical lift

Let $P$ be a Sylow 2-subgroup of $N$ containing $t$. If $g\in N_G(P)$, then $t^g\in N$ and (11) gives $D^g=D$. Thus $g\in N$. The normalizer condition in a larger 2-subgroup now shows that $P$ is Sylow in $G$. By TypeANormalizer the permutation of the two factors of $E$ gives a homomorphism $N\to\mathbf F_2$ nonzero on every conjugate of $t$ lying in $N$. Its transfer to $G$ is nonzero at $t$, since the fixed cosets of $t$ are odd in number and the two-cycles contribute zero. This contradicts simplicity. Hence $D(t)=1$.

Finally (6) gives $[O_t,r]=1$ for every sign at $t$. These signs generate the whole canonical perfect lift $K_t$ since in $M_t$ their images generate by simplicity and the remaining quotient of $K_t$ would be solvable and perfect. They lie in this lift by the odd quotient of the full preimage. Thus $[O_t,K_t]=1$ and $K_t$ is a quasisimple group with odd center, as asserted in (2). Also every $\Lambda_r$ centralizes $O_r$ by (1), so each is a perfect central extension of its prescribed paired product.

The argument uses two specified proper normalizers in succession. There is no induction over chains of normalizer choices. Each normal closure, terminal derived subgroup and sign search is in the supplied tables or a quotient by a subgroup of those tables. The four matching choices require at most $|G|^4$ simultaneous representatives and uniqueness is tested by conjugacy in the indicated finite subgroups. Together with the arithmetic bounds of TypeAGluing and TypeANormalizer these give the finite bounds in [I](../../OddOrder/01-arithmetic.tex).
