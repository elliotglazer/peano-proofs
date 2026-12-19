# A symplectic neighbor on the unique line

## S1. Claim

Keep the assumptions of [I1](LinearInput.md) through the first test, including the split linear mark on $L$, $e_p=n$ and the unique neighbor line $\langle y\rangle$ at the designated standard plane. The second test of I1 may be replaced by a neighbor with
$$
                         J/Z(J)\simeq\mathrm{Sp}_{2r}(Q)
$$
for $Q$ even, $r\ge2$, with the group on the right simple. This treats the ordinary symplectic recipe on the $B$ and $C$ labels. In fact this neighbor is impossible if (27) holds, so conjugacy of the lines already gives (21) by I1. No assumption on a multiplier of the symplectic group is needed.

Write $S=J/Z(J)$ and use the specified matrix realization. For the automorphisms we use the calculation of [Symplectic §1](../../HighRank/balance/Symplectic.md). Its characteristic-two argument distinguishes the classes in the Sylow centers by size. The transvection class has size $Q^{2r}-1$, the alternating rank-two class has size larger by factor $(Q^{2r-2}-1)/(Q^2-1)$ and the third class has size larger again by $Q^2-1$. Thus the transvection-preserving subgroup of the automorphism group has index at most two. Its action on the transvection directions is a projective semilinear similitude by the perpendicularity and incidence calculation there, with the coordinate proof also in X3. In characteristic two its linear part is an isometry after scalar correction by a square root. The center of the isometry group is trivial, by the action on transvections and the square map. Consequently the outer group is solvable, and every odd order automorphism has an isometric semilinear representative. Such a representative is unique since the scalar kernel on isometries is trivial.

## S2. Two facts about odd tori

Let $A$ be an elementary abelian group of odd prime exponent $p$ acting by isometries of a symplectic space over a field of even size $D$. Then there is an isometric involution inverting $A$ provided $A$ acts nontrivially. Also in any central extension of this isometry group the lifts of two elements of $A$ commute.

Here is a proof with the field of definition retained. Extend scalars to a finite splitting field of the $p$th roots of unity and write $F$ for $D$-Frobenius on vectors. The simultaneous eigenspaces indexed by characters of $A$ are permuted by $F$. Two eigenspaces are perpendicular unless their characters are reciprocal, and each reciprocal pair is in perfect duality. The trivial character space is nonsingular. Choose the splitting field of degree $h=\operatorname{ord}_p(D)$, so each nontrivial character has orbit length $h$.

For two different reciprocal orbits, take dual bases on the first pair of eigenspaces and transport by $F$. Swap the two dual bases on each pair. This gives an isometry because the form is alternating in characteristic two. For a self-reciprocal orbit, $h$ is even and $F^{h/2}$ takes the first eigenspace onto its reciprocal. On this first space the form
$$
                        (v,w)\longmapsto (F^{h/2}v,w)
$$
using the extended alternating form on the right is nonsingular Hermitian. Choose an orthonormal basis as in X5, use its $F^{h/2}$-transform for the dual basis and again interchange the bases on all translates. These definitions are consistent on going halfway around the orbit. All operators commute with $F$ and hence descend by the fixed entries test. Each acts as identity on the remaining orbits and on the trivial space. Their product inverts $A$.

Moreover, the actions of $A$ on each such orbit or reciprocal pair of orbits factor through a single cyclic group of order $p$, since all characters there are powers of one character. The operations acting separately on these summands, trivially elsewhere, generate an elementary abelian group containing the image of $A$. They can be inverted one generator at a time by the isometries just constructed. In a central extension the commutator of lifts of two different such generators is central, has order dividing $p$, and is fixed by conjugation by a lift of the first inversion. But that conjugation inverts the commutator. Thus the commutator is one. The preimage of each cyclic group is abelian, proving the second assertion.

If an order-$p$ semilinear isometry with nontrivial field part centralizes $A$, an inverting isometry may be chosen fixed by it. To see this, use the fixed-basis argument of [F4](LinearFusion.md) on that semilinear operator, already of order $p$. The argument on the sum of the powers and the distinct field monomials works at any fixed field size. The form has entries in the fixed field in that basis, and the matrices of $A$ are likewise defined there. Apply the first assertion over that field.

## S3. Locating $K$ and excluding the field action of $x$

As in [Z2](LinearNonsplit.md), $p\mid |S|$. Every nonidentity order-$p$ element of $S$ has a noncentral order-$p$ lift in $J$ up to changing its generator. Indeed lift it and an inverting isometry from S2 to $a,g$. Then $gag^{-1}$ commutes with $a$, has the same $p$th power and projects to the inverse. Hence $gag^{-1}a^{-1}$ projects to a nontrivial power and has order $p$.

The component orbit and $p$-layer argument of [R3](LinearLabels.md) now applies. A nontrivial $K$-orbit would require at least $2f(k-1)$ points, supplying too many independent $p$-elements in the normalizer of a $2$-subgroup of one factor. Thus $K$ normalizes $J$ and acts nontrivially by the neighbor inclusion. Its image on $J$ is inner by perfection and S1. The proof of R2 gives
$$
                        K\le J,\qquad K\triangleleft C_J(x).
                        \tag{42}
$$
Here $k=n-1\ge3$, $K=\mathrm{SL}_k(q)$, $q=2^f\ge4$.

Suppose the action of $x$ on $S$ has nontrivial field part. By the fixed-basis argument of S2 its fixed group on $S$ is $\mathrm{Sp}_{2r}(Q_0)$ with $Q=Q_0^p$. Its commutator subgroup is contained in the image of $C_J(x)$ by the commutator lift in R2.

