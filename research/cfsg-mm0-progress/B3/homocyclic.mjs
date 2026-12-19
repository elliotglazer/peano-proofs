// Arithmetic replay for B3.2 and B3.3. No floating point trigonometry.
// Model (C3)^3 semidirect ((C_m)^2 semidirect C3), m=2,4.
// The odd kernel is acted upon by signs and cyclic coordinate permutations.
import {strict as assert} from 'node:assert'
const seq=n=>Array.from({length:n},(_,i)=>i)
const add=(z,w)=>[z[0]+w[0],z[1]+w[1]]
const prod=(z,w)=>[z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]]
const bar=z=>[z[0],-z[1]||0]
const zero=[0,0]
const unit=[[1,0],[0,1],[-1,0],[0,-1]]
const dot=(A,B)=>A.reduce((s,x,i)=>add(s,prod(x,bar(B[i]))),zero)
const fixed=(n,x)=>Array(n).fill(x)

for(const m of [2,4]) {
  const Q=m*m,n=81*Q
  const idx=(k,p,c)=>k+27*(p+Q*c)
  const dec=i=>[i%27,Math.floor(i/27)%Q,Math.floor(i/(27*Q))]
  const z=(v,k)=>Math.floor(v/(3**k))%3
  const pair=i=>[i%m,Math.floor(i/m)]
  const enc=(a,b)=>(a+m)%m+m*((b+m)%m)
  const rotate=p=>{const [a,b]=pair(p);return enc(-b,a-b)}
  const rot=(p,c)=>c===0?p:c===1?rotate(p):rotate(rotate(p))
  const signs=p=>{const [a,b]=pair(p);return [a%2,b%2,(a+b)%2]}
  const trans=(p,c,k)=>signs(p).reduce((s,l,i)=>s+3**i*((l?2:1)*z(k,(i+c)%3)%3),0)
  const plus=seq(27).map(x=>seq(27).map(y=>[0,1,2].reduce((s,i)=>s+3**i*((z(x,i)+z(y,i))%3),0)))
  const action=seq(3*Q).map(u=>seq(27).map(k=>trans(u%Q,Math.floor(u/Q),k)))
  const H=seq(3*Q).map(u=>seq(3*Q).map(v=>{
    const [a,b]=pair(u%Q),c=Math.floor(u/Q),[d,e]=pair(rot(v%Q,c))
    return enc(a+d,b+e)+Q*((c+Math.floor(v/Q))%3)
  }))
  for(const u of seq(H.length))for(const v of seq(H.length)) {
    for(const w of seq(H.length))assert.equal(H[u][H[v][w]],H[H[u][v]][w])
    for(let k=0;k<27;k++)assert.equal(action[H[u][v]][k],action[u][action[v][k]])
  }
  for(const A of action)for(let k=0;k<27;k++)for(let l=0;l<27;l++)
    assert.equal(A[plus[k][l]],plus[A[k]][A[l]])
  const G=seq(n)
  const table=G.map(i=>{
    const row=new Uint16Array(n), k=i%27, u=Math.floor(i/27)
    for(const j of G)row[j]=plus[k][action[u][j%27]]+27*H[u][Math.floor(j/27)]
    return row
  })
  const inv=table.map((row,g)=>{
    const y=row.indexOf(0)
    assert.equal(table[y][g],0)
    return y
  })
  const pow=(x,d)=>{
    let y=0
    while(d){if(d%2)y=table[y][x];d>>=1;x=table[x][x]}
    return y
  }
  const primary=G.map(g=>pow(g,81)) // 81=1 mod m, odd factor of the group order
  for(const x of primary)assert.equal(pow(x,m),0)
  const odd=G.filter(g=>primary[g]===0)
  const P=seq(Q).map(p=>idx(0,p,0))
  const orbit=new Int32Array(n).fill(-1)
  for(const x of P)for(const g of G)orbit[table[table[g][x]][inv[g]]]=x/27
  const rep=primary.map(x=>orbit[x])
  assert(rep.every(x=>0<=x&&x<Q))
  const C=P.map(x=>G.filter(g=>table[g][x]===table[x][g]))
  const K=P.map(x=>odd.filter(g=>table[g][x]===table[x][g]))
  for(let p=1;p<Q;p++) {
    assert.equal(C[p].length,Q*K[p].length)
    for(const g of K[p])assert(g<27)
  }
  // For this example b has eigenvalues 0, 27 and 27(1-Q), 27(1+2Q).
  // Check the full polynomial assertion on the group algebra coefficients.
  const U=[1,27,27*(1-Q),27*(1+2*Q)]
  let prodUb=fixed(n,0)
  prodUb[0]=1
  for(const u of U) {
    const a=prodUb.map(z=>u*z)
    for(const g of G)if(prodUb[g])for(const h of odd)a[table[g][h]]-=prodUb[g]
    assert(a.every(Number.isSafeInteger))
    prodUb=a
  }
  const den=U.reduce((a,b)=>a*b,1)
  const top=prodUb.map((z,i)=>(i===0?den:0)-z)
  for(const g of G)assert.equal(27*top[g],g<27?den:0)
  for(let p=1;p<Q;p++)for(const g of C[p])
    assert.equal(Math.abs(top[g])%2,Number(K[p].includes(g)))
  // A six-dimensional character induced from a nontrivial kernel character.
  // The trace adds the two inverse third roots from each fixed coordinate.
  const trace=G.map(g=>{
    const [k,p,c]=dec(g)
    if(c)return 0
    return signs(p).reduce((s,l,i)=>s+(l?0:z(k,i)===0?2:-1),0)
  })
  assert.equal(trace[0],6)
  assert.equal(trace.reduce((s,t)=>s+t*t,0),n)
  assert.equal(odd.reduce((s,g)=>s+trace[g],0),0)
  let nonidentityMismatch=0
  for(let p=1;p<Q;p++) {
    const x=P[p]
    assert.equal(K[p].reduce((s,k)=>s+trace[table[x][k]],0),0)
    if(trace[x])nonidentityMismatch++
  }
  assert(nonidentityMismatch>0)
  // Linear characters of P have Gaussian integral values for m<=4.
  const Psi=seq(Q).map(i=>{
    const [s,t]=pair(i)
    return seq(Q).map(p=>{
      const [x,y]=pair(p)
      return unit[((s*x+t*y)%m)*(4/m)]
    })
  })
  const orbitReps=[],sums=[]
  for(let i=1;i<Q;i++) {
    const A=seq(Q).map(p=>[0,1,2].reduce((u,c)=>add(u,Psi[i][rot(p,c)]),zero))
    if(sums.some(B=>JSON.stringify(B)===JSON.stringify(A)))continue
    orbitReps.push(i)
    sums.push(A)
  }
  assert.equal(3*sums.length,Q-1)
  const cols=sums.map(A=>rep.map(p=>add(A[p],[-3,0])))
  for(let i=0;i<cols.length;i++) {
    assert.deepEqual(dot(cols[i],fixed(n,[1,0])),[-n,0])
    for(let j=0;j<cols.length;j++)assert.deepEqual(dot(cols[i],cols[j]),[n*(3+Number(i===j)),0])
    // Recover the inflated degree-three and the three degree-one characters.
    const chi=G.map(g=>dec(g)[2]===0?sums[i][dec(g)[1]]:zero)
    for(const g of G) {
      const linearSum=dec(g)[2]===0?3:0
      assert.deepEqual(add(chi[g],[-linearSum,0]),cols[i][g])
    }
    assert.deepEqual(dot(chi,chi),[n,0])
    for(let p=1;p<Q;p++) {
      const avg=K[p].reduce((s,k)=>add(s,chi[table[P[p]][k]]),zero)
      assert.deepEqual(avg,prod([K[p].length,0],chi[P[p]]))
    }
  }
  const invol=G.filter(g=>g!==0&&table[g][g]===0)
  if(m===4) {
    const i=orbitReps.findIndex(a=>Psi[a].every(v=>!v[1]))
    assert(i>=0)
    for(const x of invol)for(const y of invol)assert.deepEqual(cols[i][table[x][y]],zero)
  }
  console.log(JSON.stringify({m,order:n,sylowSize:Q,oddElements:odd.length,
    localComplementSizes:[...new Set(K.slice(1).map(k=>k.length))],columns:cols.length,
    nonidentityMismatch,involutions:invol.length,productsChecked:m===4?invol.length**2:0}))
}
