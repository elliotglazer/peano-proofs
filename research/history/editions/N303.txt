# Chromatic Smith · Sharpness by finite witnesses

[Main proof and chapter guide](../314-chromatic-smith.md) · [Previous part](layers.md)

## G. Higher gluing and finite sharpness witnesses

This chapter derives the lower bound in [*Cyclic Length and Chromatic Fixed-Point Loss*, §§6–7](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections), abbreviated CL. Two changes matter for arithmetic. We evaluate a trace on finite type probes using cobordism and a cyclic Gysin calculation. We then construct an endomorphism with prescribed fixed-point values by passing through one conjugacy class at a time. Its finite-stage cone supplies the required witness. This gives a direct substitute for passage through the topology of prime ideals.

### G.1. Conventions and inputs

All groups are finite and all spectra are $p$-local unless a different convention is specified. A finite spectrum $Z$ has type at least $h$ if $K(i)_*Z=0$ for $0\le i<h$. Write
$$
 Q_h=L_h^f S,\qquad P_h=\operatorname{fib}(S\longrightarrow Q_{h-1}),
 \qquad Q_{-1}=0.
$$
Here $Q_h$ always denotes the finite localization sphere. The cobordism field quotient in (M2) has a separate, local use of that letter. Use the countable models and fixed-oracle convention of [T.1–T.3](layers.md), with their unit and augmentation. The unit of $Q_h$ makes either unit insertion $Q_h\to Q_h\wedge Q_h$ an equivalence, and dually for $P_h\wedge P_h\to P_h$. We use their inverses as multiplication and comultiplication. The test $[P_h\wedge X,Q_h\wedge Y]$ computes morphisms for the height-$h$ layer. In this chapter $[\, ,\,]$ denotes stable maps up to homotopy. The letter $D$ on a finite spectrum denotes its Spanier–Whitehead dual.

We use these inputs of the preceding arguments.

* $P_h$ has cofinal finite stages of type at least $h$. For a finite $V$ of that type, $P_h\wedge V\to V$ is an equivalence. $Q_m$ kills finite spectra of type at least $m+1$. It has finite stages under $S$ whose units are $K(i)$-equivalences for $0\le i\le m$. Explicitly, in constructing the finite localization by cones of cells of type at least $m+1$, a finite list of completed attachments together with their earlier attaching supports gives such a stage as in T.2. Every map or homotopy with finite source in the result uses such a stage.
* Use finite spectra $V_h$ of exact type $h$ from [H.2](nilpotence.md), with $V_0=S$. By H.1–H.4 we have finite smash nilpotence, the field test and the finite thick ideal theorem, which gives a finite derivation from $V_h$ for every finite spectrum of type at least $h$. For $h>0$ write $z_h:J_h\to S$ for the fiber inclusion of the coevaluation $S\to V_{h+1}\wedge D V_{h+1}$. At each height $i\le h$ the map $z_h$ is an isomorphism on field homology. At $i>h$ and in mod-$p$ homology the coevaluation is injective on the field, since $V_{h+1}$ has nonzero homology there by nesting and the finite mod-$p$ test. Thus $z_h$ induces zero there. Set $J_0=S$ and $z_0=p$, with the same properties. In particular $1_{V_h}\wedge z_h^{\wedge d}:V_h\wedge J_h^{\wedge d}\to V_h$ has cone of type at least $h+1$ for every $d\ge0$.
* At height $k>0$ let $R=MU_{I_k}$ be the homogeneous coefficient localization from [M.3–M.5](tests.md). We use a degree-two unit, the complex orientation, and the facts that $[p](x)$ starts in order $p^k$ with invertible first coefficient modulo $I_k$, that $K(k)_*R\ne0$, and that some power of $I_k$ acts by zero on $R\wedge D F$ for every finite $F$ of type at least $k$. The last assertion is in the module sense. In particular one exponent works on smashing further with any finite spectrum or with $Q_k$. Write $L=Q_k\wedge R$.
* We use the diagonal transfer, integration and weak unit lemma in T.4 and T.7. In particular the integral over $BC$ at height $k$ is given by precomposition on probes using
  $$
  j_k(BC):P_k\longrightarrow Q_k\wedge P_k\wedge BC_+ .
  $$
  The map factors uniquely up to homotopy through the localization $P_k\to Q_k\wedge P_k$ of its source. The form without the extra $P_k$ on the target has a canonical lift as above by $P_k$-colocality. The identities used below are the covering projection formula and integration of the diagonal in one variable giving the identity.
* The character and subgroup calculation in (R) and (A) gives the following test. Put $e_A=e_A^A\in \mathbb Q\otimes\mathbb A(A)$, the full Burnside idempotent, for a $p$-group $A$. Choose a positive integer $c_A$ clearing its denominators, and put $\beta_A=c_A e_A$. If $\ell(A,1)>l$, some positive integer multiple of the transfer of $\beta_A$ is zero on all finite restrictions in $[P_l\wedge BA_+,Q_l]$. Also, if $\ell(A,1)+k>l$ and $r=1+l\log_p |A|$, then $\ell(A\times(C_{p^r})^k,1)>l$.

These are the full group-theoretic and chromatic inputs for this chapter. In particular we will need neither an unbounded ring form of nilpotence nor the calculation of the entire cohomology of a nonabelian group in a complete local theory.

### G.2. A compact convention for large cochains

We spell out the convention because an assertion about arbitrary products of spectra would leave an arithmetic issue. For a finite $p$-group $A$, let $\bar\rho_A$ be its reduced real regular representation, $a_A:S^0\to S^{\bar\rho_A}$ the Euler map, and $(Z)_{hA}=EA_+\wedge_A Z$. Use a free contractible simplicial $A$-space with finite skeleta. At fixed $l$, the symbol $U$ in this section stands for the following ordinary cohomology groups on finite test spectra $Z$.
$$
 U(Z)=\operatorname*{colim}_{s\ge0}
 [P_l\wedge (Z\wedge S^{-s\bar\rho_A})_{hA},Q_l].
 \tag{G1}
$$
Here $Z$ has trivial action. The transition is induced by the dual Euler map. This computes maps from $Z$ to the underlying full geometric cofree construction on the height-$l$ unit. We use (G1) itself. For finite $X,Y$ put
$$
 [X,Y]_U=U(X\wedge D Y).
$$
Smashing coefficient maps, using the common parameter in $EA$ and $P_l$, adding the Euler exponents and multiplying in $Q_l$ gives composition by precomposing with insertion of the coevaluation $S\to D Y\wedge Y$. It gives external products too. The augmentation and unit give the ordinary maps into these groups. The identities follow from the diagonal, unit and the Euler transition. One may take cofinal even Euler exponents to keep permutations of the representation blocks homotopic to the identity. A block rotation of two equal pairs of real representations is equivariant. The assignment is exact separately in the two finite arguments, by the ordinary cofiber sequences and the filtered colimit.

Use two meanings of zero with the following explicit conversion. A **weak zero** at one stage means a map restricts to a zero class on every finite piece of its countable source. In a colimit require one later stage with that property. For any two such maps their external smash is actually zero. Indeed, for a cellular telescope $X=\operatorname{colim} X_i$ of finite parts, a map zero on all the parts factors through the connecting map to $\bigvee_i\Sigma X_i$ in the telescope triangle. In a smash $f\wedge g=(1\wedge g)(f\wedge 1)$ both factors are zero on finite pieces by finite support. Filter the source of $f\wedge 1$ by taking finite parts in **both** variables. Then $f\wedge 1$ factors through a wedge of suspended finite pieces, and $1\wedge g$ kills the resulting map on each wedge summand. Nullhomotopies on these pieces can be found simultaneously by taking the first finite witnesses in the countable target. This proves the assertion, including for two copies of the same map. For (G1), the common-parameter product is obtained from this external smash by precomposition and postcomposition. In particular a weakly zero endomorphism has **actually zero square**, and a weakly zero identity is actually zero. For a Burnside class as in G.1, $(d\beta_A)^2=d^2 c_A\beta_A$, so one can replace weak vanishing of a multiple by actual vanishing of a possibly larger multiple. No given exponent is being divided out here.

