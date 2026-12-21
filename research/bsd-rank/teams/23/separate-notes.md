# Separated references on the arithmetic words

These are working notes for `teams/23/separate.tex`. The problem is the order of the two reference choices in R 54308–55209. The issue persists in a direct arithmetic interpretation over PA, even if every observation on an individual finite word is available.

## Which positions can be copied

For a blank position \(X\), write \(Z_{ab}\) for the orthogonal relation on its powers. The label supplied by the second choice is \(U_a\), with \(U_a^tU_b=Z_{ab}\). When an observation on the active occurrence has the form \(U_a Y_{ax}\), the blank in \(U_a\) must be the blank used by \(Y_{ax}\). In a product of several observations the *positions* \(a\) can be different, each with the same separately chosen summand. They are not copies of a freely resampled value within one observation.

A useful check is the example in b23:mincidence. Let \(b,u_1,u_2\) be independent uniform signs. Two observations \(b u_i\) sharing \(b\) have product \(u_1u_2\). Giving them different signs \(b_1,b_2\) preserves their individual laws and the unconditional product law. The product is no longer the designated edge \(u_1u_2\). Its conditional mean given \(u_1,u_2\) is zero. This prevents proving the mixed reading from the mass of the selected rectangle alone.

The neutral orientation comparison itself needs a common reference for all ordered test types. It gives actual separate tests that enter the measured phase. The active relation \(Z\) is built using the old degree comparisons on that phase. A single block sum at the raw starting point would therefore need an earlier construction of \(Z\), or a separate argument making the first choice independent. I used the order

1. Select the neutral reference on whole frames and keep both orientations.
2. Form the ordinary active words, their original degrees and the clear blank preimages on this system.
3. At each old outer index \(a\), create the additional neutral spectator and select the new reference before the horizontal displacement \(j\). Include the whole array of requests indexed by \(j\) in the source.
4. Keep one later reference on the product word. On lifting its operands at the earlier index \(h\), compute the earlier tensor by rectangles over one earlier \(B_h\).

A rectangular tensor at a single selection is obtained in \(PQB\) by intersecting \(X\otimes Q\) with \(P\otimes Y\). Using \(PQBB\) for this operation loses the incidence that gave the label. The additional tensor positions in step 4 are the distinct occurrences of the old factors.

## The numerical list problem

An initial temptation was to say that all the available cuts in a selected arithmetic family admit number codes. In the class model a selected cut may be supplied by a table, and a list of all tables does not follow from arithmetic comprehension. I instead retained a smaller ambient system.

On every parent \(P\) number the finite records from the old numerical sources. Include the given input families with number arguments, the relation operations and an optimization on the whole parent. At a numerical source choose the latter at an interior strike by successive middle quarters of the call, and take a numerical near winner. The strike may vary with the source. Every fixed finite prefix of the choices stabilizes on a large set, and its secant gap at depth \(k\) is at most \(2^{-k}\) times the rank bound on that parent. Hence the limit optimizer is unique. At the first selection this makes it constant selected by b01:sconstant. A term returning just an intersection need not recover degree. Evaluate the penalty envelope on the output after the fixed sequence of limits. Keep the records of finite degree satisfying the prescribed membership tests.

Write \(\mathcal D(P)\) for this numbered list and \(\mathcal C(P)\) for its arithmetic rank closure. For \(d(X)>-\infty\) in the closure, a numbered \(V\) with \(\Delta(V,X)<p^{-2}\) suffices to find a better approximant. The objective
\[
             d(T)-p\Delta(T,V)
\]
is a tilted call with charge \(2p\) and strike \(p\), up to its constant. Perturb the strike by less than \(1/(p(1+|P|))\). The numbered optimizer \(Y\) has \(d(Y)\ge d(X)-4/p\) and \(p\Delta(X,Y)\le H-d(X)+4/p\), where \(H\) is the unpenalized upper bound at zero. Upper semicontinuity then gives degree convergence. For nested cuts recovery of the meet and join follows by adding their degrees and using the two upper bounds.

### Why extremal cuts also stay in the closure

