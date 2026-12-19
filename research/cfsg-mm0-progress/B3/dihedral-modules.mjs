// B3.22. A7 permutation counts and an exact cyclotomic group-algebra
// determinant calculation. The below-threshold t=7 is a negative control.
import assert from 'node:assert/strict'
import {seq,a7} from './table-check.mjs'

const A=a7(),inv=A.G.filter(i=>A.order[i]===2).map(i=>A.perm[i])
assert.equal(inv.length,105)
assert.deepEqual([1,2,3].map(k=>inv.filter(g=>seq(k).every(x=>g[x]<k)).length),[45,25,21])
for(let t=11;t<=8191;t+=2) {
  const bound=t*(t+(t%4===1?1:-1))/6
  assert(Math.max((t+1)/2+1,15)<bound)
  if(t>=31)assert(t/3+t*(Math.sqrt(t)-1)<bound)
  if(t%4===3) {
    assert((t-7)/4>0&&(t-3)/4>1&&(t+1)/4>2)
  }
}
assert(5+25*4<25*26/6)
assert(9+27*2<27*26/6)

function determinant(t) {
  const mod=a=>((a%t)+t)%t
  const F=seq(t),units=F.slice(1),recip=F.map(a=>units.find(b=>mod(a*b)===1))
  assert(recip.slice(1).every(Boolean))
  const times=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h].map(mod)
  const I=[1,0,0,1],u=a=>[1,a,0,1],diag=a=>[a,0,0,1]
  const line=a=>a?[0,a,1,0]:I
  const v=[0,t-1,1,0],w=F.flatMap(a=>F.map(b=>[a,b,b,mod(-a)]))
    .find(([a,b])=>mod(a*a+b*b+1)===0)
  const E=[I,v,w,times(v,w)]
  for(const [a,b,c,d] of E.slice(1)) {
    assert.equal(mod(a+d),0);assert.equal(mod(a*d-b*c),1)
  }
  // e g e = zeta^j X_k where X_k=e line(k) e. For a nontrivial
  // diagonal multiplier the sandwich is zero unless the lower left
  // coefficient is nonzero. All field operations here are modulo t.
  function reduce([a,b,c,d]) {
    if(!c)return a===d?[0,mod(b*recip[d])]:null
    const h=recip[c]
    return [mod((b*c-a*d)*h*h),mod((a+d)*h)]
  }
  // X_i * X_j, scaled by t to clear the expansion of the middle e.
  const product=F.map(i=>F.map(j=>F.map(k=>{
    const h=reduce(times(times(line(i),u(k)),line(j)))
    return h?[h[0],mod(h[1]-k)]:null
  }).filter(Boolean)))
  const width=t*t
  // Encode right multiplication by 4D_{ab} in the scaled product.
  // Each coefficient is represented by t integers on cyclic powers
  // of zeta. Equality mod Phi_t is checked at the end only.
  const right=units.map(a=>units.map(b=>{
    const h=E.map(g=>reduce(times(times(diag(recip[a]),g),diag(b)))).filter(Boolean)
    return F.map(i=>{
      const columns=new Int32Array(width)
      if(a===b)columns[i*t]+=4*t
      for(const [j,s] of h)for(const [k,e] of product[i][j])--columns[k*t+mod(s+e)]
      return Array.from(columns,(n,k)=>n?[Math.floor(k/t)*t,k%t,BigInt(n)]:null).filter(Boolean)
    })
  }))
  const zero=()=>new Array(width).fill(0n),n=t-1
  const D=new Array(1<<n)
  D[0]=zero()
  // The seed acts as t times the identity in the scaled product.
  D[0][0]=1n
  const weight=seq(D.length).map(b=>b.toString(2).replaceAll('0','').length)
  for(let mask=0;mask+1<D.length;++mask) {
    const a=weight[mask],input=D[mask]
    for(let b=0;b<n;++b)if(!(mask>>b&1)) {
      const dest=mask|(1<<b),out=D[dest]??=zero()
      const neg=weight[mask>>(b+1)]%2
      for(let i=0;i<t;++i)for(const [base,e,c] of right[a][b][i]) {
        const coeff=neg?-c:c
        for(let j=0;j<t;++j) {
          const v=input[i*t+j]
          if(v)out[base+(j+e)%t]+=coeff*v
        }
      }
    }
  }
  const result=D.at(-1)
  const nonzero=F.filter(i=>F.some(j=>result[t*i+j]!==result[t*i]))
  console.log({t,states:D.length,nonzeroBasisTerms:nonzero.length})
  return nonzero.length
}
assert(determinant(7)>0)
assert.equal(determinant(11),0)
