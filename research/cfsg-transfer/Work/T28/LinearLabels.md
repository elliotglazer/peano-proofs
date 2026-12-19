# Admitting a split linear neighbor of arbitrary dimension and field

## R1. Stronger statement

Keep [I1–I3](LinearInput.md), including the first test of I1 at the chosen standard plane. Replace the second test by the following one.

* Some neighbor at this plane has a supplied isomorphism $J/Z(J)\simeq\mathrm{PSL}_m(Q)$ with $Q$ a power of two and $p\mid Q-1$.

Then the same conclusion (21) follows. In particular there is no requirement that $m=n$ or that $Q=q$. The action of $x$ is initially unrestricted. The proof splits into the ordinary case of I1 and two exclusions, [LinearExtra](LinearExtra.md) and [LinearField](LinearField.md). For the exclusions we use $0$ for the exceptional position of $L$ called $1$ in I3. The other $k=n-1$ positions comprise $I$. Thus $K=\mathrm{SL}_k(q)$ on $I$ and $E=\langle x,y\rangle$ for a neighbor generator $y$ acting on $L$ by the exceptional multiplier $\lambda$ of order $p$.

It suffices to treat the case in which $\langle x\rangle$ is not conjugate to $\langle y\rangle$ in $G$, by I1. In that case there is a useful fusion restriction
$$
       g\in G,\quad gxg^{-1}\in E
             \quad\Longrightarrow\quad gxg^{-1}\in\langle x\rangle .
             \tag{27}
$$
We prove it below. All actions here are left actions.

## R2. Inner actions and the fusion restriction

Recall from I4 that $L$ is normal in $C_G(x)$, by (20) and the commuting-copy argument for $L$ alone, independent of the size of the neighbor. Also $K\triangleleft C_G(E)$.

Suppose $A\le C_G(c)$ with $c\in E\setminus\langle x\rangle$, where $A$ is perfect and normalized by $x$ and $K$. If $K$ induces a nontrivial group of **inner** automorphisms on $A$, then $K\le A$. Indeed its inner image $\iota(K)\le A/Z(A)$ is perfect and is centralized pointwise by the action of $x$. The image of $C_A(x)$ contains this whole group. Lift two elements of $\iota(K)$ to $A$. Each lift changes under $x$ by a central factor, hence their commutator is fixed. These commutators map onto a generating set of $\iota(K)$. Now $C_A(x)\le C_G(E)$, and
$$
              [C_A(x),K]\le K\cap A .
$$
If $K\cap A$ were central in $K$, perfection would make $C_A(x)$ centralize $K$, contradicting the nonabelian inner image just found. As $K\cap A$ is normal in $K$, it follows that $K\le A$.

We first apply this to $A=gLg^{-1}$ when $c=gxg^{-1}\in E\setminus\langle x\rangle$. The group $A$ is normal in $C_G(c)$ and $K$ has nontrivial action on it by cyclicity of the $p$-subgroups of $C_G(A)$, since $K$ has elementary rank at least two at $p$. Its action is inner by [X3](LinearExtension.md) and perfection, using the faithfulness of automorphisms on a perfect group's central quotient. Thus $K\le A$. As in [M2](LinearMatch.md), $A$ is a $p$-component of $C_G(c)$ and the normal closure of $K$ in $A$ is $A$. The marking kernel in $B$ is $\langle c\rangle$ by cyclicity. Since $B\le C_G(c)$, this verifies every neighbor condition. The unique line would then be conjugate to $\langle x\rangle$. This proves (27).

## R3. The chosen neighbor contains the common block

In the marked neighbor $J$ the kernel on the central quotient from $B$ is exactly $\langle y\rangle$ by $\widehat S$, perfection and $B\le N_G(J)$. Recall that $J$ is an actual component of $C_G(y)$ by the perfect marking and subnormality. Here $p\mid Q-1$ implies $Q\ge4$.