For \(A\le B\), put \(Y=(X\cap B)+A\) and \(e=|X:B|+|A:X|\). The two elementary inequalities give
\[
 d(X)-d(Y)\le d(X+B)-d(B)+d(X\cap A)-d(A)
              \le u e+C_{P/B}(u)+P_A(-u).
\]
The two tails control different parts of the repair. The quotient may have a positive slope tail and the lower endpoint may have a negative one. Both are needed. The rank term \( -m e\) is a tilt with two nonnegative reference charges. If \(m>2u+L\), the remaining reward of Lipschitz constant \(L\) is absorbed. The full constrained supremum is thus an infimum of number suprema over \(\mathcal D(P)\).

At a strike \(s\), use a feasible cut \(Y\) with deficit \(h^2\) at \(s-h\). Comparing the meet at \(s\) and the join at \(s-h\) with the greatest optimizer \(V\) gives \(|V:Y|\le h\). The other direction follows from the secant on \(s-2h,s-h\). Reversing gives the least optimizer. This works even at an atom. A proof only comparing scalar supremum values at the desired strike would not recover either cut.

A threshold example explains a later distinction. The calls \(H_e(t)=\max(0,-t-e)\) converge uniformly to \(H_0\) as \(e\downarrow0\). At \(t=0\) the greatest optimizer has rank zero for every \(e>0\), and rank one in the limit. The extremal cut in the fixed class is available by one-sided secants. An effective computation on a sequence with a varying number of dependent steps needs more information at a jump.

## Moving intervals and the number of filters

A common wrong reduction is to solve one charged optimization by a new arithmetic comprehension using exact predicates on the previous answers, then repeat this a variable number of times. A procedure with arbitrary internal length must instead have a fixed evaluation predicate. This motivated b23:dcalc.