For use here the symplectic fixed group is simple and perfect unless $r=2,Q_0=2$. The primitive line action and transvection generation of [Symplectic §2](../../HighRank/balance/Symplectic.md) prove simplicity once perfection is known. Indeed a nonidentity normal subgroup is transitive, hence all direction groups have the same image in the quotient and the quotient is abelian. For generation, transvections give the two plane shears and the paired operations for distinct pairs by taking the three transvections on $v,w,v+w$ for perpendicular $v,w$. The clearing of a vector and its partner in [Generators §4](../../B5/Generators.md) works in even characteristic with signs suppressed. For $Q_0>2$ the plane groups are perfect by diagonal commutators. For $Q_0=2,r\ge3$, the three-transvection product for $v=e_1,w=f_2$ is a matrix unit in the copy of $\mathrm{SL}_r(2)$ acting on the positive positions and dually on the negative ones. It lies in the derived group by A2. The transvections are conjugate and involutory, so their common image in the abelianization is killed by both two and three, proving perfection.

At $r=2,Q_0=2$ the full fixed group has order $720$ by the symplectic basis count, less than $|\mathrm{PSL}_k(q)|\ge20160$. Otherwise (42) makes the projected $K$ equal to this simple fixed group. That too is impossible. Its Sylow two-subgroups have order $Q_0^{r^2}$ and center of order $Q_0^2$ by the block calculation in Symplectic §1. For $\mathrm{PSL}_k(q)$ the corresponding orders are $q^{k(k-1)/2}$ and $q$. Equality would give $q=Q_0^2$ and $k(k-1)=r^2$, strictly between consecutive squares $(k-1)^2,k^2$. This excludes a field part.

## S4. Inverting the inner torus

Suppose (27) and write $\bar x$ for the nonidentity element of $S$ inducing the action of $x$. Let $B_1$ be the kernel of the field action of $B$ on $S$. The inner image of $B_1$ in $S$ is an elementary group $A$ containing $\bar x$ and the image of the determinant-one diagonal $p$-group $T_K$ of $K$. Indeed $T_K\le B$ by I2 and $K\le J$ by (42).

Take an inverting isometry $\bar g$ from S2. If $B_1<B$, choose $b\in B$ outside $B_1$. Its action on $S$ has order $p$ and nontrivial field part, so the last assertion of S2 allows $\bar g$ to be fixed by $b$. Moreover $B=\langle B_1,b\rangle$ by cyclicity of the field group. Lift $\bar g$ to $g\in J$ and put
$$
                            v=gxg^{-1}x^{-1}.
$$
This is a member of $J$ projecting to $\bar x^{-2}$ and has order $p$. In fact $x$ acts on $J$ by conjugation by any lift of $\bar x$, since $J$ is perfect. The commutator calculation of S3 applies. By S2 the element $v$ commutes with $B_1$, since every such action is by a lift from $A$. If $b$ was needed, it also centralizes $v$. Indeed it fixes $x$ and sends $g$ to a central multiple in $J$ of itself. This central factor commutes with $x$ by innerness and cancels from the word for $v$.

The element $v$ centralizes $K$ since its action on $J$ is that of $x^{-2}$. Thus $v$ belongs to $B$ by adjoining it in the normalizer of a root group of $K$. It lies in $C_B(K)=E$. By (27), $g$ preserves $\langle x\rangle$, and it fixes $y$ since $g\in J$. Hence $g$ normalizes $L$ and $K$ by I3–I4. On $L$ it centralizes the action of the exceptional scaling $y$. Thus in (9) of X3 the linear part respects the distinguished line and its complementary $k$-space and the combined field and graph actions have exponent **one** on $\lambda$. The same field and graph factors act on $K$.

On the other hand $g$ inverts every member of $T_K$ modulo $K\cap Z(J)\le Z(K)$. In particular on the projective image of $T_K$ there would be a linear conjugation inducing inversion, since the field and graph factors together fix the indicated diagonal entries. This linear conjugation is monomial. Indeed the diagonal differences separate the $k$ middle positions, hence their simultaneous eigenlines are exactly the coordinate lines. On exponents a permutation would have to send each $e_i-e_j$ to $e_j-e_i$ modulo the constant vector.

For $k\ge4$ this forces interchange of each pair, impossible. If the two pairs of positions do not cover all positions, a coordinate outside the union makes the constant zero. The remaining disjoint-pair possibility at $k=4$ would require opposite nonzero entries to agree in odd characteristic. At $k=3$ and $p\ne3$ the constant vanishes by summing coordinates, again impossible.

For $k=p=3$ let $z\in Z(K)$ be a scalar of order three. It is the commutator of a three-cycle with a diagonal of entries $1,\lambda,\lambda^2$, choosing the orientation appropriately. It cannot belong to $Z(J)$. Otherwise these two elements would project to commuting elements of order dividing three in $S$, and S2 would force their lifts to commute, contradicting the displayed commutator. Thus $z$ has nontrivial image in $A$ and is inverted there by $\bar g$. Yet (9) on $K$ with combined exponent one fixes $z$ itself. This is the last contradiction and proves S1.

The internal bounds are those of R5 and F9, applied also to the marked symplectic matrices. In S2 the splitting degree is at most $p-1$, the eigenspaces are kernels of explicit matrices and the fixed-space and Hermitian basis scans are bounded by the sizes of the corresponding finite spaces. The central-extension computations choose lifts in $J$ itself. All orbit and order tests are finite integer computations. No unbounded extension, multiplier or automorphism theorem is used.
