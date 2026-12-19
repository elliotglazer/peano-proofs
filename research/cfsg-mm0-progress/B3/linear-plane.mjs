// B3.21. Finite fields, elementary roots, orbit lines and field recovery.
// No group or finite-field packages are used.
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
const gcd=(a,b)=>b?gcd(b,a%b):a

// Polynomial basis. Given relation t^f = sum rel[i]*t^i, check inverses
// for every nonzero residue to verify the field in each extension.
function field(p,rel=[0]) {
  const f=rel.length,q=p**f,F=seq(q)
  const V=F.map(x=>seq(f).map(i=>Math.floor(x/p**i)%p))
  const id=a=>a.reduceRight((x,y)=>p*x+y%p,0)
  const add=V.map(a=>V.map(b=>id(a.map((x,i)=>x+b[i]))))
  const neg=F.map(a=>add[a].indexOf(0))
  const mul=V.map(a=>V.map(b=>{
    const c=new Array(2*f-1).fill(0)
    for(let i=0;i<f;++i)for(let j=0;j<f;++j)c[i+j]+=a[i]*b[j]
    for(let k=2*f-2;k>=f;--k)for(let i=0;i<f;++i)c[k-f+i]+=c[k]*rel[i]
    return id(c.slice(0,f))
  }))
  const inv=F.map(x=>mul[x].indexOf(1))
  assert(inv.slice(1).every(i=>i>0))
  return {p,f,q,F,add,mul,neg,inv}
}
function plane(K) {
  const {q,F,add,mul,neg,inv}=K
  const I=[0,1,2],basis=I.map(i=>I.map(j=>Number(i===j)))
  const key=([a,b,c])=>(a*q+b)*q+c
  const vscale=(t,v)=>v.map(a=>mul[t][a])
  const project=v=>vscale(inv[v.find(a=>a!==0)],v)
  const P=[...F.flatMap(b=>F.map(c=>[1,b,c])),...F.map(c=>[0,1,c]),[0,0,1]]
  const idx=new Map(P.map((v,i)=>[key(v),i]))
  const pid=v=>idx.get(key(project(v)))
  const n=q*q+q+1
  assert.equal(idx.size,n)
  const root=(i,j,a,v)=>{
    const w=[...v]
    w[i]=add[w[i]][mul[a][v[j]]]
    return w
  }
  const invol=(i,v)=>v.map((a,j)=>i===j?a:neg[a])
  const roots=I.flatMap(i=>I.filter(j=>i!==j).map(j=>[i,j]))
  for(const [i,j] of roots) {
    for(const k of I)for(const a of F)for(const v of basis) {
      const lhs=invol(k,root(i,j,a,invol(k,v)))
      assert.equal(key(lhs),key(root(i,j,k===i||k===j?neg[a]:a,v)))
    }
    for(const [k,l] of roots)if(i!==k||j!==l) {
      const comm=basis.every(v=>key(root(i,j,1,root(k,l,1,v)))===key(root(k,l,1,root(i,j,1,v))))
      assert.equal(comm,i===k||j===l)
    }
  }
  for(const i of I) {
    const [j,k]=I.filter(a=>a!==i)
    // The two root factors of A_i. All q+1 directions transverse to P_i
    // are represented on the line opposite P_i.
    const D=P.filter(v=>v[i]===0)
    assert.equal(D.length,q+1)
    const covered=new Set([pid(basis[i])])
    for(const v of D) {
      const orbit=new Set()
      for(const a of F)for(const b of F)orbit.add(pid(root(i,j,a,root(i,k,b,v))))
      assert.equal(orbit.size,q)
      let fix=0
      for(const m of orbit) {
        assert(!covered.has(m))
        covered.add(m)
        if(pid(invol(i,P[m]))===m)++fix
      }
      assert.equal(fix,1)
      for(const a of F) {
        const w=[...v];w[i]=a
        assert(orbit.has(pid(w)))
      }
    }
    assert.equal(covered.size,n)
  }
  // Each affine line is a translate of a direction. Reconstruct slopes
  // by applying the upper and lower root actions on the two summands.
  const B=F.map(a=>F.map(c=>root(1,2,a,[1,0,c])[1]))
  const C=F.map(a=>F.map(c=>root(2,1,a,[1,c,0])[2]))
  for(const a of F)for(const c of F) {
    if(a)assert.equal(B[a][C[neg[inv[a]]][c]],neg[c])
    for(const b of F) {
      assert.equal(B[add[a][b]][c],add[B[a][c]][B[b][c]])
      assert.equal(B[mul[a][b]][c],B[a][B[b][c]])
    }
  }
  const lines=new Set()
  const include=v=>lines.add(v.sort((a,b)=>a-b).join(','))
  for(const a of F)for(const b of F)
    include([...F.map(c=>pid([1,add[B[a][c]][b],c])),pid([0,a,1])])
  for(const c of F)include([...F.map(b=>pid([1,b,c])),pid([0,1,0])])
  include(P.filter(v=>!v[0]).map(pid))
  assert.equal(lines.size,n)
  return n
}
// Independently count all determinant-one matrices for q=3,5,7.
// Order-two lifts are unique over the odd centre. Subgroups containing
// that centre are counted upstairs and divided by its order.
function full(q) {
  const F=seq(q),d=gcd(3,q-1)
  const V=F.flatMap(a=>F.flatMap(b=>F.map(c=>[a,b,c])))
  let order=0,invol=0,H=0,T=0,CU=0,NU=0,M=0
  for(const [a,b,c] of V)for(const [e,f,g] of V) {
    const x=b*g-c*f,y=c*e-a*g,z=a*f-b*e
    if(x%q===0&&y%q===0&&z%q===0)continue
    for(let i=0;i<V.length;++i) {
      const [h,j,k]=V[i]
      if((x*h+y*j+z*k-1)%q)continue
      ++order
      if(!e&&!h) {
        ++M
        if(!b&&!c) {
          ++H
          if(!g&&!j)++T
        }
        if(!g) {
          ++NU
          if(a===f)++CU
        }
      }
      if((a+f+k+1)%q)continue
      if((a*a+b*e+c*h-1)%q||(a*b+b*f+c*j)%q||(a*c+b*g+c*k)%q)continue
      if((e*a+f*e+g*h)%q||(e*b+f*f+g*j-1)%q||(e*c+f*g+g*k)%q)continue
      if((h*a+j*e+k*h)%q||(h*b+j*f+k*j)%q||(h*c+j*g+k*k-1)%q)continue
      ++invol
    }
  }
  const n=q*q+q+1
  assert.deepEqual([order,invol,H,T,CU,NU,M],[
    q**3*(q**3-1)*(q*q-1),q*q*n,q*(q*q-1)*(q-1),(q-1)**2,
    q**3*(q-1),q**3*(q-1)**2,q**3*(q*q-1)*(q-1)
  ])
  return {order:order/d,invol,H:H/d,T:T/d,CU:CU/d,NU:NU/d,M:M/d}
}
for(const [p,rel] of [[3],[5],[7],[3,[2,0]],[11],[13],[17],[19],[23],
                      [5,[2,0]],[3,[1,1,0]],[31],[7,[3,0]]]) {
  const K=field(p,rel),q=K.q
  console.log({q,n:plane(K),...(q<=7?full(q):{})})
}
for(let q=3;q<=8191;q+=2)assert((q+1)*(q*q+q+1)<3*q**3)
