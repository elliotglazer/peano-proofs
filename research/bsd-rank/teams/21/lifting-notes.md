# Research notes on finite lifting for the determinant

The strongest new result is the marked calculation at 243. In the notation of MI 53.11 I obtain

\[
 d=h+b,\qquad J=d+2
\]

for the needed order exponent. The printed \(d+3\max(d,2)\) is sufficient too. My change is an alternative proof with fewer digits. Its arithmetic uses the same finite group and chart inputs as the original. It also gives a direct way to pass to the joint algebra if the geometric identification of an existing order on a lower modular coordinate is inconvenient. I did not change the assembled volumes.

## How the two old errors affect the argument

The old MI 6.1 at lines 3001–3004 of the v4 pin treats generic equivariance like an integral model map. That would invalidate a proof using the spectral projectors as endomorphisms of a chosen order. Even the generic inclusion of one line need not be integral as a map from a separately prescribed model of that line. The two different orders on \(\mu_5\) in MI 34994–35018 are an example. The new qualification at MI 3001–3015 is essential.

I separated three uses of a generic map.

* The image of a stable generic subgroup receives its **closed** order. A quotient receives the **quotient** order by taking the invariant functions. A new order transported by a generic isomorphism can differ from an order already on that group. Neither the coordinate projectors nor multiplication by a new coefficient has to respect the old order.
* A morphism already integral on an ambient product passes to the indicated intervals by saturation. This applies to integer multiplication in the geometric tower, to scalar multiplication after the graph construction, and to ordinary projection on a graph product. It applies to the induced map from top to bottom in my shorter interval argument.
* For a map between prescribed models either use the inverse-evaluation test of MI 49.2 or prove extension in its stated category. One such proof is the sort by adjacent interchanges in MI 53.3 under MI 53.7. Another is the residual order rigidity for the second row of 81 in MI 37.1 and 37.3. Their hypotheses differ. A direct equation for 243 does not prove the rigidity assertion at 81.

I checked the inverse-evaluation argument over the **base**. For a source of size \(m\) the character evaluation matrix gives \(m E^{-1}\) integral. If a lifted residue matrix passes \(E A\equiv Y\) through \(P+v(m)\), the exact generic matrix differs from it by order \(P\). Equivariance places the exact entries in the base. This requires actual orders and their generic points. It cannot infer existence from approximately compatible multiplication tables. In lifting-precision.tex I extended the bound to a whole list of products, subgroups, quotients, relabelings and duals. Flattening to one interval per expression avoids summing losses over all steps of the filtration.

The old ML 49.6 at line 56422 in the v3 pin claimed that a cube vanished by the torsor equation. I get the following after the congruence on \(s\) and the lower bound \(3s\ge l\) when \(s<r\). Here \(r\) is the kernel minimum, \(l\) the quotient minimum, \(s\) the order of the proposed value of \(t\).

| \(r,l,s\) | \(3s\) | \(2r+s\) | order after dividing by \(\theta^l\) |
| --- | ---: | ---: | ---: |
| \(3,3,1\) | 3 | 7 | 0 |
| \(1,5,3\) | 9 | 5 | 0 |

In the second row \(s>r\). Using the \(s<r\) inequalities there would be erroneous. In both rows the coefficient \(\bar k\) of \(Y\) in \(t^3\) is nonzero. The split lift and the transport give trivial special \(\sigma\). Only then does the direct identity \(\sigma-\sigma^{-1}=[\eta]\tau F\) force all augmentation cubes to vanish. Since \(Y\) survives, these statements contradict each other. MI 53.7 and ML 49.6 now make precisely this inference. The direct test alone is available on the eventual equal-pair products.

