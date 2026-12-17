# Clamping to localized Maxwell states

17 December 2026 UTC. Independent mathematical check of the replacement for the Maxwell paragraph in §15, with the label order and a finite carry calculation. I contributed the comparison using $S^{-1}U$ directly on the capped input. This report tests the new argument subject to the earlier finite control, grading, group action, marker and pad constructions. It does not extend to a formal verification of those inputs or of the entire proposal.

## CL-01. Inputs and scope

| Item | SHA-256 |
|---|---|
| [Proposed S](../../isigma1/schanuel-isigma1.tex#L9303-L9420), line references below | `65de1535b2516f7de44c7e2b4fa46ebc923881169331d4c3bca2d01c6b3498e3` |
| [Adelic comparison A](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L9427-L9649) | `d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c` |
| §15 replacement `maxwell.tex` M, 135 lines beginning “Lengths and rotation on copies” | `5cd11cce33f14a24f666105d89fbc1916d9509c4789be19b0b19b66071380b9b` |
| [Earlier scope check](../cross/maxwell.md) including the alternative SI-X9 | `764cc2f3b8ea9ce5f6b286213a5d956bc147b5adc452dda4dc689d14dea1f4c9` |

This addresses S-04 and the Maxwell uses in S-05 of the [checklist](../../isigma1/CHECKS.md#L39-L40). At S 9403–09 the determinant proof of an exact defect by subtraction requires localized inputs. A 9505–24 and 9607–29 have that hypothesis. At arbitrary points in the completion, defect is given by a supremum of continuous finite tests. M 1–27 correctly separates the identity on localized states from the upper bound on the full Maxwell locus. The upper bound gives the required orbital estimates. The longer proof of the full equality from SI-X9 is unnecessary under this restriction.

## CL-02. Cost of a sparse change

M 29–52 uses the cap implications at S 8529–50 and the positive flows at S 8474–93. Let $V$ be the dyadic abelian label group, $Z$ a fresh copy, $\pi v=v+\Delta(v)$ any permutation of $V$. On $V\times Z$ apply
$$
 J(v,z)=(v,z+\Delta(v)),\quad
 L(v,z)=(v+z,z),\quad
 C(w,z')=(w,z'-\Delta(w-z')) .
$$
For fixed $w$ the last map on the second coordinate is $w-\pi(w-z')$. Thus it is invertible. Lower control fixes $J,C$ at the cold endpoint. After heating $Z$ by $T=u-l$, either has displacement at most $2T\sqrt{H(\Delta)}$. Indeed the two positive flows start together and either $Z$ reading determines the other given the change, with change entropy $H(\Delta)$ under the uniform law in both cases. In the second case $w-z'$ is uniform. Upper control fixes $L$ at the hot endpoint. Since $CLJ(v,z)=(\pi(v)+z,z)=L(\pi\times1)(v,z)$, the triangle inequality gives $4T\sqrt{H(\Delta)}$ for $\pi$ on the original state by isometric inclusion and removal of the unchanged fresh factor. All these estimates are in birth-one units. Later birth divides the entropy by its replica level. Neither the cardinality of the whole group nor the length of a word implementing a lower control multiplies the error.

## CL-03. Which shear to compare

For arbitrary pad states $x,y$ on $m$ real wires and $h=3i\log2$ with $i\ge1$, take canonical restrictions of the pair $(g_h y,x)$ to $[-n,n)$, $n>4i$, with common exterior anchors. Call their product $p$. It is capped on this band in its own groups. Use
$$
 M_0=2^{2n},\quad A_0=2^{n+i},\quad B_0=2^{n+2i},\qquad
 X=A_0 P+R,\qquad 0\le R<A_0
$$
on each wire. Low $L_0$ subtracts $R$ from $Y\bmod B_0$ without changing the quotient by $B_0$. High $H_0$ subtracts $A_0P$ modulo $M_0$. Retain $X$ in both. For the full shear $S(Y,X)=(Y-X,X)$ and $U=H_0 L_0$, elementary division with remainder gives
$$
 (S^{-1}U)(Y,X)=
 (Y+B_0\,\mathbf1_{Y\bmod B_0<R},X)\pmod {M_0}.
$$
Under uniform independent labels the event has probability exactly $(A_0-1)/(2B_0)$, bounded by $2^{-i}$. Subadditivity and monotonicity of binary entropy on $[0,1/2]$ bound the entire change entropy by $m H_2(2^{-i})$. CL-02 applies to **the original product**. One does not need the image under the low gate to be capped.

The operations need not commute. For $i=1,n=5,X=65,Y=0$, the moduli are $1024,64,128$ respectively. Low first gives $127-64=63$. High first gives $960-1=959$. The true $Y-X$ is $959\bmod1024$, and $63-959\equiv128\pmod{1024}$, in agreement with the formula. M 65–74 uses the correct order.

For $d(L_0 p,p)$ approximate only the first state by its shifted radius-$i$ core with product tails. The shift is literal on digit presentations. The low $n+2i$ digits are cold. On this comparison state the low gate fixes the product by lower control from the original capped second state. For $d(H_0p,p)$ approximate only the second state by its radius-$i$ core. Digits at and above $i$ are then hot and supply the translation $-A_0P$ into the original capped first state by upper control. Both gates act isometrically. Writing $\epsilon_i(w)=d(\rho_i w,w)$ in the ambient pad, one gets
$$
 d(Sp,p)\le
 4T\sqrt{mH_2(2^{-i})}+2\epsilon_i(x)+2\epsilon_i(y)=E_i(x,y).
$$
Here $d(Up,p)\le d(L_0p,p)+d(H_0p,p)$ by applying $H_0$ to both comparison points in the first term. The shifted radius-$i$ core is supported in $[2i,4i)$, so both approximating presentations fit in every chosen band. The contraction of direct restriction bounds these errors uniformly in $n$. This uses S 9013–27 and 9063–89. No whole-group cap for a core enlarged by product tails, or functoriality of nested restrictions, enters the proof.

## CL-04. From the shear to density

The grade in coordinates $(Y-X,X)$ has lower component the quotient by the diagonal and higher component the kernel, identified by $X\mapsto(X,X)$. It is contracting and fixes the product split in these coordinates. CL-03 therefore puts its value on the sheared pair within $E_i$ of the original split pair, componentwise. First pass on the finite restrictions at fixed $i$ to the pad comparison, using S 9234–66 and A 9491–95. The bound is independent of $n$. Then let $i$ increase. For the second stop interchange $x,y$ and apply the isometry $g_{-h}$ simultaneously on both inputs and both grades. The lower output on $(x,g_{-h}y)$ is within $E_i(x,y)$ of $x$.

Call the outputs of the unnormalized comparator $L_*,H_*$. On the required format choose a localized Maxwell marker $y$ from S 9303–78 and products. For arbitrary Maxwell $a$, set
$$
 b_i=L_*\big(H_*(g_h y,a),g_{-h}y\big).
$$
Contraction in the first input of the last comparison gives $d(b_i,a)\le 2E_i(a,y)$. The first stop supplies a high tail. Both inputs of the second comparison now have high tails. They pass to its lower output, which also inherits the low tail of the second stop, as required by A 9427–9503. Thus $b_i$ is localized for each fixed $i$. Simultaneous mixing of any number of copies on both slots commutes with the quotient and diagonal maps and induces that mixing on their grades. By tensorization $b_i$ is Maxwell. This reasoning requires neither simultaneous invariance under mixing *different* states, nor preservation of caps for the enlarged core used in a comparison.

## CL-05. Limits, current cuts, and the inequality direction

The argument admits finite tests in the sense of S 4689–4789 and 9063–89. For fixed precision on a fixed finite defect test, choose a tolerance in the inputs by its finite modulus. Accuracy of a named point in the current completion is witnessed by prescribed localized approximants there. Thus both core errors can be made that small by contraction against the approximants and their own explicit exponential tails. For a named joint list use its common approximants and the largest dimension and width bounds. For example $H_2(p)\le3\sqrt p$ for $0<p\le1/2$ follows from $p\log(1/p)\le(2/e)\sqrt p$ and $-(1-p)\log(1-p)\le p$. It gives an elementary sufficient $i$ even at internal size. With this $i$ fixed, finite restrictions on sufficiently large bands witness the comparison, then the clamped outputs have individual localization data. No choice of a new projection or compactness extraction for each successive $i$ occurs. This uses the named-list convention. A bare assertion that every point of an arbitrary external family has some modulus, or that an old modulus still belongs to a smaller cut, would not suffice.

One can obtain a common radius directly on the table, without selecting a list of individual localization rates. Include the canonical restrictions and their distances to the designated inputs. Write $e_n(x)=d(\rho_n x,x)$. For $n\ge i$ one has
$$
 e_n(x)\le d(\rho_n x,\rho_n(\rho_i x))+e_i(x)\le 2e_i(x).
$$
Indeed $\rho_n$ fixes the radius-$i$ presentation extended by product tails in the ambient space. This is the nesting in the easy direction. Given a positive target $\delta$ in the current test, every row has some $i$ in the current cut with $e_i<\delta/8$. Test on a common rational mesh of error below $\delta/16$ for a value below $\delta/4$, so any accepted hit has $e_i<\delta/2$. By S 709–27 the internal list of rows has a common upper bound for such hits in the cut. Any larger radius there works for every row, including any increase for the explicit entropy tolerance. This argument only requires direct band tests on the prepared list.

For localized $b_i$, orthogonally rotate the quotient row $(e^t,-e^v)$ on $b_i\otimes b_i$ to $(\sigma,0)$, where $\sigma^2=e^{2t}+e^{2v}$. The sign in S 8995–9002 and 9196–9202 gives
$$
 D(g_t b_i,g_v b_i)=\ell(g_t b_i)-\ell(g_{\log\sigma} b_i)=mT\log(\sigma/e^t).
$$
The localized tails permit the same exterior reference in both lengths. Each fixed continuous finite defect test on $a$ is bounded above by this common number by CL-04. Hence the supremum is bounded above as well. This direction is exactly what lower semicontinuity gives. The proof does not assign separate lengths to arbitrary Maxwell points or imply a lower bound by the same number. The normalized comparator on two identical copies rescales the quotient by $1/\sqrt 2$ and the kernel by $\sqrt 2$. In CL-04 the unnormalized operation is essential.

## CL-06. Orbital consequences and revised text

For $z\ne0$ scale the source by $|z|$. The ordinary shear comparison at S 8975–90 gives a squared displacement at most $2T D(a,g_{\log|z|}a)$, hence at most $mT^2\log(1+|z|^2)$. A phase or sign fixes the input. For $z=2\sinh t$ the singular values are $e^t,e^{-t}$ and the two orthogonal or unitary factors fix the pair, which bounds the single-copy displacement under $g_t$ since squared product distances add. Near $t=0$ the bound on the squared distance is at most $4mT^2\sinh^2 t$. At large $|t|$ it is $O(mT^2|t|)$. The same calculation on a finite list of singular values yields the claimed local orbit bound for mixing identical copies.

I reread the revised M (`f60c350b1a0f34e33d7518fafbd9da7f5a23f0accf0da7de57fa32d10c1623ec`) as incorporated at lines 9423–9557 of `schanuel-isigma1.tex` (`b4a298c3d1ea99ac4a00b6f68ae15c29a1b587456d28c9746b510e8f750c5a23`). It specifies $\rho_i$, the shifted core and both errors in CL-03 explicitly. No remaining local mathematical objection to this replacement within the stated scope. [The amendment checks](amendments.md) cover the consuming statements and other changes.

