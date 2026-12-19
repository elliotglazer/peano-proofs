/** Finite group helpers for the B3.8–11 regression checks. */
import assert from 'node:assert/strict'
export const seq=n=>Array.from({length:n},(_,i)=>i)
export const sum=a=>a.reduce((x,y)=>x+y,0)
export const sorted=a=>[...a].sort((x,y)=>x-y)
export const prime=n=>{for(let i=2;i*i<=n;++i)if(n%i===0)return false;return n>=2}
export const gcd=(x,y)=>y===0?x:gcd(y,x%y)
export const lcm=(x,y)=>x/gcd(x,y)*y
export function groupData(N,prod,one=0) {
  const G=seq(N),order=[],inv=[]
  for(const x of G) {
    let z=one
    for(let j=1;j<=N;++j) {
      const y=prod(z,x)
      if(y===one) { order.push(j);inv.push(z);break }
      z=y
    }
    assert.equal(order.length,x+1)
    assert.equal(N%order[x],0)
    assert.equal(prod(x,inv[x]),one)
  }
  const conj=(x,g)=>prod(prod(inv[g],x),g)
  const commute=(x,y)=>prod(x,y)===prod(y,x)
  const closure=generators=>{
    const xs=new Set([one])
    for(const x of xs)for(const g of generators)xs.add(prod(x,g))
    return sorted(xs)
  }
  const normalizer=(S,H=G)=>{
    const A=new Set(S)
    return H.filter(g=>S.every(x=>A.has(conj(x,g))))
  }
  const centralizer=(S,H=G)=>H.filter(g=>S.every(x=>commute(x,g)))
  return {N,G,one,prod,order,inv,conj,commute,closure,normalizer,centralizer}
}
export function psl(q) {
  assert(prime(q)&&q>2)
  const F=seq(q)
  const encode=(a,b,c,d)=>((a*q+b)*q+c)*q+d
  const canonical=(a,b,c,d)=>Math.min(encode(a,b,c,d),
    encode((q-a)%q,(q-b)%q,(q-c)%q,(q-d)%q))
  const ms=[],index=new Map()
  for(const a of F)for(const b of F)for(const c of F)for(const d of F) {
    if((a*d-b*c+q*q)%q!==1||canonical(a,b,c,d)!==encode(a,b,c,d))continue
    index.set(encode(a,b,c,d),ms.length)
    ms.push([a,b,c,d])
  }
  assert.equal(ms.length,q*(q*q-1)/2)
  const id=(a,b,c,d)=>index.get(canonical(a,b,c,d))
  const prod=(i,j)=>{
    const [a,b,c,d]=ms[i],[w,x,y,z]=ms[j]
    return id((a*w+b*y)%q,(a*x+b*z)%q,(c*w+d*y)%q,(c*x+d*z)%q)
  }
  return {...groupData(ms.length,prod,id(1,0,0,1)),ms,id}
}

