/** B3.9–11. Exhaust transporter restrictions and PSL2 line-pair checks. */
import assert from 'node:assert/strict'
import {seq,sorted,prime,groupData,psl} from './table-check.mjs'

function fusion(name,A,p,gens) {
  const {N,G,one,order,prod,conj,commute,closure,normalizer}=A
  let m=1
  while(N%(m*p)===0)m*=p
  const S=closure(gens)
  assert.equal(S.length,m)
  // Maximal cliques in the commuting graph are maximal abelian subgroups.
  const neighbors=new Map(S.map(i=>[i,new Set(S.filter(j=>i!==j&&commute(i,j)))]))
  let best=0,W=S,count=0
  function visit(R,P,X) {
    if(R.length+P.size<best)return
    if(!P.size&&!X.size) {
      if(R.length>best) { best=R.length;W=S;count=0 }
      ++count
      W=W.filter(x=>R.includes(x))
      return
    }
    const v=[...P,...X].reduce((a,b)=>neighbors.get(a).size>neighbors.get(b).size?a:b)
    for(const y of [...P].filter(x=>!neighbors.get(v).has(x))) {
      const cap=Z=>new Set([...Z].filter(x=>neighbors.get(y).has(x)))
      visit([...R,y],cap(P),cap(X))
      P.delete(y)
      X.add(y)
    }
  }
  visit([],new Set(S),new Set())
  assert(W.length>1)
  const H=normalizer(W),Hs=new Set(H),Ss=new Set(S)
  const domains=new Map()
  for(const g of G) {
    const Q=S.filter(x=>Ss.has(conj(x,g)))
    const key=Q.join(',')
    if(!domains.has(key))domains.set(key,{Q,maps:new Set(),needed:new Set()})
    const m=domains.get(key)
    const image=Q.map(x=>conj(x,g)).join(',')
    m.needed.add(image)
  }
  for(const {Q,maps,needed} of domains.values()) {
    for(const g of H)maps.add(Q.map(x=>conj(x,g)).join(','))
    for(const f of needed)assert(maps.has(f))
  }
  console.log(name,{p,N,S:m,maxAbelian:best,count,W:W.length,control:H.length,
    domains:domains.size})
}
// (F3^3 : A4) x (C7 : C3). The Sylow 3-subgroup and W are both nonnormal.
function mixed(){
  const signs=[[1,1,1],[1,2,2],[2,1,2],[2,2,1]]
  const v=seq(27).map(i=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)])
  const enc=w=>w[0]+3*w[1]+9*w[2]
  const act=(a,b,w)=>seq(3).map(k=>(signs[a][k]*w[(k+b)%3])%3)
  const A=seq(6804).map(i=>[i%4,Math.floor(i/4)%3,Math.floor(i/12)%27,
    Math.floor(i/324)%7,Math.floor(i/2268)])
  return groupData(A.length,(i,j)=>{
    const [a,b,x,c,d]=A[i],[e,f,y,g,h]=A[j]
    const image=act(a,b,signs[e])
    const s=signs.findIndex(t=>image.every((u,k)=>u===t[k]))
    const z=enc(act(a,b,v[y]).map((u,k)=>(u+v[x][k])%3))
    return s+4*((b+f)%3)+12*z+324*((c+(2**d)*g)%7)+2268*((d+h)%3)
  })
}
fusion('mixed',mixed(),3,[4,12,2268])
for(const q of [7,11,13,19,29]) {
  const A=psl(q),{G,one,order,closure,prod,conj,centralizer,commute,ms}=A
  fusion('PSL2('+q+')',A,q,[A.id(1,1,0,1)])
  if(q===7)continue
  const delta=q%4===1?1:-1,k=(q-delta)/4,p=k,R=q*(q+delta)/2
  assert(prime(p))
  const t=G.find(x=>order[x]===2),H=centralizer([t])
  const u=H.find(x=>x!==t&&order[x]===2),P=closure([t,u])
  assert.deepEqual(centralizer(P),P)
  // Test maximality by taking a representative from each double coset.
  const x=H.find(i=>order[i]===p)
  assert.deepEqual(closure([x,t,u]),H)
  const todo=new Set(G.filter(g=>!H.includes(g)))
  let reps=0
  while(todo.size){
    const g=todo.values().next().value
    for(const a of H)for(const b of H)todo.delete(prod(prod(a,g),b))
    assert.equal(closure([x,t,u,g]).length,G.length)
    ++reps
  }
  const lines=new Set(G.filter(i=>order[i]===p).map(i=>closure([i]).join(',')))
  assert.equal(lines.size,R)
  let affine=0
  for(const line of lines) {
    const y=line.split(',').map(Number).find(i=>i!==one)
    if(closure([x]).includes(y))continue
    const S=closure([x,y]),invol=S.filter(i=>order[i]===2)
    const klein=invol.length&&invol.some(a=>invol.some(b=>a!==b&&commute(a,b)))
    if(klein)continue
    ++affine
    assert(S.some(i=>order[i]===q))
    const fixed=(i,z)=>{
      const [a,b,c,d]=ms[i]
      return z===q?c===0:((a*z+b)-z*(c*z+d))%q===0
    }
    assert(seq(q+1).some(z=>fixed(x,z)&&fixed(y,z)))
    const lineCount=S.filter(i=>order[i]===p).length/(p-1)
    assert.equal(lineCount,q)
  }
  assert.equal(affine,delta===1?2*(q-1):0)
  console.log('pairs',{q,p,lines:lines.size,reps,affine})
}
let tests=0
for(let q=11;q<=100000;q+=2) {
  if(![3,5].includes(q%8))continue
  const delta=q%4===1?1:-1,k=(q-delta)/4,R=q*(q+delta)/2
  for(let p=3;p<=Math.min(k,101);p+=2)if(prime(p)&&k%p===0) {
    for(const p0 of [3,p]) {
      const n=(p0-1)*R
      assert(R>=6*p*p)
      assert(15*k*k<3*R)
      assert(2*(n-(p0-1)-q*(q-1)/p)>n)
      assert(2*(p0-1)**2*9>=8*p0*p0)
      ++tests
    }
  }
}
console.log({inequalityTests:tests})