The case $m=2$ is impossible. In this case $\mathrm{PSL}_2(Q)=\mathrm{PGL}_2(Q)$ by the square map. Its automorphisms are projective semilinear. For a direct proof, its Sylow two-subgroups correspond to points of the projective line, the translations giving the Sylow subgroup at infinity. They have the right order by the column count and their normalizer is the point stabilizer since each nonidentity translation has only that fixed point. Thus the action on Sylow subgroups is the faithful action on the line. Every automorphism induces a permutation normalizing this action. By a fractional linear map make it fix infinity, zero and one. It normalizes translations and the multiplicative group fixing zero and infinity. The resulting permutation of the field is additive by conjugating translations and multiplicative by conjugating scalings, so it is a field automorphism. The projective rank bound in [F2](LinearFusion.md) and cyclicity of the field group now give rank at most two for the image of $B$, contradicting $n\ge4$. If $m=3,Q=4$, F2 gives rank at most two again, since the field and graph factors have order prime to three. Thus in every remaining case [C1–C5](LinearCover.md) gives the actual chart on $J$.

The group $K$ normalizes $J$. Otherwise its action on the conjugates of $J$ in its orbit is nontrivial, hence faithful modulo a subgroup of $Z(K)$ by quasisimplicity. The elementary abelian $2$-subgroup in $K$ of upper shears in the first row has rank $f(k-1)$ and acts faithfully. A faithful elementary abelian group of rank $a$ at two needs at least $2a$ points. In each orbit of length $2^b$ the image is regular of rank $b$, because a stabilizer in an abelian transitive group acts trivially. Add the inequalities $2^b\ge2b$ over the orbits. Thus there are at least $2f(k-1)$ distinct components in this orbit. The components commute by F7. In each but one choose an element of order $p$ with noncentral image, for instance a determinant-one diagonal with multipliers $\lambda',(\lambda')^{-1}$ for an element $\lambda'$ of order $p$ in the chart field. These generate an elementary group of rank at least $2f(k-1)-1$, since a product relation would put each element in the center of its component. It centralizes a nonidentity $2$-subgroup of the remaining component, contradicting
$$
                    e_p(G)=k+1<2f(k-1)-1 .
$$

