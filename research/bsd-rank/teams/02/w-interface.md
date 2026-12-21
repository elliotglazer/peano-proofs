# Arithmetic input to the wave comparison

**teams/02/w-input.tex** supplies the following inputs for 10/analytic, 10/weak-w and 30. It uses MI = sigma.tex, RA = rank-arithmetic.tex and AH1 = ray.tex. The local labels have prefix b02w.

* b02w:transform is the full numerical weight-two transformation law on the group of level \(N=2^{18}3^5\prod_{p\mid D,p>3}p^2\), with \(N\mid72D^3\). It holds in IΣ₁ for the product deleting every prime over \(D=6|\Delta|\). It uses bra:growth for the determinant and bmi:main for the equivalence back to \(S^\circ(N)\). The growth assertion by itself is weaker.
* b02w:inputs gives b07:g8, b10:asize and b10:anorm with this N, the actual lower coefficient data, and b10:ablocks via the full transformation. This covers the modular inputs of b10:awaves and b10:abridge. The two-band route only needs the radius-eight bound.
* b02w:oneside gives an independent weak-arithmetic derivation of the ramp conclusion of b10:aincomplete by positivity and local zero lists. No independent derivation of receiving costs or angle data is claimed.

## Joint use with 10/weak-w.tex

The prime-window calculation uses b10:iwslash and b10:iwblock with \(k=16\). The following points connect the modules.

* b02w:transform supplies explicit cusp expansions, the parabolic choice \(m=N\), and exponential decay at the other cusp at this exact level. The preliminary Hasse and multiplicativity checks are included.
* b02w:oneside gives \(|Z(x)|\le B_*(1+\exp(\eta x))\) for **each** valid witness \((\eta,h,A)\) of the sign inequality, including \(\eta=0\). This reduction and moment inversion use finite analytic zero lists and conservation without requiring a choice for a family of witnesses in the analytic theory. Any smaller positive rational lower bound for the first coefficient, including that in b10:iwindex, works with the corresponding increased constants.
* b02w:disk and b02w:rational supply the secondary numerical conclusions of b10:adisk and b10:afactors in IΣ₁, including a rational bound on the disk, finite tests at one center and Gaussian rational moment witnesses. The direct ramp argument needs neither additional conversion.
* b02w:balanced uses just the pair \(I=(0,1),J=(x,x+1)\), \(x\ge1\) rational with the minus sign at width 64. Use b10:iwinc, \(U=0\), \(C=C_A+L_*\) and the two unit errors. The exponent-zero estimate yields \(B=2B_*\) in b10:ac2. The constants must be fixed before specifying the balancing lengths. For the method using only projected finite data see b10:iwbalanced.
* b02w:request uses MI and AH1 for a numerical alternative on any prescribed primitive recursive list of rectangle requests. It gives the trial data with \(B=2B_*+1\), or a single strict violation at one balanced pair. This is a total search in IΣ₁. Its external primitive recursive bound depends on the fixed request rule. Starting with the least witnessed index keeps that index.
* b02w:menu applies this directly to b10:iwmenu after choosing the corresponding \(C_2\). The terminal increments still require the second group of comparisons. Preliminary work for a single finite list at a fixed curve and trial needs at most one position and all required rotations there. It also works for the penalty formulation, with the rotation comparisons and directed slope hypotheses unchanged.
* b02w:rect concerns scalar and elliptic rectangle estimates. Joint cost transfer, nonnegativity, simultaneous realization of the chart, and angular laws retain their separate hypotheses. This file assumes no recovery of such hypotheses from G.

## Common input for U and W

The arithmetic audit is in **rank-interface.tex**, **ordinary-height.tex** and **rank-review.md**. The absolute weighted sum in b28:ug8 and b28:dcabel is stronger than the individual radius-eight inequalities. Use b02t:norm on the Mellin integral at \(s=4+w\), b02t:success for persistence, and b02t:direct for the derivative bound. The coupled coefficient row of b18:oneprecision already lies in its projection box. Use b02t:prefix and b02t:joint for witness conversions. At a prescribed index the cancellation equivalence b02t:three requires actual lower failures over all precisions.

The height proof gives \(2\deg\Theta_P=q(P)\) in b02h:pencil, and b02h:construct provides a primitive recursive implementation of b28:dcheights, from any supplied independent tuple. The determinant test b02h:test is equivalent to all three point boxes. The terminal row computation b02h:menu can be used with b01:wmenu when its bound is fixed before the subsequent widths.
