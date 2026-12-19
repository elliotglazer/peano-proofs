# The exceptional projection at dimension five and prime three

This note removes the exception $(k,p)=(3,3)$ in [U1](LinearUnequal.md). It uses the same charts and the same reduced tests. At this parameter the prime divides $k$ and a determinant-one torus in the common $\mathrm{SL}_3(q)$ centralizing a full $\mathrm{SL}_2(q)$ has trivial projective image. Two replacements are needed.

## D1. The plane remembers the center

Write $z$ for the central scalar of order three in the common $K=\mathrm{SL}_3(q)$, choosing the inverse scalar $\lambda^{-1}$ on that block. The coordinate scalings of $xy$ and of $z$ agree projectively. Their ratio belongs to $C_G(H)$ because they have the same conjugation action on the generators by A4. They commute and have order three, so $xy=z$ by $3\nmid |C_G(H)|$ from X2. In particular for any unequal mixed $e$ we have

$$
                             E=\langle e,z\rangle .
$$

The endpoint normality argument of F8 applies in dimension five. It gives $C_G(E)\le N_G(H)$ since this group normalizes both generating components. The subgroup $C_G(E)\cap C_G(K)$ acts on $H/Z(H)$ through the diagonal torus scaling the two endpoints. Indeed apply X3 to the projective action. On the three middle coordinates the graph case cannot fix the elementary matrices, by the image-line test of X4. The parameter-one matrices force the linear part to have scalar middle block and to preserve the complementary two-dimensional block, and arbitrary parameters force the field part to be trivial. Centralizing $E$ then forces each endpoint line to be fixed. The kernel on $H/Z(H)$ is $C_G(H)$ by perfection, of order prime to three. Consequently $C_G(E)\cap C_G(K)$ contains no perfect subgroup whose order is divisible by three.

It follows that $K\triangleleft N_G(E)$. Indeed $K\triangleleft C_G(E)$ by P2, and a distinct conjugate under $N_G(E)$ would commute with $K$ by F7 and violate the preceding conclusion. Likewise, after P7 makes $K$ a component of $C_G(e)$, **every** other component of $C_G(e)$ commutes with $K$ and therefore centralizes $E$. In particular none can be isomorphic to $K$. This proves the required normality and uniqueness in U4, including all its transported copies.

## D2. Three moving factors

Use P2 and P3 with $p=3$ and unequal mixed $e$. Suppose $\bar x$ cycles the three components $A_0,A_1,A_2$ of the supporting orbit. The image of $\bar K$ in each $A_i/Z(A_i)$ is the full projective $\mathrm{PSL}_3(q)$ by P3. The kernel $K\cap R$ is trivial since it is a $3'$-subgroup of the scalar center of order three, so $\bar z\ne1$.

In $K$ take a diagonal matrix with entries $1,\lambda,\lambda^2$ and a three-cycle permutation. Their commutator is $z$, replacing the permutation by its inverse if necessary. Express their images in $\bar K$ as products of component elements and write $z_i$ for the commutator in $A_i$ of the respective factors. Then

$$
                   \bar z=z_0z_1z_2,\qquad
                   z_i\in Z(A_i),\qquad z_i^3=1 .
$$

The first equality uses commutation of the components. The second follows since the commutator is trivial in the projective simple quotient at that coordinate. The third follows because the cubes of the factors are central and the commutator is central. As in P3 the commutators are independent of the central choices, so $\bar x$ permutes the $z_i$ cyclically. They are independent. A nonzero relation space over $\mathbf F_3$ would be invariant under a cyclic shift of order three. By orbit counting it would have a nonzero fixed vector, necessarily a constant vector, contradicting $\bar z\ne1$.

Use the lifting calculation of P4 on the **full** determinant-one diagonal $3$-group of $K$. Its projective rank is one. In each of $A_1,A_2$ take an order-three lift $t_i$ of a nontrivial projective element of that torus. Thus

$$
                        F=\langle z_0,z_1,z_2,t_1,t_2\rangle
$$

has rank five. Indeed the last two elements are independent modulo the component centers, and the first three are independent by the preceding paragraph. This $F$ centralizes $A_0$.

## D3. Lifting locally when the torus misses the common two-space

Write $O=O_{2'}(R)$. The normal closure of $\bar K$ in $\bar Y$ contains all three $A_i$. Its commutator with $A_i$ lies in the intersection and maps onto the simple quotient by surjectivity of the projection in P3. Perfection of $A_i$ then gives the assertion. The normal closure of $K$ in $Y$ centralizes $R/O$ modulo $O$ by the odd-order commutator condition in P2. Thus the image of

$$
                  D=C_{Y/O}(R/O)\longrightarrow Y/R
$$

contains all three components. The kernel is $Z(R/O)$, central in $D$ and of order prime to three.

Take a Sylow three-subgroup of the inverse image of $F$ in $D$. It maps isomorphically to $F$. There is an element of even order in $D$ above $A_0$, since its projective quotient contains a transvection. Each lift of an element of $A_0$ commutes with the lifted $F$. Their commutators lie in the central kernel, and cubing the order-three factor kills each commutator. Taking a power of the even-order element gives an actual involution $s\in D$ centralizing the lifted $F$.

Finally lift $s$ to an involution $r\in Y$ by Sylow containment through $O$ of odd order. The centralizer $C_Y(r)$ maps onto $C_{Y/O}(s)$, since two order-two lifts of $s$ are conjugate by an element of $O$ in the preimage of $\langle s\rangle$. The inverse image in $C_Y(r)$ of the lifted $F$ has a Sylow three-subgroup mapping onto it. Oddness alone would not ensure injectivity. Here $O\le R$ and $R$ has order prime to three, so the map is injective as well. Thus the actual $2$-local $C_G(r)$ contains an elementary three-group of rank five, contradicting $e_3(G)\le4$.

The moved orbit is impossible. P5 and U3 now give (17) and the genuine components as before. D1 supplies the last missing uniqueness in U4. The arguments in U5–U7 apply, giving $C(G)$ at tag $2$, index $(0,4,2,f)$.

## D4. Uniform checks

All additional computations use three components, two chosen lifts and Sylow and centralizer scans on sections of the given table. The independence argument is an action on at most $27$ coefficient vectors. The finite operations and bounds of P8 apply. The projection arguments distinguish the odd kernel $O$ from the prime-to-three kernel $R$ throughout.
