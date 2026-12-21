# Research notes on W and simultaneous point extraction

The argument (`teams/23/extraction.tex`) concerns the last step of the route in [w-status.md](../29/w-status.md). My main concern was that the desired number of points can be nonstandard. On each axis a good cut exists. Even a proof of that fact with uniform constants does not automatically give an arithmetic table of such cuts. The proposed system has joint numerical presentations of the ambient words. That distinction led to the product test below.

## One generic reference on the whole product

For one of the possible centered words let \(J\) be the kernel of the two packet multipliers at the candidate. For a subcut \(X\) put \(e(X,J)=|X|-|X\cap J|\). Write

\[
 F(D,J;t,p)=\sup_X \{d(X)+t|X|-p e(X,J)\},\qquad U(D)=\sup_X d(X).
\]

The index set of prospective words, widths and candidates is a numerical list. The reference is formed by a kernel operation on each existing word. In particular one can ask for this pressure before knowing which candidate will arise from the lower prefix.

At first I considered maximizing with one charge for each of the \(a\) cylindrical packet references on the tensor. That would require joint tilted comparisons for a variable number of references. It is unnecessary. On a rectangle \(X=\bigotimes X_i\) the single tensor kernel \(J=\bigotimes J_i\) loses at most \(\sum_i e(X_i,J_i)\prod_{k\ne i}|X_k|\), since the tensor of intersections is in the intersection. Using degree on rectangles gives

\[
 F(D,J;at,p)\ \ge\ at\prod_i \frac{(F_i-U_i)_+}{t}.
\]

The subtraction of \(U_i\) is important if the approximating input objects are only neutral in the limit. Prove the inequality on the input objects by maximizing on an arbitrary common finite truncation of the numbered trial lists. At every truncation all choices are bounded. Taking the supremum over truncations uses arithmetic induction to find one common truncation witnessing any given positive slack, starting from the individual numerical suprema. The inequality now passes through the specified transforms. The only product operation used on the chosen cuts occurs before this passage.

On neutral objects take \(t=32\beta L\) and \(p=13\beta L/\zeta\), with \(L=RN\). A good entry gives \(F_i/(tm_i)\ge17\kappa/32\). An enclosure to \(\kappa/128\) and comparison at \(66\kappa/128\) retain a number above \(65\kappa/128\). Thus a product witness has rank fraction greater than \((\kappa/2)^a\), slope greater than \(-32\beta aL\), and packet loss less than \(1/104\). This may choose different numerical labels from the original detector. Only the prescribed point test matters. All candidate packet maps are on the common list.

This calculation would be invalid if each axis had been measured under its own new selection of a reference. In the common category the product is made by intersecting the cylinders with the **same** reference on the shared extra position. The pressure and all the line actions must be on that product. This is the placement requirement in b25:wonelist (`teams/25/wcomparison.tex`).

## Where the rank is spent

Let \(K_0\) and \(K_1\) be the kernels on the witness of the varying column and of its composite with the pencil row. In the exact mixed diagram the intersection with the packet lies in \(K_1\) and meets \(K_0\) trivially. Hence the sum of the bottom and top rank losses is at most the single missed fraction. On writing \(b\) for total rank and \(b_0,b_2\) for those losses, the coefficient of \(H_w\) divided by \(b\) is at least

\[
  2/3-(21+2/3)/104=11/24.
\]

The individual loss \(1/104\) would fail the earlier hypothesis requiring \(1/128\) on each of the two pieces. One must use the displayed inequality or redo the constants. The rank and slope losses have different units. The aggregate split error \(3\varepsilon_*\) is bounded by \(3A_* b/64\) using the rank of the whole cut. There is no lower bound on the rank of each piece, and generally none on the slope of its intersection with a packet.

The exactness used for \(M^{-1}\) on the image is bundle exactness of a generating pair, preserved by the mixed extension. The varying column \(f\) is a pure multiplier at the moving ordinary scale. It is a different arrow. One divides a scalar and a power of a section in the generic jet algebra to check the implication. No integral estimate for their inverses is needed. Conversely, a zero upper budget on a pair of rank-exact maps gives no such bound on the inverse of \(M\), as the explicit example b29r:obstruction (`teams/29/realization.tex`) illustrates.

## Fixing every row in advance

Take \(H_{\max}\) over all rational candidate tuples, with repetitions, before choosing the terminal widths. This is where a purported rejection radius needs to be adequate. I checked the arithmetic draft's base-four radius directly. The shorter relation theorem of team 02 (`teams/02/proof.tex`) gives an independent alternative. One cannot infer independence for a smaller arbitrary radius just because its test is primitive recursive. A singleton torsion point illustrates the problem if the radius lies below its order. For an arbitrary prescribed test, take the maximum of its radius and the short bounds before applying the width formula.

