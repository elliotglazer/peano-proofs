"""LA-C3. Check numbers and pages against the R35 printed PDF with Poppler."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

PDF = Path(sys.argv[1])
exe = sys.argv[2] if len(sys.argv) > 2 else "pdftotext"
text = subprocess.run([exe, '-layout', str(PDF), '-'], capture_output=True,
                      check=True).stdout.decode()
print('R35 PDF', hashlib.sha256(PDF.read_bytes()).hexdigest())
pages = text.split('\f')
print('pages', len([p for p in pages if p.strip()]))
for title in ('Lemma 2.1', 'Lemma 2.2', 'Lemma 2.3', 'Lemma 3.1',
              'Lemma 3.2', 'Lemma 3.3', 'Lemma 6.1', 'Theorem 6.2',
              'Lemma 7.1', 'Lemma 7.2', 'Lemma 9.1', 'Lemma 9.2',
              'Proposition 9.3', 'Proposition 17.3', 'Corollary 17.4',
              'Lemma 18.1', 'Lemma 18.2'):
    found = [i+1 for i, p in enumerate(pages)
             if re.search('^' + re.escape(title) + r'[\.( ]', p, re.M)]
    if not found:
        raise ValueError(title)
    print(title, 'first page', found[0])