I wanted to know whether arithmetic or descent by itself would remove these two troublesome cases. It does not. The examples in lifting-counterexample.tex use \(g=1,\ \theta^{12}=3\), the generic sum of the trivial and cyclotomic lines, and \(q=i\theta^s\). Starting instead with \(q=\theta^s\) gives the right numerator orders but fails the Frobenius descent check. The chosen \(\phi\) fixes \(\theta\) and negates \(i\), so its cyclotomic sign is minus one. The factor \(i\) restores integrality of this transport. In both examples \(t=F_r(\theta^r a,qb)\), \(Y=\theta^l b\). The quotient error for adding two equal nonzero indices is \(\mp[3]_r(q)\) of order \(3l\). Its coefficients are integral. Thus the putative contradictory cube is genuinely present on a free rank-nine Hopf order. Its section pulls back \(t\) to \(i\theta^{-2}Y\). Both examples fail the direct equation and satisfy the tame involution and cyclic norm identities.

## Obtaining a shorter marked calculation

The relevant digit counts are different valuations. The chart field uses \(\nu(3)=12\), while the spectral coefficient ring has \(v_\varpi(3)=e\), possibly arbitrarily large. A coefficient order of length \(D\) has successive layers \(V\otimes k\) in increasing order of the subgroups \(\varpi^{D-j}H\). After scalar stabilization, the minima on the oriented kernel and quotient are nonincreasing along these layers. On a constant unequal block of length at most \(e\) the normalized wild action \(\sigma\) is the identity on the special group by MI 53.9. The first question was how much length one needs to contradict an unequal pair.

The argument in ML 49.11 and MI 53.10 takes two blocks of length \(e\). The reason for using two whole blocks is to have an isomorphism induced by \([3]\). But a single layer at each extreme already gives such an isomorphism if both minima agree. At length \(e+1\), split off the top layer, or cut at any change of the second minimum when the first one is constant. Both resulting blocks have length at most \(e\). On the special group \((\sigma-1)^2=0\), so the norm implies \([3]=0\). This conflicts with the map

\[
   X\longrightarrow X/X_e\longrightarrow X_1\longrightarrow X .
\]

The middle arrow is induced by ambient multiplication by three. Generically it is multiplication by the unit \(3/\varpi^e\) on the extreme layers. If just the kernel minimum agrees, restrict to matched prime-field lines there. Their coordinate pullback is a unit, so the special middle map is nonzero. The extreme arrows retain surjectivity and injectivity in the group sense. If just the quotient minimum agrees, use the corresponding quotient lines. At no point do we extend an arbitrary isomorphism between different pairs. Also the cut between the two \(\sigma\)-trivial blocks is separate from the quotient by \(X_e\).

There can be at most \(e\) layers having kernel minimum five. This covers both \((5,3)\) and \((5,1)\) together. The only other unequal pair is \((3,1)\), again in at most \(e\) layers. Thus the consecutive equal portion has length at least \(D-2e\). A test of sequences initially using only the constant first minimum admitted \((5,1)^e(3,1)^e\). My first diagnostic expected a unique boundary string and failed. The quotient version excludes that string. The count did not need this extra exclusion. The string \((5,3)^e(3,1)^e\) still meets both combinatorial tests. This says nothing about whether that string actually occurs on an order.

The second question was the precision needed on a column. Write \(x\) for one simultaneous scalar vector in the plus space of complex conjugation, \(q\) for its smallest coordinate order, \(C_u\) for the isomorphism from plus to minus furnished by the two residual off-diagonal units. For \(q<ed\),

\[
  L=R_J x\oplus R_J C_u x,\qquad
  L\simeq A_{eJ-q}^2,\qquad
  \operatorname{im}(L\to H_d)\simeq A_{ed-q}^2 .
\]

The printed argument keeps the same output length for every vector. Recovering the image inside \(H_d\) only requires \(ed-q\), which can be as small as one. This simultaneously fixes the worst case of the input loss \(q=ed-1\). The difference is exactly \(e(J-d)\), so two extra powers of three suffice. This argument uses a genuine subgroup of the free table at \(J\) and a later arbitrary reduction of that subgroup at uniformizer precision. It never divides an eigenvector to create a primitive eigenvector at a higher precision.

