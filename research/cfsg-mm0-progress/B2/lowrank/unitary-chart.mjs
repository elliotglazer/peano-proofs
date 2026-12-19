// Exact arithmetic replay for unitary-chart.md. No external packages.
// Entries of F_q are polynomial coefficient vectors. An extension entry
// a+q*b represents a+lambda*b, lambda^2 a nonsquare of F_q.
import assert from 'node:assert/strict'

const range=n=>Array.from({length:n},(_,i)=>i)
const gcd=(a,b)=>b?gcd(b,a%b):a
function field(p,relation=[0]){
  const f=relation.length,q=p**f,F=range(q),K=range(q*q)
  const coeff=F.map(a=>range(f).map(i=>Math.floor(a/p**i)%p))
  const enc=v=>v.reduceRight((a,b)=>a*p+b%p,0)
  const A=coeff.map(a=>coeff.map(b=>enc(a.map((v,i)=>v+b[i]))))
  const N=A.map(row=>row.indexOf(0))
  const M=coeff.map(a=>coeff.map(b=>{
    const t=Array(2*f-1).fill(0)
    for(let i=0;i<f;i++)for(let j=0;j<f;j++) t[i+j]+=a[i]*b[j]
    for(let i=2*f-2;i>=f;i--)for(let j=0;j<f;j++) t[i-f+j]+=t[i]*relation[j]
    return enc(t.slice(0,f))
  }))
  const inv0=M.map(r=>r.indexOf(1))
  assert(inv0.slice(1).every(a=>a>0))
  const squares=new Set(F.map(a=>M[a][a]))
  const ns=F.find(a=>!squares.has(a))
  const lo=K.map(a=>a%q),hi=K.map(a=>Math.floor(a/q))
  const bar=K.map(a=>lo[a]+q*N[hi[a]])
  const neg=K.map(a=>N[lo[a]]+q*N[hi[a]])
  const plus=K.map(a=>Uint16Array.from(K,b=>
    A[lo[a]][lo[b]]+q*A[hi[a]][hi[b]]))
  const times=K.map(a=>Uint16Array.from(K,b=>
    A[M[lo[a]][lo[b]]][M[ns][M[hi[a]][hi[b]]]]+
    q*A[M[lo[a]][hi[b]]][M[hi[a]][lo[b]]]))
  const add=(a,b)=>plus[a][b],mul=(a,b)=>times[a][b]
  const sub=(a,b)=>add(a,neg[b]), norm=K.map(a=>mul(a,bar[a]))
  const inv=K.map(a=>a?mul(bar[a],inv0[norm[a]]):0)
  const div=(a,b)=>mul(a,inv[b])
  const pow=(a,n)=>{let b=1;for(;n;n>>=1){if(n&1)b=mul(b,a);a=mul(a,a)}return b}
  for(const a of K.slice(1)){
    assert.equal(mul(a,inv[a]),1)
    assert.equal(pow(a,q),bar[a])
  }
  return {q,p,F,K,add,sub,mul,div,neg,inv,norm,bar,pow}
}

