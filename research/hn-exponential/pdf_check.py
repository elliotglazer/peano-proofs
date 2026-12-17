"""Optional validation of the print record. pypdf 6.21.4, pypdfium2 5.13.0, Pillow 13.0.0."""
from hashlib import sha256
from pathlib import Path
import csv

from pypdf import PdfReader
import pypdfium2 as pm

ROOT = Path(__file__).resolve().parents[2]
PAPER = 'releases/v1.40.0/double.pdf'
PUBLIC = ROOT/'verification/public'


def audit():
    raw = (ROOT/PAPER).read_bytes()
    tex = (ROOT/PAPER).with_suffix('.tex').read_bytes()
    h = sha256(raw).hexdigest()
    doc = PdfReader(ROOT/PAPER)
    count = 0
    uris, fonts = [], set()
    for i, p in enumerate(doc.pages, 1):
        for ref in p.get('/Annots', []):
            a = ref.get_object()
            assert a['/Subtype'] == '/Link'
            act = a.get('/A', {})
            assert act.get('/S', '') in ('', '/GoTo', '/URI')
            if act.get('/S') == '/URI':
                uri = str(act['/URI'])
                assert uri.startswith('https://') and uri.encode('ascii') in tex
                uris.append((PAPER, str(i), uri))
            else:
                name = a.get('/Dest', act.get('/D'))
                assert name in doc.named_destinations
                assert 0 <= doc.get_destination_page_number(doc.named_destinations[name]) < len(doc.pages)
            count += 1
        for obj in p['/Resources']['/Font'].get_object().values():
            font = obj.get_object()
            if '/DescendantFonts' in font:
                font = font['/DescendantFonts'][0].get_object()
            desc = font['/FontDescriptor'].get_object()
            assert any(key in desc for key in ('/FontFile', '/FontFile2', '/FontFile3'))
            fonts.add(str(font['/BaseFont']))
    assert (len(doc.pages), len(doc.named_destinations), len(fonts), count, len(uris)) == (36, 163, 29, 194, 19)
    rgb = sha256()
    with pm.PdfDocument(raw) as pdf:
        assert len(pdf) == len(doc.pages)
        for i in range(len(pdf)):
            page = pdf[i]
            bitmap = page.render(scale=1.5)
            im = bitmap.to_pil().convert('RGB')
            rgb.update(im.tobytes())
            im.close()
            bitmap.close()
            page.close()
    return [PAPER, h, h, '36', '108', rgb.hexdigest(), '194', '19', '0'], uris


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled')
    row, links = audit()
    with (PUBLIC/'page-images.tsv').open(encoding='utf8', newline='') as f:
        assert [r for r in csv.reader(f, delimiter='\t') if r[0] == PAPER] == [row]
    with (PUBLIC/'v140-links.tsv').open(encoding='utf8', newline='') as f:
        assert [tuple(r) for r in csv.reader(f, delimiter='\t')][1:] == links
    print('36 pages at 108 dpi, 29 embedded fonts, 175 internal and 19 web links checked.')
    print('SHA256 of concatenated RGB samples:', row[5])
