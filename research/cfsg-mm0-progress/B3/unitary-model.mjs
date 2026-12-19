
/**
 * Independent checks for B3.5 and B3.6. Build SU(3,4) as matrices over F16.
 * Check the 64-element Sylow model, all binary linear changes of basis on its
 * quotient, fusion and centralizers in the 62,400-element group, then use
 * class sums modulo a prime to cross-check the Fourier rows on a true model.
 */
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
const F=seq(16)
const mul=F.map(a=>F.map(b=>{
  let c=0
  for (let j=0;j<4;++j) if ((b>>j)&1) c^=a<<j
  for (let j=6;j>=4;--j) if ((c>>j)&1) c^=19<<(j-4)
  return c
}))
const pow=(a,n)=>n===0?1:mul[a][pow(a,n-1)]
const fr=F.map(x=>pow(x,4)), norm=F.map(x=>pow(x,5))
const k=F.filter(x=>fr[x]===x)
assert.deepEqual(k,[0,1,6,7])
assert.equal(new Set(seq(15).map(i=>pow(2,i))).size,15)
const encode=M=>M.reduce((s,x)=>16*s+x,0)
const prod=(A,B)=>{
  const C=[]
  for(let i=0;i<9;i+=3) for(let j=0;j<3;++j)
    C.push(mul[A[i]][B[j]]^mul[A[i+1]][B[j+3]]^mul[A[i+2]][B[j+6]])
  return C
}
const inv=A=>[8,5,2,7,4,1,6,3,0].map(i=>fr[A[i]])
const U=(a,b)=>[1,a,b,0,1,fr[a],0,0,1]
const D=a=>[a,0,0,0,pow(a,3),0,0,0,pow(a,11)]
const J=[0,0,1,0,1,0,1,0,0]
const one=U(0,0), t=U(0,1)
const W=[]
for(const a of F) for(const b of F) if ((b^fr[b])===norm[a]) W.push(U(a,b))
const V=W.filter(A=>A[1]===0)
const x=W.find(A=>A[1]===1)
const Wset=new Set(W.map(encode))
assert.equal(Wset.size,64)
assert.equal(V.length,4)
for(const A of W) {
  const conjugates=new Set()
  assert.deepEqual(prod(A,A),U(0,norm[A[1]]))
  for(const B of W) {
    const AB=prod(A,B)
    assert(Wset.has(encode(AB)))
    conjugates.add(encode(prod(inv(B),AB)))
    assert.deepEqual(prod(A,B),U(A[1]^B[1],A[2]^B[2]^mul[A[1]][fr[B[1]]]))
  }
  assert.equal(conjugates.size,A[1]===0?1:4)
}
const semilinear=new Set()
for(const a of F.slice(1)) for(const j of seq(4))
  semilinear.add(F.map(x=>mul[a][pow(x,2**j)]).join(','))
let invertible=0,preserving=0,involutions=0
for(const i of F.slice(1)) for(const j of F.slice(1))
for(const h of F.slice(1)) for(const l of F.slice(1)){
  const A=F.map(x=>((x&1)?i:0)^((x&2)?j:0)^((x&4)?h:0)^((x&8)?l:0))
  if(new Set(A).size!==16) continue
  ++invertible
  const B=new Map(F.map(y=>[norm[y],norm[A[y]]]))
  if(!F.every(y=>norm[A[y]]===B.get(norm[y]))) continue
  ++preserving
  assert(semilinear.has(A.join(',')))
  if(F.every(y=>A[A[y]]===y)&&F.some(y=>A[y]!==y)){
    ++involutions
    assert(k.every(y=>B.get(y)===y))
  }
}
assert.deepEqual([invertible,preserving,involutions],[20160,60,5])

const stabilizer=W.flatMap(A=>F.slice(1).map(a=>prod(A,D(a))))
const reps=[one,...W.map(A=>prod(A,J))]
const G=reps.flatMap(A=>stabilizer.map(B=>prod(A,B)))
const N=G.length, index=new Map(G.map((A,i)=>[encode(A),i]))
assert.equal(N,62400)
assert.equal(index.size,N)
const id=A=>{
  const i=index.get(encode(A))
  assert(i!==undefined)
  return i
}
const identity=id(one)
const T=id(t)
const L=D(pow(2,3))
const tc=seq(5).map(j=>prod(t,D(pow(2,3*j))))
assert.deepEqual(tc[1],prod(t,L))
let two=0,four=0,ct=0,cv=0,nv=0
const Vset=new Set(V.map(encode))
for(const A of G){
  const h=id(A)
  assert.equal(id(prod(A,inv(A))),identity)
  const a2=id(prod(A,A))
  if(a2===identity && h!==identity) ++two
  else if(a2!==identity && id(prod(G[a2],G[a2]))===identity) ++four
  const images=V.map(B=>encode(prod(prod(inv(A),B),A)))
  if(images.every(e=>Vset.has(e))) ++nv
  if(images.every((e,i)=>e===encode(V[i]))) ++cv
  if(id(prod(t,A))===id(prod(A,t))) ++ct
}
assert.deepEqual([two,four,ct,cv,nv],[195,3900,320,320,960])
// Confirm the order-five period and the 65 odd elements in the quotient H.
const C=G.filter(A=>id(prod(t,A))===id(prod(A,t)))
let odd=0
for(const A of C) {
  const a2=prod(A,A)
  if(id(prod(prod(a2,a2),A))===identity) ++odd
}
assert.equal(odd,65)
const classes=[],classOf=new Int32Array(N).fill(-1)
const generators=[J,D(2),t,x]
const inverse=generators.map(inv)
for(const i of seq(N)) {
  if(classOf[i]!==-1) continue
  const cl=[i], number=classes.length
  classOf[i]=number
  for(const j of cl) for(let h=0;h<generators.length;++h) {
    const g=id(prod(prod(inverse[h],G[j]),generators[h]))
    if(classOf[g]===-1) {
      classOf[g]=number
      cl.push(g)
    } else assert.equal(classOf[g],number)
  }
  const centralizer=G.reduce((s,A)=>s+Number(encode(prod(A,G[i]))===encode(prod(G[i],A))),0)
  assert.equal(centralizer*cl.length,N)
  classes.push(cl)
}
const cols=[x,...tc].map(A=>classes[classOf[id(A)]])
assert.equal(new Set(cols).size,6)
assert.deepEqual(cols.map(c=>c.length),[3900,195,3120,3120,3120,3120])
const matrices=cols.map(col=>classes.map(cl=>{
  const row=Array(classes.length).fill(0)
  const A=G[cl[0]]
  for(const h of col) ++row[classOf[id(prod(A,G[h]))]]
  return row
}))

