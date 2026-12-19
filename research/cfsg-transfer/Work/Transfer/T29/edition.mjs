// Additional small fixed computations for Sections 12 and 13.
// From research/cfsg-transfer run node Work/Transfer/T29/edition.mjs
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'

const root = new URL('../../../', import.meta.url)
function read(path, digest) {
  const b = readFileSync(new URL(path, root))
  assert.equal(createHash('sha256').update(b).digest('hex'), digest)
  return JSON.parse(b)
}
const half = read('B4/data/half-certificate.json',
  '95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0')
const {rows} = read('Shared/catalogue_data/words.json',
  '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')
assert.equal(half.revision, '8da081f38942c3b2b4930ac863f772106d6ef9d8')
const range = n => Array.from({length:n}, (_,i)=>i)
const key = v => v.join(',')
const zeros = n => Array(n).fill(0)
const unit = (n,i) => range(n).map(j=>Number(i===j))
const negative = f => assert.throws(f, assert.AssertionError)
const multiset = ws => ws.map(key).sort()

// Match each diagram as a multiset, including multiplicities and signs.
function diagrams() {
  assert.equal(rows.length, 26)
  let gens = 0, rels = 0, letters = 0
  for (const {generators:d, words} of rows) {
    gens += d
    rels += words.length
    for (const w of words) {
      assert(w.every(t=>Number.isInteger(t) && t>=0 && t<2*d))
      letters += w.length
    }
  }
  assert.deepEqual([gens,rels,letters], [124,707,8422])
  const sub = rows[8].words.filter(w=>w.every(t=>t<4))
  assert.deepEqual(multiset(sub), multiset(rows[4].words))
  console.log('Signed totals', rows.length, gens, rels, letters, 'embedded words at 8', sub.length)
  const cases = [
    [19,'d',['cba','efgj','hi'],['abcdefh'.repeat(9)]],
    [20,'d',['cbakl','efgj','hi'],['l'+'hfedcba'.repeat(9),'dcbakldefgjdhi'.repeat(17)]],
    [24,'e',['dcba','fgh','ijk'],['edcfghi'.repeat(9),'edcfijk'.repeat(9)]],
    [25,'a',['bcde','fghi','jkl'],['ajklbcf'.repeat(9)]]
  ]
  for (const [row,x,arms,extras] of cases) {
    const alphabet = [...x+arms.join('')].sort()
    const even = row===20
    const edges = arms.flatMap(a=>[...a].map((c,j)=>[(x+a)[j],c].sort().join('')))
    const words = even ? [] : alphabet.map(c=>c+c)
    for (const a of alphabet) for (const b of alphabet) if (a<b)
      words.push((a+b).repeat(edges.includes(a+b)?3:2))
    if (!even) words.push(arms.map(a=>x+a.slice(0,2)).join('').repeat(10))
    words.push(...extras)
    const signed = []
    for (const w of words) {
      assert([...w].every(c=>alphabet.includes(c)))
      if (!even) signed.push([...w].map(c=>2*alphabet.indexOf(c)))
      else {
        assert.equal(w.length%2,0)
        for (const parity of [0,1])
          signed.push([...w].flatMap((c,j)=>c==='a'?[]:[2*(alphabet.indexOf(c)-1)+(1+j+parity)%2]))
      }
    }
    assert.equal(alphabet.length-Number(even), rows[row].generators)
    const compare = () => assert.deepEqual(multiset(signed), multiset(rows[row].words))
    compare()
    console.log('Diagram', row, signed.length, signed.flat().length)
    signed.at(-1)[0] ^= 1
    negative(compare)
  }
}

// Substitute the reflection at the highest root into the spider.
function spider() {
  const labels = 'bcdefh', edges = ['bc','cd','de','ef','dh']
  function act(i,word) {
    const v = unit(6,i)
    for (const s of word) {
      const j = labels.indexOf(s)
      assert(j>=0)
      v[j] = -v[j]
      for (const edge of edges) if (edge.includes(s))
        v[j] += v[labels.indexOf(edge.replace(s,''))]
      if (!v[j]) v[j] = 0  // normalize negative zero
    }
    return v
  }
  const f = 'cdefhdcedh'
  assert.deepEqual(act(0,f), [1,2,3,2,1,2])
  const w = 'dcbdefdhi'.repeat(10).replaceAll('i',[...f].reverse().join('')+'b'+f)
  assert.equal(w.length,290)
  for (const i of range(6)) assert.deepEqual(act(i,w), unit(6,i))
  assert.equal(act(2,w.slice(1))[2], -1)
  console.log('Replaced spider',w.length,'identity on 6 columns, first deletion negates D')
}