Also $K$ acts nontrivially on $J$. In fact the $p$-layer of $C_G(y)$ normalizes $J$. For any $p$-component $A$ there, F7 gives $[A,J]=1$ or $J\le A$. In the latter case their images in the quotient by $O_{p'}(C_G(y))$ are components with one containing the other, since $J$ is itself a $p$-component by $\widehat S$. Thus the images agree and minimality gives $A=J$. If $K$ centralized $J$, the neighbor inclusion would therefore place $J$ in its own centralizer. By X3 the induced action of $K$ is inner, since $K$ is perfect. Apply R2 with $c=y$ to get
$$
                         K\le J,\qquad K\triangleleft C_J(x).
                         \tag{28}
$$

## R4. The remaining dimensions

By adjoining $y$ to the determinant-one diagonal $p$-group of $J$, as in I2, we get
$$
                        m-[p\mid m]\le n .
                        \tag{29}
$$
We next use (28) to determine the possible matrix positions of $K$ in $J$. Put $S=J/Z(J)$. The action of $x$ on $S$ is nontrivial by the neighbor clause and has no graph part by oddness. In every case the image of $C_J(x)$ contains the commutator subgroup of the fixed subgroup of $S$, by the commutator lift used in R2. Its normal subgroup given by the image of $K$ is perfect.

* For a nontrivial field part we may take the action to be entrywise of order $p$ in a suitable basis by [F4](LinearFusion.md), with fixed field of size $Q_0$ and $Q=Q_0^p$. Here $p\mid Q_0-1$ by $Q_0^p\equiv Q_0\bmod p$. The projective fixed group lies in $\mathrm{PGL}_m(Q_0)$ by normalizing a nonzero matrix entry and contains $\mathrm{PSL}_m(Q_0)$.
* For an ordinary linear representative with nonsplit polynomial as in F4, the actual linear centralizer is $\mathrm{GL}_{m/p}(Q^p)$. The quotient of the projective centralizer by the image of this centralizer in $\mathrm{PGL}_m(Q)$ embeds into a scalar group via the displacements of the representative. Thus the perfect image of $K$ lies in that linear image. The special linear group over $Q^p$ acts with determinant one over $Q$, for its elementary matrices act as block shears. It lies projectively in the fixed group.
* For a split representative of multiplicities $m_i$, the actual centralizer is $\prod_i\mathrm{GL}_{m_i}(Q)$ and the same scalar-displacement argument applies. Each special linear block lies projectively in the fixed group.

Consequently in all three cases the image of $K$ in $S$ is contained in the product of the indicated special linear groups, since the remaining determinant images are abelian. It is normal in that product because the product is perfect and lies in the image of $C_J(x)$. Blocks of size one are trivial. The nontrivial special linear blocks are quasisimple. For size at least three use A2. For size two over a field of even size at least four, perfection follows by diagonal commutators as in P4. A nontrivial normal subgroup of the projective group acts transitively on the projective line, since the faithful action is doubly transitive and the orbits of a normal subgroup form an invariant partition. Thus the quotient is an image of a point stabilizer, solvable by its description as affine maps. Perfection gives simplicity.

The product is a central product, so by F7 the nontrivial quasisimple image of $K$ is one of its blocks. Indeed a component of that product different from all the factors would centralize them all. The projective simple quotient of the chosen block has to be isomorphic to $\mathrm{PSL}_k(q)$. Its field size and dimension are determined separately. The order of the center of a Sylow two-subgroup gives the field size by the upper unitriangular calculation of X3, also true for size two. The whole Sylow order then gives the dimension by the strict increase of $h(h-1)/2$ for $h\ge2$.

Thus the field case has $m=k$, $Q=q^p$. The nonsplit case would have $m=pk>n+1$, contrary to (29). In the split case $Q=q$ and one eigenspace has dimension $k$. Nontriviality and (29) leave $m=k+1=n$, handled by I1, or $m=k+2=n+1$ with $p\mid m$.

In either outstanding case the common group $K$ can be identified in the actual chart of $J$ with the corresponding group of $q$-matrices. In the field case use the whole fixed-field block, and in the larger case use the block of dimension $k$. Indeed the two perfect subgroups with the same projective image coincide, being the derived subgroup of the full preimage of that image. The displayed $\mathrm{SL}_k(q)$ map is injective by the order of $K$. Align it with the original coordinates of $K$ by I6, extending any field automorphism of the smaller field by the same Frobenius power on the larger. The automorphism representing $x$ remains a field generator or a diagonal action as appropriate, by the corresponding changes of basis. For the larger case the two complementary eigencoordinates are kept diagonal.

## R5. Two elementary torus observations

Here is a common calculation for the two exclusions. We write $B$ additively and put
$$
 u_i=\ell(\operatorname{diag}(\lambda\text{ at }i,\lambda^{-1}\text{ at }0)),
 \qquad s_i=\ell(P_{0i}),\qquad y_i=y+u_i,\qquad y_0=y .
$$
As in I2 and M4 the $u_i$ lie in $B$, and $s_i$ normalizes $B$. In fact $s_i$ fixes $x$, sends $y$ to $y_i$ and has $s_i-1$ of rank one on $B$, with image $\langle u_i\rangle$, by the diagonal action. Every permutation of the $n$ positions in $L$ permutes the $y_i$ as indicated by their indices. This follows because the stabilizer of $0$ centralizes $y$.

An element of $N_G(B)$ preserving $\langle x\rangle$ normalizes $L$ and acts on $B/\langle x\rangle$ by a scalar times a coordinate permutation on
$$
                  \mathbf F_p^n/\langle(1,\ldots,1)\rangle .
                  \tag{30}
$$
Indeed it preserves $L$ by the uniqueness of the component of its type in $C_G(x)$ proved in I4. By X3 the matrix part of its action must permute the simultaneous eigenlines of the full diagonal $p$-group. The field and graph factors give a common scalar on the exponents. No nonidentity rank-one transvection of (30) has this form. In fact the permutation representation on (30) is faithful and contains no nonidentity scalar permutation, by testing single-coordinate classes at $n\ge4$. An element of order $p$ therefore has permutation part of order dividing $p$ and scalar one. If there are $b>0$ cycles of length $p$, the rank of the difference from the identity before quotienting is $b(p-1)$ and can fall by one only when no position is fixed. This is at least two after quotienting for $n\ge4$.

The neighbor label sizes are bounded by $|G|$ using the projective root groups and their distinct positions. Orbit sizes, subgroup and action tests and the changes of field in this proof have the finite bounds of I7 and F9. The two exclusions give the remaining arithmetic bounds separately.
