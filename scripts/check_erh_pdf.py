"""Optional PDF inspection, using pypdf. A second input is a clean rebuild."""
from hashlib import sha256
from pathlib import Path
import json
import logging
import sys

import pypdf

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'releases/v1.24.0'
DOC = ROOT / 'verification/erh'
logging.getLogger('pypdf').setLevel(logging.ERROR)


def require(value, why):
    if not value:
        raise ValueError(why)


def inspect(path):
    reader = pypdf.PdfReader(path)
    names = reader.named_destinations
    for dest in names.values():
        page = reader.get_destination_page_number(dest)
        require(page is not None and 0 <= page < len(reader.pages), 'page index')
    external = set()
    internal = []
    bodies = []
    heads = []
    require(not reader.is_encrypted and reader.metadata.title ==
            'The extended Riemann hypothesis in Peano arithmetic', 'PDF identity')
    for i, page in enumerate(reader.pages, 1):
        bounds = [float(v) for v in page.mediabox]
        require(bounds == [0, 0, 612, 792] and not page.rotation, 'page dimensions')
        b = page.get_contents().get_data()
        require(len(b) > 300 and len(page.extract_text().strip()) > 160, f'sparse page {i}')
        bodies.append(sha256(b).hexdigest())
        for ref in page.get('/Annots', []):
            annotation = ref.get_object()
            action = annotation['/A']
            if action['/S'] == '/URI':
                url = str(action['/URI'])
                require(url.startswith(('https://github.com/', 'https://doi.org/',
                                        'https://www.andrew.cmu.edu/')), 'URI type')
                external.add(url)
            else:
                dest = action['/D']
                require(action['/S'] == '/GoTo' and dest in names, 'internal link')
                internal.append([i, str(dest), reader.get_destination_page_number(names[dest]) + 1])
    for item in reader.outline:
        if not isinstance(item, list):
            heads.append([str(item.title), reader.get_destination_page_number(item) + 1])
    print(len(bodies), 'pages,', len(heads), 'top-level bookmarks,',
          len(names), 'named targets,', len(internal), 'internal links,',
          len(external), 'distinct URLs')
    require(len(heads) == 18 and len(bodies) == 162, 'section or page count')
    return {'contents': bodies, 'headings': heads, 'links': internal, 'urls': sorted(external),
            'targets': {name: reader.get_destination_page_number(dest) + 1
                        for name, dest in names.items()}}


def main():
    print('pypdf', pypdf.__version__)
    ref = inspect(BASE / 'erh.pdf')
    expected = json.loads((DOC / 'pages.json').read_bytes())
    require(expected == ref, 'original PDF inspection')
    if len(sys.argv) > 1:
        require(len(sys.argv) == 2, 'expected at most one rebuilt PDF')
        actual = inspect(Path(sys.argv[1]))
        require(ref == actual, 'rebuild differs, inspect before relying on it')
        print('All decompressed page streams, links, headings and target pages agree.')


if __name__ == '__main__':
    main()
