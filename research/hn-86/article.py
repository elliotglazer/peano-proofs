"""Recover the release article from the combined and reviewed source."""
from pathlib import Path
from hashlib import sha256

def article(p):
    s=p.read_text(encoding='utf8')
    assert sha256(s.encode()).hexdigest()=='3c5f8aa9fc475db4ce3f361ca3156e0fcb26d922346470b072e8fcce08a8cad7'
    def edit(a,b):
        nonlocal s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    edit(r'\usepackage[hidelinks]{hyperref}',r'''\usepackage{unicode-math}
\setmathfont{latinmodern-math.otf}
\usepackage[hidelinks,pdfdisplaydoctitle]{hyperref}
\hypersetup{pdftitle={Five-colourings of planar point sets with at most 465 unit pairs}}
\setlength{\emergencystretch}{2em}
\AtBeginDocument{\renewcommand{\mathbf}{\symbfup}\renewcommand{\mathsf}{\symsfup}\renewcommand{\setminus}{\mathbin{\backslash}}}''')
    edit('Indeed $f=(\\cos\\theta-w)(\\cos\\theta-\\rho\\sin\\theta)$ in the first\ninterval and $f=(w-\\cos\\theta)(2w-\\cos\\theta-\\rho\\sin\\theta)$ in\nthe second.\n', 'Indeed $f=(\\cos\\theta-w)(\\cos\\theta-\\rho\\sin\\theta)$ on $[0,t]$ and $f=(w-\\cos\\theta)(2w-\\cos\\theta-\\rho\\sin\\theta)$ on\n$[t,\\pi/6]$.\n')
    return s
