"""Assemble blocks.tex from the four sections and the pinned planar paper.

Place double.tex from the cited v1.40.0 release next to this file, or
run inside a checkout containing releases/v1.40.0/double.tex. The
input hash refers to UTF-8 text with LF line endings and no BOM.
"""
from pathlib import Path
from hashlib import sha256
import sys
root=Path(__file__).resolve().parent
def get(p):
    return (root/p).read_text(encoding="utf-8-sig")
pin='9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c'
rel=Path('releases/v1.40.0/double.tex')
for p in [root/'double.tex',*(folder/rel for folder in (root,*root.parents)),
          root/'../../peano-public'/rel]:
    if p.is_file():
        old=get(p)
        if sha256(old.encode()).hexdigest()==pin:
            break
else:
    raise SystemExit("Missing pinned double.tex. Expected SHA-256 "+pin)
lines=old.splitlines()
def part(a,b,*pairs):
    data="\n".join(lines[a-1:b])+"\n"
    for before,after in pairs:
        assert before in data,before
        data=data.replace(before,after)
    return data
paper=r"""\documentclass[11pt,a4paper]{article}
\usepackage{amsmath,amssymb,amsthm,geometry}
\geometry{margin=1.1in}
\usepackage{unicode-math}
\setmathfont{latinmodern-math.otf}
\usepackage[unicode,hidelinks]{hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{proposition}[theorem]{Proposition}
\setlength{\emergencystretch}{2em}
\raggedbottom
\allowdisplaybreaks[1]
\author{}
""" + part(31,36) + get("opening.tex")
paper+=part(101,102)+r"""Fix $e,m,h,J$ as in Theorem~\ref{main} and $1\le k\le5$.
"""+part(104,120,("m&=s+1024","m&\\ge s+1024"))+r""" \delta&=197/1000,& n&=2^{15},&\omega&=2^{-16},&B&=2^{14},\\
 A&=2^{200m},&N&=2^{22m},&R&=2^{180m},&g&=2^{51}m(1+h),\\
 K&=2^g,&H&=2^{g/2},&H_c&=16n^2H .
""" + part(124,149,(r"2^{20}mR",r"2^{23}R"),(r"2^{19}mR",r"2^{22}R"),
 (r"161/1000",r"1972/10000"))
paper+=part(150,166,(r"2^{17}mR",r"R"),(r"2^{19}mR",r"2^{22}R"),
            (r"w=32B^2 b",r"w=32B^2=2^{33}"))
paper+=r"""Put $\rho_j=d_B(1-1/B)^j$, $\rho=\rho_{32B}<2^{-18}$.
For the denominator estimate we assume $(N^8)!\mid L$.
This requirement is compatible with \eqref{L}, as verified below.
""" + part(167,180,(r"2^{145\Lambda} L^{-d_B}",r"2^{2^{52}} L^{-d_B+\rho}"),
               (r"2^{146\Lambda}L^{-D}",r"2^{2^{53}}L^{-D+\rho}"))
