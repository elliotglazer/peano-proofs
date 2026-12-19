"""Index named sources by literal terms. Never execute or elaborate the inspected files."""
import collections,hashlib,os,pathlib,re,subprocess,sys,tempfile
from pathlib import Path
os.environ['GIT_NO_LAZY_FETCH']='1'
rev='a41915e0ff87cecea74bdae2913db9b498a39c90'
git=['git','--no-lazy-fetch','-C',sys.argv[1]]
out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
assert subprocess.check_output(git+['rev-parse',rev]).decode().strip()==rev
order=['CFSG','Certificates','CFSG.lean','CFSGWithCertificates.lean','Certificates.lean']
ls=subprocess.check_output(git+['ls-tree','--full-tree','-r',rev,'--',*order])
entries=[(x.split()[2],x.split(b'\t')[1].decode('utf8')) for x in ls.splitlines() if x.endswith(b'.lean')]
terms=('AlgebraicClosure IsAlgClosed IsAlgebraic AlgebraicGeometry FieldTheory IsPreconnected FreeGroup FreeAbelianGroup FreeMonoid MonoidAlgebra '
       'PresentedGroup Presentations IsNoetherian DirectLimit Nat.find Classical.choose Classical.choice Exists.choose '
       'Ordinal Infinite Topology Zorn zorn_subset_nonempty WellFounded.fix WellFoundedRelation WellFounded.induction CompactSpace '
       'Complex CharZero NumberField Real Rational ℝ ℂ ℚ NNReal Cardinal Module.finrank Transfinite Real.sqrt '
       'MeasureTheory IsLocalRing IsIntegrallyClosed noncomputable maximalChain IsCompact IsConnected '
       'Filter.Tendsto Nat.strong_induction_on Nat.strongRecOn Nat.decreasingInduction Nat.strongRec Nat.strong_induction '
       'native_decide decide +kernel axiom sorry admit unsafe run_tac').split()
atom=re.compile(rb'(?<![A-Za-z0-9_])(?:'+b'|'.join(re.escape(w.encode()) for w in terms)+rb')(?![A-Za-z0-9_])')
imports=re.compile(rb'^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+(?:all[ \t]+)?([^ \t\r\n]+)',re.M)
module=re.compile(rb'^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+[^\n]*\n',re.M)
tally=collections.Counter()
summary=hashlib.sha256()
with tempfile.TemporaryFile() as requested,(out/'sources.tsv').open('w',encoding='utf8',newline='\n') as meta,(out/'imports.tsv').open('w',encoding='utf8',newline='\n') as edges:
 for oid,n in entries: requested.write(oid+b'\n')
 requested.seek(0)
 with subprocess.Popen(git+['cat-file','--batch'],stdin=requested,stdout=subprocess.PIPE) as proc:
  for index,(oid,n) in enumerate(entries):
   parts=proc.stdout.readline().split()
   assert parts[:2]==[oid,b'blob'],(n,parts)
   src=proc.stdout.read(int(parts[2]))
   assert proc.stdout.read(1)==b'\n'
   assert hashlib.sha1(b'blob '+parts[2]+b'\0'+src).hexdigest()==oid.decode()
   dep=imports.findall(src)
   edges.write(n+'\t'+b'\t'.join(dep).decode('utf8')+'\n')
   hits=collections.Counter(atom.findall(module.sub(b'',src)))
   tally.update(hits.keys())
   line='\t'.join([n,oid.decode(),str(len(src)),str(src.count(b'\n')+int(not src.endswith(b'\n'))),' '.join(k.decode()+':'+str(v) for k,v in sorted(hits.items()))])+'\n'
   meta.write(line)
   summary.update(line.encode('utf8'))
   if index%10000==0:print(index,n,flush=True)
  assert proc.wait()==0
print(len(entries),summary.hexdigest(),tally)
