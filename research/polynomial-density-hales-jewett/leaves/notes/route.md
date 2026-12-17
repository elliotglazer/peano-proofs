# Mathematical working note on the two steps

This note accompanies L2. The first full working proof is retained in [L1](../drafts/l1/split.tex) and [its continuation](../drafts/l1/amplify.tex).

## HL-N1. Why restriction must act on the laws too

Under the original stationary system the array itself has a sampling law given the entire environment. Adding the observations at zero probes makes this description insufficient by itself. For instance, independence of each proper subfamily can be lost on adjoining a common function. The safe point is a *comparison of conditional means*. Retain every restricted law, keep the zero-probe constraints whenever their slot is retained, and restrict all moved slots to the same string \(x\).

Take the residual of a test against this restricted join, with possibly extra observation fields specified by fixed roles. Approximate that residual **inside the restriction** first. Then take an opposing test of the enlarged join. Move only its entries on the indicated slots into the free reserve of the same colors in the same order. Its new copy belongs to the restricted join. Matching colors make the common exterior comparison applicable even though the residual has been kept in place. Approximation costs at most the product of the two relevant norms by Cauchy–Schwarz. This proves the desired identity. Reversing the order of subtraction and restriction would not establish vanishing against the original larger join.

At a new zero probe, retain \(m-1\) whole columns. First reveal the new zero restrictions of these columns separately, preserving their product given the previous data. To reveal the last zero restriction, project a test of it on the first \(m-1\) whole columns plus previous data. Its projection already uses just their new restrictions and the previous data by the preceding move. This handles common conditioning without a joint independence assumption on all \(m\) columns. For \(m=3\) the three signs \(U,V,UV\) show exactly where that stronger assumption would fail.

## HL-N2. A collision among parallel lines

Use the numerical list of perfect tuples **without** supposing the enlarged probe law diagonal. Applying diagonalization to each fixed enlarged law would require an unproved symmetry. The rank-one slice projection of a perfect tuple is sufficient for this list. Test its splitting by inclusion in the product space of its endpoints and vanishing of flattening minors.

Fix the witnesses to nonzero pairing before replacing a slot by \(n\) coordinates. Taking fresh detector cylinders on each line would destroy the \(K^{p p^n}\) bound, adding a factor of \(n\) to the entropy. For a maximal family without signed relations the real parts of rotations suffice. One rotation per cell is chosen on the whole space, because a rotation depending on the sample would spoil the unconditional mean of the product. The logarithm bound then follows by comparing the conditional means with the reciprocal cell masses.

Any remaining detected line is forced by maximality into a relation in which its exponent is a unit sign. A polynomial relation using a larger coefficient need not split the original function. Move all parallel terms together. For every other parallel term multiply both sides by the product giving it nonzero mean. Upon projection the parallel terms become nonzero scalars by the independence of distinct assignments. The transverse terms and multipliers project to a product by the conditional-mean comparison. The selected line therefore splits. For one available endpoint, distinct directions must still be counted, even though the vertex sets coincide.

## HL-N3. Erasing the added axes

Keep \(b,d\) free in the environment while conditioning on role zero of the probe in the observations at \(b=d=1\). The entire latter observation table, including those zero observations, has conditional law determined by the restriction of the environment. Disintegration again after the zero observations therefore has the same description. An individual witness might still use the erased coordinates as parameters. Instead carry the event of existence in the countable list for the restricted law. Prefix restriction thereafter either retains all the previous factors together or projects one endpoint to the prefix. The previous choices need not be measurable in the prefix alone. Only the numerical existence assertion recurs. After reaching a leaf, freeze its placement and letter string on a positive part before changing the defaults.

## HL-N4. Amplification without a uniform trial count

If \(T_k=\bar h Z_k\) has conditional mean \(A>0\) at the old environment, rotate the trial phase *before* taking this mean. Given the old environment and old observations these are iid. They need not be iid after revealing all other probe-zero observations. Thus first bound the mean squared error of their average before revealing those data. The projection of its conditional target then equals \(A\) by survival of the old law. On the exceptional event that every projected pairing vanishes, integration bounds the squared norm of \(A\) there by \(1/n\) for every \(n\). No eventwise demand for a prescribed trial count is necessary. This is stronger than extracting a single positive-probability trial, which could give no common lower bound.

The amplitude in the full conditioning comes from preservation of the *old range* of \(M_l\). The conditional identity for \(R_l\) alone only determines the new joining. The example in [TESTS.md](../TESTS.md) gives two finite systems with exactly the same old projection lengths yet different old coefficients according to that range condition.

## HL-N5. Keeping the incoming law fixed

The incoming restriction holds \(v=1\) and bundles all trial and right-reservoir observations. The full-probe conditional law is stationary in distribution for the ordinary order on the left by order identifications fixing the bundle. Only at this level is the common incident list used. Given a fixed incoming law, the chosen functions and their joint chart law are fixed. Marks vary across the incident extensions. For every exponent vector supported on the marked set \(S\), the number \(x=|\mathbf E z^k|^2\) in the fixed law therefore satisfies \(\nu(S)x(1-x)=0\). These closed equations remove both the need to choose a particular incident extension and the need to evaluate \(1/\nu(S)\) when it vanishes. Mixing incoming laws before imposing them can destroy them, even in the three-sign model in HL-T3.