Only spanning on the plus side is needed. The witnesses can be \(E_+p_i x_j\) for an ambient basis. Their traces are simultaneous scalars by commutation of each \(s_g\) with \(E_+\). Even if the \(p_i\) are not order maps, the closed group \(L\) is stable. The generic sum of the resulting column images contains \(3^b H_d\). I take that stable subgroup of the sum. Taking the entire sum as \(H_h\) would be wrong. For example for \(T=\left(\begin{smallmatrix}0&1\\0&3\end{smallmatrix}\right)\) the operators \(T\) and \(3-T\) sum to \(3\), yet their total image contains a vector with first coordinate a unit.

## Recovering the dual identity

An attempted cancellation of \(F\) on the finite special order would be invalid. In the endomorphism ring of group maps the direct relation, norm and \(FT=T^{-1}F\) give \(F^2=[-3]\). The diagonal coproduct gives \(FV=[3]\), where \(V\) is the transpose of dual Frobenius. Therefore \(F(F+V)=0\), and multiplying once more gives \([3] (F+V)=0\). This last identity needs no cancellation. On \(\mu_3^2\) one can have the direct tests with \(F=0\) and invertible \(V\). Hence the defect is real on finite algebras.

In the actual marked construction the image of \([3]\) is already on the subgroup \(U\) supported on the new leaves. As soon as \(j\ge2\), the map \([3^j]\) onto the lower interval factors as \([3]\) after a map into \(U\). This kills the defect. On coordinate algebras the inclusion of the special intersection into \(U\) gives a surjection, and pullback from the lower interval along the full map is injective. They are enough. We do not assume the special intersection is the closure of a generic intersection. Transposing \(V=[-1]F\) after this step gives the same sign on the dual. This alternative consumes no additional layer at the required \(j=J\).

The sign itself depends on the Fricke normalization. On \(Y^3+Y=cX^2\) with \(c=\pm1\), the difference of the translates by \(b=-ic,-b\) gives \((-Y^3,iX^3)\) in \((Y,X)\) order. The returning substitution followed by cubing gives \((-Y^3,-iX^3)\). Thus the unnormalized sign is negative. The selected pullback satisfies \(A W_0=[\nu]\) with \(A\) the deck half-power and \(\nu=-\bar g\). The normalized sign is \(-\nu=\bar g\). All curves in one product use the actual twisted curve's final \(g\).

## Recovering a joint tangent and the determinant

Projecting a tangent calculation separately to scalar factors loses information. For example take the pairs \((a,b)\) modulo nine with \(a=b\bmod 3\). The map to dual numbers over \(\mathbb F_3\) given by \(a+\epsilon(b-a)/3\) is multiplicative and factors through neither coordinate. In lifting-determinant.tex I used the subring \(C_*\) of simultaneous scalar values, retaining the curve. Any polynomial killed there kills the plus witnesses, their minus translates and the scalar target. Hence there is a quotient map to the requested simultaneous trace algebra. The two-coordinate column over the subring is a stable subgroup of the product of the short columns, with inverses present by the explicit matrix-unit formula. A specialization to dual numbers is its quotient after taking two copies. This is an alternative to reconstructing every \(H_h\) and then using faithfulness. It also permits different ramification indices and different output exponents at separate levels.

I checked that the common deck generators are indeed in the trace algebra at the point where the dimension count is made. The simple root uses both \(t(F_q)\) and \(t(F_q\iota_q)\). Including a base target with trivial deck changes none of the choices because \(z=1\) is then the unique root of the chosen residue. The extra coordinate precision determined after the auxiliary choices does not feed back into \(n,m,h\). In contrast, computing \(b\) just on the augmentation is invalid even for the regular cyclic representation in MI 44.1.

The terminal determinant still requires a lift to the **full** final augmentation at all coefficient digits, including on the five-adic smaller images. A relation proved only after killing the coefficient prime would give coefficients in \((\ell,Y)\), which can have nonzero value even at \(Y=0\). Using the full characteristic polynomial gives lower coefficients already in \((Y)\). On the smaller image we can substitute the genuine common lifts \(f_i\), whose target values are zero. The basic length comparison then acts on the smaller image itself. The first-order result does not supply a signed transfer, an initial entry, or the two local intersection tests. Their placement in the determinant proof is recorded in lifting-review.md.
