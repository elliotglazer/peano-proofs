"""HA-02. Compare cited TeX labels and printed numbers in Peano v1.31.0.

Inputs: the released four-fillings.tex and four-fillings.pdf. Requires a local
pdftotext with -layout. No PDF contents or extracts are needed for replay after
reading the original release. A printed page number here is a physical page.
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path


def main(source, pdf):
    tex = source.read_bytes()
    assert hashlib.sha256(tex).hexdigest() == (
        'c52409dc759313a6e7c387bf7b96d23cb2d59f665fac8a382ae0bb78f395680c')
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == (
        'af4383bfc034d37d3e43fb1afdc7932f44dcc3faf1c24713c8ae012723796a7b')
    pages = subprocess.check_output(['pdftotext', '-layout', str(pdf), '-'])
    pages = pages.decode('utf-8').split('\f')
    labels = set('ga:alignment po:adjust ff:fields ff:nullity ff:interpolate '
                 'ff:rectangular ff:planes ff:linked ff:joint fr:pivot '
                 'fr:alignment ag:criterion ag:one ag:split'.split())
    sections = {(25, 2), (26, 1), (26, 2), (34, 1), (34, 2), (34, 3),
                (44, 3), (45, 5), (46, 1), (46, 2), (46, 3), (46, 4)}
    print('label section.theorem-or-subsection tex-line pdf-page')
    s = t = j = 0
    for n, line in enumerate(tex.decode('utf-8').splitlines(), 1):
        if line.startswith(r'\section{'):
            s, j, t = s + 1, 0, 0
        if line.startswith(r'\subsection{'):
            j += 1
            if (s, j) in sections:
                matches = [i for i, p in enumerate(pages, 1)
                           if re.search(rf'^{s}\.{j}\. [A-Z]', p, re.M)]
                assert matches
                print('subsection', f'{s}.{j}', n, matches[0])
                sections.remove((s, j))
        typ = re.match(r'\\begin\{(theorem|lemma|proposition|corollary)\}', line)
        if not typ:
            continue
        t += 1
        marker = re.search(r'\\label\{([^}]+)\}', line)
        if marker and marker[1] in labels:
            key = marker[1]
            pattern = rf'^{typ[1].title()} {s}\.{t}\.'
            matches = [i for i, p in enumerate(pages, 1)
                       if re.search(pattern, p, re.M)]
            assert matches, (key, pattern)
            print(key, f'{s}.{t}', n, matches[0])
            labels.remove(key)
    assert not labels and not sections


if __name__ == '__main__':
    main(*(Path(x) for x in sys.argv[1:]))
