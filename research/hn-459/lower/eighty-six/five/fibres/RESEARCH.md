# Working record on coupled fibres

A finite graph with rigidity at five colours suggests lifting each residue to a finite set of planar points. There are two obstacles. A set of residue lifts spread across a large box cannot have contact between arbitrary subsets of density $1/5$ on adjacent residues. Even localized fibres are ruled out by a stronger argument if the quantitative mixing inequality is imposed.

## First spectral calculation

In split coordinates the step set is $(x,x^{-1})$. Summing a character amounts to counting the field values of the phase $x+c/x$ by their first coordinate. The initial [field computation](field.py) records the eigenvalue labels and sumsets of the minimizing frequencies. It was used to look for additive restrictions on colour classes. The final proof needs only the least eigenvalue. The [final program](check.py) recalculates it by direct character evaluation and the reduced phase formula. It checks multiplicities and the comparison against $1/3$ without using the exploratory output.

A unit-circle test with complex exponential phases suggests using the minimum of the radial average. A bound for arbitrary complex phases does not follow directly from one-sided control on subsets at the same constant. To keep the mixing parameter unchanged, take a sign test whose positivity event is one subset of each fibre. Alternating parallel strips accomplish this. Their period is chosen so the mean sign product has a stationary point at distance one. Its value $-1/3$ is below the minimum eigenvalue of the base graph. The difference of these two constants rules out the intended lift even at the weaker threshold $1/3$.

At equality, a bound on a mixture of the two spectral constants alone would allow the exceptional case of vanishing fibre means. This is why the finite-support jump argument is needed. Infinitely supported fibres are outside the strict claim. For the quantitative estimates strictness is unnecessary.

## Support alone

The support condition tests only large subsets. It lets a light atom escape the forced dominant colour, as shown by the $K_5$ example. An earlier possible argument from a proper assignment of dominant colours directly to rigidity of every lifted atom would therefore be invalid. The quantile argument uses only support. It excludes the natural uniform growing boxes without assuming that all support-only lifts are impossible.

The present argument does not furnish a better exponent in the planar transfer theorem. It isolates a hypothesis of a proposed alternate construction which cannot hold and leaves the finite graph theorem intact.
