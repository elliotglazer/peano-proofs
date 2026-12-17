"""Generate the MX revision from the frozen v1.23.0 TeX.

Run with the original release TeX as first argument. The second argument
is a fresh output directory. No input files are changed. Python 3.9+.
"""
import difflib
import hashlib
from pathlib import Path
import sys

SOURCE = "a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1"
EDITS = [
    (86, 86, r"""
\noindent\emph{Revised edition.}
The companion \cite{MX} gives the extension of the dilation
calculation in \S9.3 to the full Maxwell locus used in \S9.8.
We also specify the projection, clipping and restriction
conventions in \S9. The arithmetic statement and its bound
are unchanged from release 1.23.0.
"""),
    (9360, 9361, r"""Comparison, coordinate grading along a flag over the
given field, and temperature slicing preserve this
property by equivariance. This does not assert Maxwell
invariance on isolated digit bands. Use the increasing prefix groups"""),
    (9411, 9411, r"""in label coordinates. This identity holds on the entire
Maxwell locus, as follows from the preceding inputs by
\cite[Theorem~1]{MX}. We recall how to pass to that locus.
For a Maxwell point $x$ take a localized Maxwell marker
product $b$ of the same format. Put $h=3i\log 2$ and
clamp $x$ by keeping the higher output against $g_h b$,
then the lower against $g_{-h}b$. This gives a localized
Maxwell point $c_i$. Write $d_i^+,d_i^-$ for the two
discarded outputs, in order. By the finite shear estimate
of \cite[Lemma~3]{MX},
\[
       c_i\to x,\qquad g_{-h}d_i^+\to b,\qquad
                        g_h d_i^-\to b .
\]
For $\Phi(y)=D(g_t y,g_v y)$, simultaneous dyadic shifts
reindex the finite tests. Thus equivariance and the
summed defect inequality give
\[
 \Phi(c_i)+\Phi(g_{-h}d_i^+)+\Phi(g_h d_i^-)
                            \le \Phi(x)+2\Phi(b).
\]
Now $\Phi(c_i)=\Phi(b)$ by localization. Lower
semicontinuity first at $x$, then at $b$ for both
discarded outputs, gives $\Phi(x)\le\Phi(b)$ and
$\Phi(x)\ge\Phi(b)$ respectively. This uses no length
of an unlocalized point.

At $t=v=0$ the lower and higher"""),
    (10004, 10007, r"""At each fixed number $n$ of exposed replicas, precede
the rotation by any translation controlled by the fresh
hot pool, before upper projection. Condition on the pool.
The correction $z(Y)-Gz(X)$ is determined up to vanishing
error by the affine piece and both sets of coarse labels
in X2. The pool and old integral coordinates are already
read. Away from the unit cubes meeting piece boundaries,
the old lower corner gives the piece and predicts the
new coarse labels with the rotation estimate above.
The exceptional cubes have fraction $O_n(2^{-N'})$
at band radius $N'$, uniformly in the translation by
the hyperplane count. There send the full labels."""),
    (10069, 10072, r"""This bound passes through the upper projection and to the
closed convex hull of the prefix orbit. Indeed the estimate
is uniform on all those translated inputs. For each finite
term use common band approximants and convexity of the
displacement of a fixed gate through the finite averages
and segments. Then use that displacement changes by at most
twice the state distance. See also \cite[\S3]{MX}."""),
    (11042, 11042, r"""including nonlocalized points. The repeated pair
$(w_s,w_s)$ in the variation above has the orbit bound
of \S9.3 by the full-locus calculation. For its segment
to $(a,b)$ use the bounds at both endpoints and convexity
of displacement. For $h=2^{-j}$ use first"""),
    (11374, 11377, r"""use a common large band at fixed data. In calculations
with lengths we use localized inputs, with convergence
by the reading-speed bounds uniformly on prescribed
finite families or with common localization. For
Maxwell scalar defects in general use the full-locus
formula of \S9.3 and its upper bound on restriction.
The error bounds which survive this limit"""),
    (11584, 11584, r"""For unit caps and $0\le s\le1$ the inequality"""),
    (11592, 11592, r"""For the other direction assume $y$ pure. Then
$(y+s)\wedge c_1=y\vee c_s$ in order, giving
$D_s(x,y)=\ell(x\vee c_s)-\ell(y\vee c_s)$
to the same allowance with the profile error for $y$
by \cite[\S3]{MX}."""),
    (11595, 11595, r"""affine profile for $0\le s\le T$ on other caps.
They give the clip sandwich"""),
    (11906, 11909, r"""For a shear of size $|z|\le R+1$ both defects on the
full repeated node against its transform are
$T\log(4+|z|^2)/r$ by the reciprocal singular values
and (X.6). This is an upper bound after restriction.
Thus both graphs are between the repeated"""),
    (12955, 12959, r"""and for localized inputs adds $T\log|\det_{\R}g|$ to
length, hence preserves length differences. Simultaneous
order defects are unchanged. For general inputs balance
by the inverse determinant on a fresh localized pair
and cancel the finite, unchanged auxiliary defect in
the determinant-one identity of \S9.3. For a complex
Maxwell state of rank $d$ on the full pad the scalar
defect formula of \S9.3 becomes"""),
    (23824, 23824, r"""\bibitem[MX]{MX}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.28.0/maxwell-pa.tex}{\emph{Maxwell states on the completed pad}},
proof supplement in this release. The source line
references in that supplement are to release 1.23.0.

\bibitem[Pe]{Pe}"""),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build(source):
    if sha(source) != SOURCE:
        raise ValueError("unexpected source digest")
    lines = source.decode().splitlines(keepends=True)
    revised = []
    last = 0
    for lo, hi, replacement in EDITS:
        if not last < lo <= hi <= len(lines):
            raise ValueError("overlapping or out-of-range edit")
        revised.extend(lines[last : lo - 1])
        revised.extend((replacement + "\n").splitlines(keepends=True))
        last = hi
    revised.extend(lines[last:])
    patch = "".join(difflib.unified_diff(lines, revised, "a/schanuel.tex",
                                          "b/schanuel.tex", n=4))
    return {"schanuel.tex": "".join(revised).encode(),
            "r27-maxwell.patch": patch.encode()}


if __name__ == "__main__":
    original = Path(sys.argv[1]).read_bytes()
    results = build(original)
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=False)
    print(SOURCE, "v1.23.0/schanuel.tex")
    for name, data in results.items():
        (out / name).write_bytes(data)
        print(sha(data), name)
