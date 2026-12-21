# Proposed changes for EQ revision 9

Use the numbered lines of EQ9 (`rank-equality.tex`, v9), pinned in the source list (`teams/11/neutral-audit-sources.tsv`). Append the fragment (`teams/11/neutral-audit-proof.tex`) after line 19075 and before the bibliography. It is grouped and uses only local labels beginning with b11na. Keep the existing section numbers. The earlier EQ file is untouched.

The needed change in the mathematical requests is to include the bottom at its own coefficient displacement before padding. In §§2 and 6 the old list already allows all displaced tests. In §20 the cap can be increased at that same index. The other edits identify proofs of the comparisons on the actual operands and make the order of use explicit.

## Entry and upper strike

After line 238 in the introduction, mention the internal order.

~~~tex
Section~\ref{b11na:section} supplies the marked and
external tests and the two grade comparisons used
in Section~\ref{b11ka:section}. For this use of
Section~\ref{b11ia:scope} only the argument through
Theorem~\ref{b11ia:window} is needed.
~~~

In **b27uc:strike**, after line 391 add the following. Here $t$ is the trace in the upper split, so the twist for this vertex is $J^2t$.

~~~tex
One may use Proposition~\ref{b11na:uniform} and
Lemma~\ref{b11na:widths} with the bottom test at
$c-J^2t$. If necessary transfer to a larger rational
testing width, using half the tolerance in the
comparison and the rest for the strike approximation.
~~~

At lines 829–830 change the sentence beginning with “In particular include” to the following.

~~~tex
In particular include both $N(B,w+c-\mu)$ on the
\emph{whole} profile and $N(B,c-t_U)$ at each
vertex of effective width $w+t_U$.
~~~

At lines 6140–6141 after “of an entire union” add the following sentence.

~~~tex
For a vertex of effective width $w+t$ include the
bottom at $c-t$ itself, also for every image preimage
used as a bottom.
~~~

At lines 6167–6168 replace the convergence list by
$|J|=1$, $e\to0$, $N(B,c-t)\to0$ and $N(B,v-\mu)\to0$ at the listed masses.
After the comparison at 6221–6223 refer to Corollary~\ref{b11na:grades} for the two different tests.

## Old data in §§9, 19 and 20

After 8067 insert the arithmetic convention below. Keep the larger testing rectangle at 8070–8072.

~~~tex
For the external cycles and the active columns use
Corollary~\ref{b11na:join}. All original requests,
including the spare occurrences for the two-copy
calculation, use number arguments on the same families.
~~~

After 16938, before “A field extension”, include the following.

~~~tex
In particular retain positive rational auxiliary
widths, their clear section operations, the original
radix comparisons from the prescribed vertices and
the integer continuations of Lemma~\ref{b11na:widths}.
~~~

At 18013–18016 replace the sentence on X 138.21.

~~~tex
For the ordinary coordinate costs use the old
assertion of X 138.21 with the active event imposed,
as verified in Proposition~\ref{b11na:old}. Use
its old trace estimate before inserting the next
blank and its selected conclusion only after
the metric identification of Section~7.
~~~

At 18078–18080 after “translation of a query” add the following.

~~~tex
For the ordered readings and their signed extension
use Lemmas~\ref{b11na:cycles} and \ref{b11na:det}
and Proposition~\ref{b11na:signed}. A reversed
step uses the conjugate of its entire transformed
label. In particular the ordered three-step
contraction for $s,g,\bar t$ is
$-2\operatorname{Re}(\bar t g s)$.
~~~

## After adjustment

At 18608 replace “and dominating all requested $|t-w|$” by the following.

~~~tex
and dominating all requested $|t-w|$ and $1+|t|$
~~~

After 18613 add the reason. The $b$ in the following lines of EQ is the shift of the padding profile, which may differ from the displacement of the vertex.

~~~tex
Thus the same choice also controls $N(B,c-t)$
at the displacement of each vertex and the
corresponding test on every original image bottom.
~~~

At 18703 after “adjusted intervals” add the following.

~~~tex
Alternatively use Corollary~\ref{b11na:grades}
and Lemma~\ref{b11na:widths}, using
Proposition~\ref{b11na:uniform} in the near-kernel
estimate. The focus for that estimate can be
fixed in the original parameters. The actual
window errors are chosen after the endpoints.
~~~

## Order and retained claims

1. Use §§10–14 on the old measurements, retaining the positive separated tests before either relevant contraction. Use §19 through **b11ia:window** only. The old trace comparison in **b11na:old** precedes the application of §7 to the new blank. The selected comparison then supplies the coordinate readings of **b11ka:calibration**.
2. Use **b11na:cycles**, **b11na:det** and **b11na:signed** for the neutral test inputs of **b11ka:calibration**. Use **b11na:grades** in **b11ka:main** independently of the new mixed degree. Active columns are needed on the vertical pieces. External neutral ranks use their own copies.
3. Apply **b11ia:mixed** at 17376–17585 only now, then **b11ka:late** at 18842–18888. The stronger recovery in **b11ka:exact** remains optional for this order. Keep the full two-copy horizontal bundle in the intercept.
4. No change to **eq:pairerror** at 19007–19051 is required. Its sign agrees with the two successive readings. The original larger rectangle covers the exact argument and the one-sided estimate. The smaller rectangle in 19053–19061 is stated only for the exact use.

The PA conclusion is relative to the incoming systems listed in the review (`teams/11/neutral-audit-review.md`). The fragment supplies the additional pressure and geometric tests at this interface. It does not prove the earlier analytic wave estimates or construct the ordinary path anew.
