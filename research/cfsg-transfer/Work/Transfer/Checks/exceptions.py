"""Search for mathematical operations needing separate interpretation in the classification source.

Usage: python exceptions.py /path/to/CFSG output.tsv
All matches are candidates. This is not a parser, a theorem-dependence test or a correctness proof.
"""
from pathlib import Path
import hashlib
import collections
import re
import sys
import subprocess
import tempfile
REV = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
TERMS = {
   'descent': r'WellFounded\w*|Acc\.rec\w*|termination_by|decreasing_by|Nat\.(?:decreasingInduction\w*|find\w*|strongRec\w*|strong_induction\w*|sInf\w*|exists_least\w*|minimal\w*)|IsWellFounded\w*',
   'choice': r'zorn\w*|Zorn\w*|maximalChain|Cardinal\w*|Ordinal\w*|Choice|Countable\w*|Uncountable\w*|encodable|Ultrafilter\w*|CompactSpace|IsCompact\w*|DirectedSystem|DirectLimit\w*|IsInductiveLimit',
   'chains': r'Noetherian\w*|IsNoetherian\w*|isNoetherian\w*|Artinian\w*|IsArtinian\w*|Jacobson\w*|Hilbert\w*|IsMaximal|IsPrime|IsAlgebraicClosure|IsAlgebraicExtension|IsTranscendental\w*|TranscendenceBasis\w*',
   'limits': r'Filter|atTop|atBot|IsClosed|IsOpen|IsConnected|IsPreconnected|UniformSpace|Tendsto\w*|Summable\w*|HasSum\w*|tsum\w*|MeasureTheory|ProbabilityTheory|Fintype\.ofInfinite|TopologicalSpace|Continuous\w*|CompleteSpace|Cauchy\w*|Analytic\w*|HasDeriv\w*|limsup|liminf|IsCompact|IsBounded|IsLocallyConstant|tendsto\w*',
   'numbers': r'NumberField\w*|CyclotomicField\w*|AlgebraicNumber\w*|IsIntegralClosure\w*|IsIntegrallyClosed\w*|Padic\w*|PadicInt\w*|PadicVal\w*|padicVal\w*|IsLocalRing\w*|Henselian\w*|Valuation\w*|IsDiscreteValuationRing|IsDedekindDomain\w*|IsPrincipalIdealRing\w*|IsGalois\w*|IsAdjoinRoot\w*|Zsqrtd\w*|ℚ_\w*|ℤ_\w*',
   'syntax': r'partial|axiom|sorry|admit|implemented_by|extern|native_decide|ofReduceBool|ofReduceNat|reduceBool|reduceNat|trustCompiler|ofScientific|sorryAx|unsafe|\+native',
   'size': r'sInf|sSup|sInf\w*|sSup\w*|BddAbove|BddBelow|iSup|iInf|IsLUB|IsGLB|Nat\.sSup\w*',
   'systems': r'FreeProduct\w*|Amalgamated\w*|Amalgam\w*|Abelianization\w*|Subgroup\.normalClosure|FreeAbelianGroup|GroupCohomology\w*|groupCohomology|groupHomology|CategoryTheory|ProjectiveResolution|DerivedCategory|TensorAlgebra|CliffordAlgebra|PowerSeries\w*|LaurentSeries\w*|Multiset\.strongInduction\w*|IsPreprimitive|Transfinite\w*',
}
pattern=re.compile(b'(?<![A-Za-z0-9_])(?:'+b'|'.join(b'(?P<'+k.encode()+b'>'+v.encode()+b')' for k,v in TERMS.items())+b')(?![A-Za-z0-9_])')
# Handle common line comments, nested block comments and ordinary strings.
punct = re.compile(br'/-|-/|--|"(?:[^"\\]|\\.)*"')
module = re.compile(rb'^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+')
def code(b):
    depth = 0
    for n,line in enumerate(b.split(b'\n'),1):
        if not depth and module.match(line):
            continue
        if not depth and not pattern.search(line) and b'/-' not in line:
            continue
        parts=[]
        i=0
        for m in punct.finditer(line):
            op=m[0]
            if depth:
                if op==b'/-':
                    depth+=1
                elif op==b'-/':
                    depth-=1
                    if depth==0:
                        i=m.end()
            else:
                parts.append(line[i:m.start()])
                if op==b'--':
                    i=len(line)
                    break
                if op==b'/-':
                    depth=1
                i=m.end()
        if not depth:parts.append(line[i:])
        actual=b' '.join(parts)
        for m in pattern.finditer(actual):
            yield n,m.lastgroup,m[0].decode('utf8')
def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    git=['git','--no-lazy-fetch','-C',sys.argv[1]]
    dst=Path(sys.argv[2])
    tree=subprocess.check_output(git+['ls-tree','--full-tree','-r',REV,'--','CFSG','Certificates','CFSG.lean','CFSGWithCertificates.lean','Certificates.lean'])
    rows=[(x.split()[2],x.split(b'\t')[1].decode('utf8')) for x in tree.splitlines() if x.endswith(b'.lean')]
    counts=collections.Counter()
    with tempfile.TemporaryFile() as f, dst.open('w',encoding='utf8',newline='\n') as out:
        for oid,name in rows:f.write(oid+b'\n')
        f.seek(0)
        with subprocess.Popen(git+['cat-file','--batch'],stdin=f,stdout=subprocess.PIPE) as p:
            for j,(oid,name) in enumerate(rows):
                h,kind,size=p.stdout.readline().split()
                assert h==oid and kind==b'blob'
                b=p.stdout.read(int(size))
                assert p.stdout.read(1)==b'\n'
                assert hashlib.sha1(b'blob '+size+b'\0'+b).hexdigest()==oid.decode()
                if j%10000==0:print(j,flush=True)
                if not pattern.search(b):continue
                for no,cat,tok in code(b):
                    counts[cat]+=1
                    print(name,no,cat,tok,sep='\t',file=out)
            assert p.wait()==0
    print(len(rows),counts,hashlib.sha256(dst.read_bytes()).hexdigest())
if __name__=='__main__':main()
