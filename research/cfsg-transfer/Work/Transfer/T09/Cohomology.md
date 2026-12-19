# Low-degree cohomology and the integral multiplier

I checked the 22 files against [AxiomMath/CFSG a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90).
Source paths below omit CFSG and the Lean suffix. LA denotes LocalAnalysis,
QT denotes Quasithin and AS denotes Milestones/ASVolI.

**Conclusion.** No retained call needs an infinite coefficient group or
an infinite cochain space in the transfer. The integral $H_2$ comparison
really does use integral chains in the source. Section 4 below identifies
its map on the finite Hopf kernel, including the identity correction.
The four Hilbert 90 calls use finite fields. Several abstract type
parameters are finite by a supplied isomorphism, surjection or dimension.
The following checks distinguish general formulations from the actual
instances.

## 1. Finite cochains and first cohomology

For a finite group $D$ acting on a finite abelian group $A$ by $\rho$,
write $ga=\rho(g)a$. Store a cochain of degree $i$ as $|D|^i$ entries of
$A$. For $i=0,1,2$ use
$$
\begin{aligned}
 d^0a(g)&=ga-a,\\
 d^1f(g,h)&=gf(h)-f(gh)+f(g),\\
 d^2c(g,h,k)&=gc(h,k)-c(gh,k)+c(g,hk)-c(g,h).
\end{aligned}
$$
The action law gives $d^{i+1}d^i=0$. Take the kernel modulo the preceding
image, with the class of the actual input table as projection. A least
representative and a preimage for any boundary are obtained by scanning
at most $|A|^{|D|^i}$ tables in degree $i$. For $\mathbf F_p$-modules
of dimension $r$, linear elimination has $r|D|^i$ columns and
$r|D|^{i+1}$ rows for $d^i$. Its nullspace modulo the image gives
coordinates, dimension and cardinality $p^{\dim H^i}$. These are
primitive recursive bounds with variable group, module and characteristic.
Pullback by $\varphi:E\to D$ and equivariant coefficient change $b$
send $f$ to $b f\varphi^{\times i}$ and commute with $d$ using the
pulled-back action. An isomorphism gives the inverse by reversing both
maps. An epimorphism on the acting group alone need not give an
isomorphism on $H^1$.

### Binary modules and the marked maps

**QT/Background/JonesParshallBasic 13–42, 301–330** takes precisely
$Z^1=\ker d^1$ and $B^1=\operatorname{im}d^0$. The quotient of the
subspace $Z^1$ uses $B^1$ pulled back along its inclusion. The map
identifying the two definitions sends a cocycle to its own class.
Surjectivity is automatic from representatives, and zero means a
solution to $d^0a=f$. This supplies the cardinality comparison there
and the dimension comparison in **AS/I1Cohomology 17–31**.

* **Open/QuasithinH1NaturalModulesMilestoneDefs 12–25** takes matrix
  multiplication on columns with scalars restricted to $\mathbf F_2$.
  A $d$-space over $q=2^a$ has binary dimension $ad$.
  **Milestones/CL_LIT_AS_vol_I_background 42–51** and
  **QT/Background/ASVolIRegistered 639–680, 701–708** give cardinalities
  $q,1,q$ respectively for the natural $\mathrm{SL}_2(q)$,
  $\mathrm{SL}_3(q)$ and $\mathrm{Sp}_4(q)$ at $a\ge2$, and $2,1,1$
  for $\mathrm{SL}_3(2),\mathrm{SL}_4(2),\mathrm{SL}_5(2)$ respectively.
  The symplectic label with
  index set of size two acts on four coordinates.
* **AS/B4 64–66, 498–500, 584–593** requires order 168 and an
  injective three-dimensional binary representation. Its image is
  all of $\mathrm{GL}_3(2)$ by order. I checked this instance by
  binary elimination. Order all invertible binary matrices by their
  three columns, encoding $e_1,e_2,e_3$ as $1,2,4$. The columns
  $(1,3,4)$ and $(2,4,1)$ generate 168 matrices by right multiplication.
  Impose $f(gs)=f(g)+gf(s)$ for every $g$ and these two generators
  $s$. This suffices by induction on positive words. The 1008 equations
  on 504 coordinates have nullity four and $d^0$ has rank three.
  With trivial action both $Z^1$ and $B^1$ are zero.
  Using only the first generator reaches two matrices and raises the
  nullity to 251, illustrating why the generation check matters.
