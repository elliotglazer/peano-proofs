// Derive the missing spider on the even diagram. Node 24.
// The coset routine is adapted from T11/subdiagram.mjs with a different
// relator set. Input of the reflection check is the 31671-point action.
import {fi23Action} from '../T11/subdiagram.mjs'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function reject(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const edges='ab bc cd de ef fg gj dh hi ak kl'.split(' ')
const vertices='abcdefghijkl'
const ninth='abcdefh'.repeat(9)
const long='dcbakldefgjdhi'.repeat(17)
function pairs(v) {
  const r=[]
  for(const x of v) for(const y of v) if(x<y)
    r.push((x+y).repeat(edges.includes(x+y)?3:2))
  return r
}
const parent=pairs(vertices).concat(['l'+Array.from(ninth).reverse().join(''),long])
function literal(words) {
  const bytes=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
  check(createHash('sha256').update(bytes).digest('hex')===
    '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','digest')
  const row=JSON.parse(bytes).rows[20]
  const signed=[]
  for(const w of words) {
    check(w.length%2===0,'even lengths')
    for(const parity of [0,1]) {
      const v=[]
      for(let i=0;i<w.length;i++) {
        const j=vertices.indexOf(w[i])
        check(j>=0,'alphabet')
        if(j) v.push(2*(j-1)+((i+1+parity)%2))
      }
      signed.push(v.join())
    }
  }
  check(row.generators===11 && signed.length===136 &&
    signed.sort().join(';')===row.words.map(w=>w.join()).sort().join(';'),'signed list')
}

// Insert forward and reverse edges of each involution and scan from every
// newly assigned slot. Resolve coincidences before scanning further.
function oddIndex(nodes,cap) {
  const m=nodes.length, rels=pairs(nodes)
  if(Array.from('abcdefh').every(x=>nodes.includes(x))) rels.push(ninth)
  const rules=Array.from(nodes,()=>[])
  for(const w of rels) {
    const word=Array.from(w,c=>nodes.indexOf(c))
    for(const u of [word,word.slice().reverse()]) for(let j=0;j<u.length;j++) {
      const rest=u.slice(j+1).concat(u.slice(0,j))
      const list=rules[u[j]]
      if(!list.some(v=>v.join()===rest.join())) list.push(rest)
    }
  }
  const parent=new Int32Array(cap+1), table=new Int32Array((cap+1)*m)
  const conflicts=[], tasks=[]
  let n=1,lost=0
  function root(x) { while(parent[x]) x=parent[x]; return x }
  function link(x,i,y) {
    const k=m*root(x)+i
    y=root(y)
    if(table[k]) {
      if(root(table[k])!==y) conflicts.push(table[k],y)
    } else {
      table[k]=y
      tasks.push(k)
    }
  }
  function fill(x,i,y) { link(x,i,y); link(y,i,x) }
  function settle() {
    while(conflicts.length || tasks.length) {
      if(conflicts.length) {
        const p=root(conflicts.pop()),q=root(conflicts.pop())
        if(p===q) continue
        const x=Math.min(p,q),y=Math.max(p,q)
        parent[y]=x
        lost++
        for(let i=0;i<m;i++) if(table[m*y+i]) link(x,i,table[m*y+i])
        continue
      }
      const k=tasks.pop(), x=Math.floor(k/m)
      if(parent[x]) continue
      for(const w of rules[k%m]) {
        let y=root(table[k]),z=x,j=0,h=w.length-1
        while(j<=h && table[m*y+w[j]]) y=root(table[m*y+w[j++]])
        if(j>h) {
          if(y!==x) conflicts.push(y,x)
          continue
        }
        while(h>j && table[m*z+w[h]]) z=root(table[m*z+w[h--]])
        if(j===h) fill(y,w[j],z)
      }
    }
  }
  const omit=nodes==='abcdefghi'?nodes.indexOf('g'):m-1
  for(let i=0;i<m;i++) if(i!==omit) fill(1,i,1)
  settle()
  for(let x=1;x<=n;x++) for(let i=0;i<m && !parent[x];i++) {
    if(table[m*x+i]) continue
    check(n<cap,'row cap')
    fill(x,i,++n)
    settle()
  }
  for(let x=1;x<=n;x++) if(!parent[x]) {
    for(let i=0;i<m;i++) {
      const y=root(table[m*x+i])
      check(y>0 && root(table[m*y+i])===x,'reverse edge')
    }
    for(const w of rels) {
      let y=x
      for(const a of w) y=root(table[m*y+nodes.indexOf(a)])
      check(y===x,'failed relator')
    }
  }
  for(let i=0;i<m;i++) if(i!==omit) check(root(table[m+i])===1,'root loop')
  return [n,lost,n-lost]
}

// Vectors use the basis b,c,d,e,f,g,h,j. The omitted vertex i=b-c+h.
const basis='bcdefghj', orthogonalLetters='bcdefghij'
const gramEdges=edges.filter(e=>basis.includes(e[0]) && basis.includes(e[1]))
  .map(e=>Array.from(e,c=>basis.indexOf(c)))
const zero=Array(8).fill(0)
const add=(x,y,a=1)=>x.map((v,i)=>(v+a*y[i]+9)%3)
const neg=x=>x.map(v=>(3-v)%3)
const normalize=x=>x.join('')<neg(x).join('')?x:neg(x)
const key=x=>normalize(x).join('')
function bil(x,y) {
  let a=x.reduce((s,v,i)=>s+2*v*y[i],0)
  for(const [i,j] of gramEdges) a+=2*x[i]*y[j]+2*x[j]*y[i]
  return a%3
}
const roots={}
for(const [i,c] of Array.from(basis).entries()) roots[c]=zero.map((_,j)=>Number(i===j))
roots.i=add(add(roots.b,roots.c,-1),roots.h)
const lambda=Array.from('dddccbeefhhi').reduce((x,c)=>add(x,roots[c]),zero)
const reflect=(x,y)=>add(x,y,-bil(x,y))
const project=x=>add(x,lambda,-((2*x[0])%3))
const alphabet='abcdefghij'
function labels(g) {
  const p={a:11589}
  for(const e of edges.slice(0,9)) {
    const [x,y]=e
    p[y]=g[alphabet.indexOf(x)][g[alphabet.indexOf(y)][p[x]]]
  }
  return p
}
function assignment(g,p) {
  const sites=new Map([[key(roots.b),[roots.b,p.b]]]),used=new Set([p.b])
  for(const [x,i] of sites.values()) for(const c of orthogonalLetters) {
    const z=reflect(x,roots[c]),j=g[alphabet.indexOf(c)][i]
    const a=sites.get(key(z))
    if(a) check(a[1]===j,'inconsistent label')
    else {
      check(!used.has(j),'noninjective labeling')
      used.add(j)
      sites.set(key(z),[z,j])
    }
  }
  for(const c of orthogonalLetters) check(sites.get(key(roots[c]))[1]===p[c],'initial label')
  for(let m=0;m<3**8;m++) {
    const v=zero.map((_,i)=>Math.floor(m/(3**i))%3)
    check((bil(v,v)===2)===sites.has(key(v)),'norm enumeration')
  }
  check(sites.size===1080,'label count')
  const perp=Array.from(sites.values(),a=>a[0]).filter(v=>bil(v,lambda)===0)
  const lines=new Set(perp.map(v=>key(project(v))))
  check(perp.length===351 && lines.size===117,'projected lines')
  console.log('norm lines, perpendicular, projected',sites.size,perp.length,lines.size)
  return lines
}
function verifyBasis(vectors,lines) {
  const seen=new Map()
  for(const v of vectors) {
    check(lines.has(key(v)) && v[0]===0,'basis line')
    seen.set(key(v),v)
  }
  for(const x of seen.values()) for(const v of vectors) {
    const y=reflect(x,v)
    if(!seen.has(key(y))) seen.set(key(y),y)
  }
  check(seen.size===117 && Array.from(seen.keys()).every(k=>lines.has(k)),'line closure')
  const tuples=new Set()
  for(let m=0;m<729;m++) {
    const v=vectors.reduce((x,y,i)=>add(x,y,Math.floor(m/(3**i))%3),zero)
    tuples.add(vectors.map(y=>bil(v,y)).join(''))
  }
  check(tuples.size===729,'pairing rank')
  console.log('seed closure and distinct pairing tuples',seen.size,tuples.size)
}
function finiteWord(w) {
  const order='bcdefh'
  let x=[1,0,0,0,0,0]
  for(const c of w) {
    const i=order.indexOf(c)
    check(i>=0,'finite alphabet')
    let y=-x[i]
    for(const e of edges) if(e.includes(c) && order.includes(e[0]) && order.includes(e[1]))
      y+=x[order.indexOf(e.replace(c,''))]
    x[i]=y
  }
  check(x.join()==='1,2,3,2,1,2','highest root')
}

literal(parent)
reject(()=>literal(parent.slice(0,-1)),'signed list')
reject(()=>literal(parent.concat(['a'])),'even lengths')
reject(()=>oddIndex('abcdefh',8),'row cap')
let bound=1n
for(const [nodes,count] of [['a',2],['ab',3],['abc',4],['abcd',5],['abcde',6],['abcdef',7],
  ['abcdefh',288],['abcdefhi',9477],['abcdefghi',28160]]) {
  const [made,removed,left]=oddIndex(nodes,691520)
  check(left===count,'index comparison')
  bound*=BigInt(left)
  console.log(nodes,made,removed,left)
}
check(bound*31671n===3n*4089470473293004800n,'upper comparison')
console.log('upper bound on nine letters',bound.toString())
const g=fi23Action(), p=labels(g)
console.log('ten labels',Array.from(alphabet,x=>p[x]).join())
check(lambda.join('')==='21021000' && bil(lambda,lambda)===0,'radical')
for(const c of 'bcdefhi') check(bil(lambda,roots[c])===0,'orthogonality')
const lines=assignment(g,p)
reject(()=>assignment(g,{...p,i:p.h}),'initial label')
const vectors=['01021000','02021000','02121000','02101000','02121010','00012001']
  .map(v=>Array.from(v,Number))
verifyBasis(vectors,lines)
reject(()=>verifyBasis(vectors.slice(0,5),lines),'line closure')
finiteWord('cdefhdcedh')
reject(()=>finiteWord('cdefhdced'),'highest root')
console.log('signed comparison, highest root, negative controls passed 6')