paper+=r"""For integer $X\ge 1$ write $V_u(X)$ for the number of pairs
of lists of length $u$ from $[1,X]$ with equal power sums in
degrees $1,\ldots,B$. We repeat the argument in
\cite[Lemma~4]{LR} with fixed moment order. For $u=jB$,
$0\le j\le 32B$, we prove
\[
 V_u(X)\le 2^{2^{51}+4jB^2}X^{2u-d_B+\rho_j}.
\]
This holds for $u=0$ and at $X<B^{16B}$ by counting all lists,
since $16B^3\log B<2^{51}$. If collisions in the first $B$
entries of the first list account for half the count, the
orthogonality integral for one equality of two entries is bounded by
$X V_u(X)^{1-1/u}$. Indeed the doubled phase sum has modulus at
most $X$ and H\"older bounds the remaining $2u-2$ factors.
Hence $V_u(X)\le (B^2X)^u$, which suffices since $d_B-\rho_j\le u$
and $2u\log B<2^{51}$.

""" + part(188,192) + r"""Put $Y=\lceil X^{1/B}\rceil$. There are at least $B^3$
primes in $(Y,4Y]$. In fact for integral $y\ge 2$ the sum
$\vartheta(y)=\sum_{q\le y}\log q$ over primes satisfies
$\vartheta(y)\le y+\vartheta(\lceil y/2\rceil)$ by the central
binomial coefficient. Iterating gives $\vartheta(y)\le 2y+2\lceil\log y\rceil$.
The logarithm of $\binom{4Y}{2Y}$ is at least $4Y-\log(4Y+1)$.
Each prime power contributes at most once by the factorial formula.
The powers of exponent at least two cost at most $2\sqrt Y\log(4Y)$
in all. Since $Y\ge B^{16}$, this leaves at least $Y$ for primes
in $(Y,4Y]$.
"""
paper+="The Vandermonde"+lines[192].split("The Vandermonde")[1]+"\n"
paper+=part(194,196)+lines[196].split(" Now $")[0].replace(r"\rho_{t-1}",r"\rho_{j-1}")+r""" More explicitly,
the power $q^{B^2-\rho_{j-1}}$ costs at most
$8^{B^2}X^{B-\rho_{j-1}/B}$, which changes the remaining
exponent $2u-B-d_B+\rho_{j-1}$ to $2u-d_B+\rho_j$.
The asserted moment
bound follows by orthogonality and translation by one, since
$2^{51}+128B^3<2^{52}$.
""" + part(198,201,(r"2^\Lambda",r"2^{2^{52}}"))
paper+=r"""Set
\[
 W_0=\prod_{\substack{q\le2^{100m}\\q\ \mathrm{prime}}}q^{2^{25}m},
 \qquad t_0=2^{\lfloor\log m\rfloor-13}.
\]
Thus $m/2^{14}<t_0\le m/2^{13}$ and $t_0\ge64$.
We use $t$ for an integer moment parameter, distinct from the
cosine $t(x)$.

\begin{lemma}\label{inverse}
Suppose $t_0\le t\le 2^{-52}\log L$ and $M_P(\theta)\ge\gamma=2^{-36t}$.
Then
\[
 \theta=u/v+\lambda/Q^D,\quad (u,v)=1,\quad v\ge1,\quad
 \log v\le 2^{38}+2^{22}t,\quad |\lambda|\le4A/\gamma .
\]
If $t=t_0$ then $v\mid W_0$.
\end{lemma}
\begin{proof}
""" + part(211,212)+r"""   2^{2^{52}}L^\rho(2/\gamma)^{2w}(100B/\gamma)^B\le L^{1/500}
\]
boxes can be disjoint. In fact $72w\,2^{-52}<1/6000$ and
$2^{52}+2w+B\log(100B)<2^{-20}\log L$.
Assign each to a meeting member of a maximal disjoint collection.
On at least $\sigma L$ shifts, with $\sigma=\gamma L^{-1/500}/8$,
the coefficient in degree $D-1$ gives
""" + part(217,240)
paper+=get("local.tex")+"\n"+get("lists.tex")+"\n"+get("selection.tex")+"\n"

# The last four sections retain the planar proof of FT. Include the
# elementary arc and prime estimates so no additional input is needed.
paper+=part(416,462,
    (r"with nonnegative orders of sum less than $D$.",
     r"with the index $i$ varying independently in $\{1,\ldots,J\}$ in each factor and with nonnegative orders of sum less than $D$."),
    (r"write $G_D$ for fitting",r"write $G_D$ for the event that $\psi_f$ fits"))