function cartan(type) {
  const r = Number(type[1]), C = range(r).map(i=>unit(r,i).map(x=>2*x))
  const edges = type==='D4'?[[0,2],[1,2]]:type[0]==='E'?[[0,2],[1,3]]:[]
  for (let i=edges.length;i<r-1;i++) edges.push([i,i+1])
  for (const [i,j] of edges) C[i][j]=C[j][i]=-1
  if (type==='C2') C[1][0]=-2
  if (type==='G2') C[1][0]=-3
  if (type==='F4') C[1][2]=-2
  return C
}
const step = (v,c,a) => v.map((x,j)=>x+a*c[j])
function orbit(C, starts) {
  const ws = starts.slice()
  const loc = new Map(ws.map((v,j)=>[key(v),j]))
  for (const w of ws) for (const [i,c] of C.entries()) {
    const v = step(w,c,-w[i])
    if (!loc.has(key(v))) {
      loc.set(key(v),ws.length)
      ws.push(v)
      assert(ws.length<=240)
    }
  }
  return [ws,loc]
}

// Sparse columns, zero or one output per elementary column.
function mixed(type,mode,dimension) {
  const C=cartan(type), r=C.length, nodes=range(r)
  const full = mode==='full'
  const starts = type==='E6'?[0]:type==='E7'?[6]:[3,1,0]
  const [ws,loc] = orbit(C,full?C:starts.map(i=>unit(r,i)))
  if (type==='E6' && mode==='twist') for (const v of ws.slice()) {
    const u=v.map(a=>-a)
    assert(!loc.has(key(u)))
    loc.set(key(u),ws.length)
    ws.push(u)
  }
  const m=ws.length
  if (full) for (const i of nodes) ws.push(zeros(r))
  assert.equal(ws.length,dimension)
  const cols=(s,i)=>ws.map((v,j)=>{
    if (j>=m) return C[i][j-m]?[[loc.get(key(C[i].map(x=>s*x))),Math.abs(C[i][j-m])]]:[]
    const y = step(v,C[i],s)
    if (full && y.every(x=>!x)) return [[m+i,1]]
    if (!full) {
      assert(Math.abs(v[i])<=1)
      if (v[i]!==-s) return []
      assert(loc.has(key(y)))
      return [[loc.get(key(y)),type==='E6' && j>=27?-1:1]]
    }
    if (!loc.has(key(y))) return []
    let t=1
    while (loc.has(key(step(v,C[i],-s*t)))) ++t
    return [[loc.get(key(y)),t]]
  })
  const E=nodes.map(i=>cols(1,i)), F=nodes.map(i=>cols(-1,i))
  function bracket(i,j,l) {
    const out=zeros(dimension)
    for (const [a,b,x] of [[E[i],F[j],1],[F[j],E[i],-1]])
      for (const [t,k] of b[l]) for (const [u,d] of a[t]) out[u]+=x*k*d
    if (i===j) out[l]-=ws[l][i]
    assert(out.every(x=>x===0))
  }
  for (const i of nodes) for (const j of nodes)
    for (let l=0;l<dimension;l++) bracket(i,j,l)
  let arrows=0
  if (mode==='twist') {
    const pi = type==='E6'?[5,1,4,3,2,0]:[3,0,2,1]
    const perm = ws.map(v=>{
      const u=zeros(r)
      for (const i of nodes) u[pi[i]]=v[i]
      assert(loc.has(key(u)))
      return [loc.get(key(u)),type==='E6'?(-1)**(v[1]+v[2]+v[3]+v[4]):1]
    })
    for (const X of [E,F]) for (const i of nodes) for (let j=0;j<m;j++) {
      const [pj,f]=perm[j], opposite=X[pi[i]][pj]
      assert.equal(X[i][j].length,opposite.length)
      for (const [u,d] of X[i][j]) {
        const [pu,h]=perm[u], [v,t]=opposite[0]
        assert(pu===v && d*h===t*f)
        ++arrows
      }
    }
  }
  const l=E[0].findIndex(c=>c.length)
  E[0][l][0][1]++
  negative(()=>{for (let t=0;t<dimension;t++) bracket(0,0,t)})
  console.log(type, mode, dimension, 'bracket columns', r*r*dimension, 'transported arrows', arrows)
}

