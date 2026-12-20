"""Check the files and arithmetic of abc-isigma1-v1.0.0.

The default mode needs Python 3.11 or later and only the standard library.
Use --pdf for a separate stream, link and rendering check. Use --draft first
or --draft second to write the corresponding working TeX bytes to stdout.
"""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import sys

sys.dont_write_bytecode = True
from constants import report, require

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = ROOT / 'releases/abc-isigma1-v1.0.0'
TEX = PAPER / 'abc.tex'
PDF = PAPER / 'abc.pdf'
TEXT_HASH = '31ad7644fc7077aa2f772cf627dbc6e8988ce14aa3e50567d789f32b29654a4e'
PDF_HASH = 'd9868f5bad9270cc992a01b2c5a594227086fdc49802a8ba7a7306315c40cac5'
RGB = '1b1955e767c33eb64792ca0d6dbfff9e7db64b868d02944058d886434d05d4ed'
DRAFTS = {'first': '58156a957e0441bc3150ab7a5ac5e0ce7c20babc62373c7d5acf8636ab9b4eeb',
          'second': '8b3d6f45723e0d51841813601823783d8ca49c7bb6b703ab6e9f25b48d361567'}


def sha(data):
    return sha256(data).hexdigest()


def sums(name):
    paths = set()
    for row in (HERE / name).read_text(encoding='utf8').splitlines():
        digest, rel = row.split('  ', 1)
        path = PurePosixPath(rel)
        require(not path.is_absolute() and '..' not in path.parts and ':' not in rel
                and path.as_posix() == rel and '\\' not in rel, 'relative path')
        f = ROOT / path
        require(f not in paths and f.is_file() and not f.is_symlink(), rel)
        require(sha(f.read_bytes()) == digest, 'SHA-256 ' + rel)
        paths.add(f)
    return paths


def restore(source, entry, digest):
    require(entry['sha256'] == digest, 'draft checksum record')
    lines = source.decode('utf8').splitlines(keepends=True)
    parts = []
    end = 0
    for i, j, text in entry['changes']:
        require(end <= i <= j <= len(lines) and isinstance(text, str), 'draft range')
        parts.extend(lines[end:i])
        parts.append(text)
        end = j
    parts.extend(lines[end:])
    result = ''.join(parts).encode('utf8')
    require(sha(result) == digest, 'draft contents')
    return result


def arithmetic():
    current = sums('SHA256SUMS')
    expected = {TEX, PDF} | {f for f in HERE.rglob('*')
                              if f.is_file() and '__pycache__' not in f.parts}
    expected.remove(HERE / 'SHA256SUMS')
    require(current == expected and sum(f.suffix == '.md' for f in current) == 12,
            'handoff inventory')
    previous = sums('INPUTS.sha256')
    require(not (current & previous), 'input versions')
    for k in ('releases/v1.28.0/abc4.tex', 'releases/flt-isigma1-v1.0.0/flt.tex',
              'releases/v1.28.0/erh-isigma1.tex', 'research/erh/erh.tex'):
        require(ROOT / k in previous, 'source ' + k)
    source = TEX.read_bytes()
    require(sha(source) == TEXT_HASH and sha(PDF.read_bytes()) == PDF_HASH, 'release pair')
    require(len(source.splitlines()) == 2691, 'source locations')
    for token in (rb'\newcommand{\TK}{2^{2^{2^{2^{168N+590}}}}}',
                  rb'c^{100N-99}\le\rad(abc)^{100N}', rb'M=\lceil99N/100\rceil',
                  rb'Nu+99((N-1)u-v)', rb'\label{A:obs}', rb'\label{A:aux}',
                  rb'\label{A:end}'):
        require(token in source, 'missing formula or locator ' + str(token))
    require(report().encode('utf8') == (HERE / 'constants.txt').read_bytes(), 'arithmetic log')
    obj = json.loads((HERE / 'drafts.json').read_bytes())
    require(obj['base'] == TEXT_HASH and set(obj['drafts']) == set(DRAFTS), 'draft index')
    drafts = {k: restore(source, obj['drafts'][k], v) for k, v in DRAFTS.items()}
    broken = obj['drafts']['second']
    broken['changes'][0][2] += 'x'
    try:
        restore(source, broken, DRAFTS['second'])
    except ValueError as exc:
        require(str(exc) == 'draft contents', 'wrong draft diagnostic')
    else:
        raise ValueError('corrupt draft accepted')
    return drafts, len(current), len(previous)


def table(file):
    with (HERE / file).open('r', encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def deref(obj):
    return obj.get_object() if hasattr(obj, 'get_object') else obj


def printing():
    import pypdf
    import pypdfium2 as pm

    records = table('pages.tsv')
    book = pypdf.PdfReader(PDF)
    names = {k: book.get_destination_page_number(v) for k, v in book.named_destinations.items()}
    require(len(names) == 130 and all(0 <= x < 34 for x in names.values()), 'destinations')
    web, internal = [], 0
    digest = sha256()
    with pm.PdfDocument(PDF) as doc:
        require(len(records) == len(book.pages) == len(doc) == 34, 'page count')
        for number, (record, page) in enumerate(zip(records, book.pages, strict=True), 1):
            require(int(record['page']) == number and
                    sha(page.get_contents().get_data()) == record['stream_sha256'], 'stream')
            for slot, ref in enumerate(deref(page.get('/Annots', [])), 1):
                obj = deref(ref)
                action = deref(obj.get('/A', {}))
                kind = action.get('/S', '/GoTo' if '/Dest' in obj else '')
                require(obj.get('/Subtype') == '/Link' and '/Next' not in action and
                        '/AA' not in obj and not ('/Dest' in obj and '/A' in obj), 'action')
                if kind == '/URI':
                    web.append(dict(page=str(number), slot=str(slot), target=str(deref(action['/URI']))))
                else:
                    require(kind == '/GoTo', 'internal action')
                    dest = deref(obj.get('/Dest', action.get('/D')))
                    n = (book.get_page_number(deref(dest[0])) if isinstance(dest, list) and dest
                         else names.get(str(dest)))
                    require(n is not None and 0 <= n < 34, 'internal page')
                    internal += 1
            p = doc[number - 1]
            try:
                bitmap = p.render(scale=108/72)
                try:
                    with bitmap.to_pil().convert('RGB') as im:
                        pixels = im.tobytes()
                        require(sha(pixels) == record['rgb_sha256'], 'pixels ' + str(number))
                        digest.update(pixels)
                finally:
                    bitmap.close()
            finally:
                p.close()
    book.close()
    require(web == table('web.tsv') and len(web) == 9 and internal == 166, 'link table')
    require(digest.hexdigest() == RGB, 'whole rendering')
    print('34 page streams and RGB images at 108 dpi, 166 internal links and 9 URI links agree.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--pdf', action='store_true')
    mode.add_argument('--draft', choices=DRAFTS)
    args = parser.parse_args()
    drafts, current, previous = arithmetic()
    if args.draft:
        sys.stdout.buffer.write(drafts[args.draft])
        return
    print('abc-isigma1-v1.0.0: %d release files, %d inputs, 2 drafts, 12 mathematical records.' %
          (current, previous))
    print(report(), end='')
    print('Rejected a corrupted TeX revision. AI1-AI5 are informal mathematical arguments.')
    if args.pdf:
        printing()


if __name__ == '__main__':
    main()