paper+=r"""\begin{lemma}\label{arc}
For an arc $I$ of length $|I|$ in radians, including the whole
circle, and $\xi\in\mathbb R^2$ with $R'=|\xi|\ge1$,
\[
 \left|\EE\,\eph(\xi\cdot y_I)\right|
                         \le \frac8{|I|\sqrt{R'}} .
\]
\end{lemma}
\begin{proof}
After rotation the phase is $R'\cos\theta$. The part on which
$|\sin\theta|\le (R')^{-1/2}$ has length at most
$4\arcsin((R')^{-1/2})\le2\pi/\sqrt{R'}$. The remainder splits
into at most five intervals of monotonicity of $\sin\theta$
in a period cut at the initial point. On each the derivative of
the phase has constant sign and modulus at least $\sqrt{R'}$.
Integrating by parts costs at most $1/(\pi\sqrt{R'})$, since the
sum of the two endpoint values in modulus of the reciprocal
derivative and its total variation is at most $2/\sqrt{R'}$.
Now $2\pi+5/\pi<8$.
\end{proof}

"""
paper+=part(463,475,
    (r"By \cite[Lemma~7]{AR}",r"By Lemma~\ref{arc}"),
    (r"The series is absolutely convergent, with coefficients summing to one by evaluation at zero.",
     r"""The series is absolutely convergent. Its sum agrees with the interpolant
after division by the exponential, since their continuous difference
has zero Fourier coefficients. Indeed convolution with the kernels
$j^{-1}|\sum_{h=0}^{j-1}\eph(hx)|^2$ converges uniformly to the
function by uniform continuity, unit integral and the geometric
sum bound off any neighbourhood of zero. Evaluation at zero shows
that the coefficients sum to one."""))
paper+=part(476,560,
    (r"Lemma~\ref{discard}, averaged over $S$, now yields the stronger estimates",
     r"""For any subset $F$ of the exponent vectors, apply Lemma~\ref{discard}
on $E\cap F$ and average over $S$. The errors on $E\cap F$
and $E^c\cap F$ together cost at most $2^{-13}$, since
the two sets are disjoint. Using $\delta+2^{-13}<1972/10000$
we obtain"""),
    (r"161/1000",r"1972/10000"))
paper+=part(266,271,
    (r"by the prime product bound in \cite[Lemma~4]{LR}.",
     r"since the primes in $(z,2z]$ divide $\binom{2z}{z}\le2^{2z}$ for integral $z\ge1$."))
paper+="\n"+part(561,665,
    (r"as in Section~\ref{lists}",r"as above"),
    (r"2^{-17}\epsilon",r"2^{-20}\epsilon"))
paper+=part(666,715,
    (r"\tau=41/250",r"\tau=99/500"),
    (r"\kappa=1-6\tau=2/125",r"\kappa=1-5\tau=1/100"),
    (r"4096,4608",r"10100,11000"),
    (r"k\le6",r"k\le5"),
    (r"\sum_i D_i\ge1/6",r"\sum_i D_i\ge1/5\ge1/6"),
    (r"As in \cite[Lemma~3]{AR}",r"By Lemma~\ref{arc}"),
    (r"6.10 M",r"5.051 M"))
paper+=part(716,736,
    (r"6.10M",r"5.051M"),
    (r"4608 D'(y)+28672D'(y-u)",r"11000 D'(y)+71000D'(y-u)"),
    (r"k\le6",r"k\le5"),
    (r"33280\sqrt6",r"82000\sqrt5"),
    (r"82000\cdot16",r"184000\cdot16"),
    (r"6.10\cdot0.161)M>0.016M",r"5.051\cdot0.1972)M>0.002M"),
    (r"0.016/(49\cdot38)>2^{-17}",r"0.002/(49\cdot38)>2^{-20}"))
paper+=part(737,784,
    (r"2^{20}mR",r"2^{23}R"),
    (r"2^{19}mR",r"2^{22}R"),
    (r"2^{-18}\epsilon",r"2^{-21}\epsilon"),
    (r"<2^{2J}",r""),
    (r"Use the following denominator and coefficient bound:",r"We use the denominator and coefficient bound"))
paper=paper.replace("B_{u'}",r"\mathcal R_{u'}").replace("B_u",r"\mathcal R_u")
paper+="\n"+part(1498,1498)+part(1514,1517)+part(1526,1527)+r"""\bibitem{FT}
\href{https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.40.0/double.pdf}{\emph{Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions}}, version 1.40.0, 2026.
"""+part(1532,1533)

target=root/"blocks.tex"
if sys.argv[1:]==["--check"]:
    if target.read_bytes()!=paper.encode("utf-8"):
        raise SystemExit("The assembled manuscript differs from blocks.tex")
elif not sys.argv[1:]:
    target.write_bytes(paper.encode("utf-8"))
else:
    raise SystemExit("Usage: python derive.py [--check]")
print("blocks.tex",sha256(paper.encode("utf-8")).hexdigest())
