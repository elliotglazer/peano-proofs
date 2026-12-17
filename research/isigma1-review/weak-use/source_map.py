"""Index predecessor references and changes. Does not verify the mathematics."""
from collections import Counter
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3]
paths = dict(P1='verification/r32/earlier/schanuel-review.tex.txt',
    P3='releases/v1.23.0/schanuel.tex', P4='releases/v1.28.0/schanuel.tex',
    M='releases/v1.28.0/maxwell-pa.tex',
    E='releases/v1.28.0/erh-isigma1.tex',
    S0='research/isigma1/schanuel-isigma1.tex',
    S='verification/r32/earlier/pre-anchors/schanuel-isigma1.tex',
    SP='verification/r32/changes/schanuel-anchors.patch',
    Sf='verification/r32/earlier/pre-height/schanuel-isigma1.tex',
    SH='verification/r32/changes/schanuel-height.patch',
    Sr='releases/v1.28.0/schanuel-isigma1.tex')
hashes = dict(P1='4426c86f02ac009d1aa1f0544477612e5ddae2ad84778ec172dd98fdd74d99e3',
    P3='a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1',
    P4='26cbc647df849985d378c14d905703300459057b4901f82748657aec54a95559',
    M='4bf7614e5e4ebd00aab7a4ba091c8ccc6feefe5f2c8b7fd2d202a7a17bc1318a',
    E='4b3771ce84bca78b2643326f93705454d5a8074c5253e03d6255412374747f63',
    S0='65de1535b2516f7de44c7e2b4fa46ebc923881169331d4c3bca2d01c6b3498e3',
    S='4d1b069fd38efed88bb70f41bbc74b1bee6513e62ea0bc32c447ee5b7a6b86a5',
    SP='805de4ded5d2842ebe0cf6fc27845fe31c28157d2746d0521a82eeaeede2e040',
    Sf='815357e8e8264cc297b0447136da8e1b6006547c4c6ceb77d43849de43bc93c1',
    SH='693ebd2544cfe0ecf4ec5b24af654d59cf6260d91eb99db71dbbd7dfc0fc1664',
    Sr='7dee7287e6fd9a1d1224681efd139ac89f45952e9872527c2017d67f7a7dcc2f')

def sections(lines):
    n = 0
    out = []
    for line in lines:
        n += int(line.startswith('\\section{'))
        out.append(n)
    return out

def clean(source):
    return '\n'.join(re.sub(r'(?<!\\)%.*', '', line) for line in source.splitlines())

def entries(source):
    source = clean(source)
    sec = sections(source.splitlines())
    rx = r'\\cite(?:\[(.*?)\])?\{([^{}]+)\}'
    for match in re.finditer(rx, source, re.S):
        n = source.count('\n', 0, match.start()) + 1
        for key in match[2].split(','):
            yield (n, sec[n-1], key, ' '.join((match[1] or '').split()) or '-')

def changes(before, after):
    a, b = before.splitlines(), after.splitlines()
    secs = sections(a)
    by_section = Counter()
    for group in SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(1):
        edits = [entry for entry in group if entry[0] != 'equal']
        i, j = edits[0][1], edits[-1][2]
        k, l = edits[0][3], edits[-1][4]
        sec = secs[min(i,len(a)-1)]
        by_section[sec] += 1
        label = '%02d.%02d' % (sec, by_section[sec])
        def span(x,y):
            return '%d+' % x if x==y else '%d-%d' % (x+1,y)
        print(label,span(i,j),span(k,l),sep='\t')
    print('Changed groups by source section', dict(sorted(by_section.items())))

def apply_changes(src, patch, count):
    before = src.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    assert lines[:2] == ['--- before/schanuel-isigma1.tex\n', '+++ after/schanuel-isigma1.tex\n']
    out, pos, i, hunks = [], 0, 2, 0
    while i < len(lines):
        match = re.fullmatch(r'@@ -(\d+),(\d+) \+(\d+),(\d+) @@\n',lines[i])
        assert match
        a,n,b,m = map(int, match.groups())
        assert pos <= a-1
        out.extend(before[pos:a-1])
        assert len(out)==b-1
        pos, i = a-1, i+1
        while i < len(lines) and not lines[i].startswith('@@'):
            line = lines[i]
            assert line[0] in ' +-'
            if line[0] in ' -':
                assert before[pos]==line[1:]
                pos += 1
            if line[0] in ' +':
                out.append(line[1:])
            i += 1
        assert pos==a-1+n and len(out)==b-1+m
        hunks += 1
    assert hunks==count
    return ''.join(out+before[pos:])

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('rerun with assertions enabled')
    assert list(entries(r'X\cite[\S1]{PSPA}%\cite{PSPA}')) == [(1,0,'PSPA',r'\S1')]
    assert list(entries('\\cite[one\ntwo]{PSPArev,ERweak}')) == [
        (1,0,'PSPArev','one two'),(1,0,'ERweak','one two')]
    txt = {}
    for key, name in paths.items():
        data = (root / name).read_bytes()
        if sha256(data).hexdigest() != hashes[key]:
            raise ValueError('unreviewed version '+name)
        txt[key] = data.decode()
        print(key,hashes[key],name,sep='\t')
    assert apply_changes(txt['S'], txt['SP'], 4) == txt['Sf']
    print('S to Sf checked against four exact patch hunks')
    assert apply_changes(txt['Sf'], txt['SH'], 3) == txt['Sr']
    print('Sf to Sr checked against three exact patch hunks')
    assert list(entries(txt['Sf'])) == list(entries(txt['Sr']))
    print('S line\tSf and Sr line\tsection\tkey\tlocator')
    counts = Counter()
    before, after = list(entries(txt['S'])), list(entries(txt['Sf']))
    assert len(before)==len(after)
    for row, new in zip(before,after):
        assert row[1:]==new[1:]
        counts[row[2]] += 1
        if row[2] in ('PSPA','PSPArev','ERweak'):
            print(row[0],new[0],*row[1:],sep='\t')
    for key in ('PSPA','PSPArev','ERweak'):
        # exclude the width argument of thebibliography and count one bibitem
        for version in ('S','Sf','Sr'):
            body = clean(txt[version]).replace(r'\begin{thebibliography}{PSPA}', '')
            assert body.count('{'+key+'}') == counts[key]+1
    print('Reference counts',dict(sorted(counts.items())))
    for s,t in [('P1','P3'),('P3','P4'),('S0','S'),('S','Sf'),('Sf','Sr')]:
        print('group',s,t,sep='\t')
        changes(txt[s],txt[t])

