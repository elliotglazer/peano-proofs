
/**
 * B3.7 numerical and group checks on odd PSL2 models, both signs and
 * non-prime fields. Elements are normalized determinant-one matrices modulo
 * the two scalars. Products, centralizers and pairs are computed directly.
 */
import assert from 'node:assert/strict'
const range=n=>Array.from({length:n},(_,i)=>i)
for(const [p,poly] of [
  [7],[3,[1,0]],[11],[13],[17],[19],[23],[5,[2,0]],[3,[1,2,0]],[29],[31]
]) {
  const f=poly?.length??1,q=p**f,F=range(q)
  const digits=t=>range(f).map(i=>Math.floor(t/(p**i))%p)
  const enc=A=>A.slice(0,f).reduce((s,v,i)=>s+(p**i)*((v%p+p)%p),0)
  const plus=F.map(x=>F.map(y=>enc(digits(x).map((a,i)=>a+digits(y)[i]))))
  const neg=F.map(x=>enc(digits(x).map(a=>-a)))
  const mul=F.map(x=>F.map(y=>{
    const w=Array(2*f-1).fill(0)
    for(const i of range(f))for(const j of range(f))w[i+j]+=digits(x)[i]*digits(y)[j]
    for(let i=w.length-1;i>=f;--i)for(let j=0;j<f;++j)w[i-f+j]-=poly[j]*w[i]
    return enc(w)
  }))
  const reciprocal=mul.map(row=>row.indexOf(1))
  assert(reciprocal.slice(1).every(t=>t>0))
  const det=(a,b,c,d)=>plus[mul[a][d]][neg[mul[b][c]]]
  const code=(a,b,c,d)=>((a*q+b)*q+c)*q+d
  const canonical=(a,b,c,d)=>Math.min(code(a,b,c,d),code(neg[a],neg[b],neg[c],neg[d]))
  const G=[],map=new Map()
  for(const a of F)for(const b of F)for(const c of F)for(const d of F) {
    if(det(a,b,c,d)!==1||canonical(a,b,c,d)!==code(a,b,c,d))continue
    map.set(code(a,b,c,d),G.length)
    G.push([a,b,c,d])
  }
  const N=G.length
  const names=range(N)
  assert.equal(N,q*(q*q-1)/2)
  const id=(a,b,c,d)=>map.get(canonical(a,b,c,d))
  const one=id(1,0,0,1)
  const inv=G.map(([a,b,c,d])=>id(d,neg[b],neg[c],a))
  const prod=(i,j)=>{
    const [a,b,c,d]=G[i],[w,x,y,z]=G[j]
    return id(plus[mul[a][w]][mul[b][y]],plus[mul[a][x]][mul[b][z]],
              plus[mul[c][w]][mul[d][y]],plus[mul[c][x]][mul[d][z]])
  }
  const conj=(i,j)=>prod(prod(inv[j],i),j)
  const action=(i,x)=>{
    const [a,b,c,d]=G[i]
    const u=x===q?a:plus[mul[a][x]][b],v=x===q?c:plus[mul[c][x]][d]
    return v===0?q:mul[u][reciprocal[v]]
  }
  const fixed=names.map(i=>range(q+1).filter(x=>action(i,x)===x).length)
  const allInvol=names.filter(i=>i!==one&&inv[i]===i)
  const r=allInvol.length,t=allInvol[0]
  const centralizer=i=>names.filter(j=>prod(i,j)===prod(j,i))
  const H=centralizer(t)
  const M=H.length/2
  const delta=q-2*M,R=M+delta
  assert.equal(Math.abs(delta),1)
  assert.equal(r,q*R)
  assert.equal(new Set(names.map(j=>conj(t,j))).size,r)
  const T=H.filter(i=>i===one||i===t||inv[i]!==i)
  assert.equal(T.length,M)
  for(const i of T)for(const j of T)assert.equal(prod(i,j),prod(j,i))
  for(const i of H.filter(i=>!T.includes(i)))for(const j of T)assert.equal(conj(j,i),inv[j])
  const torus=new Set()
  for(const g of names) {
    if(T.some(u=>u!==one&&T.includes(conj(u,g))))assert(H.includes(g))
    for(const i of T)if(i!==one)torus.add(conj(i,g))
  }
  assert.equal(torus.size,r*(M-1))
  const alpha=fixed.map(n=>-delta*(n-1))
  assert.equal(alpha.reduce((s,v)=>s+v,0),0)
  assert.equal(alpha.reduce((s,v)=>s+v*v,0),N)
  for(const i of torus)assert.equal(alpha[i],-1)
  const counts=new Int32Array(N)
  for(const i of allInvol)for(const j of allInvol)++counts[prod(i,j)]
  for(const i of torus)assert.equal(counts[i],M)
  const rest=names.filter(i=>i!==one&&!torus.has(i))
  const qPart=rest.filter(i=>alpha[i]===0),rPart=rest.filter(i=>alpha[i]===1)
  assert.equal(qPart.length,q*q-1)
  assert.equal(rPart.length,q*M*(R-1))
  assert.equal(qPart.length+rPart.length,rest.length)
  const E=centralizer(rest.reduce((a,b)=>counts[a]>=counts[b]?a:b))
  assert.equal(E.length,delta===1?q:R)
  assert.equal(centralizer(qPart[0]).length,q)
  assert.equal(centralizer(rPart[0]).length,R)
  for(const i of qPart)assert.equal(counts[i],delta===1?q:0)
  for(const i of rPart)assert.equal(counts[i],R)
  const Q=F.map(x=>id(1,x,0,1)), squares=new Set(F.slice(1).map(x=>mul[x][x]))
  const C=names.filter(i=>action(i,0)===0&&action(i,q)===q)
  assert.equal(C.length,(q-1)/2)
  assert(C.every(i=>squares.has(action(i,1))))
  const w=id(0,neg[1],1,0)
  assert.equal(prod(w,w),one)
  for(const y of F.slice(1))assert.equal(action(w,y),neg[reciprocal[y]])
  const g=prod(w,Q[1])
  assert.equal(prod(g,prod(g,g)),one)
  if(delta===1)assert([...squares].some(x=>x!==1&&!squares.has(plus[x][neg[1]])))
  console.log({q,N,M,delta,r,selectedCentralizer:E.length})
}
