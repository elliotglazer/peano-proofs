"""Read back the two articles from the three reviewed manuscripts."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
L = root / 'lower'
pair = root.parents[1] / 'releases' / 'v1.47.0'


def rd(p):
    return p.read_text(encoding='utf8')


def sha(v):
    return sha256(v).hexdigest()


def sub(s, *pairs):
    for a, b in pairs:
        assert a in s, a[:40]
        s = s.replace(a, b)
    return s


def add_supplement():
 a=rd(L/'lower.tex')
 b=rd(L/'continuation/narrow.tex')
 b=b[b.index(r'\begin{theorem}'):b.index(r'\begin{thebibliography}')]
 b=sub(b,
 (r'\begin{theorem}',r'\section{Necessary conditions at order 85}\label{sec:order}\n\n\begin{theorem}\label{thm:order}'.replace('\\n','\n')),
 (r'\cite[\S3]{L}',r'Section~\ref{sec:hex}'),
 (r'\cite[Theorem~1]{L}',r'Theorem~\ref{thm:main}'),
 (r'\cite[\S7]{L}',r'Section~\ref{sec:crossing}'),
 (r'\cite[\S\S5--6]{L}',r'Sections~\ref{sec:distances} and~\ref{sec:verifydist}'),
 (r'\cite[\S5]{L}',r'Section~\ref{sec:distances}'),
 (r'\cite[\S6]{L}',r'Section~\ref{sec:verifydist}'),
 (r'\cite[\S4]{L}',r'Section~\ref{sec:average}'),
 (r'\cite{V}',r'\cite{prior}'),
 (r'\section*{Restrictions on the five pairs}',r'\subsection*{Restrictions on the five pairs}'),
 ('The stated proposition there has range',r'Proposition~\ref{prop:distances} has range'),
 ('The weighted inequality of Section~'+r'\ref{sec:hex}',r'Proposition~\ref{weighted}'),
 ('The left hand side is at least','The left-hand side is at least'),
 ('a single cycle of length','a cycle of length'),
 ('would exclude order\n85 by the theorem.','would exclude order\n85 by Theorem~'+r'\ref{thm:order}.'))
 assert not any(x in b for x in ['{L}','{V}'])
 a=sub(a,
 (r'''The programs \texttt{refine.py} and \texttt{geometry85.py} use the modules
\texttt{mixed.py} and \texttt{verify.py} to perform the
enumeration by integer and rational arithmetic.''',r'''We use integer and rational arithmetic throughout. Both programs,
\texttt{refine.py} and \texttt{geometry85.py}, use the modules
\texttt{mixed.py} and \texttt{verify.py}.'''),
 (r'\section{Averaging over rigid motions}',r'\section{Averaging over rigid motions}\label{sec:average}'),
 ('the analytic verification.',r'''the analytic verification. In Section~\ref{sec:order} we show that
a set of 85 points requiring six colours has at most 464 unit pairs.
For more than $40.88\%$ of the rigid motions in our averaging argument,
exactly five unit pairs are monochromatic, each within a cell.'''),
 ('at least 459 unit pairs. We first show','at least 459 unit pairs. If the set has 85 points, it determines\nat most 464 such pairs. We first show'),
 ('Either result is sufficient.',r'Either result suffices for Theorem~\ref{thm:main}.'),
 (r'\begin{thebibliography}',b+r'\begin{thebibliography}'),
 (r'\usepackage[hidelinks]{hyperref}',r'''\usepackage[hidelinks,pdfdisplaydoctitle]{hyperref}
\hypersetup{pdftitle={Five-colourings of planar point sets with few unit distances}}
\setlength{\emergencystretch}{2em}'''))
 return '\n'.join(l.rstrip() for l in a.splitlines())+'\n'

def new_upper():
 a=rd(L/'eighty-six/upper.tex')
 assert sha(a.encode())=='75da56ca2c10eb6c391d093e123d64d5e6c4d9d68cf5c41ff6b64a5f14411d54'
 a=sub(a,(r'''The reflection, interpolation and comparison of
colourings in Sections~6--9 follow \cite[\S\S6--9]{FT} with
changed thresholds for five colours. The new estimates are in
Sections~\ref{scalar}--\ref{select}. The higher-dimensional''',r'''Sections~\ref{scalar}--\ref{select} give the scalar
estimates and the selection of the rotations. Section~\ref{cancel}
uses weighted overlapping intervals in the cancellation argument.
The interpolation and comparison of colourings in
Sections~\ref{continuation}--\ref{finite} follow
\cite[\S\S7--9]{FT} with adjusted thresholds. The higher-dimensional'''),
 (r'\section{Cancellation and rounding}',r'\section{Cancellation and rounding}\label{cancel}'),
 (r'''\emph{Five-colourings of planar point sets with few unit distances},
companion paper in this volume, 2026.''',r'''\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.47.0/releases/v1.47.0/lower.pdf}{\emph{Five-colourings of planar point sets with few unit distances}},
Peano Proofs, release 1.47.0, 2026.'''),
 (r'$m=2^{21}$, $h=21$ and $J+1400m+4<2^{42}$.',r'''$m=2^{21}$, $h=21$ and
\[
             J+1400m+4=4\,366\,622\,785\,540<2^{42}.
\]'''))
 return '\n'.join(l.rstrip() for l in a.splitlines())+'\n'

def check():
    assert add_supplement() == rd(pair/'lower.tex')
    assert new_upper() == rd(pair/'double.tex')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    check()
    print('Both article texts agree with the recorded editorial changes.')
