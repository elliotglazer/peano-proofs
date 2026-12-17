"""Recreate the manuscript replacement from the retained source files."""
from pathlib import Path
from hashlib import sha256
import sys

here = Path(__file__).resolve().parents[1]


def read(name, digest):
    data = (here / name).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError("source mismatch at " + name)
    return data.decode("utf-8")


def change(text, old, new):
    if text.count(old) != 1:
        raise ValueError("missing or repeated snippet: " + old)
    return text.replace(old, new)


flags = read("drafts/01-flags.tex", "1c991b815b27bb01cbbdf82f63521b20a8496c6ef8e5e24259f4af2d57f23499")
body = read("diffuse.tex", "a243667f21a1abb72c62655ea76df367730b3c17d78255ccb5fbc409818e6010")
fragment = read("direct.tex", "b3bbd7319817e79d8c44188e8e542014d84bfbbf01c3501fdc420b33fab4062d")
pre = flags[:flags.index("We give a finite transfer theorem.")]
pre += r"""We use the repeated-label
and interpolation arguments there. For diffuse inputs we will
combine these with a direct induction on finite subgroups.
All estimates concern finitely many sites at a time.

"""
pre += flags[flags.index(r"\subsection{Bit edits"):flags.index("For any $n\\le M$ set")].rstrip() + "\n\n"
pre += flags[flags.index(r"\subsection{Two sampling"):flags.index(r"\subsection{Interpolation")].rstrip() + "\n\n"
pre = change(pre, "common finite probability space. Suppose these actions commute.",
             r"""common probability space, writing $T_i^g f(x)=f(T_i^g x)$.
It suffices to have a common table of expectations, including
finite maxima and the indicated moment bounds, invariant under
the specified transformations. Suppose these actions commute.""")
body = change(body, "other sites available for (T4).", "other sites available for the sampling estimates.")
body = change(body, "$M_L(n;b)$\nand $w_L(n;b)$.", "$M_L(n;b)=\\brL_b(s_L^n)$.")
start = body.index(r"\begin{proof}[Proof of Theorem~\ref{br:marked}]")
end = body.index("\\end{proof}\n", start) + len("\\end{proof}\n")
body = body[:start] + fragment + body[end:]
body = change(body, """The witnesses to diffuseness
at a fixed tolerance, the subgroup thresholds and then the
finite size for (T4) are needed in this order.""",
"""First specify the diffuseness
threshold by the tolerance recursion in (DB6). After the
prefix length $s$ has been fixed, compute the required
site count by that same recursion.""")
body = change(body, r"diffuseness, paying at most $2^H$ terms.",
              r"""diffuseness, paying at most $2^H$ terms, where $H$ is the
number of subgroups of $K$.""")
body = change(body, "Assume their joint law", r"""Assume the joint
law of the complex coefficients $(u_a)_a$""")
body = change(body, "by induction on its order. Permit weights zero, using sup norms",
              r"""by induction on its order. State the numerical induction
assertion for all finite arrays of nonnegative rationals.
Each invocation, including one on coset norms, then extends
to the particular real arrays required by simultaneous
rational approximation. All expressions are continuous on
bounded finite boxes. For instance
$|x^{p/q}-y^{p/q}|^q\le |x^p-y^p|$ on nonnegative inputs
for positive integers $p,q$. Thus a strict violation would
already occur on a rational array. Permit weights zero, using sup norms""")
result = (pre + body).encode()
out = here / "short.tex"
if sys.argv[1:] == ["--write"]:
    out.write_bytes(result)
elif len(sys.argv) != 1 or out.read_bytes() != result:
    raise ValueError("expected an exact match to short.tex")
print("short.tex", len(result), sha256(result).hexdigest())
