/**
 * B3.18 cross-checks. Recover the two groups, their class sums,
 * three-local structures, and the two incidence geometries.
 */
import assert from 'node:assert/strict'
import {seq,sum,groupData,characters} from './table-check.mjs'
const key=xs=>xs.reduce((v,y)=>13*v+y,0)
function permutations(gens) {
  const n=gens[0].length,ms=[seq(n)],names=new Map([[key(ms[0]),0]])
  const compose=(g,h)=>h.map(v=>g[v])
  for(const x of ms)for(const y of gens) {
    const z=compose(x,y),k=key(z)
    if(names.has(k))continue
    names.set(k,ms.length);ms.push(z)
    assert(ms.length<=7920)
  }
  return groupData(ms.length,(i,j)=>names.get(key(compose(ms[i],ms[j]))))
}
const mul=(v,t)=>v.map(x=>t*x%3)
const project=v=>v.find(x=>x!==0)===2?mul(v,2):v
const V=seq(27).map(i=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)])
const pts=V.slice(1).filter(w=>key(w)===key(project(w)))
const trans=[]
for(const i of seq(3))for(const j of seq(3))if(i!==j)
  trans.push(pts.map(w=>{
    const z=project(w.map((v,k)=>(v+(k===i?w[j]:0))%3))
    return pts.findIndex(y=>key(y)===key(z))
  }))
const cycle=(...cs)=>{
  const g=seq(11)
  for(const c of cs)for(let i=0;i<c.length;++i)g[c[i]]=c[(i+1)%c.length]
  return g
}
const m11=[cycle([1,9],[3,10],[4,6],[7,8]),cycle([0,3,2,7],[1,4,5,8])]
const keySet=S=>[...S].sort((a,b)=>a-b).join(',')
for(const [gens,target,degrees] of [
  [trans,5616,[1,12,13,26,26,26,27,39]],
  [m11,7920,[1,10,10,10,11,44,45,55]]
]) {
  const A=permutations(gens)
  const {G,N,one,order,conj,closure,centralizer,normalizer,inv,commute}=A
  assert.equal(N,target)
  const {rows,m,recip,lift}=characters(A)
  const chars=rows(G),odd=G.filter(i=>order[i]%2===1)
  assert.equal(odd.length,N*7/16)
  const selected=chars.filter(c=>lift(m(sum(odd.map(c)))*recip(c.d))%2)
  assert.deepEqual(selected.map(c=>c.d).sort((a,b)=>a-b),degrees)
  assert(chars.filter(c=>!selected.includes(c)).every(c=>c.d===16))
  const invs=G.filter(i=>order[i]===2),t=invs[0],H=centralizer([t])
  assert.equal(H.length,48)
  const u=H.find(i=>order[i]===3)
  const special=new Set(G.map(g=>conj(u,g)))
  assert.equal(special.size,N===5616?104:440)
  const lines=[...special].filter(i=>i<inv[i])
  const planes=new Map()
  for(const x of lines)for(const y of lines) {
    if(y<=x||!commute(x,y))continue
    const P=closure([x,y])
    assert.equal(P.length,9)
    assert(P.every(g=>g===one||special.has(g)))
    planes.set(keySet(P),P)
  }
  const W=[...planes.values()]
  if(N===5616) {
    assert.equal(W.length,26)
    const orbit=new Set(G.map(g=>keySet(W[0].map(v=>conj(v,g)))))
    const points=W.filter(A=>orbit.has(keySet(A))),lin=W.filter(A=>!orbit.has(keySet(A)))
    assert.equal(points.length,13)
    const flags=points.map(A=>lin.filter(B=>A.some(v=>v!==one&&B.includes(v))))
    assert(flags.every(f=>f.length===4))
    for(let i=0;i<13;++i)for(let j=0;j<i;++j)
      assert.equal(flags[i].filter(L=>flags[j].includes(L)).length,1)
    console.log({N,degrees,order3:lines.length,pure:W.length,points:points.length,
                 flags:sum(flags.map(f=>f.length))})
  } else {
    assert.equal(W.length,55)
    const norms=W.map(P=>normalizer(P))
    assert(norms.every(A=>A.length===144))
    const adj=norms.map(A=>seq(55).filter(j=>norms[j]!==A&&
      A.filter(v=>norms[j].includes(v)).length===8))
    assert(adj.every(a=>a.length===18))
    for(let i=0;i<55;++i)for(let j=0;j<i;++j)
      assert.equal(adj[i].filter(x=>adj[j].includes(x)).length,adj[i].includes(j)?9:4)
    const cliques=[]
    function extend(part,available) {
      if(part.length===10) {cliques.push(part);return}
      if(part.length+available.length<10)return
      for(const y of available)extend([...part,y],available.filter(z=>z>y&&adj[y].includes(z)))
    }
    extend([],seq(55))
    assert.equal(cliques.length,11)
    assert(seq(55).every(i=>cliques.filter(C=>C.includes(i)).length===2))
    console.log({N,degrees,order3:lines.length,sylows:W.length,points:cliques.length})
  }
}
