"""Insert the short version of Corollary 18 in the original Astra article."""
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
from sys import argv

source = Path(argv[1]) if len(argv) == 2 else Path("../../sources/astra/hadwiger-nelson/releases/v1.21.0/double.tex")
raw = source.read_bytes()
if sha256(raw).hexdigest() != "78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c":
    raise ValueError("Expected the original Astra v1.21.0 double.tex")
original = raw.decode()
intro = r"Section~\ref{all} treats colour-labelled certificates in arbitrary dimension."
bib = r"\begin{thebibliography}{9}"
out = original.replace(intro, intro + r" Corollary~\ref{dimension} gives an unconditional bound in terms of the dimension alone, recovering Corollary~\ref{five} in the plane.")
out = out.replace(bib,Path("cor18.tex").read_text().rstrip()+"\n\n"+bib)
Path("double.tex").write_text(out)
Path("cor18.patch").write_text("".join(unified_diff(original.splitlines(True),out.splitlines(True),"a/double.tex","b/double.tex")))
print("double.tex",sha256(out.encode()).hexdigest())