The local operation is assembled first. On disjoint components \(v\), let \(M_v\) be one target of duration \(b_v\). Its full preimage between the combined lower shift and \(P\) gives \(P'\). Bundle presentations of local relations are useful here. To take the meet use the kernel of the difference of the two presenting injections on the direct sum of their domains. To project use the domain modulo the generic kernel, retaining the resulting inclusion. Saturating that image in the target could erase a torsion quotient. These are operations on the generated category, so \(P'\) can be constructed there. The changed degree on a generic \(X\) is
\[
 d_{P'}(X)=d_P(X)+\sum_v n_v(\ell([X]_v\cap M_v)-b_v|X|).
\]
Local length completions are harmless since the uniform error is bounded by the sum of the weighted local distances. The strike in the modified form is \(s-\sum_v n_v b_v\). Independent charges at the same place cannot be inserted as disjoint components. The application uses the one preimage made from the shifted flag or product rectangles.

The upper procedure for a moving interval uses \(U_m=\sup_X(J_s(X)-m e(X))\), over the numbered list, with \(J_s=d+f_s\). It needs only rank names for the endpoints used as references. The lower procedure initially seemed to require a degree name for every clamped trial. The two supermodular inequalities instead give
\[
 d(X)+d(A)+d(B)-D_p(X+B)-D_p(X\cap A)+f_s((X\cap B)+A)
 \ \le H(s),
\]
where \(D_p(Z)=\sup_T(d(T)-p\Delta(T,Z))\). Both upper tables at numerical arguments are fixed before any new choices. At a rank name the error in \(D_p\) is bounded by \(p\) times the rank error, and there are corresponding weighted bounds on \(U_m\). At fixed \(p\) approximate a true optimum by numerical \(X\) in rank and degree. The two upper terms tend to \(D_p(B)\) and \(D_p(A)\). Only after this step send \(p\) to infinity. The lower expression now increases in supremum to \(H(s)\). Thus a search over finite rational enclosures provides arbitrarily good feasible competitors. The two endpoint degree names are the only moving degree inputs.

For a common continuity strike on a finite list of calls use their sum. In the middle-quarter step at depth \(k\) evaluate the two child secant gaps within \(2^{-k-4}\) and choose by the rational outputs, using the same deterministic precision each time. Exact equality of two new real names would introduce an extra predicate. With the approximate comparison the gap is bounded by \(2^{-k}(e_0+k/4)\). At the limiting strike \(s\), a feasible competitor of deficit \(\epsilon\) has distance at most \(2\omega_h+4\epsilon/h\) from the optimizer, for \(\omega_h=(H(s+h)+H(s-h)-2H(s))/h\). This gives a terminating accuracy search. The degree follows by subtracting the realized reward from the value. At a jump one can instead use a known extremal rank. Numerical requests for each such output can be evaluated by a finite record pointing to earlier requests. Totality, Cauchy bounds, feasibility and degree can all be expressed using number quantifiers on the same initial tables.

### Supplying the next degree names

A strict map has \(d(\ker f)+d(\operatorname{im}_{\rm sat} f)=d(\mathrm{source})\). For either term the penalties yield decreasing upper bounds. Subtracting the other upper bound from the known total recovers a lower bound. The same calculation applies to an integral complementary splitting. On a tensor of intervals \(B_i/A_i\), the upper degree is \(\sum_i d(B_i)\prod_{j\ne i}|B_j|\). The degree difference with the lower rectangle sum is \(\sum_i (d(B_i)-d(A_i))\prod_{j\ne i}(|B_j|-|A_j|)\). The formulas include zero-rank factors.

A meet and join without an excess test do not have this known total. Take \(d(X)=\dim(X\cap F)\) on a two-dimensional space over the field of order two, \(F\) a line. If \(A,B\) are the other two lines, then \(d(A)+d(B)=0\), while \(d(A+B)+d(A\cap B)=1\). This is included as a guard in the finite tests (`teams/23/separate-check.py`).

## Marked letters and the two signs

The compact ranges may be chosen after reading a reference. Use numerical labels \(r'b/|b|\), where \(r'\) is positive rational and \(b\) a nonzero integral vector. At \(s=r u\) round the four entries of \(m u\) separately with ties toward zero. The unit error is at most \(2/m\). Every signed coordinate permutation commutes with this rounding, so it respects both basis-unit multiplications, either complex component, stabilizers and repeated names. The positions \(s_o=1\) are preserved exactly. At fixed \(N\) divide all these labels by \(N\) after the rounding. Their frequencies are multiplied by \(1/N^2\).

This supplies rank names on the old parents. Degrees still need the profile translation and recovery theorems. A vanishing rank alone could carry a negative degree bounded away from zero, as for mass \(1/n\) at slope \(-n\). The two components also matter. A disconnected occurrence can be carried from a connected one by \(j\), and two identical occurrences can be carried at once. A product with different components uses the actual tensors and the common unit action on the final product. The real right-linear query formula is used only on the connected labels.

The two signed expressions in R (11.23) can use the common scalar matrices b12:xpair. In affine notation on \(y^2=x^3+ax+b\) the two abscissa numerators are \(C\mp2Y_1Y_2\), with \(C=(X_1X_2+a)(X_1+X_2)+2b\). Their product is \((X_1-X_2)^2((X_1X_2-a)^2-4b(X_1+X_2))\). The two actual matrices use the homogeneous products, so the diagonal and torsion cases introduce no division by the abscissa difference. I used b12:xmaps and b12:xrow for the global fiber and local splitting assertions. The auxiliary curve \(M\) also uses the Gaussian coordinate change \(X\mapsto-X,\ Y\mapsto iY\). Its old section identities and grid recovery precede the link back to \(E\).

In the exchange test the three arrows \(s,g,t\) with the last read backwards give \(-2\operatorname{Re}(\bar t g s)\). The reverse gives \(-2\operatorname{Re}(\bar s\,\bar g\,t)\). The first comparison is made on actual separate neutral tests from the angular choice. Later angular arguments are on the same test graphs and products. The scalar field and denominator of a finite section list are fixed before the scale \(K\) of the ordinary matrix bounds. At a divisor of a cleared denominator the saturated graph and its actual local comparison must be retained.

## Integration

The main exit is b23:djoint with the incoming numerical and analytic assumptions stated there. The route uses b24:sactual before the selected comparison and b29m:main only after the termwise second choice. The ordered application of b29m:mixed gives the original axis data. Neither the scalar upper bound on an arbitrary new centered operation nor the later point extraction is proved by this fragment. The class construction may be used independently of the later elliptic applications.
