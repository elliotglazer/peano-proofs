# T15.D. A direct higher-rank contradiction on two special factors

## 1. Statement

Assume the simple singleton hypotheses, matching and fixed-group comparison (C1) of [T08 C](../T08/04-Singleton.md), with all the projected centralizers of rank at least two. Suppose the simple type, over $q=2^f$, is one of
$$
  \operatorname{PSL}_n(q),\quad n\ge8,\qquad
  \operatorname{PSU}_{2r}(q),\quad r\ge8,\qquad
  \operatorname{PSU}_{2r+1}(q),\quad r\ge8 .
$$
**Theorem D.** The configuration is impossible. The proof after (C1) and the large crossing does not require $K_C(G)$, a proper-section comparison, or an odd signalizer completion. The ranks of natural blocks in this proof are four. The earlier [Proper](Proper.md) and [UnitaryCrossing §4](UnitaryCrossing.md) arguments give separate tests in their stated ranges.

If there is an internal label, use [Internal](Internal.md) or [UnitaryInternal](UnitaryInternal.md), followed by [T08 G](../T08/05-Reciprocal.md) and [T08 H](../T08/06-Pairs.md). Assume henceforth there is none. Then $q\ge4$ by the single-pencil test at the crossing, by [Crossing §3](Crossing.md) or [UnitaryInternal §5](UnitaryInternal.md). Write $k=\mathbf F_q$.

## 2. The data needed from the shear construction

Take a selected point $b$, the lifted elementary group $E=T\oplus A\le H_b$ with $b\in T$, and $\lambda:T\hookrightarrow k$ with $\lambda(b)=1$. Write $h=\dim_{\mathbf F_2}T$ and $m=\dim_{\mathbf F_2}A$. In all cases $2\le h\le f$ and $m>h$. We record precisely the inputs.

1. The group $Q_b$ is elementary and $T$ maps onto it. The group $A$ projects to a full maximum radical in the simple group $M_b$. The shears
   $$
                t+Y\longmapsto t+Y+\lambda(t)X,\qquad X\in A
   $$
   lift to $N_G(E)$. Every $u\in T^\#$ is a label and $Q_u$ is elementary of rank $h$. Every elementary subgroup of $\operatorname{Aut}(M_b)$ has rank at most $m$, with equality only in the inner group. Every inner involution belongs to a conjugate of the chosen radical.
2. There is an elementary group $V$ of rank $2m$ containing $A$, normalized by $T$, with $[V,b]=C_V(b)=A$. Under the identification $V/A\simeq A$ given by $[v,b]$, the action of $t\in T$ on $V$ is the shear adding $\lambda(t)[v,b]$ to $v$.
3. The pure special block operations of $M_b$ described in §4 lift at $b$ to operations normalizing $T,E,V$, fixing $T$ pointwise. Their actions on $V$ descend to a homomorphism from the indicated special groups, acting on $A,V/A$ in the same way. The kernel of projection to $M_b$ on these representatives is odd.

For the linear case see [Crossing §§4–7](Crossing.md), [CrossingShears §§8–11](CrossingShears.md) and [Signalizer §§1–3](Signalizer.md) **only**. Here $b$ is the point called $d$ there. For the even unitary case use [Hermitian §2](Hermitian.md) and [UnitaryCrossing §§2–3](UnitaryCrossing.md) up through the elementary lift of $V$. For odd unitary dimension these are [UnitaryOdd §§1,3–5](UnitaryOdd.md). In each case the representatives in item 3 are taken over pure block elements in $M_b$ at $b$, first adjusted through the odd kernel to normalize $E$, then adjusted to preserve the lifted shear group. The remaining kernel acts trivially on $V$ as proved in those arguments. We only need the order and actions on $V$, even when the whole lifted shear group has a further unipotent subgroup as in (57).

## 3. A consequence of the rank equality

