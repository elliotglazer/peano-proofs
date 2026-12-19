# The rank-three overlap and a direct factor in a Sylow subgroup

## 1. The assertion

Take [ClosedCoordinates](ClosedCoordinates.md) including its induction hypothesis on proper simple sections. Let $P$ be Sylow at two in the nonabelian simple group $G$, $A\le Z(P)$ elementary abelian, strongly closed and minimal nonzero as in that paper. We prove that
$$
 \dim A=3\quad\Longrightarrow\quad
 \begin{cases}
  P\text{ is abelian},\quad\text{or}\\
  \text{there is a proper }M\ge N_G(A),H_a\ (a\in A^\#)
        \text{ with }A O(M)\triangleleft M.
 \end{cases}                                                     \tag{1}
$$
If none of the $X_a$ has a moving component this is [ClosedMany §1](ClosedMany.md). Suppose there is movement.

Write $C=C_G(A)$, $N=N_G(A)$ and $L=N/C$. The odd irreducible group $L$ on three binary dimensions is transitive on $A^\#$. Indeed its order divides $21$, and a group of order dividing three fixes a nonzero vector. In particular every point $a\in A^\#$ has a moving component $J_a$ in $X_a$. It is unique and its moving space $V_a$ is a plane with fixed complement $\langle a\rangle$ by ClosedCoordinates (2)–(3). As $a$ varies these planes are distinct. Equal fibers would have equal sizes dividing seven, and a constant plane would be invariant. The $J_a$ are all isomorphic. The alternatives are the projective lines with Sylow four, or $\mathrm{PSU}_3(4)$.

## 2. Comparing the Sylow subgroups

For each $a$ identify $P$ with its image in $X_a$ and write $Q_a=P\cap J_a$. These are normal subgroups of the same actual $P$. They have centers killed by two equal to $V_a$. By ClosedCoordinates (4) there is $\alpha_a\in N_G(P)\cap H_a$ rotating $V_a$ and satisfying
$$
                           [P,\alpha_a]\le Q_a .              \tag{2}
$$

The unitary option cannot occur. In the unitary root group $Q_a$ each noncentral element has commutator set with $Q_a$ equal to the whole center $V_a$, by the polar form of the norm on the quadratic field. Its derived group is $V_a$. For different $a,b$ the intersection $Q_a\cap Q_b$ is central in both. Indeed otherwise its normality in one, say $Q_a$, would give $V_a\le Q_b$, impossible since $A\cap Q_b=V_b$. Thus $[Q_a,Q_b]\le V_a\cap V_b$, of order two. But $Q_b$ acts on $Q_a$ by the centralizer of $V_a$ in the automorphism group of $J_a$. Trivial action on $Q_a/V_a$ implies inner action by $Q_a$, by [UnitaryLines (1)](../lifting/UnitaryLines.md). A nontrivial such inner action has the full commutator set just computed. Therefore $[Q_a,Q_b]=1$. For $g\in Q_b$ the commutator with $\alpha_a$ lies in $Q_a$ by (2) and centralizes $Q_a$ since $g$ and $g^{\alpha_a}$ do. Hence it belongs to $V_a\le Z(P)$. This forces $\alpha_a$ to fix $Q_b'=V_b$ pointwise, contradicting its one-dimensional fixed space on $A$.

Thus $J_a$ is a projective line with Sylow four. The action of $P$ on $J_a$ is inner by $V_a$ by AbelianSlots (3), giving a retraction $P\to V_a$ which kills $\Phi(P)=P'P^2$. Consequently $A\cap\Phi(P)\le\langle a\rangle$ for every $a$, so
$$
                            A\cap\Phi(P)=1.                     \tag{3}
$$

## 3. A complement respected by all fusion

The following deduction works for any strongly closed elementary $A\le Z(P)$ satisfying (3). Choose a projection $P\to A$ restricting to identity on $A$ by linear algebra on $P/\Phi(P)$. Compose transfer from $C$ with this projection. The result $C\to A$ is identity on the central $A$ since $[C:P]$ is odd. Average its conjugates by the odd group $N/C$ on homomorphisms $C\to A$, using conjugation also on the target. This leaves the identity restriction unchanged. Its kernel $D$ gives
$$
            C=A\times D,\qquad D\triangleleft N,\qquad
            P=A\times R,\quad R=P\cap D .                      \tag{4}
$$
By ClosedCoordinates §2, $R$ is strongly closed in $P$. Assume $R\ne1$ since otherwise (1) holds. The group of elements killed by two in $Z(R)$ contains a four $B$, since a single central involution there would be fixed by $N_G(P)$ and hence isolated by fusion control.

We record the following more general use of (4). For any involution $d$ centralizing $A$, let $S$ be a Sylow two-subgroup of $H_d$ containing $A,d$. It lies in $C$, and $S=A\times (S\cap D)$. Conjugation in $C$ puts $S$ into $P$, so $A\cap\Phi(S)=1$. On projecting into $X_d$, every moving component $J$ has **abelian** Sylow subgroup. Indeed a Suzuki or unitary root group has a nontrivial square in $V=A\cap J$, contrary to (3) on $S$. Thus $S$ acts on $J$ by inner automorphisms from $V$. In fact
$$
                           [S\cap D,J]=1                       \tag{5}
$$
in $X_d$. To prove this, the rotation in $J$ of ClosedCoordinates §4 normalizes the image of $S$ and lifts to an element $\alpha$ of $N_{H_d}(S)$ by odd-kernel adjustment. It normalizes $A$ by strong closure. Its commutators with $S$ lie in the actual $V$ by projection and injectivity on $S$. Thus it centralizes $S\cap D$ by normality of $D$ in $N$. Any inner action from $V$ commuting with this rotation is trivial. This proves (5), also when $S$ is smaller than a Sylow subgroup of $G$.

## 4. The seven planes force one rank-three component

Let $y\in D$ be any involution. For each $a\in A^\#$ the group $J_a$ in $X_a$ is centralized by $y$ there, by (5) and Sylow conjugacy inside $D$. In more detail $D\le H_a$ and $C$ preserves $J_a$ by fixing its noncentral $V_a$ pointwise, so it suffices to know the assertion for $y\in R$.

Compare the two descriptions of $H_a\cap H_y$ modulo its odd core. At $a$ the full $J_a$ survives with moving space $V_a$, since it is centralized by $y$ and is simple and subnormal. At $y$ the list is exactly that of ClosedCoordinates §5 with $u=a$. All seven planes $V_a$ must arise in this way. Since the moving spaces at a single point are disjoint and nonzero ones have dimension at least two, there is just one moving component $J_y$ in $X_y$. It must use the entire space $A$ and have the nonsoluble rank-three type of AbelianSlots (1). Indeed a full plane can only supply the same plane each time. This forces
$$
                 O(C_{X_y}(a))=1\qquad(a\in A^\#).            \tag{6}
$$
Here ClosedCoordinates §5 applies to the whole odd core of the fixed group, including possible actions on other coordinates.

In particular $C_{U_a}(y)\le U_y$. The reverse containment for $C_{U_y}(a)$ in $U_a$ is not needed and would require considering the other components at $a$.

## 5. The odd groups needed for the comparison

Fix $a,u\in A^\#$, an involution $y\in D$, and write $z=ay$. We have
$$
              C_{U_a}(u)\le U_u,\qquad
              [C_{U_z}(u),A]\le U_u.                          \tag{7}
$$
We prove these simultaneously. Put $d=a$ or $z$. In $X_u$ the group $J_u$ is centralized by $y$, and $d$ acts on $J_u$ by an inner automorphism. The group $C_{U_d}(u)$ has odd normal image in $C_{X_u}(d)$ and preserves $J_u$.

For the last assertion, if $d$ centralizes $J_u$ then the entire product of the components it centralizes pointwise is normal in $C_{X_u}(d)$ and odd-core-free. Thus the odd normal image centralizes it. If the inner automorphism is nontrivial, take all centerless components of $X_u$ preserved by $d$ on which it acts by a nonidentity inner automorphism. The corresponding unique inner involutions form a set permuted by $C_{X_u}(d)$, and generate a normal elementary abelian subgroup there. The odd normal image centralizes this subgroup, so it cannot move $J_u$. This argument allows $y$ to permute other components.

The action on $J_u$ is therefore already supplied by $C_{U_d}(u,y)$, by fixed lifting on the odd group under $y$. This last group lies in $U_y$ by (6) since $a$ and $z$ give the same action in $X_y$. But $C_{U_y}(u)$ has odd normal image in $C_{X_u}(y)$, which centralizes $J_u$ by the pointwise-fixed argument. Thus $C_{U_d}(u)$ acts trivially on $J_u$.

For $d=a$, ClosedCoordinates §5 now gives the first assertion of (7). For $d=z$, the commutator with $A$ centralizes not only $J_u$ but also every other component and $O_2(X_u)$. Indeed $A$ centralizes all of these, and $C_{U_z}(u)$ preserves their product and the normal two-subgroup. The commutator belongs to the odd group $C_{U_z}(u)$, so the generalized Fitting centralizer bound gives the second assertion of (7).

Complete the first inclusion of (7) on $A$ by [ClosedMany (2)](ClosedMany.md). Thus
$$
               W=\langle U_a:a\in A^\#\rangle
                \text{ is odd},\qquad M=W N_G(A)<G.           \tag{8}
$$
The second assertion of (7) gives $C_{U_z}(u)\le U_u C$ by the fixed-point decomposition under $A$ of this odd group. Generating by a four in $A$ therefore gives
$$
                  U_{ay}\le M\quad(a\in A^\#,\ y\in D
                                             \text{ an involution}). \tag{9}
$$
In particular (9) does not assert that the mixed odd cores lie in $W$.

## 6. A mixed involution

Fix $a\in A^\#$ and let $v$ be any $G$-conjugate of an involution of $R$. By (4) and strong closure, $v$ is not conjugate to $a$. Thus $av$ has even order. Its two-part has order exactly two since it is inverted by $a$, and $a$ is central in any two-subgroup containing it. Write $|av|=2e$ with $e$ odd, $z=(av)^e$. Then $z$ commutes with $a,v$, and in $H_z$ the element $az$ is conjugate to $v$ and $vz$ to $a$, by the two reflection classes in the dihedral group.

We can move $z$ into $P$ by an element of $H_a\cap M$. Indeed first choose any $h\in H_a$ doing this. Then $z^h=ay$ with an involution $y\in R$, by conjugacy of $az$ to $v$ and strong closure of $R$. Hence the projected $z^h$ in $X_a$ centralizes $J_a$ by (5) and the fact that $a$ is central. In $X_a$ we have $X_a=N_{X_a}(A)J_a$ by ClosedCoordinates (3). Therefore in its image a multiplier by a member of $J_a$ on the right of $h$ can be discarded without changing the conjugated element. Lift the resulting normalizer element to $N_{H_a}(A)$ by Sylow adjustment over $U_a$. The two resulting involutions agree modulo $U_a$ and are conjugate by $U_a$ inside the preimage of that involution subgroup. This gives the required transport in $M$ by (8).

After this adjustment let $S$ be Sylow in $H_z$ containing $A,y$. At $X_z$ the element $a=zy$ centralizes all moving components by (5) as $y\in S\cap D$, and thus belongs to $O_2(X_z)$ by ClosedCoordinates (3). Since $vz$ is conjugate to $a$ in $H_z$, it belongs to $S U_z$. But $S\le C$ by strong closure and $U_z\le M$ by (9). Consequently $v\in M$. The first adjustment was within $M$, so this holds for the original arbitrary conjugate of a fixed involution of $R$. This contradicts simplicity and proves (1).

The same last paragraph applies in any direct product (4), in any dimension, provided (5) holds and a proper $M$ contains $C$, the required transporters at $a$, and the mixed odd cores in (9). In dimension two $H_a=U_a C$ follows from absence of a moving space at $a$ and the odd automizer of a four. There every transporter at $a$ is available if $C,U_a\le M$.

The only large products and searches above are subgroups of the given group and images on its sections, ordered Sylow adjustments, and the fixed rank-three completion already specified. The averaging in (4) is a sum with at most the order of the input group many terms. Powers in the dihedral subgroup are bounded by its order. The argument has the same induction on proper simple sections as ClosedCoordinates.
