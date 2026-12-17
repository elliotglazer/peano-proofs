# LA-D. Effective relation without an exponent restriction

December 17, 2026. Independent argument supplied for the prime-field step of the arbitrary-alphabet proof. The version in the main chain is in letters-orbit/orbit.tex, Proposition cp:reduce. I record the argument, the two compression issues, and precise consequences for the later tests. This argument concerns the orbit of one pure scalar, or each member of a finite equivariant family. It starts after proving purity on the two-color reservoir. No source outside the earlier PA manuscripts is used as a theorem.

## LA-D1. Image of the stabilizer

Write \(V=H^{(O)}\), \(V^*=H^O\), using a nondegenerate symmetric pairing \(B\) of a nonzero finite abelian group \(H\) with itself into \(\mathbb Q/\mathbb Z\). Only the first of these spaces requires finite support. A pure scalar has support a coset with direction \(S\le V\) of finite index \(D\), and quadratic phase with polar \(b\) on \(S\). Let
\[
 R=\{(x,y): x\in S,\ [y,u]=b(x,u)\quad (u\in S)\},
 \qquad Z=S^\circ .
\]
Characters of \(S\) extend to \(V\) by adjoining one generator at a time, choosing a root for the first multiple in the subgroup. The root can always be chosen of order dividing the order of the generator, using the relation for its full order. Thus \(R\) is a subgroup with domain \(S\) and vertical \(Z\), of size \(D\) on each vertical fiber. Finite changes \(G\) of the coded edges send \((x,y)\) to \((x-Gy,y)\) by the Fourier chirp calculation in pr:shear. Here \(G\) acts by integer scalars, with transpose on the position index.

Choose any prime \(p\) dividing \(e=\exp H\). Put
\[
 t=e/p,\quad F=tH,\quad B_t(tx,ty)=t B(x,y),\quad
 R_F=(t\oplus t)R,\quad P=tS .
\]
Then \(F\) is a nonzero elementary group, \(B_t\) is well-defined by biadditivity and nondegenerate by \(B_t(tx,ty)=B(tx,y)\). Identify its values with \(\mathbb F_p\) via \(a/p\leftrightarrow a\). On the image, the alternating pairing of two vectors is \(t\) times the corresponding alternating pairing of lifts. Thus \(R_F\) is isotropic, with vertical \(Z_F\subseteq P^\circ\), and
\[
 |Z_F|\le p^{\operatorname{codim}P}\le D .
\]
The second inequality holds by the quotient map. Changes \(G\) commute with this projection. In particular all effective coordinates undergo the identical shear with the correct scalar.

Choose a linear section on \(P\) by lifting a basis. Its associated form is symmetric on \(P\times P\). Extend the section to \(Q\) on \(F^{(O)}\) by filling the mixed block by symmetry and setting the complement-complement block zero. This gives
\[
 R_F=\{(x,Qx+z):x\in P,\ z\in Z_F\}.
\]
The extension represents an exact section on \(P\). Arbitrarily lifting only the polar on \(P\) can differ by an element of \(P^\circ\) outside \(Z_F\), so one should choose the exact section before using a relation identity. Changing this choice has finite rank. For arbitrary extensions before and after a shear, the exact identity is
\[
 (I-GQ)x\in P', \qquad Q'(I-GQ)x-Qx\in Z_F'
       \qquad (x\in P).
\]
There is no need for a simultaneous choice of equivariant sections.

## LA-D2. Two distinct compression arguments

For a set of retained positions \(A\), compression permits only horizontal vectors supported in \(A\) and restricts the vertical coordinates to \(A\). For every nonempty slice, the original relation is compressed exactly. Indeed, any error between a full lift and a prescribed vertical representative on \(A\) vanishes on \(S\cap H^{(A)}\). Extend the corresponding character of the projection of \(S\) onto omitted positions to all those positions. Using that correction gives the prescribed representative. This works for a finite set or a cofinite set, since a character extension needs only the enumeration of the direct sum.

A projected horizontal entry can vanish even when its initial lift was nonzero. Put \(K=H[t]\) and
\[
 L=\{x\in K^{(O)}:\ (x,y)\in R \text{ for some }y\text{ with }ty=0\}.
\]
On \(K^{(O)}\cap S\) the map \(x\mapsto ty\bmod tZ\) on a vertical lift is a well-defined homomorphism into \(Z/tZ\), since \((0,ty)=t(x,y)\in R\). Its kernel is exactly \(L\), by subtracting a vertical element of \(Z\). Thus \([K^{(O)}:L]\le D^2\).

* Finite deletion. In a permutation-invariant experiment with equivariant relation, the finite annihilator of \(L\) almost surely has no nonzero finitely supported character. The union of supports of its finitely supported members is a finite equivariant subset of the sites. On the event that its size is at most \(a\), exchangeability bounds the probability of membership of any specified site by \(a/n\) for every \(n\). Union over the sites and \(a\). The same argument works simultaneously over a random finite equivariant family by taking the finite union first, and applies to \(S\) as well. Hence \(S\) and \(L\) project onto all their entries on each finite list \(I\), by character separation. Every frozen slice is nonempty. If \(tx\) vanishes on \(I\), choose a member of \(L\) matching \(x_I\), and subtract it with its witnessing vertical lift. Neither projected coordinate changes, and \(x_I\) is now zero. Compression is therefore exact after projection, at each fixed marked reading and after each fixed finite prescription of available entries.
* Initial lists. No symmetry is needed here. Some initial list contains both a supported point and representatives for all cosets modulo \(L\) in \(K^{(O)}\). For every larger initial list \(A\), if \(tx\) is supported on \(A\), the tail of \(x\) extended by zero is in \(K^{(O)}\). Replace it modulo \(L\) by an element supported in \(A\), subtracting a member of \(L\) with its vertical witness. The horizontal lift is now supported on \(A\), and the image is unchanged. Hence \(C_A R_F=(t\oplus t)C_A R\) on all sufficiently long initial lists.

