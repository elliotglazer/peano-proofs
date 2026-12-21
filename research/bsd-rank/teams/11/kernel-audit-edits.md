# Integration with the PA rank equality argument

These are proposed edits to the frozen v6 source (`rank-equality.tex`, v6). I have preserved that source and the earlier late-profile proof (`teams/11/input-audit-proof.tex`). The new kernel comparison (`teams/11/kernel-audit-proof.tex`) uses local labels in the prefix b11ka. Where an earlier passage references a renumbered section, use its title.

## Where to place the proof

One can append the whole proof after the late-profile argument. The logical order is slightly different from the linear order of the text.

1. Use EQ §§9–14 with the late-profile input through **b11ia:window**, ending at input-audit-proof.tex line 881.
2. Use **b11ka:sum**, **b11ka:lines**, **b11ka:completion**, **b11ka:linear**, **b11ka:calibration**, **b11ka:relations**, **b11ka:pad** and **b11ka:main**. These use no conclusion of **b11ia:mixed**. For actual equality after the change of shifts also use **b11ka:exact**.
3. The two hypotheses retained by **b11ia:mixed** now follow. Apply that comparison to get **b11ka:late**. The upper-side calculation with the actual ordinary point in v6 lines 14118–14329 is unchanged.

If the late-profile argument is split into two sections, place the kernel proof up through **b11ka:exact** before the one-sided mixed comparison. The last corollary is optional in that arrangement. The arithmetic scope paragraph applies in either arrangement.

## EQ §3 near lines 3419–3427

Insert after the sentence ending “the row denominators.”

~~~tex
The two limiting signed degrees before induction
can be checked on this very generator word by
Proposition~\ref{b11ka:calibration}. At fixed
rational row use the two pencils on the pulled-back
word. In the further row limit the relaxed degrees
of the two kernels can only increase. Their sum
is already fixed by the split terms in
Lemma~\ref{b11ka:sum}, so both degrees pass
with equality. The change of shifts and the
strict induced comparison are verified in
Theorem~\ref{b11ka:main}. In particular the
latter comparison uses the two matrix expressions
of V (59.1) on the split product and gives the
lower estimate for their actual representative
kernels.
~~~

After “AX, Theorem 3.8 supplies the second group.” add

~~~tex
For its mixed grade assertion use
Corollary~\ref{b11ka:late}, keeping the actual
horizontal structures in the two mesh estimates.
~~~

## EQ §9 near lines 8015–8019

Insert before “This proves the lower assertion.”

~~~tex
For the final two kernels the output test
in Lemma~\ref{b11ka:sum} uses the fixed rectangle
$-6\le i\le30$, $-6\le j\le50$ in units
$2x^2,2y^2$. The supplying rational substitutions
can have different sizes at different row
precisions. For each precision their complete
finite codes are read first in the preceding
division exhaustion. In the row passage only
the output grids and fixed matrix expressions
are needed. The old replacement powers are
tested at fixed row and division levels, with
the horizontal rank errors tending to zero
in the inner displacement.
~~~

## EQ §14 near lines 13959–13964

After “The identity with a clear replacement in a generic quotient proves no equality of metrics.” insert

~~~tex
For the signed kernels the precise recovery
test on the induced side is
Lemma~\ref{b11ka:relations} applied to the
strict periodic matrices. On the uninduced
side the weaker upper estimate in
Theorem~\ref{b11ka:main} suffices even at a
later compact selector. With the recovering
split graphs one also has
Corollary~\ref{b11ka:exact}.
~~~

## Late-profile fragment near lines 1003–1018 and 1074–1076

The existing conclusion about the limiting kernel and its degree follows from **b11ka:exact**. A shorter variant replaces the argument from “The calibrated mixed line” down through “including its identification with that kernel.” by the following.

~~~tex
Theorem~\ref{b11ka:main} gives $u_s\to r_y$
and
\[
       \lim_s(d_s(U_{s,z_s})-f_\varepsilon(z_s))
                                      \le0 .
\]
In this upper estimate the negative raw
entry degrees need no uniform lower bound
before adjustment. The full calibration
of the adjusted limiting line is also
available by Corollary~\ref{b11ka:exact}.
~~~

Replace “The indicated strict induced comparison of X 136.24, on the common lines of X 136.22, gives the lower estimate on this side.” by

~~~tex
The strict comparison of
Theorem~\ref{b11ka:main} on the lines of
X 136.22 gives the lower estimate on this
very solution cut, with the same $A_S$
for both signs.
~~~

Keep the subtraction at actual $u_s$ and the convention that $H_s$ is the horizontal pair while $r_y,d_y$ are the data of one copy. Do not apply the large split rectangle at a signed neutral pair boundary or to the ordered horizontal ordinary-point test of the other implication.
