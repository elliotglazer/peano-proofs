/**
 * B3.8–11. Independently recover ordinary rows over a finite splitting field.
 * Test the integral columns, class products, orbit multiplicities, principal
 * reciprocal sum and the small projective-line subgroup count.
 */
import assert from 'node:assert/strict'
import {seq,sum,lcm,groupData,psl,characters} from './table-check.mjs'

// Signed cyclic permutations realize A4. Extend by either (C3^3 x C7)
// or the Heisenberg group on two vectors in C3^3.
function tetrahedral(mode) {
  const signs=[[1,1,1],[1,2,2],[2,1,2],[2,2,1]]
  const cyclic=seq(12).map(i=>Math.floor(i/4))
  const rot=(i,v)=>seq(3).map(h=>(signs[i%4][h]*v[(h+cyclic[i])%3])%3)
  const acting=seq(12).map(i=>seq(12).map(j=>{
    const s=rot(i,signs[j%4])
    return signs.findIndex(t=>t.every((v,h)=>v===s[h]))+4*((cyclic[i]+cyclic[j])%3)
  }))
  const vectors=seq(27).map(i=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)])
  const enc=v=>v[0]+3*v[1]+9*v[2]
  const add=vectors.map(v=>vectors.map(w=>enc(v.map((x,i)=>(x+w[i])%3))))
  const dot=vectors.map(v=>vectors.map(w=>sum(v.map((x,i)=>x*w[i]))%3))
  const apply=seq(12).map(i=>vectors.map(v=>enc(rot(i,v))))
  if(mode==='A4')return groupData(12,(i,j)=>acting[i][j])
  if(mode==='cyclic') {
    const A=seq(12*7*27).map(i=>[i%12,Math.floor(i/12)%7,Math.floor(i/84)])
    return groupData(A.length,(i,j)=>{
      const [a,z,v]=A[i],[b,t,w]=A[j]
      return acting[a][b]+12*((z+(2**cyclic[a])*t)%7)+84*add[v][apply[a][w]]
    })
  }
  const A=seq(12*3*27*27).map(i=>[i%12,Math.floor(i/12)%3,
    Math.floor(i/36)%27,Math.floor(i/(36*27))])
  return groupData(A.length,(i,j)=>{
    const [a,z,v,u]=A[i],[b,t,w,h]=A[j],Y=apply[a][h]
    return acting[a][b]+12*((z+t+dot[v][Y])%3)+
      36*(add[v][apply[a][w]]+27*add[u][Y])
  })
}

function check(name,A) {
  const {N,G,one,order,prod,conj,inv,closure,centralizer,normalizer}=A
  const {m,mod,recip,lift,dot,rows}=characters(A)

  const invol=G.filter(x=>order[x]===2),r=invol.length,t=invol[0]
  const H=centralizer([t]),U=H.filter(x=>order[x]%2)
  assert.equal(H.length,4*U.length)
  assert.equal(r*H.length,N)
  const u=H.find(x=>x!==t&&order[x]===2),P=closure([t,u])
  const B=centralizer([u],U),I=U.filter(x=>conj(x,u)===inv[x]),k=I.length
  assert.equal(k*B.length,U.length)
  const n=normalizer(P).find(x=>conj(t,x)===u)
  assert(n!==undefined)
  const C=rows(G),D=rows(U),E=rows(B),d=C.map(c=>c.d),h=C.map(c=>lift(c(t)))
  const dotRow=(R,a,b)=>lift(m(sum(R.map(x=>m(a(x)*b(inv[x])))))*recip(R.length))
  const oddLabels=theta=>E.filter(nu=>dotRow(B,theta,nu)%2)
  const q=D.map(theta=>C.map(c=>dotRow(U,x=>c(prod(t,x)),theta)))
  const labels=[],orbits=[]
  let nonfixed=0,fixed=0,nonlinear=0,triples=0,tau
  for(let i=0;i<D.length;++i){
    const theta=D[i],e=theta.d,col=q[i]
    const j=D.findIndex(a=>U.every(x=>a(x)===theta(conj(x,u))))
    assert(j>=0)
    assert.equal(dot(col,d),0)
    assert.equal(dot(col,h),4*e)
    for(let a=0;a<D.length;++a)
      assert.equal(dot(col,q[a]),2*(Number(a===i)+Number(a===j)))
    const square=m(sum(C.map((c,a)=>m(m(col[a]*h[a]**2)*recip(c.d)))))
    if(i!==j){
      ++nonfixed
      assert.equal(square,0)
      for(const a of seq(C.length))if(col[a])assert.equal(h[a],2*e*col[a])
      continue
    }
    ++fixed
    if(e>1)++nonlinear
    const lab=oddLabels(theta)
    assert.equal(lab.length,1)
    const nu=lab[0]
    labels[i]=nu
    assert.equal(m(square*e*r),m(8*k*k*nu.d**2))
    if(k>1&&nu.d===1)assert(e<k)
    const orbit=[nu]
    let f=nu
    for(let step=0;step<3;++step){
      const a=E.find(w=>B.every(x=>w(x)===f(conj(x,n))))
      assert(a)
      f=a
      if(a===nu)break
      orbit.push(a)
    }
    assert(f===nu)
    orbits[i]=orbit
    if(U.every(x=>theta(x)===1)){
      const signed=d.map((v,a)=>col[a]*v).filter(Boolean)
      assert.equal(signed.length,4)
      const multiple=signed.reduce(lcmAbs,1)
      tau=sum(signed.map(x=>multiple/x))
      assert.equal(tau*r,8*k*k*multiple)
      if(name.startsWith('PSL'))assert(15*tau>=8*multiple)
    }
  }
  function lcmAbs(a,b){return lcm(a,Math.abs(b))}
  assert(tau!==undefined)
  assert.equal(new Set(labels.filter(Boolean)).size,fixed)
  for(const a of seq(C.length)){
    const support=seq(D.length).filter(i=>labels[i]&&q[i][a])
    if(!support.length)continue
    const orb=orbits[support[0]]
    assert.equal(orb.length,support.length)
    assert(support.every(i=>orb.includes(labels[i])))
    if(orb.length===3) {
      ++triples
      assert.equal(support.reduce((x,i)=>x*q[i][a],1),1)
      assert.equal(d[a]*k*k*orb[0].d**2,support.reduce((x,i)=>x*D[i].d,r))
    }
  }
  if(name==='cyclic')assert(triples>0)
  if(name==='Heisenberg')assert(nonlinear>0)
  console.log(name,{N,r,m:k,B:B.length,classes:C.length,mod,fixed,nonfixed,nonlinear,triples})
}

for(const name of ['A4','cyclic','Heisenberg'])check(name,tetrahedral(name))
for(const q of [5,11,13,19,29])check('PSL2('+q+')',psl(q))
