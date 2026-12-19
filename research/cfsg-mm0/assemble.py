"""Assemble one self-contained LaTeX file including the earlier proof texts."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
old = here.parent / "cfsg-isigma1" / "editor" / "sections"


def pieces():
    parts = sorted((here / "parts").glob("*.tex"))
    for path in parts:
        if path.name == "18-layer.tex":
            continue
        yield path.read_bytes()
        if path.name == "08-fields.tex":
            text = (old / "01-question.tex").read_bytes()
            start = text.index(br"\subsection{Field convention")
            assert br"\label{cf:towers}" in text[start:]
            yield text[start:].replace(br"\label{cf:towers}", b"")
            for k in range(2, 21):
                src, = old.glob(f"{k:02}-*.tex")
                yield src.read_bytes()
                if k == 11:
                    yield (here / 'parts' / '18-layer.tex').read_bytes()


def assemble():
    return b"\n".join(pieces())


if __name__ == "__main__":
    sys.stdout.buffer.write(assemble())