This convention applies to countable cellular presentations with finite attaching supports. The maps asserted zero on every finite piece in the arithmetic inductions below have specified representatives. Precomposition, smashing with a finite object and postcomposition preserve that condition. For countable CW models, the telescopes can equivalently use cellular maps on finite parts and consecutive homotopies. Exactness on such maps is the mapping-cone argument on one coded diagram. We perform no induction over the collection of all these maps.

For a countable $B$ write $[X,B]_U=\operatorname{colim}_{M\subset B}[X,M]_U$ for finite $X$, taking cofinal finite parts in an ordinary projective cellular model. A test of weak vanishing here includes a common $M$ and an Euler stage $s$ before the universal quantification over finite pieces of the source in (G1).

In particular, for $L=Q_k\wedge R$ use a projective approximation $L^c\to L$ under the unit. Factor $S\to L$ by the ordinary free boundary attachments and a level trivial fibration. Take finite lists of these free cells closed under their attaching dependencies and containing the unit. Each list gives a finite stable spectrum, as required in G.3. For products of such stages use the maps to the original coefficients and their multiplication. The resulting finite-source map lifts up to homotopy through $L^c$ and factors through a later finite stage, enlarged to include the comparison on the units. For the indexed product of T.7 the copies of $L^c\to L$ form a map of permutation diagrams. The source at the last factorization is $J\wedge(EC[t]_+\wedge_C M^{\wedge p})$, finite by the free parameter cells. Thus the indexed multiplication can stay on the original coefficient throughout.

The weak unit tests at height $k$ for $L$ are the images of
$$
 F\longrightarrow P_k\longrightarrow S\longrightarrow L,\qquad F\subset P_k\text{ finite}.
 \tag{G2}
$$
A finite map to $L$ means any chosen factorization through such an $M$. Further enlargements witness equality of choices. By (T10), this is exactly the unit test of (T11). After dropping the prime-to-$p$ part of the scalar, (T11) implies
$$
 \begin{split}
 &\text{one nonzero integer kills (G2) weakly for every }F\\
 &\hspace{30mm}\Longrightarrow\quad
 \text{every (G2) is weakly zero}.
 \end{split}
 \tag{G3}
$$
In fact (T11) gives actual vanishing as well. The integer is independent of $F$. The stages $M,s$ can depend on $F$. This distinction will be used twice.

### G.3. From the weak unit test to a finite map

Suppose $k>0$ and the conclusion of (G3) holds. Then
$$
 1_{V_k}\wedge z_k^{\wedge d}=0\quad\text{in }[V_k\wedge J_k^{\wedge d},V_k]_U
 \quad\text{for some }d .
 \tag{G4}
$$
To prove this, put $V=V_k$. Lift the identity of $V$ along $P_k\wedge V\to V$. It factors through $F\wedge V$ for some finite $F$ as in (G2). Tensoring (G2) with $V$ and precomposing with this lift makes $1_V$ followed by the coefficient unit weakly zero. Thus for some finite $M\to L$ under $S$ the map
$$
 V\xrightarrow{1\wedge u}V\wedge M
$$
is weakly zero in the groups with subscript $U$. Use two copies and compose on the $V$ variable. The weak-zero calculation of G.2 gives actual zero with coefficient $M\wedge M$, still finite and under $S$ with map to $L$ by multiplication. Replace $M$ by this finite coefficient. In particular $K(k)_*(u:S\to M)$ is injective. Its composite to $K(k)_*L$ takes $1$ to a nonzero element because $Q_k$ is a $K(k)$-equivalence on the unit and $K(k)_*R\ne0$.

Let $I=\operatorname{fib}(u)$ with $i:I\to S$. By exactness the identity of $V$ in $[V,V]_U$ has a lift $b\in[V,V\wedge I]_U$ along $1\wedge i$. The ordinary finite map
$$
 x:V\wedge J_k\wedge I
       \xrightarrow{\,1_V\wedge z_k\wedge i\,}V
$$
induces zero in every field test. At heights below $k$ the $V$ factor has zero homology. At $k$ we have $K(k)_*i=0$ by the injectivity just proved. At higher heights, including mod-$p$ homology, $z_k$ acts by zero. Finite smash nilpotence gives $x^{\wedge N}=0$ for some $N>0$. Tensor also with $(D V)^{\wedge (N-1)}$. By iterating the duality retraction $V\to V\wedge DV\wedge V\to V$, the resulting map has as a retract
$$
 V\wedge J_k^{\wedge N}\wedge I^{\wedge N} \xrightarrow{\,1_V\wedge z_k^{\wedge N}\wedge i^{\wedge N}\,} V,
$$
so this map is null. In the groups (G1) compose $b$ successively on the $V$ factor to lift $1_V$ through $V\wedge I^{\wedge N}$. Explicitly set $b_1=b$ and $b_{a+1}=(b\wedge 1_{I^{\wedge a}})b_a$. The identity $(1_V\wedge i^{\wedge a})b_a=1_V$ follows by induction on this finite expression, with comparisons at later stages. Tensor the lift with $J_k^{\wedge N}$ and apply the last nullhomotopy. This proves (G4), using nilpotence only for a map of finite ordinary spectra.

### G.4. An abelian trace with finite coefficients

Fix $k>0$ and $C=(C_{p^r})^k$ with $r\ge1$. At height $k$ set
$$
 H^t(Y)=\lim_{F,X}[\Sigma^{-t}F\wedge X_+,L],
 \qquad F\subset P_k,\quad X\subset Y
 \text{ finite}.
 \tag{G5}
$$
We use finite or countably cellular $Y$.

In (G5) take compatible families **presented by $\mathcal O_2$-programs**. Each program, given a pair of stages $(F,X)$, returns a finite representative in $[\Sigma^{-t}F\wedge X_+,L]$. The compatibility equations and equality of two families are assertions about stable classes at each finite input. They are arithmetic. In particular the ring at the point consists of classes of number indices. All finite restrictions of a given program cochain have this form. Conversely, to assemble a given program family on a diagonal exhausting sequence, search on the finite stages for its successive homotopies. Existence follows from compatibility, so this searches uniformly in the input stage. Changing a lift by a map zero on all finite parts does not affect any of the formulas. Thus no oracle for a new family is needed.

Pullbacks and products use finite supports. To apply a fixed countable map to a finite probe, search for a finite stage and a comparison on that probe. The same applies to the diagonal of $P_k$ and $j_k$. For a product of a family at the point and an orientation monomial, the answer at $F$ is ordinary scalar multiplication of its value at $F$ by the monomial. Indeed factor the probe diagonal through two larger probes and augment the slot used for the orientation. The remaining map represents $F\to P_k$ by the counit identity, witnessed after a finite enlargement. Compatibility of the family gives the claimed formula. There is no assumption of a ring structure on every individual probe.

The integration and covering identities in T.4 consequently act on (G5).

We write $\epsilon_C$ for integration to the point and $\Delta_!$ for the diagonal transfer on $BC$.