// A character with the given eigenvalues has a common eigenvector on all
// conjugacy classes. Test its necessary class-algebra equations modulo 65521.
const prime=65521
for(let i=2;i*i<=prime;++i) assert(prime%i!==0)
const mod=z=>((z%prime)+prime)%prime
const power=(z,i)=>i===0?1:i%2?mod(z*power(z,i-1)):mod(power(z,i/2)**2)
let zeta=1
for(let g=2;zeta===1;++g) zeta=power(g,(prime-1)/5)
assert.equal(power(zeta,5),1)
function dimension(values,d){
  const n=classes.length,basis=Array(n)
  let free=n
  for(let c=0;c<cols.length;++c) {
    const val=mod(cols[c].length*values[c])
    for(let i=0;i<n;++i) {
      const row=matrices[c][i].map((x,j)=>mod(d*x-(i===j?val:0)))
      for(let j=0;j<n;++j) {
        const y=row[j]
        if(!y) continue
        if(!basis[j]) {
          const inverse=power(y,prime-2)
          basis[j]=row.map(x=>mod(x*inverse))
          if(--free===0)return 0
          break
        }
        for(let h=j;h<n;++h) row[h]=mod(row[h]-y*basis[j][h])
      }
    }
  }
  return free
}
const ratios=new Map()
for(let b=-4;b<=4;++b)for(let x0=-4;x0<=4;++x0)
for(let u=-4;u<=4;++u)for(let v=-4;v<=4;++v)
for(let w=-4;w<=4;++w)for(let z=-4;z<=4;++z) {
  const a=x0+u+v+w+z
  if((a-b)%4!==0||(!a&&!b&&!x0&&!u&&!v&&!w&&!z)) continue
  if(4*b*b+16*(x0*x0+u*u+v*v+w*w+z*z)-3*a*a>64) continue
  for(let m=0;m<=16;++m) {
    const m0=m+b,c=4*m+(b-a)/4,d=64*m+4*b-3*a
    if(m0<0||c<0||d<1||d*d>N||N%d||195*a%d||3900*b%d)continue
    const values=[b,...seq(5).map(j=>mod([x0,u,v,w,z].reduce((s,t,h)=>s+t*power(zeta,h*j),0)))]
    const mult=dimension(values,d)
    if(!mult)continue
    const key=values.map(t=>mod(t*power(d,prime-2))).join(',')
    const row=[b,x0,u,v,w,z],previous=ratios.get(key)
    if(previous) {
      assert.equal(previous.mult,mult)
      assert(previous.row.every((r,i)=>r*d===row[i]*previous.d))
      if(previous.d<=d)continue
    }
    ratios.set(key,{d,row,regular:m0>=1&&m>=1&&c>=4,mult})
  }
}
// Class-sum eigenvalues only encode ratios. Keep the smallest candidate on
// each ray. Their Gram diagonals already saturate all six column norms.
const accepted=[...ratios.values()].flatMap(r=>Array(r.mult).fill(r))
for(let i=0;i<6;++i) for(let j=0;j<=i;++j)
  assert.equal(accepted.reduce((s,{row})=>s+row[i]*row[j],0),i===j?16:j===0?0:12)
assert(accepted.some(r=>r.d===12&&!r.regular))
assert.equal(accepted.filter(r=>r.d===1).length,1)
assert.equal(accepted.reduce((s,r)=>s+r.d*r.d,0)+64**2*(classes.length-accepted.length),N)
for(const i of seq(6)){
  assert.equal(accepted.reduce((s,r)=>s+r.row[i]*r.d,0),0)
  const sum=accepted.reduce((s,r)=>{
    const a=r.row.slice(1).reduce((h,l)=>h+l)
    return s+(N/r.d)*r.row[i]*a*a
  },0)
  assert.equal(sum,i===0?0:N*128/195)
}
console.log({invertible,preserving,involutions,order:N,classes:classes.length,
  orderTwo:two,orderFour:four,ct,cv,nv,odd,characterDegrees:accepted.map(r=>r.d).sort((a,b)=>a-b)})