In PA these arguments require the finite quotient tests, and extensions of characters specified by tables of finite equations. Horizontal words are finite lists. Given a horizontal word, every vertical fiber is one extendible sequence plus the finite annihilator. The first extension is found by always using the first symbol leaving every finite depth feasible in the finitely branching tree of equations. The same criterion allows the restriction \(ty=0\). The dimension, quotient representatives and all section choices are accordingly arithmetic at fixed description complexity. This does not iterate a selection principle over the order of \(H\).

## LA-D3. Verification at the prime-field interfaces

On the first \(n\) positions with nonzero slice let the Fourier coefficients at coded zero have support a coset with direction \(\Sigma_n\) and polar \(b_n\). At actual coded bits \(X\), the vertical representatives over \(x\) are negatives of solutions \(z\in\Sigma_n\) of
\[
  b_n(z,s)+[Xz,s]=[x,s]\qquad(s\in\Sigma_n).
\]
Indeed shift the Fourier sum by \(z\) and compare the factor \(\exp(-2\pi i[z,h])\) at the current letter \(h\). The kernel of the displayed map is precisely the vertical by counting or the squared-norm calculation. On \(t\Sigma_n\) the polar \(b_{n,t}(tz,ts)=t b_n(z,s)\) is well-defined. Consequently, for every effective horizontal \(x\in P\) supported on the first \(n\) positions, \(-(Qx)|_{[n]}\in t\Sigma_n\) satisfies the projected equation. This follows by LA-D2 on initial lists. The implication in this direction suffices. A projected equation need not lift every solution back.

For the no-common-kernel test cp:ann, the required projection sizes follow under the following hypothesis on the scalar being tested. Its expected maximum coarse Fourier mass tends to zero for each nonzero order-\(p\) subgroup of \(F\) as a subgroup of \(H\). The same hypothesis for a scalar against which the ray has overlap bounded below suffices. For \(0\ne a\in F\), \(B_t(a,ts)=B(a,s)\). If the projected labels in direction \(a\) had at most \(p^m\) values, Cauchy bounds the squared overlap with a unit vector on that support by \(p^m\) times the maximum coarse mass. On a fixed first list, or a uniformly placed list by symmetry, use the coarse prefix estimate at that list. More explicitly, the coefficient mass after grouping by labels there is the average over frozen complementary letters of the corresponding smaller-list mass, by orthogonality. The maximum of the averaged masses is bounded by the average maximum. First bound random support indices, finite ray counts and rank losses with high probability, then choose a fixed number of groups, then group size, then \(n\) sufficiently large.

In the test against a nonzero common kernel vector, independent thinning on these groups gives full projected rank on the probe columns. For each nontrivial linear functional on the output, at least one group sees its corresponding nonzero \(a\), and the independent-bit equation there has probability at most \(2^{-m}\) if the scalar projection dimension is at least \(m\), by solving pivot bits. Also there is with high probability no nonzero \(z\in t\Sigma_n\) supported on the finite union of groups whose projected polar at \(X\) annihilates all vectors of \(t\Sigma_n\) vanishing there. For a fixed candidate \(z\), take a nonzero entry and expose the independent edge bits to the complementary positions. Its nonzero entry tests the corresponding coarse projection, losing at most the union size times \(\dim F\) on imposing the zero coordinates. A union bound over the finitely many candidates after fixing the group size applies as \(n\) increases. For a random finite list use the list of Fourier directions before the independent bits, undoing the chirp. An ordering chosen after observing the bits must not be treated as independent. The argument then contradicts the bounded off-group rank of \(Q\) on the tested columns under a common-kernel hypothesis, since the projected equations force rank at least the number of columns less \(\operatorname{codim}P\). For a new scalar the coarse-mass or overlap premise must be proved in that application.

The relation argument in R35 px:diagram uses a subgraph of codimension at most \(r+L\) and the upper bound on vertical size at the individual state, where \(r=\operatorname{codim}P\) and \(L\) bounds the rank of a matrix approximation error. Indeed take \(P\cap\ker(Q-A)\), additionally intersecting scalar translates over the finite extension field to form the core. It uses symmetry of \(Q\) to control the skew rank of \(A\), and finite changes of the graph for the relation annihilator and isotropic restriction. All these inputs hold with the stated bounds. The final actual-state cost inequality uses \(|Z_F|\le p^r\le D\) before the index allowance. No lower bound on the vertical in terms of \(r\) is used.

## LA-D4. Negative checks

* In \(H=\mathbb Z/4\), \(B(x,y)=xy/4\), take a single-site ray supported on \(2H\) with constant phase. Here \(R=2H\oplus2H\), \(t=2\), \(R_F=0\), \(P=0\), \(P^\circ=F\), \(Z_F=0\). Thus replacing the image by the full polar relation is unjustified.
* Multiplying only the horizontal coordinate by \(t\) and retaining a vertical coordinate already in \(F\) would displace the horizontal by \(tGy\) instead of \(Gy\). For \(H=\mathbb Z/4,\ y=2\), these are respectively zero and two along a coded neighboring edge. Both coordinates must be projected.
* Exact compression on arbitrary finite slices without the hypotheses in LA-D2 can fail. On two coordinates in \(\mathbb Z/4\), take \(S\) generated by \((1,2)\) with zero polar. The image domain contains \((2,0)\), yet no lift of this image has second coordinate zero. There is a nonempty zero slice and projection does not commute there. The exceptional coordinate is detectable by a finitely supported character and violates the infinite exchangeability premise.