For every $j\in b^G\cap N_G(V)$ set $F=C_V(j)$. Then
$$
          [V,j]=C_V(j),\qquad F\le K_j .                        \tag{59}
$$
First $V$ contains no conjugate of any $u\in T^\#$. Indeed such an element would have elementary rank at least $2m$ in its centralizer, while the bound there is $m+h$ by projection to the automorphism group and the kernel $Q_u$, with odd kernel on passing to the quotient. It follows that $V\cap R_j=1$. A Sylow group of $R_j$ is conjugate to $T$ in $G$, using $j\sim b$.

Thus $F$ acts faithfully on $M_j$. Since $j-1$ is square-zero on $V$, $F$ has rank at least $m$. Equality and inner action follow from item 1. In particular $F=[V,j]$. Its projection into $X_j$ lies in $M_j\times Q_j$. Every product of an involution of $M_j$ with a nonidentity member of $Q_j$ lifts only to involutions conjugate to members of $T^\#$ when we restrict to involutory lifts. Indeed transport first to $b$. Move the inner involution into the specified radical by an inner element, which leaves the other coordinate unchanged. Now the product has a lift $t+Y$ in $E$ with $t\ne0$, and the shears conjugate it to $t$ since $\lambda(t)\ne0$. Any other involutory lift is conjugate through the odd kernel. Hence $F$ has trivial $Q_j$ coordinate. The preimage of $M_j$ has odd index over the canonical lift $K_j$, giving (59).