* **AS/I1 69–71, 1799–1827** and **AS/I1Cohomology 34–85, 160–239,
  647–663, 1318–1332** also include the hearts, orthogonal, derived
  $G_2$ and specified irreducible modules. The abstract irreducible
  spaces have prescribed positive finite rank over the binary field.
  Equivalently the span of one nonzero orbit is already the entire
  space. All model actions are on finite sections. For a faithful
  representation of a varying cover in dimension six the image in
  $\mathrm{GL}_6(2)$ bounds the cover itself. Use the actual module
  identification, including the dual when requested.

[Section 19](../T19/section.tex#L137-L154) uses the upper bounds in
[I16 §§1–2](../T19/I16.md). For the variable parameters the proofs
there normalize and restrict cocycles uniformly. Computing a separate
rank for each $q$ alone would not prove a uniform inequality. For the
exact cardinalities in the first bullet the symplectic lower bound also
has a short uniform check. In dimension two or four take a quadratic form
$Q$ with polar form the invariant symplectic form $b$. Define $f(g)$ by
$$
 b(f(g),x)^2=Q(g^{-1}x)+Q(x).
$$
The right side has zero polar form, so its square root is linear.
Nondegeneracy gives a unique vector, and substitution gives the cocycle
law. A coboundary would produce a $G$-invariant refinement
$Q'(x)=Q(x)+b(v,x)^2$. The transvection
$x\mapsto x+\lambda b(u,x)u$ forces $\lambda^2 Q'(u)+\lambda=0$
for every $\lambda$ when $u\ne0$. This fails for two distinct
nonzero scalars. Thus scalar multiples give $q$ classes, including
zero, since the coboundary space is $\mathbf F_q$-linear. Here
$\mathrm{Sp}_2(q)=\mathrm{SL}_2(q)$. For $\mathrm{SL}_3(q)$ take a
cocycle vanishing on the odd diagonal torus by averaging. Each root
transvection commutes with a diagonal having the repeated entry
$\lambda\ne0,1$ on its two indices and $\lambda^{-2}$ on the third.
There is no fixed vector, so the cocycle vanishes on every generator.

In the application let $D\twoheadrightarrow H$ be the prescribed model
map, $U=[W,H]$, $Z=C_W(H)$. Pull the full action back to $D$.
For $Z=0$ the map $w+U\mapsto[g\mapsto gw-w]$ into $H^1(D,U)$
is injective since a principal displacement leaves a fixed representative.
For $U=W$, extend a functional on $Z$ to $W$. Its displacement has
values in $(W/Z)^*$ with the contragredient action. The class is
independent of the extension and injective on $Z^*$ since an invariant
functional kills $U$. The same calculation on the stable subspace $U$
with its fixed subspace $Z\cap U$ uses $[U,H]=U$ when supplied.
These are the arrows in I16 §1. They require no descent of arbitrary
cocycles through the epimorphism.

### A block index

In **AS/C1 969–985, 998–1011**, $W$ is finite because
$\beta:U\to W$ is onto from the block subgroup with kernel the
block subgroup $Z$. Put $Q=O_2(LT)$, $D=L/O_2(L)$. The map in
**QT/Vol2/Ch11C113b 762–841, 843–967** is
$$
 Q\longrightarrow H^1(D,W),\qquad
 q\longmapsto[\bar\ell\mapsto\beta(\ell q\ell^{-1}q^{-1})].
$$
The local commutator inclusions there give membership in $U$,
vanishing modulo $Z$ on $O_2(L)$ and additivity in $q$. Equivariance
gives the crossed law in $\ell$. For a principal class lift its
adjusting vector to $u\in U$. Then $u^{-1}q$ commutes with $L$
modulo $Z$, and the local centralization lemma at line 945 puts it
in $T\cap C_G(L)$. This kernel inclusion gives the required index
bound. In **QT/Vol2/Ch12Sec7L5u 218–232** a central $z\in D$ has
$z-1$ invertible on $W$. Commuting $g$ with $z$ gives
$(z-1)f(g)=(g-1)f(z)$, hence $f=d^0((z-1)^{-1}f(z))$. The bound
is one there. The adjacent multiplier epimorphism in C1 concerns
a different quotient, treated by Section 4 below.

### A four-space in characteristic three, and the hexad action

**RankThree/PartTwo/Toolkit/Statements 81–108, 126–136** has
$Y\simeq \mathrm{SL}_3(3)$, hence finite. Here is a direct check of
the vanishing used in **Toolkit/H1 113–129**. On the natural module
subtract a coboundary so $f$ vanishes on the determinant-one diagonal
sign group. Indeed if $m$ is the average of the values on this group,
$f(g)=m-gm$ there. For $x_{ij}=1+E_{ij}$, the diagonal with two
minus signs in places $i,j$ commutes with $x_{ij}$, so
$f(x_{ij})\in\langle e_k\rangle$ for the remaining index $k$.
Write the values on $x_{ij},x_{jk},x_{ik}$ as $A e_k,B e_i,C e_j$.
Applying the crossed law to
$x_{ij}x_{jk}=x_{jk}x_{ij}x_{ik}$ gives
$$
 A e_k+B e_i=B e_i+A(e_k+e_j)+C(e_i+e_j).
$$
Thus $C=A=0$. Elementary generation gives vanishing everywhere.
Precomposition by inverse transpose proves the dual statement.
Pull back by the specified isomorphism of $Y$.

**Toolkit/Split 169–183** uses these coboundary witnesses, in
particular at **Sec21/Item211ResProofSplitBloomB 188** in the setting
of [Section 23](../T23/section.tex). For a trivial quotient line,
subtract the adjusting vector from a lift of its generator to get a fixed
line. For a fixed submodule line, extend a nonzero functional on it.
The displacement is in the dual of the quotient. Subtract a principal
adjustment there and take the kernel of the resulting invariant
functional. Both sequences have total dimension four.

**Monster/B/Fischer/HexadAffineInputs 16–30** opens the namespace
and writes the crossed equation. **HexadAffine 51–56, 139–195,
349–425, 435–469** uses an actual cocycle. For $A_g x=\rho_g x+b_g$
take $b_g=A_g0$. Translation by $t$ intertwines $A$ with $A'$ iff
$b'_g-b_g=t-\rho_g t$, equal to $d^0t(g)$ in characteristic two.
The source checks ranks six and five for $Z^1,B^1$ and a specified
nonprincipal affine action. Thus one tests the two possible classes
and solves for $t$ in the matching one. Injectivity of $d^0$ makes
$t$ unique. **Monster/B/TwoA/Fischer/FullIntertwinerFiber 684–698**
excludes the linear option and returns this origin. The coefficient
space is the marked binary five-space. The class count alone would
lose the origin.

## 2. Complements and second cohomology

In **FeitThompson/Foundations/ComplementsDifferByCrossedHom 28–41,
85–107** let $s_H,s_K$ be the sections from two complements to
an abelian normal subgroup. Their difference is
$s_K(g)s_H(g)^{-1}$, with the quotient acting by conjugation via
$s_H$. Multiplying the two sections proves the crossed law directly.
This identity even makes sense without finiteness. For the finite
coprime use, a cocycle is principal by the averaging argument above.
For the degree-two formula in **AveragingFactorSetCoboundary 57–72,
79–86** put $m=|D|$ and
$$
 s(g)=m^{-1}\sum_{k\in D} c(g,k).
$$
The inverse means the inverse of multiplication by $m$ on $A$.
Summing $d^2c=0$ in $k$ and permuting $k\mapsto hk$ gives
$c=d^1s$. This calculation is on the finite kernel. Even the generic
coprimality premise with infinite $A$ forces $m=1$ under the convention
that its natural cardinal is zero. The two final cohomological
reformulations have no separate downstream use that needs a derived
functor.

**GroupTheory/GLnTwoSplitting/Cohomology 14–44, 89–123, 130–162,
175–202, 235–253** concerns a different, generally noncoprime action.
Its $H^2$ conclusions for the natural and dual modules at $n\ge6$
are additional conclusions of a splitting theorem. The import at
**LA/SteinbergCCDempwolffBasic 100–101** uses the representation
construction at $n=5$. It makes no such vanishing assertion. I found
no external invocation of the $H^2$ conclusions in the pinned CFSG
Lean files.

The finite translation is available in any event. For a possibly
unnormalized cocycle use the multiplication
$$
 (a,g)(b,h)=(a+gb+c(g,h),gh),\qquad
 1=(-c(1,1),1),\qquad \iota(a)=(a-c(1,1),1).
$$
Here $c(1,g)=c(1,1)$ and $c(g,1)=gc(1,1)$. Conjugation on
$\iota(A)$ is the given action. For the faithful dimension-$n$
representation of $\mathrm{GL}_n(2)$ its image is all of
$\mathrm{GL}(A)$ by order. A complement in this finite extension
gives unique lifts $(b_g,g)$ and $c=d^1(-b)$. Conversely such a
cochain constructs the complement. This reduction preserves the
minus sign and does not assume a splitting in dimension five.

The central cocycles at [Section 08](../T08/section.tex#L133-L161)
and [Section 13](../T13/section.tex#L78-L97) require no such
vanishing theorem. For commuting $x,y$ the lift commutator is
$c(x,y)-c(y,x)$, unchanged by a coboundary for the trivial action.
In the determinant transfer let $s(i,g)=x_i g x_{ig}^{-1}$ for a
coset transversal. Substitution of
$s(i,gh)=s(i,g)+s(ig,h)$ and reindexing $i\mapsto ig$ gives
$d^2c=0$ for the sum of determinants. The ordered difference
$8\bmod3$ thus detects a nonzero central element in the derived
subgroup.

## 3. Hilbert 90 with the specified scalar

Let $K$ be finite, $\sigma$ of order $d$ and $k=K^\sigma$ of order
$q$. One may compute $k$ by the fixed-entry test. In $\mathbf F_{p^f}$
a Frobenius power $p^j$ fixes $p^{\gcd(f,j)}$ entries by cyclicity
of the unit group. Thus $|K|=q^d$ and the powers of $\sigma$
list the $q$-Frobenius powers in some order. The norm on units is the power
$(q^d-1)/(q-1)$, hence onto $k^\times$. The map
$$
 \Delta(y)=y/\sigma(y)
$$
has kernel $k^\times$ and lands in $\ker N$. Both its image and
$\ker N$ have size $(q^d-1)/(q-1)$. Thus it suffices to scan the
units once and save a preimage for each value. This also covers
$d=1$. No division by $d$ or extension to an algebraic closure occurs.

* **LA/ComponentClassification/AutL2FactsSubfield 15–17, 90–115**.
  At order two the returned subfield and cardinality are exactly
  $K^\sigma$ and $|K|=|k|^2$. For $c\sigma(c)=1$ use
  $\Delta(y)=c$. This is the orientation required at
  **AutL2FactsAutPSL2FieldCent 58**, **AutL2FactsFieldClass 267**
  and **AutL2FactsFooteCore 148**.
* **LA/ComponentInitial/SteinbergBUProjectivePlaneHilbertNinety
  15–33, 53–74**. For $N(t_i)=c_0$ choose one $a$ with
  $N(a)=c_0^{-1}$ and use the saved preimages to get
  $at_i=u_i/\sigma(u_i)$. For a nonempty family $c_0\ne0$ and
  $a=t_{i_0}^{-1}$ also works. For the empty family take $a=1$.
  The formal index type can be arbitrary. The output rule factors
  through the finite set of values of $t_i$, so even a uniform
  formula requires no choice of an infinite cochain. In
  **LieType/SeitzGeneration/QuasiHigh6 237–243** the two inputs are
  $c,1$. Their ratio cancels the common scalar. In
  **SteinbergBUProjectivePlaneUnitaryNorm 145–150** keep that scalar
  common while applying the additional norm condition.
* **LA/StandardType/GGNbrFieldFixKnownLinearDescent 118–120,
  137–194, 196–209**. If $\sigma(M)=cM\ne0$, take a nonzero entry
  $\beta=M_{ij}$. Then $\sigma(\beta)=c\beta$, and for every power
  $g$ of $\sigma$ the scalar multiplying the matrix is
  $g(\beta)/\beta$. This gives the whole multiplicative coboundary
  of lines 139–158. Return $\mu=\beta^{-1}$ and descend $\mu M$
  entrywise. For invertible $M$ the descended inverse is fixed too.
  This is the precise projective comparison at
  **GGNbrFieldFixKnownLinearConj 124**, **KGLangTorALinLift 72**
  and **LA/GLTheoremA/CatA/T156GUniGeom 127**. The scalar
  calculation alone asserts no isometry or determinant condition.
* **LA/StandardType/KGLangT3ModelNorm 11–40**. Here $[K:k]=3$,
  $\sigma$ generates the field action and $\zeta\in k^\times$
  has $\zeta^3=1$. Solve $\Delta(y)=\zeta$ and return $c=y^{-1}$,
  so $\sigma(c)=\zeta c$. This is the input to **KGLangT3ModelCyc
  147** and **KGLangT3ModelDiag 105**.

For comparison, [Section 14](../T14/section.tex#L43-L54) and
[23, finite semilinear calls](../T23.md#L1328-L1344) also use matrix
descent. If $T(v)=g\sigma(v)$ and $T^d=1$, the sums
$\sum_{i<d} T^i(av)$ are fixed. A linear functional annihilating all
these sums gives $\sum_{i<d}\sigma^i(a)\ell(T^iv)=0$ for every $a$.
The distinct automorphisms are independent. Indeed, in a shortest
dependence, substitute $ba$ and subtract the original relation times
one automorphism's value at $b$. Choosing $b$ distinguishing two
automorphisms shortens it. Thus $\ell(v)=0$ for all $v$. A basis
of fixed columns gives $g\sigma(h)=h$. For $\det g=1$ the determinant
of $h$ is fixed, so multiply on the right by a fixed diagonal matrix
of reciprocal determinant. For forms one retains the descended Gram
matrix. This finite argument has a prescribed cyclic action and norm
condition. The algebraic Lang calls in [26](../T26.md#L440-L454)
use the separate rationality argument of [03](../T03/Lang.md).

## 4. Integral $H_2$ and the actual kernel maps

**RankThree/PerfectCover/HopfFormula 19–61, 198–207, 542–646,
654–709** presents a real coefficient issue. For $X$ finite of order
$h$, write $C_2=\mathbf Z^{X^2}$, with generators $c(x,y)$.
The two differentials in the source are
$$
 \begin{aligned}
 \partial c(x,y)&=\mathbf e_y-\mathbf e_{xy}+\mathbf e_x,\\
 \partial_3(x,y,z)&=c(y,z)-c(xy,z)+c(x,yz)-c(x,y).
 \end{aligned}
$$
The second line is the negative of the associativity row in the
[paper's finite cover theorem](../transfer.tex#L1382-L1497).
Put $D=C_2/\operatorname{im}\partial_3$ in the sense of integral
vectors with supplied row derivations. The paper constructs the
finite group $P$ on $(D/hD)\times X$ with defect $c(x,y)$ and
$U=P'$. Its multiplier is $M_X=\ker(U\to X)$.

Here is the explicit comparison. For an **integral** cycle $a$ take
$$
 [a]\ \longmapsto\ (a-e\bmod hD,1),\qquad e=c(1,1).
$$
Indeed in the integral product $(b,x)$ the exponent vector is
$\partial b+\mathbf e_x$. The central coordinate of $(b,1)$ is
$b+e$, since even the letter $[1]$ occurs. A zero exponent word is
a product of commutators by collecting inverse pairs. The displayed
map therefore lands in $M_X$. Conversely generate $U$ in the finite
table while saving a product of commutators of words in the letters
for each element. This is possible since the letters $(0,x)$
generate $P$, including the central defects. For an element over one,
collect its saved word using integral coordinates, giving $(b,1)$.
Then $b+e$ is the required integral cycle.

For injectivity lift an equality of residue labels to an integral
combination of the $h^3$ rows plus $hd$, choosing the coefficients
of the rows in $[0,h)$. If the original difference was a cycle then
$h\partial d=0$ over the integers, so $\partial d=0$.
Summing the rows in the last variable gives
$$
 h c(x,y)=u(x)+u(y)-u(xy),\qquad u(x)=\sum_z c(x,z).
$$
Multiply by $d_{xy}$ and sum. Each $u$ coefficient vanishes by
$\partial d=0$, which supplies the row witness for $hd=0$ in $D$.
Hence no unbounded membership test is needed. The table of order at
most $h^{1+h^2}$ and its saved words realize both directions.
Taking all cycles modulo $h$ would be incorrect. For example, when
$X=\langle s\rangle=C_2$, $c(s,s)-e$ is a residue cycle detected by
the binary cocycle supported on $(s,s)$. Yet $P$ is abelian for a
cyclic base with central kernel, so $M_X=1$.

For a central surjection $p:Y\to X$ and lifts $s_x$ the actual map
on cycles in **HopfFormula 557–564, 603–646** is
$$
 a\longmapsto \prod_{x,y}(s_xs_y s_{xy}^{-1})^{a_{xy}} .
$$
The defects are central. Changing the lifts contributes a product
with exponents $\partial a$, and the boundary rows evaluate to one.
Thus this is evaluation on $M_X$ of the saved words. For perfect
$X$ take $Y=U$ first. The source lifts into the cover. The lifts
$(0,x)$ in $P$ differ from those in $U$ by central elements and
therefore give the same cycle map. The resulting identification with
the Griess kernel at 654–688 uses the very same word. A relabelling
of $X$ permutes both letters and pair coordinates. This explains
why the map, including its sign, agrees with [16 §2](../T16.md),
[13, review §§1–2](../T13/Review.md) and
[12, universal maps §§1–2](../T12/Universal.md).

The induced $\lambda_p:U\to Y$ has image $Y'$, since commutators
of lifts generate it, and $\lambda_p(M_X)=Y'\cap\ker p$. For
perfect $X$, $U$ is perfect, so central displacement gives uniqueness
over $X$. For perfect $Y$ the kernel map is onto $\ker p$ and induces
$m\ker(\lambda_p|_{M_X})\mapsto\lambda_p(m)$. This is exactly the
map in lines 696–709. The unrestricted target in lines 693–695 need
only be used at finite targets. Even with arbitrary central kernel
the subgroup generated by commutators of lifts is bounded by $|U|$.
One need not define a map from the whole residue group $P$ to $Y$.

* **GH74/GLS/Stage2/Signalizer/Ivk8P4S55L2Cover 31–88** uses
  $X=K/Z(K)\simeq\mathrm{PSL}_2(5)$. The kernel bound is two by
  [Section 16](../T16/section.tex#L9-L39) and the map above.
  Evenness forces equality. The subsequent identification of $K$
  with $\mathrm{SL}_2(5)$ uses the perfect double cover comparison.
* **LA/RankFourTheoremC/PPointFrobenius/Point/SchurBound 16–61**
  composes the quotient by $Z(L)$ with the given line identification
  at $q=p^n\ge25$. The multiplier has order $\gcd(2,q-1)$, so
  $|Z(L)|\le2$. Neither application needs homology with a varying
  nontrivial coefficient action.
* In **QT/Vol2/Ch11C113b 193–271**, $L/U\to L/O_2(L)$ is a
  perfect central extension under the additional quasisimplicity
  hypothesis. Compose the preceding multiplier epimorphism with
  the inverse of the inclusion-induced identification
  $O_2(L)/U\simeq\ker(L/U\to L/O_2(L))$. This gives precisely the
  surjection needed next to the block index.
* **LA/QuasithinUnique/Constrained/Lin2/In2411Cover 13, 18–21,
  50–68** opens the homology namespace. The actual input bounds
  an elementary abelian central kernel of a perfect cover of
  $M_{22}$ by two. **LA/QuasithinUnique/Ch1/M22CoverMain 228–269**
  gives the separate finite argument. Equivalently the
  [cyclic multiplier of order twelve](../T16/section.tex#L190-L199)
  has elementary abelian 2-quotients
  of order at most two. Its order alone would not suffice for that
  deduction.
