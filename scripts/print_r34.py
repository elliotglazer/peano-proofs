"""Rebuild a pair of Peano proofs papers with the R32 audit."""
from argparse import ArgumentParser
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import print_r32 as r

def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('out', type=Path)
    cli.add_argument('--gallery', action='store_true')
    cli.add_argument('--cache', type=Path)
    cli.add_argument('--offline', action='store_true')
    options = cli.parse_args()
    options.out.mkdir(parents=True, exist_ok=True)
    r.RELEASE = r.ROOT/'releases/v1.30.0'
    print('Python',sys.version.split()[0],'pypdf',r.pypdf.__version__,
          'pypdfium2',r.pm.PYPDFIUM_INFO, 'PDFium',r.pm.PDFIUM_INFO,
          'Pillow',r.PIL.__version__,flush=True)
    print('article\tpages\tlabels\tjumps\turls\tmargins\ttex\tpdf\trgb',flush=True)
    with TemporaryDirectory() as tmp:
        for name in ('ordered-squares', 'paired'):
            r.proof(name,options.out, Path(tmp), options)

if __name__ == '__main__':
    main()
