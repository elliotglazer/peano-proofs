/** B3.13, B3.17. Test both kinds of reflected tori in PGL2(q), the
 * order-p lines of both torus types, and the field arithmetic. */
import assert from 'node:assert/strict'
import {seq,prime,psl} from './table-check.mjs'

for(const q of [5,7,11,13,17,19,23,29,31,41,47]) {
  const {G,one,order,conj,closure,centralizer,commute,ms,id}=psl(q)
  const delta=q%4===1?1:-1,t=G.find(i=>order[i]===2)
  const det=(a,b,c,d)=>(a*d-b*c+q*q)%q
  const mm=([a,b,c,d],[w,x,y,z])=>[(a*w+b*y)%q,(a*x+b*z)%q,
                                    (c*w+d*y)%q,(c*x+d*z)%q]
  const reciprocal=seq(q).map(i=>seq(q).find(j=>(i*j)%q===1))
  const inverse=([a,b,c,d])=>[d,(q-b)%q,(q-c)%q,a].map(x=>(x*reciprocal[det(a,b,c,d)])%q)
  const inner=(i,B)=>id(...mm(mm(inverse(B),ms[i]),B))
  const squares=new Set(seq(q).map(i=>(i*i)%q))
  const F=seq(q)
  let s
  for(const a of [0,1])for(const b of F)for(const c of F){
    const B=[a,b,c,(q-a)%q]
    if(!squares.has(det(...B))&&inner(t,B)===t)s=B
  }
  assert(s)
  const ts=mm(ms[t],s),h=(q+delta)/2
  const torus=v=>{
    const C=G.filter(i=>inner(i,v)===i)
    assert.equal(C.length,2*h)
    const K=C.filter(i=>order[i]%2)
    assert.equal(K.length,h)
    const z=K.find(i=>order[i]===h)
    assert(z!==undefined)
    assert.deepEqual(closure([z]),K)
    assert.equal(id(...mm(ms[z],ms[conj(z,t)])),one)
    return z
  }
  const u=torus(s),v=torus(ts)
  const pair=closure([u,v])
  assert.equal(pair.length%2,0)
  assert.equal(closure([u,v,t]).length%4,0)

  let k=q-delta
  while(k%2===0)k/=2
  let representatives=0,linePairs=0
  if(k>1) {
    const p=seq(k+1).find(i=>prime(i)&&k%i===0)
    const H=centralizer([t]),x=H.find(i=>order[i]===p)
    const lines=new Map()
    for(const g of G)if(order[g]===p){
      const line=closure([g]).join(',')
      lines.set(line,g)
    }
    assert.equal(lines.size,q*(q+delta)/2)
    lines.delete(closure([x]).join(','))
    for(const [key,y] of lines){
      const orbit=new Set(H.map(g=>closure([conj(y,g)]).join(',')))
      assert(orbit.has(key))
      for(const str of orbit)assert(lines.delete(str))
      ++representatives
      linePairs+=orbit.size
      const S=closure([x,y])
      const inv=S.filter(i=>order[i]===2)
      if(inv.some(a=>inv.some(b=>a!==b&&commute(a,b))))continue
      assert.equal(delta,1)
      assert(S.some(i=>order[i]===q))
      assert.equal(S.filter(i=>order[i]===p).length,q*(p-1))
    }
    assert.equal(linePairs,q*(q+delta)/2-1)
  }
  console.log({q,k,h,generated:pair.length,linePairs,representatives})
}

let fields=0
for(let b=3;b<=1001;b+=2)for(let p=3;p<=31;p+=2)if(prime(p)&&b**p<=1e10){
  const q=b**p,delta=q%4===1?1:-1
  let k=q-delta
  while(k%2===0)k/=2
  const j=(q-delta)/(b-delta)
  assert.equal(k%j,0)
  assert.equal(j%p===0,(b-delta)%p===0)
  assert(j%(p*p)!==0)
  while(k%p===0)k/=p
  assert(k>b+1)
  ++fields
}
console.log({fieldArithmetic:fields})