It follows in particular that for $j'\in C_{R_j}(j)\cap N_G(V)$,
$$
                         (j'-1)(j-1)V=0.                        \tag{60}
$$
Indeed $j'$ preserves $F$ and centralizes its projected image at $j$. The projection is injective on $F$, so $j'$ fixes it pointwise.

## 4. Two varying roots

There are two commuting groups giving an action of $D=\operatorname{SL}_4(k)\times\operatorname{SL}_4(k)$ in item 3. In the linear case take four coordinates in each block of the radical. In the unitary case take two disjoint sets of four positive coordinates, and extend by inverse adjoint on their paired coordinates, fixing any middle position. Use entries in $k$ on these selected coordinates. In suitable markings the $k$-space $B_1=M_4(k)$ is a direct summand of $A$ on which $D$ acts by
$$
                          X\mapsto gXh^{\mathsf T}.
$$
In the linear case mark the second factor by inverse transpose and take the selected rectangular submatrix. In the unitary case take the corresponding off-diagonal block of a Hermitian matrix, with entries in $k$ and the opposite block determined by adjunction. Choose a basis $1,\omega$ of $l$ over $k$ and split the other coefficient off in this block. In either case the other independent blocks give the remaining invariant complement $B_2$, which is a $k$-subspace.

Put $N=E_{12}$ in both four-spaces, and let the pair $(1+aN,1+aN)$ give the projected special element $\bar x_a$ at $b$, $a\in k$. In the full natural model its unipotent difference is $aN_0$ for a **fixed** matrix $N_0$ of square zero. Indeed the inverse transpose blocks have difference $aN^{\mathsf T}$ and, in the unitary case, coefficient conjugation fixes $a$. The images form an additive root subgroup of order $q$. Lift it to an elementary group $x_a$ of the representatives in item 3, by Sylow conjugacy over the odd kernel. In particular it centralizes $T$ and normalizes $V$.

The entire family $\bar x_a$ belongs to a common conjugate of the chosen radical. For $a=1$ take such a radical by item 1. The other matrices have the same support and are its $k$-multiples in the additive coordinates. Lift this conjugate of $E$ by a member of $H_b$ projecting into $M_b$, and adjust by the odd kernel to contain the actual $T$ and all the chosen $x_a$. This is possible because they form a 2-group with projection in that conjugated product, and the lift is a Sylow group in its preimage. The resulting transporter fixes $T$ pointwise, since projection on the lift is injective and the transporting inner action centralizes $Q_b$. It takes the chosen rank parameter and all of its $k$-multiples to $x_1,x_a$ respectively. Here multiplication by $a$ is respected since the transporting inner element acts by linear conjugation on the unipotent differences.

Apply the transported shear with parameter $x_1$ in this new elementary group. It sends $b$ to $j=b x_1$ and $e\in T\setminus\langle b\rangle$ to $j'=e x_c$ for $c=\lambda(e)\notin\{0,1\}$. In particular $j\sim b$ and $j'\in R_j$ by equivariance, and both normalize $V$. We have obtained (60) on $V$.

## 5. Splitting the required summand

Take the inverse image of $B_1$ in $V$ under $[\,\cdot\,,b]$, and quotient by $B_2\le A$. On this section $V_1$ we have an extension of $B_1$ by $B_1$ as binary $D$-modules. It splits as such an extension.

Here are details for the four-dimensional factors. The equivariant lift argument of [Algebra §1](Algebra.md) applies to the natural four-space over $k$ since $q\ge4$. In the proof there the dimension of the complement in a point stabilizer is three. Every crossed homomorphism of $\operatorname{SL}_3(k)$ to its natural space is a coboundary as needed. First adjust to vanish on the determinant-one diagonal subgroup by odd averaging on the affine action. For $1+aE_{ij}$ its value must be fixed by the diagonal subgroup with the two entries $i,j$ equal. This contains a diagonal with entries $z,z,z^{-2}$, $z\ne0,1$, which has no fixed vector. Thus the crossed homomorphism vanishes on the elementary generators. The other steps of Algebra §1 use only the absence of a map from the dual three-space to the natural one, transitivity and independent triples, all valid here.

As a module of the first factor each copy of $B_1$ is a sum of four natural spaces. Split the extension on that factor, applying the lift argument on each quotient copy with its four kernel coordinates separately and adding the resulting sections. Equivalently for each quotient copy take the four quotients keeping just one kernel copy each, split them and use the fiber product over the common quotient. The full commutant of the first factor on this sum is the matrix algebra on multiplicities over $k$, since all differences $a E_{ij}$ and their products include the matrix units with all scalar multiples. Thus the other factor acts on an eight-dimensional multiplicity space over $k$, extending its natural four-space by itself. Apply the lift argument once more. The binary equivariant section in this last space can be made $k$-linear by averaging the maps $x\mapsto z^{-1}s(zx)$ for $z\in k^\times$, of odd cardinality. This proves the claimed split on $V_1$.

Under any such splitting, $t\in T$ acts by adding $\lambda(t)$ times the quotient into the first copy. On both copies $x_a$ acts by the same operation $1+D_a$, with
$$
               D_a(X)=a(NX+XN^{\mathsf T})+a^2 NXN^{\mathsf T}.
$$
The products $D_cD_1=D_1D_c=0$ follow by $N^2=0$ and characteristic two. On $V_1$, in the order kernel then quotient, (60) would therefore imply the vanishing of the upper-right block
$$
   D_c(1+D_1)+c(1+D_c)D_1
              =D_c+cD_1,\qquad
   (D_c+cD_1)(X)=(c^2+c)NXN^{\mathsf T}.
$$
This is nonzero at $X=E_{22}$. The contradiction proves Theorem D.

## 6. Scope and bounds

All uses of other working rows in the higher-rank branch here are the singleton and crossing selection and the reciprocal pair exclusion. No argument about fourth roots or special subgroup lifting through a general even kernel enters the split summand. The selected four-positions, lifted 2-group, maximal radical and projection on $V_1$ are chosen by the finite subgroup and matrix lists of the cited shear arguments. The extra summand has binary dimension $32f$, and all its splitting maps can be listed on its binary coordinate spaces. The odd averages have length at most $q^3$. The divisions by $z$ use the given field operations. These are bounded by [I.1](../../OddOrder/01-arithmetic.tex) with the same bounds on the model parameters as in the cited constructions.

