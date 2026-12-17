"""Rebuild the single paper in isolation and check pages, labels, and PDF links."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import PIL
from PIL import Image, ImageChops, ImageOps
import pypdf
import pypdfium2 as pm

from print_r32 import inspect, table, render
from release_text import ROOT, require, digest

EDITION = ROOT / 'releases/v1.39.0'


def save(directory, name, fields, rows):
    t = '\t'.join(fields.split()) + '\n'
    t += ''.join('\t'.join(map(str, v)) + '\n' for v in rows)
    (directory / name).write_bytes(t.encode('utf8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--gallery', action='store_true')
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--font-dir', type=Path, help='local Latin Modern OpenType directory, if needed')
    opt = parser.parse_args()
    opt.out.mkdir(parents=True, exist_ok=True)
    version = subprocess.check_output(['tectonic', '--version']).decode().strip()
    print(version, 'Python', sys.version.split()[0], 'pypdf', pypdf.__version__,
          'pypdfium2', pm.PYPDFIUM_INFO, 'PDFium', pm.PDFIUM_INFO, 'Pillow', PIL.__version__, flush=True)
    source = (EDITION / 'density.tex').read_bytes()
    pdf = EDITION / 'density.pdf'
    with TemporaryDirectory() as work:
        d = Path(work)
        (d / 'density.tex').write_bytes(source)
        args = ['tectonic', '--keep-logs', '--keep-intermediates']
        if opt.offline:
            args.append('-C')
        if opt.font_dir:
            args.extend(['-Z', 'search-path=' + str(opt.font_dir.resolve())])
        proc = subprocess.run([*args, 'density.tex'], cwd=d,
                              env=dict(os.environ, SOURCE_DATE_EPOCH='1797490800'),
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        require(proc.returncode == 0, proc.stdout.decode('utf8', 'replace')[-1400:])
        log = (d / 'density.log').read_text('utf8', errors='replace')
        for word in ['Overfull', 'Missing character', 'Undefined control sequence',
                     'There were undefined', 'multiply defined', 'unresolved references',
                     'Fatal error', 'Token not allowed in a PDF string', 'Rerun to get']:
            require(word not in log, word)
        orig, jumps, urls = inspect(pdf)
        new, other, links = inspect(d / 'density.pdf')
        require((jumps, urls) == (other, links), 'links changed')
        labels = table((d / 'density.aux').read_text('utf8'), source.decode('utf8'), orig)
        loc = orig.named_destinations
        for k, (_, page, addr, _) in labels.items():
            # A heading at a page boundary may have a preceding anchor in
            # some classes. Here we require the indicated page itself.
            require(1 + orig.get_destination_page_number(loc[addr]) == int(page), 'anchor page ' + k)
        with pm.PdfDocument(pdf) as a, pm.PdfDocument(d / 'density.pdf') as b:
            require(len(orig.pages) == len(new.pages) == len(a) == len(b), 'page counts')
            rgb = hashlib.sha256()
            sheets = []
            for i in range(len(a)):
                x, y = render(a, i), render(b, i)
                require(x.size == y.size and ImageChops.difference(x,y).getbbox() is None,
                        'rendered difference on page ' + str(i+1))
                bits = x.tobytes()
                rgb.update(bits)
                bbox = ImageOps.invert(x.convert('L')).getbbox()
                require(bbox is not None, 'blank page ' + str(i+1))
                l,t,r,bot = bbox
                margins = (l,t,x.width-r,x.height-bot)
                require(min(margins) >= 12, 'margin ' + str(i+1))
                sheets.append((i+1, *margins, digest(bits)))
                if opt.gallery:
                    if i % 25 == 0:
                        gallery = Image.new('RGB', (900,1175), '#d7dddf')
                    gallery.paste(ImageOps.contain(x,(177,232)), ((i%5)*180,((i%25)//5)*235))
                    if i%25 == 24 or i == len(a)-1:
                        gallery.save(opt.out / ('pages-%02d.png' % (i//25+1)))
        row = ('density',len(sheets),len(labels),len(jumps),len(urls),
               ','.join(str(min(c)) for c in list(zip(*sheets))[1:5]),
               digest(source),digest(pdf.read_bytes()),rgb.hexdigest())
        save(opt.out, 'build.tsv', 'article pages labels jumps urls margins tex pdf rgb', [row])
        save(opt.out, 'labels.tsv', 'label print_number page target line', ((k,*v) for k,v in labels.items()))
        save(opt.out, 'urls.tsv', 'page url', urls)
        save(opt.out, 'jumps.tsv', 'page target', jumps)
        save(opt.out, 'pages.tsv', 'page left top right bottom rgb', sheets)
        print(*row)


if __name__ == '__main__':
    main()