For \(Y\) as in the width choice, a simultaneous overestimate of the row applications is all integer rows with squared length in \((9Y,16Y]\). The normalizing multiple \(k\) is the greatest with \(k^2\sum v_i^2\le16Y\), found through \(4Y\). None of \(k,w\) depends on the chosen widths. The three signed lower forms have residual of rank at most \(2a\) on the formal \(2a\) coordinates. Their marker trace is at most \((2a+1)N\). Dividing each positive square into \(1+\lceil(2a+1)N/\delta_s\rceil\) parts gives an explicit number of pencil columns. The cost of their sum is charged only at the target copies. A nonsquare rational coefficient can be implemented by two powered sections on a divided row.

The row substitutions on the original linked marks also have to be bounded. The common lower frame bound in b11f:axis (`teams/11/placement.tex`) is given before the desired terminal mesh. At dimension \(4a\), b24:align (`teams/24/proof.tex`) then bounds the row norms and the common denominator \(4M'\) from the prescribed entry error and the compact parameter range. Including the integer coefficient rows up to this bound and using fresh positions for the copies handles that separate part of the order of choices. Pair sums are converted to off-diagonal Gram entries by subtracting both singletons and halving. Raw readings to half the specified entry error suffice.

## Four corners on the unrestricted positions

The exact proof in b25:wevaluation (`teams/25/wreturn.tex`) obtains constant rank and linear positive degree using arbitrarily long signed progressions. The full arithmetic action allows this. To make explicit which extra tests suffice for the terminal column, I used the two diagonal bounds \(-sI\preceq X\preceq sI\). One has an injection into at most \(2^k\) copies of the lower diagonal and a cover by at most \(2^k\) copies of the upper diagonal. Their semistability gives \(|p(X)|\le 4k2^k s\), for \(p=-d\). For two signed square steps on an \(M\)-by-\(M\) rectangle, the alternating sum at the outer corners is \(M^2\) times the unit mixed difference. The corner norms grow at most linearly in \(M\), giving the needed bound of order \(1/M\). Testing every earlier step against each later one and summing gives the explicit accuracy in b23:xcorners. A length-one difference comparison alone would leave the mixed term uncontrolled.

The finite variant then bounds the evaluation of \((x-\widehat x)^2\) by the weighted sum of same-axis differences and the errors of a finite list of positive square tests. The two further squares \(((x-\widehat x)\pm\lambda(x+\widehat x))^2\) control the difference of the two squared lengths. None of their individual old-to-fresh cross-axis coefficients needs measurement against a target. A single column gives the slope estimate with the error budget in b23:xdiagonal. This local finite calculation requires exact pencil triples and the stated diagonal input. The earlier detector and return still use the full arithmetic action.

## What is bounded and what remains arithmetic

* Given the initial numerical constants, the first factorial prime, comparison primes, polynomial, root field, obstruction primes, all widths, rows, powered-pair requests, rank tolerances and substituted rows above use bounded searches and primitive recursion. Arity and all exponents may be nonstandard numbers.
* The two finite strike lists in the propagation and alignment argument can be demanded at once. For the alignment quantile, first cross \(3\kappa_j/2\) on rank enclosures with error at most \(\kappa/8\). This preserves the chosen lower rank and spends at most twice the old bound on earlier ranks. The denominator \(D_0\) has room for this factor. There is no reliance on finding an atom-free plateau of a particular length.
* At fixed outer parameters the square ordinary index can run through a common divisibility progression with ratio tending to the required scale. Basis distortions and dimension log factors enter at this step. They affect how far along that progression one goes. They do not enter the initial relation coefficient, which is uniform in the integral sum row.
* The seed gives one success at a specified precision. It does not put a bound on the witness at the **least** successful index. The descending-list proof in b27r:index (`teams/27/realization.tex`) suffices for existence. Similarly, the arithmetic limit construction of a transform or extremal prefix is not a bounded computation from a finite scalar table. It is performed using the supplied number predicates and their induction principles.
* At the end one may discard every choice and simply search the finite rational candidate list to power \(a\) with the actual point predicate. Nonemptiness has already been proved. If that search was justified in an extension with extra bounds, reflect just the existential number formula at \(E,a\). The original witness for \(\mathsf V\) is in the bottom model.

A finite record for b27x:joint (`teams/27/extension.tex`) is a separate input. For example, a subpiece of rank \(\epsilon^2\) and slope \(1/\epsilon\) has excess \(\epsilon\) at strike zero. An additive call allowance of that size is compatible with this subpiece for arbitrarily small positive \(\epsilon\). It cannot be used as a small maximum slope error. The direct PA argument avoids this conversion and any commitment to one finite scale at which all exact selected identities would hold.