function test({q,p,F,K,add,sub,mul,div,neg,inv,norm,bar,pow}){
  const lambda=q,c=add(lambda,lambda),kappa=inv[c],d=gcd(q+1,3),n=(q*q-1)/d
  const T=new Set(K.slice(1).map(a=>pow(a,d)))
  const Z=K.filter(a=>T.has(a)&&norm[a]===1)
  assert.equal(T.size,n)
  assert.equal(Z.length,(q+1)/d)
  assert(F.slice(1).every(a=>T.has(a)))
  const J=[[0,0,kappa],[0,1,0],[neg[kappa],0,0]]
  const w=[[0,0,neg[1]],[0,1,0],[1,0,0]]
  const u=(a,b)=>[[1,mul(c,bar[a]),add(b,mul(lambda,norm[a]))],[0,1,a],[0,0,1]]
  const star=B=>B.map((r,i)=>r.map((_,j)=>bar[B[j][i]]))
  function inner(r,B,j){
    return add(add(mul(r[0],B[0][j]),mul(r[1],B[1][j])),mul(r[2],B[2][j]))
  }
  const prod=(A,B)=>A.map(r=>r.map((_,j)=>inner(r,B,j)))
  function same(A,B){
    for(let i=0;i<3;i++)for(let j=0;j<3;j++)assert.equal(A[i][j],B[i][j])
  }
  const corr=(a,y)=>mul(lambda,sub(mul(bar[a],y),mul(a,bar[y])))
  const first=(Y,v)=>add(v,mul(lambda,norm[Y]))
  same(prod(prod(star(w),J),w),J)
  let matrices=1,pairs=0
  for(const a of K)for(const b of F){
    const h=u(a,b)
    same(prod(prod(star(h),J),h),J)
    matrices++
    const l=first(a,b)
    assert.equal(add(mul(kappa,sub(bar[l],l)),norm[a]),0)
    if(l){
      const Y=div(a,l),v=neg[div(b,norm[l])]
      assert.equal(first(Y,v),neg[inv[l]])
      assert.equal(div(Y,first(Y,v)),neg[a])
    }else assert(a===0&&b===0)
    // For small fields check every pair. For larger fields vary both
    // central entries deterministically over all noncentral entries.
    if(q>9&&b!==norm[a])continue
    for(const y of K){
      const vs=q<=9?F:[norm[add(a,y)]]
      for(const v of vs){
        const yy=add(a,y),vv=add(add(b,v),corr(a,y))
        assert(vv<q)
        assert.equal(first(yy,vv),add(add(first(a,b),first(y,v)),mul(mul(c,bar[a]),y)))
        if(q<=9||v===0)same(prod(h,u(y,v)),u(yy,vv))
        pairs++
      }
    }
  }
  // Nontrivial permissible change of chart by an additive field map.
  const twist=a=>mul(add(lambda,1),pow(a,p))
  const image=y=>twist(inv[y])
  const key=arr=>[...arr].sort((a,b)=>a-b).join(',')
  const vertical=new Set()
  for(const y of K.slice(1)){
    const line=F.map(m=>mul(y,add(m,div(lambda,norm[y]))))
    assert(!line.includes(0))
    vertical.add(key([0,...line.map(image)]))
  }
  assert.equal(vertical.size,q*q-1)
  let circles=0,steps=0
  for(const r of F.slice(1)){
    const C=K.filter(y=>norm[y]===r)
    assert.equal(C.length,q+1)
    const D=C.map(twist)
    assert.equal(new Set(D.map(a=>norm[a])).size,1)
    for(const a of C){
      const t=twist(a)
      const projected=D.map(b=>sub(b,t))
      assert(vertical.delete(key(projected)))
      const directions=new Set(projected.filter(Boolean).map(v=>div(v,bar[v])))
      assert.equal(directions.size,q)
      const after=new Set()
      for(const b of C)if(a!==b){
        const y=sub(b,a),m=neg[corr(a,b)],l=first(y,m)
        assert.equal(l,mul(neg[mul(c,bar[a])],y))
        after.add(div(y,l))
        steps++
      }
      assert.equal(after.size,1)
      circles++
    }
  }
  assert.equal(vertical.size,0)
  assert.equal(circles,q*q-1)
  assert.equal(steps,(q*q-1)*q)
  console.log('q=%d d=%d isometries=%d product coordinates=%d affine lines=%d circle transitions=%d',q,d,matrices,pairs,circles,steps)
  return [matrices,pairs,circles,steps]
}

const totals=[0,0,0,0]
for(const [p,rel] of [[5],[7],[3,[2,0]],[11],[13],[17],[19],[23],[5,[2,0]],[3,[1,1,0]],[29],[31],[7,[3,0]]]){
  const stats=test(field(p,rel))
  stats.forEach((v,i)=>{totals[i]+=v})
}
console.log('Totals across 13 fields: isometries=%d product coordinates=%d affine lines=%d circle transitions=%d',...totals)
