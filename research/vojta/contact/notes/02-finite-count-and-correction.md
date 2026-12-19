# Finite weighted counts and correction of a vanishing jet

Working note, 18 December 2026 UTC. This is an original worksheet
for the contact argument. It records the changes from the methods
in the OpenAI Vojta manuscript and Peano Proofs' rational abc paper.

## Counting the same number of vector variables

Use all monomials of weight $\le(m+\tau)D'$ in the $m$ Witt vectors,
where $D'=A p^{s-1}$. For each pattern make the unimodular
coordinate change $(U_i,V_i)$, then put $U_i=G^{e_i}Y_i$ with
one $Y_{i_0}=1$ and $e_{i_0}>0$. Exactly $m$ vector variables
remain. Bound every output weight by $C_0D'$ with
$C_0=(2E+1)(m+1)$. In the original, all changed, and all substituted
expressions impose zero coefficients whenever some vector has
positive-slot degree outside $(1\pm\tau/(4m))D'$.

The OpenAI count compares grid cells to a continuous simplex. An
alternative uses the decreasing energy weights of the Peano abc
paper. For $\omega\in(0,1)$ weight every coefficient by
$\omega^{\mathrm{energy}}$. If the weighted input sum exceeds the sum
on forbidden outputs then it does so in ordinary counts through some
energy cutoff. Indeed, summing all cumulative inequalities against
$\omega^e-\omega^{e+1}$ and the last cumulative inequality against
the last weight recovers the weighted inequalities. Ring
substitution does not increase energy. Thus at that cutoff higher
conditions are identically zero on the restricted input space.

Take $h=\sum_{j<s,\ j>0}1/j$, $t=D'/h$, $\omega=t/(1+t)$ and a
common exponent cap $R>C_0D'+4t^2$. For $w_j=p^j$ give exponent
$I_j$ geometric tails $\Pr(I_j\ge i)=q_j^i$ through $R$, where
$q_j=\omega^{j w_j}$. The probability of every counted positive
list equals the energy weight times the same constant in all
expressions. No counted exponent reaches $R$. Use $A\ge h$, so
$t\ge p^{s-1}=P$. For $W=\sum w_j I_j$ the mean lies between
$D'-3P$ and $D'$ and the variance is at most $6t^2$. These follow
from the finite geometric sums with
$t/(jw_j)-1\le q_j/(1-q_j)\le t/(jw_j)$ and
$q_j^R\le t/(Rjw_j)$. Thus for $A\ge24m/\tau$ the probability of
any atypical variable is at most
$\gamma=6m(8m/\tau)^2/h^2$. Typical lists allow each base exponent
up to $\tau D'/(2m)$. The total normalized input sum is at least
$(1-\gamma)(\tau D'/(2m))^m$ and the forbidden sum in each
expression is at most $\gamma((C_0+1)D')^m$. First choose $s$ to
make $\gamma$ small enough for the finite number of expressions.
Then choose $A$. This method avoids volume and limits uniformly in
the dimension and in the prime.

## Restoring the variable

The order estimate for $G_0$ with $Y_{i_0}=1$ implies it after
putting $G\mapsto GR$ with an independent vector $R$. Equivalently
in the fully restored expression one substitutes
$Y_{i_0}\mapsto R^{e_{i_0}}$ and $Y_i\mapsto R^{e_i}Y_i$ for
$i\ne i_0$. This is injective on coefficients of every $G_0$-power.
The power substitution has successive leading coefficients
$e_{i_0}R_0^{(e_{i_0}-1)p^j}$ for $j>0$ and sends the base to a
nonconstant monomial. Each other substitution has successive leading
coefficients $R_0^{e_i p^j}$. Take leading terms one variable at a
time. All calculations now take place over the prime field for
$p>2E$ with no root lifting or density argument.

Scaling two independent increments by $[G_0]^{2E+s}$ costs
$(2E+s)(2ms+1)P$ in the $G_0$-order. This is paid by increasing
$A$ before fixing the exceptional degree. Omitting the second
increment would not prove divisibility after perturbing the label
equations.

## Elimination and nonvanishing

For polynomials of degree $\le aP$ take $p$ larger than the sum
of the sequence of $m(s-1)+1$ factors starting at $a$ and iterating
$z\mapsto z(1+z)$. Eliminate a last slot of individual degree $d$
with the row determinant of $F,TF,\ldots,T^dF$, where
$T=\partial_z-z^{p-1}\partial_y$ on the last two slots and
$T^p=\partial_y$. A first dependence is stable under $T$ over the
fraction field in the other slots, forcing inclusion of all ordinary
derivatives in $y$ through $d$. They are independent for $d<p$.
Expansion in the column of full polynomials gives an ideal identity.
Each determinant uses multiplier weight at most the next factor times
$P$. Modulo individual $p$th powers of the shorter increments, pass
from the monomials in these increments to the monomials in the
translated slots. The inverse change has weight at most $m(P-1)$
in its coefficients, since both bases are homogeneous and the
changes have homogeneous polynomial inverses. This recovers the
$p$th powers of all components of the shorter polynomial split by
exponent residues. Raising a shorter identity to $p$th powers
restores the degree scale. The multiplier bound is
$(m(s-1)+\sum_{j=1}^{m(s-1)} a_j)P$.

If all the resulting derivatives vanish at the target, the integer
rows detect a nonzero coefficient pairing $V$ of the elimination
equation. Write $t=\theta^{KM}$, $d=\prod g_\nu^{b_\nu}$, and
$U=Z_0^P$ for the ordinary base variables. The discrepancy on jets
is $dV-tdW=\sum_\alpha T_\alpha f_\alpha$ with
$T_\alpha=d\,u\,R_\alpha(x(Z))$. The issue is that $R_\alpha$ may
be much too large in the base variable $\theta_0$. Split
$T_\alpha=A_\alpha+t C_\alpha$ by the $\theta_0$ exponent $KMP$.
In $A_\alpha$ the remaining degree comes from positive slots of
$\theta$ and all digit slots. Energy bounds the former. Linearity of
the digit polynomials, treating the whole $\theta$ vector as a
coefficient, bounds the latter by a constant times $P$ independent
of $K$. Now $dV-\sum A_\alpha f_\alpha$ retains the saving and its
nonzero value at the target. On the other side,
$td(W+\sum C_\alpha L_\alpha)$ supplies the prescribed factor
because $f_\alpha$ agrees with $d L_\alpha$ on all jets. The sign
is plus in this second representative.

The equality of jets modulo each single $g_\nu(U)^{b_\nu}$ cannot
be multiplied directly. Distinct integer entries at the target do
not guarantee comaximality of polynomials. One must impose the
integer identity $\sum q_\nu\prod_{\mu\ne\nu}g_\mu^{b_\mu}=1$
at all labels and lift the $q_\nu$ simultaneously at each simulation
prime. This makes the single congruences combine in the jet ring.
