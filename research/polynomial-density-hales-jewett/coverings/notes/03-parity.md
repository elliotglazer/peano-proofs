# A five-site obstruction in the balanced pair model

This is a special case of a direct test, not a proof at arbitrary
density. Suppose we have stationary avoiding charts with mean
\(\alpha\) as in the chain note and independence at every
pair of words of different class strings. Write \(X_0,X_1,X_\beta\)
for one line. Conditional on \(X_0=1\), each of \(X_1,X_\beta\)
has mean \(\alpha\), but they cannot both be 1. Consequently
\(\alpha\le1/2\). In case of equality they are complements
conditionally on that event. On the other event each has
mean \(1/2\), and the chain variance gives
\(\mathbb E X_1X_\beta\ge1/4\). Thus they are equal conditionally
on \(X_0=0\). This forces
\[
                 X_0=X_1+X_\beta\quad\text{in }\mathbb F_2
\]
at every line simultaneously on the finite five-site chart.

Here is a finite computation refuting the latter possibility.
On a fixed chart let \(A(g,z)\) denote the value at all nonzero
singletons with the \(\beta\)-sites indicated by the mask
\(z\) and pair bits by \(g\). The site weights are
\(1,2,4,8,16\), and proper pair weights are successive powers
of two in lexicographic order. By singleton equations the
value at zero sites \(u\) and \(\beta\)-sites \(z\) disjoint
from them is the sum of \(A(g,z+s)\) over submasks \(s\) of
\(u\). For each \(u\) of size at least two with pair mask
\(e(u)\) disjoint from \(g\), equate this sum to
\(A(g+e(u),z)+A(g+e(u),z+u)\). Order the \(2^{15}\)
columns by \(32g+z\). Process these rows in increasing
\((g,u,z)\), reducing their greatest occupied column against
a stored pivot if available, otherwise storing the row at that
column. The rank is 29935. Reducing the sum for
\((g,u,z)=(7,19,4)\) gives zero, so the corresponding response
is zero in every solution. Its expectation cannot be \(1/2\).
These specific integer checks are replayed by
../checks/parity.py. As a negative control \(A(7,0)\) has
nonzero remainder, also witnessed directly by the solution
which accepts exactly the words containing no \(\beta\).

One might hope singleton parity propagation by itself
immediately enforces a unique extension on multi-site zero
clusters. In fact a natural example is to sum independent
binary values indexed by complete 1-versus-\(\beta\)
orientations after imposing equality on every 0-edge, with
existing nonzero labels pinned. This construction does satisfy
every parity identity because a zero clique has a common
orientation. But it vanishes whenever a 0-edge joins opposite
labels. The rank argument shows that no alternative choice
of linear solutions can restore common positive means
everywhere. No extension of this obstruction below \(1/2\)
has been established.

The exploratory program ../drafts/attempt-01.py used a faulty
submask iterator in a different coefficient basis and is
superseded. Its negative search has no evidential use.
../checks/lift.py corrects it as a separate optional sparsity
search. The rank and contradiction use the direct assignment
basis only.

## Direct certificate and a strict margin

The corrected search at maximum block size three, graph
radius six about bit mask 7, without pruning, found the
5,856 rows in ../checks/selected1.txt. The independent
checker ../checks/verify_witness.py expands the rows
directly to symmetric differences of triples of words
on legitimate lines and checks that exactly the desired
word remains. To see the expansion, if \(Y(g,s)\) denotes
the value with zeros at \(s\) and 1 on the remaining sites,
a stored row \((g,u,z)\) represents
\[
  Y(g,u\cup z)+
  \sum_{\varnothing\ne t\subseteq u} Y(g+e(u),z\cup t).
\]
Indeed apply the line on \(u\), then expand the
\(\beta\)-letters through singleton lines recursively.
Expanding the target in the same coordinates costs one
additional singleton line. There remain 18,949 distinct
ordinary lines after cancellation. Deleting a single
survivor breaks the certificate.

There is consequently a small explicit margin. On each
line for this stationary pair model the probability of
an odd parity error is
\[
 \alpha(1-2\alpha)+2\alpha(1-\alpha)-2p
 \le 3\alpha(1-2\alpha),
\qquad p=\mathbb E X_1X_\beta\ge\alpha^2.
\]
For the first term take \(X_0=1\) and use the exclusion
of two successes. For the second take \(X_0=0\) and
count unequal remaining entries. By the certificate,
success at the target implies at least one error. Thus
\(\alpha\le 18949\cdot 3\alpha(1-2\alpha)\), or
\(\alpha\le1/2-1/113694\) at positive density. This bound
is conditional on stationary pair independence. It is
separate from the direct arbitrary-density question.