// One generic central convolution has each ordinary row as an eigenvector.
// Reduce it by similarity to upper Hessenberg form, recover the eigenvectors
// by backward substitution, normalize at 1, and recover squared degrees
// from orthogonality. Prime > |G| makes lifting the squared degrees unique.
export function characters(A) {
  const {N,one,order,prod,conj,inv}=A
  const exponent=order.reduce(lcm,1)
  let mod=1+Math.ceil(Math.max(N,60000)/exponent)*exponent
  while(!prime(mod))mod+=exponent
  assert(mod<1e6)
  const m=x=>((x%mod)+mod)%mod
  const pow=(x,j)=>j===0?1:j%2?m(x*pow(x,j-1)):m(pow(x,j/2)**2)
  const recip=x=>{assert(m(x)!==0);return pow(x,mod-2)}
  const lift=x=>m(x)>mod/2?m(x)-mod:m(x)
  let seed=98129
  const rnd=()=>seed=(48271*seed)%2147483647
  const dot=(x,y)=>sum(x.map((v,i)=>v*y[i]))
  function rows(U) {
    const cl=new Int32Array(N).fill(-1),reps=[],sizes=[]
    for(const x of [one,...U.filter(x=>x!==one)]) {
      if(cl[x]>=0)continue
      let s=0
      for(const g of U) {
        const z=conj(x,g)
        if(cl[z]===-1) { cl[z]=reps.length;++s }
        else assert.equal(cl[z],reps.length)
      }
      reps.push(x)
      sizes.push(s)
    }
    assert.equal(sum(sizes),U.length)
    const n=reps.length,I=seq(n)
    const cinv=reps.map(x=>cl[inv[x]])
    for(let trial=0;trial<15;++trial) {
      const weights=I.map(()=>rnd()%mod)
      const H=reps.map(x=>{
        const row=Array(n).fill(0)
        for(const g of U)row[cl[prod(x,g)]]+=weights[cl[g]]
        return row.map(m)
      })
      const T=I.map(i=>I.map(j=>Number(i===j)))
      let bad=false
      for(let j=0;j<n-1;++j) {
        const b=j+1
        let k=b
        while(k<n&&H[k][j]===0)++k
        if(k===n) {bad=true;break}
        if(k!==b) {
          const x=H[k];H[k]=H[b];H[b]=x
          for(const R of [H,T])for(const row of R){
            const y=row[b];row[b]=row[k];row[k]=y
          }
        }
        const a=recip(H[b][j])
        for(let i=b+1;i<n;++i) {
          const r=m(a*H[i][j])
          if(!r)continue
          for(let z=j;z<n;++z)H[i][z]=m(H[i][z]-r*H[b][z])
          for(let z=0;z<n;++z){
            H[z][b]=m(H[z][b]+r*H[z][i])
            T[z][b]=m(T[z][b]+r*T[z][i])
          }
        }
      }
      if(bad)continue
      const pol=[[1]]
      for(let j=0;j<n;++j){
        const row=[0,...pol[j]]
        let h=1
        for(let i=j;i>=0;--i){
          const r=m(h*H[i][j])
          for(let t=0;t<=i;++t)row[t]=m(row[t]-r*pol[i][t])
          if(i)h=m(h*H[i][i-1])
        }
        pol.push(row)
      }
      const roots=[]
      for(let x=0;x<mod;++x) {
        let y=1
        for(let i=n-1;i>=0;--i)y=m(y*x+pol[n][i])
        if(!y)roots.push(x)
      }
      if(roots.length<n)continue
      assert.equal(roots.length,n)
      const chis=roots.map(root=>{
        const v=Array(n).fill(0)
        v[n-1]=1
        for(let i=n-1;i>0;--i)v[i-1]=m(m(root*v[i]-dot(H[i],v))*recip(H[i][i-1]))
        const w=T.map(row=>m(dot(row,v)))
        const first=recip(w[cl[one]])
        const z=w.map(x=>m(first*x))
        const d=Math.sqrt(m(U.length*recip(sum(I.map(i=>m(z[i]*z[cinv[i]])*sizes[i])))))
        assert(Number.isInteger(d)&&d>0)
        const vals=z.map(x=>m(d*x))
        const chi=x=>vals[cl[x]]
        chi.d=d
        return chi
      })
      assert.equal(sum(chis.map(c=>c.d**2)),U.length)
      for(const a of chis)for(const b of chis) {
        const s=m(sum(reps.map((x,i)=>sizes[i]*m(a(x)*b(inv[x])))))
        assert.equal(s,a===b?U.length:0)
      }
      return chis
    }
    throw Error('failed to separate rows')
  }
  return {m,mod,pow,recip,lift,dot,rows}
}

export function a7(){
  const perm=[]
  function visit(xs,available,parity) {
    if(!available.length) {
      if(!parity)perm.push(xs)
      return
    }
    for(let i=0;i<available.length;++i)
      visit([...xs,available[i]],available.filter((_,j)=>j!==i),parity^(i&1))
  }
  visit([],seq(7),0)
  assert.equal(perm.length,2520)
  const enc=xs=>xs.reduce((s,x)=>s*7+x,0)
  const id=new Map(perm.map((xs,i)=>[enc(xs),i]))
  const prod=(i,j)=>id.get(enc(perm[j].map(k=>perm[i][k])))
  return {...groupData(perm.length,prod),perm}
}