We compute a free basis by a finite-probe version of the complex-oriented cyclic calculation in [Hopkins–Kuhn–Ravenel, Lemma 5.7 and Corollary 5.10](https://www.sas.rochester.edu/mth/sites/doug-ravenel/mypapers/hkr.pdf). For every abelian $p$-group $D_0=\prod_i C_{q_i}$ with $q_i$ powers of $p$,
$$
 H^*(B D_0)=\bigoplus_{0\le a_i<q_i^k}
                  H^*(*)\prod_i x_i^{a_i}.
 \tag{G6}
$$
Here $B D_0$ denotes the classifying space of $D_0$, and the $x_i$ are the Euler coordinates moved to degree zero by the periodicity unit. The monomials are external products. It suffices to compute at a finite type-$\ge k$ probe $F$ and give bounds uniform in the other finite space factors. On such a probe put
$$
 M^t=[\Sigma^{-t}F\wedge Z_+,L]
$$
for a finite parameter space $Z$. The ideal $I_k^N$ kills all these groups for some $N$ depending on $F$ alone. Use (M7) for $DF$, tensor its module null by the additional factors and apply the unit and multiplication. The Gysin sequence for the circle bundle of the $q$-th tensor power of the universal line over $\mathbb CP^{n-1}$ computes the factor $Y_n=S^{2n-1}/C_q$. The projective basis gives $M^*[x]/x^n$ on the base. The Gysin multiplier is $g(x)=[q](x)$ in the degree-zero coordinate, up to a periodic unit. At each degree the result is an extension of the kernel of that multiplier in an adjacent degree by its cokernel. Both descriptions respect restriction in $n$. These facts follow by taking the disk–sphere cofiber of the line, using the Thom class, and the finite projective basis. The same calculations hold with the parameter $Z$ by the finite-cell Thom and projective formulas.

Write $b=q^k$. On $M^*[[x]]$ the multiplier is $x^b u(x)+w(x)$ with $u(0)$ invertible and $w$ a polynomial with $\deg w<b$, all its coefficients in $I_k$. This follows by iteration of the $p$-series modulo $I_k$. The following facts are finite coefficient calculations.

* Multiplication by $g$ on the power series module is injective and its quotient has unique representatives of degree below $b$. Indeed, project $g f$ to its terms of degree $\ge b$ and shift down by $b$. The resulting operator is the invertible multiplication by $u$ plus an operator raising the $I_k$-filtration. Factor multiplication by $u$ on the left, invert the remaining operator by the geometric sum of length $N$ and apply this sum after multiplication by $u^{-1}$. The terms through order $c$ of the inverse applied to an input need that input only through order $c+bN$.
* Multiplication by $x^{bN}$ factors through multiplication by $g$ since $x^{bN}u^N=(g-w)^N$ and $w^N$ acts by zero. Hence for $n\ge bN$ the finite cokernel already has the above representatives. Also the kernel at stage $n+bN$ restricts to zero at $n$. Indeed $g f=0\bmod x^{n+bN}$ implies $x^{bN} f=0\bmod x^{n+bN}$.
* The image from stage $n+bN$ to $n\ge bN$ is exactly the cokernel summand. It contains the representatives by their pullback from projective space. It has no other terms by the kernel calculation.

For the product choose one lens for each factor. Restrict in each coordinate successively from larger stages. The image is exactly the indicated monomial module on the probes, since $N$ works with **all** other finite parameters. For example take the smaller common stage at least $\max_i q_i^k N$ and the larger common stage greater by $\sum_i q_i^kN$. At each step the monomial coefficients left in the other variables are given uniquely by the preceding calculation. Restricting in another variable acts on the coefficients just obtained, by naturality of the finite Gysin and projective calculations. Conversely every table lifts by pullback of the monomials on the larger projective products. This proves (G6) by induction on finite tables of stages, before passing to compatible families. The lens models exhaust a model of the classifying space since the union of the spheres with scalar action is free and has arbitrarily high connectivity. One may equally restrict and compare on finite pieces with the usual free resolution. The coordinates and coefficient extraction commute with restricting $F$ since the monomials are pulled back from fixed orientations. This proves freeness over $H^*(*)$ including for the product of two such groups. The argument avoids an induction about all elements of an inverse limit. For this use of (M7) search for a single $N$ with module nulls for all monomials of length $N$ in the generators of $I_k$, on $R\wedge DF$. By free adjunction each null is a finite-source comparison from a shift of $DF$ into $R\wedge DF$. Thus each $N$ can be tried by a dovetailed search for positive witnesses. In particular the matrices below can be computed simultaneously on the probes. More explicitly, one program for coefficient extraction, given an index for a compatible family, $F$ and an exponent tuple, computes $N$ by the preceding search and takes the cutoffs $n_i=b_iN$. On the smaller product it searches jointly for a finite tuple of coefficient representatives and a homotopy to the value of the family there. The larger product guarantees existence and the smaller-stage injection gives uniqueness in stable classes. Output the requested entry. The search halts for every $F$, and compatibility follows by comparison at common cutoffs. Products of the finite free lens models and the ordinary free bar may be compared on finite stages by resolving cells into larger joins. The converse construction from a finite tuple of program families uses the orientation monomials. In this way (G6) holds in the restricted program groups themselves. Both matrix traces (G7) and (G8) are ordinary finite matrix identities over that commutative degree-zero ring.

For an integral virtual $C$-set $\gamma$ let $a$ be its class in $H^0(BC)$ given by transfer of the unit. First compute the trace of multiplication by $a$ on the free $H^0(*)$-module (G6). For a single orbit $C/D$ the operator is $\operatorname{tr}_D^C\operatorname{res}_D^C$ by the projection formula. Rectangular matrix traces can be cycled over a commutative ring. In the opposite order, restriction after transfer on $BD$ is $[C:D]$ times the identity by the double-coset formula and commutativity of $C$. Thus the trace is
$$
 [C:D]|D|^k
  =\sum_{\mathbf g\in C^k}\big|(C/D)^{\langle\mathbf g\rangle}\big|.
$$
By integer linearity and marks, for $\gamma=\beta_C$ it is
$$
 c_C\,N_{k,r}\cdot1,\qquad
 N_{k,r}=p^{k^2(r-1)}\prod_{i=0}^{k-1}(p^k-p^i)>0 .
 \tag{G7}
$$
Indeed one counts the generating $k$-tuples by reduction of their matrix modulo $p$.

For the same trace one has
$$
 \operatorname{Trace}(m_a)
   =\epsilon_C\big(a\,\Delta^*\Delta_!1\big)
   =|C|\,\epsilon_C(a).
 \tag{G8}
$$
To check it, expand $\Delta_!1$ in the exterior product basis for $BC\times BC$. If its expression is $\sum x_i\otimes y_i$ in this calculation, the projection formula and integration of the diagonal in the second variable say $z=\sum x_i\,\epsilon_C(y_i z)$. Thus taking the ordinary matrix trace of multiplication by $a$ gives $\sum \epsilon_C(a x_i y_i)$. The diagonal pulled back over itself has fiber the conjugation set $C$, which is constant because $C$ is abelian. This gives the second equality. In particular the trace has been computed using maps from compact probes that can also act on the unit tests (G2).

### G.5. Passing from a product mark to the higher-height obstruction

We prove, for $l,k\ge0$ and $A$ a finite $p$-group, that
$$
 l<k+\ell(A,1)\quad\Longrightarrow\quad
 \alpha_{A,k}(d,s)=1_{V_k}\wedge z_k^{\wedge d}\wedge a_A^s=0
 \quad\text{for some }d,s
 \text{ with coefficients }[P_l\wedge -,Q_l].
 \tag{G9}
$$
More explicitly the right side is (G4) with the vanishing witnessed at some Euler stage. At $k=0$ this follows at once from the rational character test. After clearing the scalar as in G.2, expand $\beta_A$ in orbits. The coefficient of $A/A$ is $c_A$. Every proper orbit has its transfer killed after multiplying by $a_A$ because the restriction of $\bar\rho_A$ to a proper subgroup has a fixed line. Use the projection formula and the Euler null along that line. A nonzero integer multiple of the unit therefore dies in (G1). In the $p$-local category this is a power of $p$ up to a unit.

For $k>0$, choose $r$ as in G.1 and put $C=(C_{p^r})^k$. By the character test a positive multiple of $\beta_{A\times C}$ is actually zero on the cochains $[P_l\wedge B(A\times C)_+,Q_l]$, using G.2 to turn weak vanishing into actual vanishing if necessary.

We need a product comparison only on finite tests. Let $X$ be a finite piece of $BC$. Restrict this zero relation to $BA\times X$ and insert the Euler transitions for $A$ as in (G1). Consider the transfer for a finite $(A\times C)$-set $S$. Over $X$ the associated $A$-space is
$$
 Y=(EC|_X\times S)/C
$$
with the evident residual action. Each transitive orbit has either all points or no points fixed by $A$, since $A$ is normal. If $S^A$ is empty, $Y$ is a finite $A$-complex of proper isotropy. Indeed $C$ acts freely on the first factor before taking the quotient. The Euler map on $Y_+$ is stably null after sufficiently many insertions. One can contract it by equivariant cell extension, since on each isotropy group $D<A$ the dimension of $(s\bar\rho_A)^D$ is $s([A:D]-1)$. More explicitly, extend the homotopy from the zero section to infinity over each cell times the interval, taking this dimension greater than the dimension of $Y$ plus one. On each orbit cell the extension is an ordinary sphere extension in the fixed coordinates. The transfer for the covering with total space $Y_{hA}$ followed by Euler insertion is therefore zero by the covering projection formula. The transfer over $X$ can be computed by pulling the finite sum of T.3 to $EC|_X$. The biproduct comparisons agree with all transport maps of the finite covering on simplices. Taking the free resolution in the $A$-variable now gives the transfer from $Y_{hA}$ to $BA\times X$ in cohomology. Thus the projection formula applies even if $X$ was just a finite subcomplex of a groupoid nerve. This argument is at a finite $X$. It does not assert that a single such Euler exponent works for all $X$.

For an orbit with stabilizer containing $A$ the transfer is pulled back from an orbit of $C$. Thus taking the surviving terms of a virtual set amounts to taking its $A$-fixed set as a virtual $C$-set. Its $D$-mark for $D\le C$ was the $A\times D$-mark. In particular the image of $\beta_{A\times C}$ has marks $c_{A\times C} e_C$. Clearing denominators gives a **single** positive integer $b$, independent of $X$, for which
$$
 b\beta_C|_X=0\qquad\text{in }[X_+,S]_U
 \quad\text{for every finite }X\subset BC.
 \tag{G10}
$$
Here $\beta_C|_X$ first denotes the ordinary stable covering transfer to the sphere. Its coefficient extension agrees with transfer of the unit by the projection formula. In particular if $t\beta_{A\times C}$ is actually zero, $t>0$, one can take $b=t c_{A\times C}$, by multiplying the equality of the fixed virtual sets by $c_C$.

Here are details of the passage through the second localization, where it would be unsafe to commute a filtered colimit past an entire classifying space. For a class $z\in H^0(Y)$ consider the condition that for every pair $F,X$ in (G5) the finite restriction $F\wedge X_+\to L$ vanishes weakly in $[F\wedge X_+,L]_U$. By (G10) this holds for $b\,a$, where $a$ is the image of $\beta_C$ in $H^0(BC)$. In fact its restriction is the smash of the two unit tests, the augmentation on $F$ and the transfer on $X$, followed by the coefficient unit. The property is preserved by integration to a point. Restrict $j_k(BC)$ to $F$ and factor its image through
$$
 Q'\wedge F'\wedge X_+
 \ \subset\ Q_k\wedge P_k\wedge BC_+
$$
with all three factors finite. At $(F',X)$ choose a finite coefficient part of $L$ and Euler stage witnessing weak vanishing. Tensor with $Q'$, precompose with the indicated factorization and postcompose by the finite restriction of $Q_k\wedge L\to L$. These operations preserve weak vanishing, and precisely compute the test of $\epsilon_C(z)$ on $F$. A finite enlargement in $L$ suffices to compare any two representatives. This proves the assertion.

By (G7) and (G8) we have $|C|\,\epsilon_C(b a)=b c_C N_{k,r}\,1$. This uses no division in the coefficient ring. The nonzero integer $b c_C N_{k,r}$ kills every weak unit test (G2), so the weak unit implication (G3) followed by the finite-map argument of §G.3 gives (G9). The reasoning has used (G10) at each requested finite input, and has preserved the same scalar through all of them. Thus it requires no uniform bound on the orders of finite pieces in the product comparison.

The finite localization form needed below is
$$
 m<k+\ell(A,1)\quad\Longrightarrow\quad
 1_{V_k}\wedge z_k^{\wedge d}\wedge a_A^s=0 \quad\text{for some }d,s
       \text{ with coefficient }Q_m .
 \tag{G11}
$$
Here and below the tests with coefficient $Q_m$ use $S$ on the source in place of $P_l$ in (G1). The antecedent gives (G9) at every $l\le m$, which is precisely (T8) by moving the finite duals to the other side. Finite fracture (T9) therefore gives (G11).

### G.6. Annihilation in the single-group cochains

For a finite $p$-group $A$ put $U_m^A(Z)$ equal to (G1) with coefficient $Q_m$ and source factor $S$, and keep the associated composition groups. If $Z$ is an ordinary finite spectrum and
$$
 K(k)_*Z\ne0,\quad 0\le k\le m
 \quad\Longrightarrow\quad m<k+\ell(A,1),
 \tag{G12}
$$
then $1_Z=0$ in $[Z,Z]_{U_m^A}$. In particular all the groups with source or target $Z$ in this calculus vanish.

To prove this, say a finite $W$ is killed if the identity of $W\wedge Z$ vanishes with these coefficients. This is an arithmetic test, since weak and actual vanishing agree for an identity. The killed objects form a thick tensor ideal. The tensor and retract implications use the identity directly. For a triangle use exactness of maps to any one finite target with these coefficients, then take as target the third object tensored with $Z$. The implication on a finite thick-generation derivation is induction on numbers. Every $W$ of type at least $m+1$ is killed, since $W\wedge Q_m=0$. Equivalently the constant identity representative factors through this ordinary null before any Euler transition.

Induct down from $k=m$ through $0$, supposing every object of type at least $k+1$ killed. It suffices to kill $V_k$. If $K(k)_*Z=0$, $V_k\wedge Z$ has type at least $k+1$. The induction hypothesis applied with $W=V_k\wedge Z$ kills $(V_k\wedge Z)\wedge Z$. To remove the duplicated $Z$, tensor also with $D Z$ and use the duality retraction $Z\to Z\wedge DZ\wedge Z\to Z$. This kills the identity of $V_k\wedge Z$. If $K(k)_*Z\ne0$, let $g=1_{V_k}\wedge z_k^{\wedge d}$ for the exponent given by (G11). This kills the map $g\wedge 1_Z$ in the composition groups. Its cone is $\operatorname{cofib}(g)\wedge Z$ and has zero identity by the induction hypothesis since $\operatorname{cofib}(g)$ has type at least $k+1$. Thus $g\wedge 1_Z$ is also invertible there, forcing its target to have zero identity. The finite thick ideal theorem extends the result from $V_k$ to all spectra of type at least $k$. At $k=0$ take $W=S$ to finish.

### G.7. Families of subgroups on finite inputs

Here are details of the separation step. They replace both the prime-space compactness and the large right adjoints in [CL, §7](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/07-support.tex). The isolation argument adapts [Balmer–Sanders, Theorem 9.1](https://arxiv.org/abs/1508.03969). We will use arithmetic predicates on maps with finite genuine sources. From now on $[\, ,\,]^K$ denotes **genuine** equivariance. Write $[\, ,\,]_{\rm n}^K$ for maps in the naive diagrams of T.1, with the coherent action retained.

We recall exactness for finite genuine inputs in M.1. For maps out of a cone it follows from the mapping-cone sequence. For maps into the triangle $A\to B\to C\xrightarrow{h}\Sigma A$, suppose $x:X\to C$ satisfies $h x=0$. Compare the triangles starting with $X\to0$ and $C\xrightarrow{h}\Sigma A$ using $x$, zero and the given nullhomotopy. A homotopy-commuting square induces a map of cones by using the homotopy on a collar. The third map $\Sigma X\to\Sigma B$ thus lifts $\pm\Sigma x$ along the suspended $B\to C$, by cone rotation. Desuspend to get exactness. All these operations use one common representation suspension and clearing of denominators on a finite list. With a countable target made as a cellular union, take the direct limit on the finite pieces.

Fix a finite $p$-group $G$, a finite genuine $G$-spectrum $a$ and $m\ge0$. For a family $\mathscr F$ closed under conjugacy and taking subgroups let
$$
 S_{\mathscr F}=\operatorname{cofib}(E\mathscr F_+\to S).
$$
Use the union of the joins $E_s\mathscr F$ of $s$ ordered copies of $\coprod_{J\in\mathscr F}G/J$, and the empty space for the empty family. Write $S_{\mathscr F,s}$ for the corresponding finite cofibers. The $\Phi^K$-value of $S_{\mathscr F}$ is zero for $K\in\mathscr F$ and $S$ by the unit otherwise. Indeed in the first case a fresh join factor has a $K$-fixed vertex and cones off every earlier stage. In the second case there are no $K$-fixed vertices in any factor.

Smashing two such spheres gives the sphere for the union by the join formula for augmented spaces. Restriction to a subgroup gives the sphere for the restricted family. For these comparisons, any two orbit lists with the same family of stabilizers and their subgroups admit equivariant maps in both directions, by choosing an image fixed by each stabilizer. For each list map use separate target slots for the join factors. Any two resulting maps from a finite stage are homotopic in a later stage by passing through a third set of fresh slots and interpolating the barycentric weights. This gives the unit, associativity, symmetry and restriction identities on finite inputs.

Let $\mathscr P_K$ be the family of proper subgroups of $K$. Then $S_{\mathscr P_K}$ has model $S^{\infty\bar\rho_K}$, the colimit by Euler insertion. The unit spheres of increasing multiples of $\bar\rho_K$ have proper isotropy and arbitrarily highly connected fixed sets at every proper subgroup. Equivariant extension on cells compares them with the joins. For a finite genuine $K$-spectrum $u$ and a countable genuine $K$-cell spectrum $D'$ we have
$$
 [u,S_{\mathscr P_K}\wedge D']^K
       \cong [\Phi^K u,\Phi^K D'] .
 \tag{G13}
$$
For finite $D'$ this is (M1) with normal subgroup $K$ in $K$. A map or homotopy on either side with finite source uses a finite piece, giving the countable case.

A useful localized comparison for a finite $K$-spectrum $Z$ is
$$
 S_{\mathscr P_K}\wedge Z
 \simeq S_{\mathscr P_K}\wedge\operatorname{inf}_K\Phi^K Z .
 \tag{G14}
$$
For an actual finite based $K$-complex the inclusion of its fixed subcomplex has cofiber with only proper orbit cells. For a representation shift, split off the fixed summand. The Euler inclusion for its complement becomes an equivalence because its unit sphere has only proper isotropy. This also treats inverse shifts. These comparisons are natural on maps by using a common suspension and the actual inclusion. Homotopies and prime-to-$p$ denominators cause no change. We leave inflation of ordinary spectra implicit when it is clear.

Denote by
$$
 \mathcal R_{\mathscr F}^K(a)
  =[a|_K,\,a|_K\wedge Q_m\wedge S_{\mathscr F|K}]^K
 \tag{G15}
$$
the local endomorphism ring. Composition uses the multiplications of the two coefficient spheres. Such a map is represented at a finite piece, and equality means equality after a further finite enlargement. At $K\notin\mathscr F$ it has a well-defined full geometric value in $[\Phi^K a,\Phi^K a\wedge Q_m]$. We will use restrictions of elements of $\mathcal R_{\mathscr F}^G(a)$ to (G15).

### G.8. The cochain comparison for one subgroup

Fix a conjugacy class represented by $J\le G$. Write $\bar\Phi^I$ for geometric fixed points followed by passage to the naive action of $W=N_K(I)/I$. For finite genuine $K$-spectra $u,v,D'$ put
$$
 \mathcal B_J^K(u,v;D')=
 \bigoplus_{\substack{I\sim_G J,\ I\le K\\\text{up to }K\text{-conjugacy}}}
 [\bar\Phi^I u,\,\bar\Phi^I v\wedge\bar\Phi^I D'\wedge Q_m]_{\rm n}^{W}.
 \tag{G16}
$$
For a countable cellular $D'$ take the **direct limit** of (G16) over finite pieces in this argument, keeping the full $Q_m$ at each piece. In particular put
$$
 \mathcal B_{J,\mathscr F}^K(u,v)=\mathcal B_J^K(u,v;S_{\mathscr F|K}).
$$
There is a natural comparison
$$
 [u,v\wedge Q_m\wedge D']^K\longrightarrow
 \mathcal B_J^K(u,v;D').
 \tag{G17}
$$
We specify its construction to keep the coherent action throughout.

For a finite group $W$ and a representation sphere $S^V$ appearing in a finite representative, let $A_V$ be its suspension spectrum in **naive** $W$-diagrams. Choose the finite polytopal model and a local fibrant ordinary sphere $S^{\mathrm{loc}}$ with trivial $W$-action. A naive inverse of $A_V$ is
$$
 A_{-V}=\operatorname{Map}_*(S^V,S^{\mathrm{loc}})
$$
where the notation means levelwise cotensor with the finite based simplicial set and the conjugation action. All levels have countable presentations since the cotensor uses finite simplicial labels, including on a finite simplex parameter. Take underlying cellular replacements for derived smashes. Evaluation $A_{-V}\wedge A_V\to S^{\mathrm{loc}}$ is a $W$-map and an underlying stable equivalence, by ordinary suspension and duality for the sphere. Thus it is an equivalence in naive diagrams by T.1. This proves that smashing by $A_V$ can be cancelled on the **full naive mapping groups**, retaining their parameter homotopies. No action is forgotten in doing the cancellation.

A finite genuine representative $S^{-V}\wedge\Sigma^\infty Z$ therefore gives $A_{-V}\wedge\Sigma^\infty Z$ in naive diagrams. Clear prime-to-$p$ denominators and choose a common suspension realizing the maps as maps of based $W$-complexes. Take ordinary suspension spectra, cancel that common $W$-sphere by the preceding equivalence and restore the denominators. Further simultaneous suspension gives the same morphism, by naturality of evaluation. For multiple spheres use ordered smashes of the finite sphere models and successive cotensors. The comparisons of inverses are determined after smashing with the corresponding positive spheres and evaluating. Hence all the associativity and symmetry comparisons used for a finite list of maps agree, since after this cancellation they are the ordinary associativity and symmetry comparisons. One may calculate any particular finite diagram after a common enlargement. This proves compatibility with composition, integer sums, twists, exact cone sequences, duals, restriction to a subgroup and prime-to-$p$ denominators. Retracts are treated by the specified idempotents. The construction sends an inflated finite ordinary spectrum to that spectrum with trivial action. In fact it can be represented with a trivial suspension, and the same cancellation applies if an additional representation suspension was chosen. For inflation along $K\to K/I$ with $I\triangleleft K$, taking $\Phi^I$ restores the given representation spheres and the finite complexes with their quotient action, by the fixed-point prescription in M.1.

For (G17) factor the genuine map through finite pieces of $Q_m$ and $D'$, apply $\bar\Phi^I$ and include the ordinary coefficient piece into $Q_m$. Equality of finite representatives holds at a common later stage. On the family groups compose componentwise. For maps $\alpha:X\to Y\wedge D_1\wedge Q_m$ and $\beta:Y\to Z\wedge D_2\wedge Q_m$ in a summand, apply $(\beta\wedge1)\alpha$ and multiply coefficients, combining the two family pieces at a larger piece as in G.7. The unit and associativity follow from the comparisons in G.7 and T.2. This makes (G17) on endomorphisms of $a|_K$ a ring map, denoted $\rho_{J,\mathscr F}^K$.

A comparison of coefficient models acts on (G16) by sending each finite piece to a finite piece. Homotopies on that piece in later stages give equality on the **whole** naive mapping group. Thus the family comparisons in G.7 apply. Both sides of (G17) are exact on finite triangles in each of $u,v,D'$ by G.7 and T.1, with the comparison respecting connecting maps. For the family triangles below use the finite sequences
$$
 (E_s\mathscr L)_+\wedge S_{\mathscr F,r}
 \longrightarrow S_{\mathscr F,r}
 \longrightarrow S_{\mathscr L,s}\wedge S_{\mathscr F,r}
$$
at the group in question, restricting families to that group. Take direct limits in $r,s$ after applying the two functors. Exactness holds because any finite equality holds at a common later stage. The last coefficient becomes the sphere for $\mathscr L\cup\mathscr F$. This gives the needed exact sequences without interchanging a homotopy fixed point test with a filtered colimit of targets.

For $H\le K$, smashing any one of $u,v,D'$ with $(K/H)_+$ gives (G16) for $H$ on the restricted inputs. Indeed decompose $(K/H)^I$ into $W$-orbits. At $gH$ the stabilizer identifies with $N_H(g^{-1}Ig)/(g^{-1}Ig)$. These orbits as $I$ varies correspond bijectively to the $H$-classes of $G$-conjugates of $J$ lying in $H$, by sending $gH$ to $g^{-1}Ig$. Use induction adjunction in the source and coinduction in the target, evaluating at the chosen coset. The genuine adjunctions in M.2 give the same comparisons under (G17). In fact the orbit evaluation collapses off-diagonal pairs and is the identity on matching pairs. Its coevaluation in naive diagrams is determined by the two duality identities, hence agrees with the transfer given by the finite wedge–product equivalence. No index factor is introduced.

A class in (G16) is **weakly zero** if at one later coefficient piece all its component maps are phantom in the sense of T.5, vanishing on every finite free part of their source resolutions. For a product of two weakly zero endomorphisms first advance both to witnessing pieces. The two successive maps $\alpha$ and $\beta\wedge1$ are then phantoms by T.5, so their composite is actually zero. In particular, for $f$ as in (G15),
$$
 \exists N>0:\ \rho_{J,\mathscr F}^K(f)^N
   \text{ is weakly zero}
 \quad\Longleftrightarrow\quad
 \exists N>0:\ \rho_{J,\mathscr F}^K(f)^N=0.
 \tag{G18}
$$
The left side is arithmetic. Use the specified finite representative in (G17) and the fixed program presentations of T.1–3. The exponent and common later coefficient piece precede the universal quantifier over finite free tests. Each test and each witness for its nullhomotopy has a number code. The same formulas work for all group tables, families and finite inputs.

### G.9. Adding a single class

Suppose every proper subgroup of $J$ belongs to $\mathscr F$ but $J\notin\mathscr F$. Let $\mathscr F'$ add the conjugates of $J$. For $K=G$ abbreviate $\mathcal R,\mathcal B,\rho$ by suppressing $G$ and the identical input $a$ on both sides. We claim that compatible pairs on the right and bottom of
$$
\begin{matrix}
 \mathcal R_{\mathscr F} &\longrightarrow&\mathcal R_{\mathscr F'}\\
 \downarrow\rho_{J,\mathscr F} && \downarrow \rho_{J,\mathscr F'}\\
 \mathcal B_{J,\mathscr F}&\longrightarrow&\mathcal B_{J,\mathscr F'}
\end{matrix}
\tag{G19}
$$
lift to the top left. Compatibility means actual equality in the bottom right group.

In the triangles of G.8 take $\mathscr L=\mathscr F'$. It suffices to prove that (G17) is an isomorphism on their first term and its shifts after taking the direct limits. Fix $s$ and first take the direct limit in $r$. Write
$$
 T_s=(E_s\mathscr F')_+\wedge S_{\mathscr F},\qquad
 Y_s=(E_s\mathscr F')^J,\qquad W=N_G(J)/J .
$$
The unit identifies $\Phi^J S_{\mathscr F,r}$ with $S$ at every stage. The space $Y_s$ is finite free over $W$. Indeed the join slots are ordered, and the only orbits in the list admitting a $J$-fixed point are of type $G/J$, with fixed set $W$.

Retain genuine $W$-structure on $\Phi^J$. The map
$$
 [u,v\wedge Q_m\wedge T_s]^G
 \longrightarrow
 [\Phi^J u,\Phi^J v\wedge Q_m\wedge (Y_s)_+]^W
 \tag{G20}
$$
is an isomorphism by induction over the finite orbit cells of $E_s\mathscr F'$. Orbits in $\mathscr F$ die on the left by restriction of $S_{\mathscr F}$ to their stabilizers and have no $J$-fixed points on the right. On $G/J$ the left group is the full $J$-calculation (G13) by orbit adjunction, since $\mathscr F|J$ is the proper family. Evaluation at the identity coset of the free $W$-orbit gives the same ordinary group on the right. Under these adjunctions the map is precisely (G13). Use exactness on all shifts to pass through the cells.

For $A=\Phi^J u$ and $B=\Phi^J v$ write bars for passage to naive diagrams. The next comparison is
$$
 [A,B\wedge Q_m\wedge (Y_s)_+]^W
 \longrightarrow
 [\bar A,\bar B\wedge Q_m\wedge (Y_s)_+]_{\rm n}^W .
 \tag{G21}
$$
Filter $Y_s$ by its finite free cells. On a free orbit cell both targets are coinduced from the identity subgroup after untwisting. Projection to the identity coset identifies the comparison with the identity of the ordinary mapping group. On the genuine side the restricted source is finite, so one may compute through the finite pieces of $Q_m$. On the naive side the adjunction uses the finite biproduct comparison and the free resolution of T.1. The exact sequences on shifts now prove (G21) is an isomorphism. Its target is (G16) at $T_s$, with just one summand for $K=G$. The composite of (G20) and (G21) is (G17) there. Only now take the direct limit in $s$, obtaining the assertion for $T=E\mathscr F'_+\wedge S_{\mathscr F}$.

Use the two exact sequences for the triangle of $T$. The boundary of a prescribed top right element vanishes in the corresponding lower sequence by compatibility with a bottom left lift, and thus vanishes upstairs by injectivity on the corresponding suspension of $T$. Lift upstairs. Its difference from the prescribed bottom left class comes from the lower group on $T$. Lift that difference by surjectivity on $T$ and adjust the first lift. This proves (G19). The comparison at the point of $BW$ sends the prescribed bottom left class to the ordinary geometric value at $J$, since $\Phi^J S_{\mathscr F}$ is the sphere by its unit. In particular choosing $0$ or $1$ at the bottom left prescribes exactly that value.

### G.10. Killing a comparison after taking powers

For $f\in\mathcal R_{\mathscr F}^G(a)$ suppose that for every $K\notin\mathscr F$ and every $I\sim_G J$ normal in $K$, at least one of the two conditions below holds.

1. The full geometric value $\Phi^K f$ is zero with coefficient $Q_m$.
2. The identity of $\Phi^K a$ is zero with coefficients $U_m^{K/I}$ from G.6.

Then some positive power of $\rho_{J,\mathscr F}^G(f)$ vanishes.

At $K\le G$ write $w=\rho_{J,\mathscr F}^K(f|_K)$. If $K\in\mathscr F$ each stage of $S_{\mathscr F|K}$ maps by zero into a later stage by the fixed vertex contraction. Otherwise adjoin $S_{\mathscr P_K}$ to this coefficient as in G.8. The union family is $\mathscr P_K$. Use the stages $S^{s\bar\rho_K}$ of G.7. If $\Phi^K f=0$ the resulting image is already zero on the genuine side of (G17), by (G13) with $u=a|_K$ and $D'=a|_K\wedge Q_m$.

Suppose then that $\Phi^K f\ne0$. In the summand for $I\sim_G J$ in $K$ put $W=N_K(I)/I$. The fixed dimension is
$$
 \dim \big((\bar\rho_K)^I\big)^W=[K:N_K(I)]-1 .
$$
If $I$ is nonnormal a fixed line contracts the Euler transition by a path from zero to infinity. This is an equivariant nullhomotopy, so the whole summand vanishes. For $I$ normal the residual representation is $\bar\rho_W$ with $W=K/I$.

In the normal case consider finite genuine $W$-spectra with morphisms
$$
 \mathcal E_W(A,B)=
 \operatorname*{colim}_{s}
 [\bar A,\bar B\wedge S^{s\bar\rho_W}\wedge Q_m]_{\rm n}^W .
$$
Use the composition of G.8 with addition of Euler exponents as in G.2. This is exact in both finite variables. A proper orbit cell has zero identity here since the Euler map restricted to its stabilizer is null. Exactness therefore kills any finite complex of such cells. In particular the inclusion of the fixed part of a finite based complex is invertible here. So is insertion of the Euler class of a representation with no full fixed vectors, by the proper isotropy of its unit sphere. As in (G14) this handles inverse representation shifts and is natural after common suspension, hence respects retracts. Thus $B=\Phi^I(a|_K)$ becomes isomorphic to the inflation of $\Phi^W B=\Phi^K a$. On this inflated object ordinary finite duality and T.5 identify the summand, preserving its identity, with
$$
 \mathcal E_W(B,B)\ \cong\ [\Phi^K a,\Phi^K a]_{U_m^{K/I}} .
 \tag{G22}
$$
The second hypothesis kills the identity for **each** such normal $I$, hence the entire group in each case. Taking a common stage for the finitely many components proves that $w$ maps to zero after adjoining $S_{\mathscr P_K}$.

We now induct on subgroups using the weak predicate of (G18). By exactness for $\mathscr L=\mathscr P_K$ in G.8, $w$ lifts to a map
$$
 \widetilde w:a|_K\longrightarrow a|_K\wedge Y
 \qquad\text{in }\mathcal B_{J,\mathscr F}^K,
 \qquad Y=(E_s\mathscr P_K)_+
$$
at a single finite stage $s$, with collapse carrying $\widetilde w$ to $w$. For $K=1$ the extra factor is zero, proving the base case.

For $H<K$ take weak exponents $b_H\ge1$ from the induction and put $e=2\max(\{1\}\cup\{b_H:H<K\})$. By (G18) this is a common actual exponent on the proper subgroups. Write $w(X)$ for the comparison of $f|_K\wedge1_X$. For $X=(K/H)_+$ use the source orbit adjunction in G.8. At a fixed coset $gH$ the diagonal action of $w(X)^e$ is the corresponding restriction of the power followed by inclusion of that coset in the target. After conjugation it is zero by the $H$ assertion at $g^{-1}Ig$. Hence $w(X)^e=0$, also on shifts.

Filter $0=Y_0\to Y_1\to\cdots\to Y_r=Y$ by orbit cells. Weak exponents for $w(Y_i)$ are given by
$$
 b_0=0,\qquad b_{i+1}=2b_i+e ,
$$
where the zeroth power on the zero object is zero. Given the weak assertion at $i$, the phantom calculation in G.8 gives $w(Y_i)^{2b_i}=0$. The composite of $w(Y_{i+1})^e$ with projection to the quotient is zero by naturality and the orbit calculation. By exactness this power factors through $a|_K\wedge Y_i$. Postcomposition with the $2b_i$th power kills that factorization by naturality. This proves the weak assertion at $i+1$. Finally
$$
 w^{2b_r+1}=\operatorname{collapse}\circ w(Y)^{2b_r}\circ\widetilde w=0 .
$$
Both inductions thus require only finite restrictions of specified powers in their formulas. No choice of a sequence of infinite nullhomotopies enters the recurrences. Taking $K=G$ proves the claim.

### G.11. Finite witnesses by height induction

Let $B\le G$ with $G$ a finite $p$-group. We prove
$$
 m<n+\ell(G,B)
 \quad\Longrightarrow\quad
 \exists\, c\ \text{finite genuine with }\
 K(m)_*\Phi^B c=0,\quad K(n)_*\Phi^G c\ne0 .
 \tag{G23}
$$
Induct on $m$, simultaneously for all subgroups $B$ of $G$, with $n$ fixed. This is an induction on an arithmetic assertion about finite codes. When $m<n$, inflate an ordinary finite spectrum of type $m+1$. Nesting of the finite Morava acyclic ideals gives the second test. Hence we may assume $n\le m$. In particular $B\ne G$.

Take the finite smash product $a$ of already obtained witnesses for all pairs $(K,k)$ with $K\le G$, $0\le k<m$ and $k<n+\ell(G,K)$. Use $S$ for the empty product. The field test and monoidality give
$$
 K(n)_*\Phi^G a\ne0,\qquad
 k<m,\ K(k)_*\Phi^K a\ne0
   \quad\Longrightarrow\quad n+\ell(G,K)\le k .
 \tag{G24}
$$
In particular all heights below $m$ vanish at $B$. If $K(m)_*\Phi^B a=0$ we already have our witness.

We record the two consequences of G.6 that allow the separation.

* For $K$ not conjugate to $B$ and $B'\sim_G B$ normal in $K$, the identity of $\Phi^K a$ is zero over $U_m^{K/B'}$. In fact, $d=\ell(K/B',1)=\ell(K,B')>0$ by subgroup correspondence. For any nonzero $K(k)$-test of $\Phi^K a$ with $k\le m$ one has $m<k+d$. This is immediate at $m$. At a smaller height concatenate subnormal chains and use (G24) to get
  $$
   m<n+\ell(G,B')\le n+d+\ell(G,K)\le d+k.
  $$
  This checks (G12).
* For every proper normal $J'\triangleleft B$ the identity of $\Phi^B a$ is zero over $U_m^{B/J'}$. The only possible nonzero test in (G12) is at $m$, and $\ell(B/J',1)>0$. The same holds for each conjugate of $B$.

Order the conjugacy classes $J_1,\ldots,J_t$ by increasing order of subgroup, breaking ties arbitrarily. Let $\mathscr F_i$ consist of the first $i$ classes. We produce a map $f_i\in\mathcal R_{\mathscr F_i}^G(a)$ whose geometric values outside $\mathscr F_i$ are the identity at the conjugates of $B$, and zero elsewhere. Here the identity means the identity followed by the localization unit. Work down from $i=t$ and use zero as long as $B\in\mathscr F_i$.

To pass through the class of $B$ use (G19) with $\mathscr F=\mathscr F_{i-1}$, $\mathscr F'=\mathscr F_i$ and $J=J_i$. The top right is prescribed to be zero and the bottom left is prescribed to be the identity. Its image at the bottom right is zero. Indeed apply G.10 to the identity at $\mathscr F_i$. Every remaining $K$ is outside the conjugacy class of $B$, so the first consequence of G.6 above gives the hypotheses. A nilpotent identity is zero. The compatible pair lifts by G.9, giving the new desired value.

At every subsequent step prescribe the bottom left to be zero. At the top right replace $f_i$ by a positive power. By G.10 there is such a power with zero comparison. For $K$ outside the conjugacy class of $B$ the value of $f_i$ is already zero. For $K$ conjugate to $B$ every normal conjugate of $J_i$ inside $K$ is proper, so the second consequence of G.6 applies. The power retains all prescribed geometric values. Now G.9 lifts the pair again. In both steps the geometric values at the earlier retained subgroups are preserved because the map on the family spheres is their unit identification there. This completes the descending induction. Its assertion quantifies over a finite representative of $f_i$ and its geometric values in countable targets. Neither the auxiliary cochains of (G19) nor any infinite list of nullhomotopies occurs in the induction formula.

At $i=0$ this produces $f:a\to a\wedge Q_m$ with geometric values the identity at $B$ and zero at $G$. Factor through $a\wedge Q'$ for a finite stage $Q'$ under $S$ made of completed attachments as in G.1. One can enlarge it to include witnesses of both stated values because the two geometric sources are finite. Let $c$ be the cone of the resulting map to $a\wedge Q'$. At $B$ the map is a $K(m)$-isomorphism. At $G$ the map is zero on a nonzero $K(n)$-group by (G24), so the cone has nonzero $K(n)$-homology. This establishes (G23). No idempotent lift in a completed category is needed.

In the finite-complex version take a common representation suspension and clear prime-to-$p$ denominators of the map defining the cone. These operations preserve both tests, up to shifts on fixed points. A finite pointed simplicial mapping cone after subdivision therefore suffices. The same conversion at the retract steps is provided by the finite coding argument. Alternatively, for a retract given by an idempotent $e=x/b$ on a finite object with $p\nmid b$, use the cone of $b-x$. On each field homology of each geometric fixed point its kernel and cokernel detect exactly the image of $e$. Thus the existence conclusion has the same content for the finite codes of the problem.

Taking $m=n+r$ proves failure of every proposed loss $r<\ell(G,B)$. Conversely the cyclic upper bound iterated along a shortest cyclic subnormal chain gives the implication at $r=\ell(G,B)$, and nesting on finite spectra gives it at larger $r$. This proves equality, including $n=0$ and the empty chain at $B=G$.

**A simultaneous witness.** For fixed $p,G,n$ one finite pointed $G$-complex can attain all the losses at once. Put $d_B=\ell(G,B)$ for each $B\le G$, so $d_G=0$. For every proper subgroup $B<G$ choose the witness in (G23) at $m_B=n+d_B-1$. Smash these finitely many witnesses together with a finite spectrum of exact type $n$ inflated from the trivial group. Call the result $Z$. We have $K(n)_*\Phi^G Z\ne0$ by the field product test. For every $B\le G$ the cyclic upper bound along a shortest chain therefore implies
$$
             K(n+d_B)_*\Phi^B Z\ne0 .
$$
For $B<G$ all lower tests are zero by the factor chosen for $B$ and nesting of the finite acyclic ideals. For $B=G$ the inflated factor gives all lower vanishings, with no lower test if $n=0$. Consequently
$$
              \operatorname{type}(\Phi^B Z)=n+\ell(G,B)
              \qquad(B\le G).
$$
The finite-complex conversion of M.1 preserves these assertions simultaneously. Each suspension shifts degrees, and for a retract the cone of $b\,1-a$ detects the nonzero image of $a/b$ at every tested subgroup and height. The construction also covers $G=1$, where the empty smash contributes the sphere. In particular the same $Z$ witnesses every smaller proposed loss for each $B$. The finite certificates may be gathered by number induction over the tables of subgroups and the bounded heights.

### G.12. The arbitrary finite-group corollary

For completeness one can recover the finite-group inclusion statement of CL by finite operations too. For $H,K\le G$, with $G$ any finite group, let $\mathcal P_i^G(K)$ denote the finite objects whose $K(i)$-test at $K$ vanishes. Put $O^p(H)$ equal to the intersection of the normal subgroups of $p$-power index. The quotient is a $p$-group by its embedding in a finite product of $p$-groups. We claim
$$
 \mathcal P_m^G(K)\subseteq\mathcal P_n^G(H)
 \quad\Longleftrightarrow\quad
 \begin{gathered}
 \exists\, K'=gKg^{-1}\le H,\qquad N=O^p(H)=O^p(K'),\\
 m\ge n+\ell(H/N,K'/N).
 \end{gathered}
 \tag{G25}
$$
For sufficiency restrict to $H$, apply $\Phi^N$, and use transitivity and the $p$-group implication just proved.

For necessity assume there is no qualifying conjugate. First construct a single finite $H$-spectrum killing all $I\le H$ with $O^p(I)\ne O^p(H)$ and surviving at $H$ at every height. Consider the integer tuple
$$
 h_I=\begin{cases}
 1& O^p(I)\ne O^p(H),\\
 0& O^p(I)=O^p(H).
 \end{cases}
$$
It is a tuple of marks of an element of the $p$-local Burnside ring. Here are details of divisibility in the triangular solution for the orbit coefficients. For a Sylow $p$-subgroup $S_0\le N_H(I)/I$ one has
$$
 \sum_{s\in S_0} h_{\langle I,\tilde s\rangle}=|S_0|h_I,
$$
where $\tilde s$ is any lift in the normalizer. Indeed passing to a normal extension with $p$-group quotient preserves $O^p$. In $I\triangleleft J$ with $J/I$ a $p$-group, $O^p(I)$ is characteristic in $I$ so $J/O^p(I)$ is a $p$-group, and $I/(I\cap O^p(J))$ is a $p$-group. These two inclusions give equality.

For an orbit mark tuple the same sum is divisible by $|S_0|$, by counting fixed points of the $S_0$-action on the $I$-fixed cosets and summing by orbits. This divisibility in $\mathbb Z_{(p)}$ therefore persists after subtracting orbit tuples with $p$-local coefficients. Work down through conjugacy classes by subgroup order. After the larger entries have been cleared, all terms in the sum except the identity term are zero. Thus the remaining $I$-entry is divisible at $p$ by $|S_0|$ and can be cleared using $H/I$, whose diagonal mark is $|N_H(I)/I|$. This proves the assertion. Realize the element as a sphere endomorphism by the finite orbit transfers, whose geometric degrees count fixed cosets. Its cone has the required property.

For every conjugate $K'\le H$ with $O^p(K')=O^p(H)=N$ the numerical condition fails. Apply (G23) in $H/N$ for $K'/N$ and inflate to $H$. It survives at $(H,n)$ and dies at $(K',m)$. Smash all these factors with the preceding cone. The resulting finite $H$-spectrum survives at $(H,n)$ and dies at every $(K',m)$ with $K'\sim_G K$ and $K'\le H$. Induce it to $G$. The fixed-coset decomposition of an induced spectrum gives zero at $(K,m)$, including if there are no fixed cosets, whereas the identity coset at $H$ gives a nonzero summand at $(H,n)$. This contradicts inclusion and proves (G25).