// Sparse triples [row,column,integer]. Addition is concatenation.
const scale=(a,t)=>t===0?[]:a.map(([i,j,x])=>[i,j,t*x])
const transpose=a=>a.map(([i,j,x])=>[j,i,x])
function mul(a,b) {
  const z=[]
  for (const [i,j,x] of a) for (const [l,m,y] of b) if (j===l) z.push([i,m,x*y])
  return z
}
function halfMap(type, data) {
  const {basis,exponents:e,n,p,roots,weights:ws}=data
  const C=cartan(type), r=C.length
  const dense=a=>{
    const m=zeros(n*n)
    for (const [i,j,x] of a) {
      assert(i>=0 && i<n && j>=0 && j<n && Number.isSafeInteger(x))
      m[n*i+j]+=x
    }
    return m
  }
  function equal(a,b,mod=0) {
    const x=dense(a), y=dense(b)
    assert(x.every((v,i)=>mod?(v-y[i])%mod===0:v===y[i]))
  }
  const identity=range(n).map(i=>[i,i,1])
  const win=ws.map(key)
  const short=range(r).filter(i=>e[i]===p)
  const zero=range(n).filter(i=>ws[i].every(x=>x===0))
  if (type!=='C2') {
    const [Q]=orbit(C,short.map(i=>C[i]))
    assert.equal(Q.length,n-short.length)
    assert(Q.every(v=>win.includes(key(v))))
    assert.deepEqual(zero,type==='G2'?[3]:[12,13])
  }
  assert.equal(roots.length,2*r)
  for (const s of [1,-1]) for (const i of range(r))
    assert(roots.some(([u,j])=>s===u && i===j))
  for (const [s,i,I,A,B] of roots) {
    equal(I,identity)
    equal(mul(A,A),scale(B,2))
    for (const x of [mul(A,B),mul(B,A),mul(B,B)]) equal(x,[])
    for (const [power,coeff] of [[1,A],[2,B]])
      for (const [y,j] of coeff) assert.equal(win[y],key(step(ws[j],C[i],s*power)))
    if (type!=='C2') {
      const a=[], b=[], z=short.indexOf(i)
      for (const [j,v] of ws.entries()) {
        const y=win.indexOf(key(step(v,C[i],s)))
        if (zero.includes(j)) {
          if (z>=0) a.push([y,j,Math.abs(C[i][short[zero.indexOf(j)]])])
          continue
        }
        if (y<0) continue
        if (zero.includes(y)) {
          assert(z>=0)
          a.push([zero[z],j,1])
          b.push([win.indexOf(key(C[i].map(x=>s*x))),j,1])
        } else a.push([y,j,1])
      }
      equal(A,a)
      equal(B,b)
    }
    if (s===1) for (const [u,j,J,F] of roots) if (u===-1)
      equal(mul(A,F).concat(scale(mul(F,A),-1)),i===j?ws.map((w,x)=>[x,x,w[i]]):[])
  }
  const columns=basis.map(([a])=>dense(a))
  const pivots=columns.map((col,j)=>col.findIndex((v,i)=>
    v===1 && columns.every((y,l)=>l===j || y[i]===0)))
  assert(pivots.every(x=>x>=0))
  assert(range(n).every(i=>basis.some(([,v])=>v.length===1 && key(v[0])===key([i,0,1]))))
  function graph(b,v) {
    const ary=dense(b), c=pivots.map(ii=>ary[ii]%p)
    for (const q of [0,1])
      equal(basis.flatMap((pair,z)=>scale(pair[q],c[z])),q===0?b:v,p)
  }
  if (type!=='F4') {
    const pairs=type==='C2'?['01','03','23','12']:['01','02','14','15','25','46','56']
    const alternating=([x,y])=>[[Number(x),Number(y),1],[Number(y),Number(x),-1]]
    for (const [i,t] of pairs.entries())
      graph(alternating(t).concat(type==='G2' && i===3?alternating('24'):[]),[[i,0,1]])
    for (const [a,z] of basis) {
      const w=dense(a)
      equal(pairs.map(([x,y],i)=>[i,0,w[n*Number(x)+Number(y)]-
        (type==='G2' && i===3?w[6]:0)]),z,p)
    }
  }
  let count=0
  for (const [s,i,...L] of roots) {
    const [u,j,...V]=roots.find(([t,l])=>s===t && l===r-1-i)
    const D=type==='F4'?L.map((a,t)=>scale(a,(-1)**t)):L.map(transpose)
    for (const [a,z] of basis) for (let t=1;t<=Math.max(4,2*e[i]);t++) {
      const b=[]
      for (let l=0;l<3;l++) if (D[t-l]) b.push(...mul(mul(L[l],a),D[t-l]))
      graph(b,t%e[i] || !V[t/e[i]]?[]:mul(V[t/e[i]],z))
      ++count
    }
  }
  return count
}

diagrams()
spider()
for (const [type,n] of [['G2',14],['F4',52],['D4',28],['E6',78],['E7',133],['E8',248]])
  mixed(type,'full',n)
mixed('E6','small',27)
mixed('E7','small',56)
mixed('E6','twist',54)
mixed('D4','twist',24)
for (const [type,expected] of [['C2',80],['G2',280],['F4',1664]]) {
  const count=halfMap(type,half[type])
  assert.equal(count,expected)
  console.log(type,'half map, basis',half[type].basis.length,'coefficients',count)
  for (const change of [
    v=>{v.roots[0][3][0][2]++}, v=>{v.basis[0][1]=[]}, v=>{v.exponents.reverse()}
  ]) {
    const copy=structuredClone(half[type])
    change(copy)
    negative(()=>halfMap(type,copy))
  }
}
console.log('Negative tests passed for 4 signs, 1 deletion, 10 brackets and 9 half-map changes')
