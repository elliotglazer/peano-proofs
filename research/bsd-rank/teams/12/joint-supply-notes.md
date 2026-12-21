# Research notes on arithmetic point placement

## What had to be supplied

The two lower bounds of the mixed packet argument are sensitive to the structure on the image at the critical place. At an old index the physical primal packet $W$ maps into a larger split sum $T$, and the moving local interval has to see the image of the same column. It is easy to identify its generic image by the extension proof. This does not identify the reduced image or its degree. One might wait for the strict limit of small packets. That introduces a recovery problem at the mixed vertices and at the moving signed kernels.

The first useful simplification is that the contact calculation has already paid the exact defect of $W\to I$, where $I$ is the saturated image of $g=ab:S\to T$. Its lower bound on $d(W)$ contains $-[d(I)-d(W)]$, with unit coefficient. The contact is therefore a lower bound on $d(I)$ itself. For this cancellation the auxiliary prices, moving full-to-grade payment and preceding price must still be included. At a prime with several conjugate contact places use the sum against the whole auxiliary subspace. Multiplying by the number of contacts would make the bound unusable.

The following step was to replace the entire convergence argument on the columns by an inequality on each arithmetic diagram. That step also controls the change to another presentation after changing from the physical contact to the finite square stencils.

## Working at actual degrees

For a relation $R\subset U\oplus V$ with domain $D$ and vertical part $A$, $L=d(D)+d(A)-d(R)$ is its projection defect. At a reverse column it is the incoming loss, at a reverse row the outgoing loss, assuming the original arrows integral. With fresh variables for every choice, the history $P$ over the retained input $X$ has price $d(P)-d(P_0)$, where $P_0$ is its part over zero. The difference drops by at most $L$ under appending a solve whose domain contains the entire readout. The proof uses the sum of the two full cylinders in the enlarged ambient. The sum has the domain $D$ in its readout coordinate. This gives a finite lower bound on $d(P')$ by supermodularity even if many other cuts have degree $-\infty$. Then $P'_0$ is rational by projection. That last check lets us remove clipping when the generic implications are exact.

There were two unsuccessful shortcuts.

- Subtracting inequalities for the projections of $P$ and $P_0$ has no justified sign. Instead intersect $P$ with the full cylinder above the projected vertical space. The sum is the cylinder above the projected relation. This gives the correct sign.
- Assigning zero price to an arbitrary inverse of $g$ would already assume the conclusion. The calculation starts by applying cleared face maps to a point of $I$, builds a stable cycle, solves higher boundaries, and ends with the grid inverse. The prices come from the basic reverse relations in this specific solution table.

In the exact arithmetic system the resulting bound is
\[
 0\le [d(I)-d(W)]+[d(W)-d(S)+d(\ker g)]\le c_X .
\]
Here each bracket is nonnegative independently. This is the sum for the **factorization of one map**. On a pencil the two nonnegative losses instead occur with opposite signs in its alternating degree. For a mixed pencil with physical values, transfer the solution cost of the first reverse relation by charging the defect of the first containing column. Transfer the reverse row by charging the two copies of the middle containing column. The last term is subtracted with favorable sign.

A second presentation $S',T'$ of the same width is compared by solving on $S$ and applying the single split cross matrix $F(a'b)$. Forward costs in both directions control the ordinary change in degree. Entire strictly completed horizontal blocks can thus be expanded at the generator and container. This avoids making the mixed horizontal presentation a new initial graph in the arithmetic library.

## Linking and exchanges

For the link quotient use a natural strictly exact sequence of **horizontal** functors, tensored by the same physical vertical packet at every retained grid vertex. The associated mixed images are generically exact. Their first map is a restriction of the strict containing injection. The inverse on its image costs zero. The last reverse row can be made by solving just on the quotient grid, lifting a generating element in the strict horizontal sequence, and applying the middle split matrix. Consequently the signed quotient degree differs from the difference at the two offsets by an error between zero and the quotient-grid solution cost. The two sign copies are then averaged. This replaces the prospective hypothesis that a lone linking section on a mixed vertical packet has small saturation defect.

For the ordered contact the raw sign measurement is $H\operatorname{Re}(q\sqrt\nu\kappa g)$. Retain the first marker $p$ and link the second marker $r$ of that very ordered pair to the literal point. The reversed pair has label $\bar q$. Negating an imaginary output marker changes the sign once and leaves its square fixed. This gives $H\sqrt\nu\operatorname{Re}(\kappa g\bar q)$ for the chosen link. The numerical check uses actual rational unit quaternions and the four contact sign combinations.

The exchanges elsewhere in the proof need special care. Two different positions inside one conditioned frame do not automatically give interchangeable tensor factors. The first selection in 27/packets.tex constructs genuine external copies. The old point exchange uses the same ordinary point coordinates and multiples on both factors. The probe exchange uses the same test name on repeated external copies including the sequence for a CM-normalized name. These exchanges are before linking. The six further pairs for the section determinant are separate from the linked pairs. No interchange of differently translated caps is necessary.

The translated-word construction in 11/action.tex uses additional comparison hypotheses on moving old words. The point construction uses only the original neutral graphs from its earlier fixed-graph argument. There is still one central translation of a profile to make the auxiliary slope. For a prescribed positive-moment old box, choose a cofinal frequency translate and use the matched evaluation kernel of that translated box. This only requires the old profile action. No real multiple of a general old coefficient is put into a new translation operator. The rational substitution $Y=y/k$ is on the ordinary division tower. The old packet label remains $[k]P$. Replacing $C(Z-\mu)^2$ by $CZ^2$ is a genuine change of the marked ordinary line and a change of its jet center.

## Breaking a possible circular dependence

In the small-height comparison the upper witness contains $\tau(Z-\mu)^2$ with $\tau$ large. A strike obtained from the upper witness itself might grow too quickly with $\tau$. Instead use one fixed positive lower split with nonnegative center. The generating map from this split is integral and generically onto its saturated image. Every quotient of the upper position is dominated from below by a corresponding source quotient. Its negative tail at zero can be made arbitrarily small. Only the number of copies in this estimate depends on $\tau$, and that number is fixed before taking the accuracy on the small packet. A fixed upper split for the two sources bounds every subcut and the two anchor degrees entering the other slope. Choose $\tau$ from those preliminary bounds. The actual change of origin and the interpolation tests can then be made as accurate as needed compared with $1/\tau$.

## From the contact to the sum on a receiving profile

At the last mixed width choose the containing column of the signed kernel itself. Its split matrix image is exactly the desired kernel. The degree computed by the finite stencils is therefore the ordinary kernel degree up to the price of a presentation change. The critical comparison restricts to this kernel with cost at most the whole doubled-source defect. The first twist removes the base heights by the actual kernel rank. The auxiliary interval for the second shift is divided by its actual rank. Both assertions matter when the second shift is large.

The four ordinary neighboring tail tests of 16/extrema.tex then give the common penalty of the preimage at the two displacements. A reverse step at $-4$ uses a positive physical coefficient span and takes place before section induction. In the receiving comparison, the two opposing targets at $0,4$ add to the full split source target. Its degree lower bound and integrality of the two matrices convert the upper inequality at four into a lower inequality at zero. This gives an estimate on the signed degree difference at the actual induced kernels, before measuring their limiting degree.

The receiving grid still needs its own admissibility and recovery. The two induced basic losses are estimated separately by the two original losses times the frequency moment. The neighboring induced split terms control the receiving kernel tails, or one uses strictness on the recovered product and the complementary kernel/image inequalities. Nothing here supplies a uniform numerical modulus for the first phase selection, the measured envelope or the receiving arithmetic limit.
