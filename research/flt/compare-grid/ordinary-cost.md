# Single-window costs suffice for the Fermat packet

17 December 2026 UTC. This supplements [DG-01–07](direct-rank-two.md). All line numbers refer to [Height, second assembly](../../height/drafts/assembly-02/height.tex), SHA-256 `ef3625fb06c0ea7a155facb8ed6a5ef33142cd2e7a07e73de197ac70212ba0ab`. The supplementary implication uses the integral spanning realization of DG-05. The stronger simultaneous charge used for [WR-01](weighted-radical.md) is retained there.

## DG-08. Replacing the archimedean estimate

Use only mode M on the old and current markers and mode R on the auxiliary windows introduced in the proof of neutral substitution. Keep the two active leaves $l=1,2$, with $c_l=1/2$, on $[1,2)$, both labels. All three additional rows of DG-05 have empty profiles. At lines 10038–10079, the leaf coordinates are literal elements of $\mathcal O_E$ and their windows use the full leaf sector. The sector is allowed to depend on $l$. The marker tops are constant. At lines 12741–12789 all supplied outputs, primed outputs and differences have finite ranges after fixing $G,L$. Their literal taps can use reductions in a finite group injective on those ranges. The background has only taps. Thus these are tests of lines 3535–3589 with ordinary taps.

In lines 12784–12790 define $\mathcal A_\infty$ by summing mode M also on the current windows. In lines 12948–12953 apply the comparison of lines 3627–3652 to $T^*$, with mode R on all changed windows and precisely those M choices on the markers. Every new denominator occurs at a place in the indicated finite set, by the allowed poles in lines 12522–12546. The changes by signed multiples of $1/r$ are those in mode R, while M makes no change. The common dilation of lines 5457–5545 is still available. The estimates of lines 12956–13082 only need the identity of the marker charges before and after the auxiliary-row substitution, so the proof gives (in the notation there)
\[
 \sum_{v\in\mathcal S} n_v(C(T^0)-\overline W_v(T^v))
 \le C(T^-)-C(T^0)+\mathcal A_\infty^{\mathrm M}.
\]
The estimates for old markers in lines 13133–13138 are unchanged.

For a current leaf at index $\alpha$ the relative endpoints after enlargement are $l_0=\exp(-\epsilon)/2$, $u_0=\exp(\epsilon)$. The actual endpoints are $\kappa_0 l_0,\kappa_0 u_0$. In \emph{reported units}, integrating one marker at label $\sigma$ with leaf mass $\omega_l$ and signal coordinate $x_j$, the M charge of lines 3605–3615 at an infinite place with embedding $\iota$ is
\[
 \omega_l(1/l_0-1/u_0)
 \left(\tfrac12\log(1+\mathbb E_{\rm asn}|\iota\sigma x_j|^2)
                     +\psi(u_0/l_0)\right).
\]
The scale $\kappa_0$ cancels and the formula is unchanged by reported dilation. For that one embedding, $\iota\sigma$ runs through all $e$ embeddings exactly once. Average over labels and all $b$ batch coordinates. The average of the half logarithms is at most $\tfrac12\log(1+\mathrm{RMS}^2)$ by $\log z\le z-1$ applied to each positive argument divided by their arithmetic mean. This uses exactly the uniform assignment law of lines 10077–10079. There is no independence requirement between the coordinates or the two labels. Using the specified upper bound for the RMS and $B_{1l}/e=\log2$ gives the upper estimate
\[
 \frac12 W_\alpha+\frac{\ell_{\alpha l}}e+\log2
       +\frac{D_E}2-\frac12\log(2\pi\exp(1))+o(1)
\]
because the upper bound tends uniformly to infinity. The remaining factors satisfy
\[
 1/l_0-1/u_0=1+O(\epsilon),\qquad
 \psi(u_0/l_0)=\psi(2)+O(\epsilon),\qquad
 \psi(2)=1-\gamma+\log2 .
\]
Indeed the ratio stays in $[2,3]$ for large $G$ and the displayed formula in line 3602 has bounded derivative there. The $O(\epsilon)$ error and the negligible errors in $\omega_l/\omega_0$ are still $o(1)$ after multiplication by $O(G^{100})$. These are estimates at fixed input data, with the batch size already accounted for by the arithmetic mean.

Sum over the two leaves and average over $\alpha$ in the normalization $Ab\omega_0$ of the height proof. The resulting replacement for lines 13127–13175 is
\[
 \mathcal A_\infty^{\mathrm M}\le
 e\bar W+\sum_l\bar\ell_l+
 e\big(2\log2+D_E-\log(2\pi\exp(1))+2\psi(2)\big)+o(1).
\]
Here $A$ in the normalization is the number of indices, not a coordinate of the Fermat triple.

## DG-09. Checking the cancellations from the finite side

For the rational leading row at these pure orders the finite contacts satisfy $C(q)=eD_E$ and $\sum_l C(d)/c_l=4C(d)=C(q)$. Indeed the only possible contact in $[1,2)$ is at $p=2$ between the two labels, where the difference of the conjugate uniformizers $1\pm i$ has valuation $\log2$. There is no scalar shift pair. The nominal old-marker contribution in the common finite term $\mathcal B_L$ of lines 13177–13197 is $\sum_l R(d)\bar\ell_l/(e c_l)=\sum_l\bar\ell_l$. Also $R_*=e$, $B_h=2e\log2$, $\Delta_h=1/2$.

In the lower bound before graph comparison, lines 13529–13593, the contact from $\mathcal B_L$ therefore cancels the subtraction of $C(q)$. In the upper bound, lines 13119–13125 cancel $e\bar W$, leaving $e\langle\log P_L\rangle_L$ and $\Delta_h(B_h-eG_h)$. The old-marker lengths and $e\langle\log P_L\rangle_L$ cancel between sides. Divide by $e$. The determinant term is $-\log12$ on the right, as checked in DG-05. The left total local volume after division is $\sum_p D_p^0+D_E$. Thus the remaining inequality is
\[
 \sum_p(D_p^0-w_p S'_p)\ \le\
 \log2-G_h/2-\log12+2\log2
                     -\log(2\pi\exp(1))+2\psi(2).
\]
This is exactly the graph formula of DG-05 with
\[
 K_{\mathrm M}=\log2-\log(2\pi\exp(1))+2\psi(2)
             =3\log2+1-2\gamma-\log(2\pi)
\]
in place of $K$. We have $\gamma>0.575$ by [WR-02](weighted-radical.md) and $\pi>3$ by DG-03. In particular $K_{\mathrm M}<\log(4/3)$ because $2\gamma>1$. This is all that DG-07 requires.

## DG-10. Scope of the reduction

The calculation establishes the same large-exponent conclusion from a more limited part of the height proof. It needs the ordinary product formula and the ordinary modes on constant-top tests, including signed corrections in R. Lines 5719–5734 construct M with one node and one column by choosing $K=0$, $\mu=0$ and $G=(p-q)/(1+\mathbb E|x|^2)>0$. All requirements on distinct indices within a single node are then void. Direct substitution gives the charge in lines 5724–5727, including the terminal cost, even when the signal is constant. The proof of this comparison is still needed, as are the local jet and calibration arguments. No improvement by linking successive nodes, finding a matrix for interactions of several labels, or removing terminal costs is used here. In particular the reciprocal-kernel estimate of lines 6892–7437 and the approximation by prescribed frames of lines 13594–13719 are unnecessary for this implication. The latter conclusion uses the four explicit integral rows of DG-05.
