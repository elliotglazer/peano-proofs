// Two finite quaternion tests for the B7 inspection at characteristic 3.
// Read the four literal G2 matrix lists at the pin. Use no external code.
import { execFileSync } from 'node:child_process'
import assert from 'node:assert/strict'

const pin='a41915e0ff87cecea74bdae2913db9b498a39c90'
const src='CFSG/RankThree/PartTwo/Census/Carrier/G2ThreeData.lean'
assert(process.argv[2], 'usage: node quaternion.mjs <repository>')
const data=execFileSync('git', ['--no-lazy-fetch','-C',process.argv[2],'show',pin+':'+src],
  {encoding:'utf8',windowsHide:true})
const matrix=name=>{
  const i=data.indexOf('def '+name+' : List')
  assert(i>=0)
  const a=data.indexOf('[',i), b=data.indexOf(']',a)
  assert(a>0 && a<b)
  const M=JSON.parse(data.slice(a,b+1))
  assert(M.length===196 && M.every(x=>[0,1,2].includes(x)))
  return M
}

const key=A=>A.join('')
const neg=x=>(3-x)%3
function matrices(n) {
  const one=Array.from({length:n*n}, (_,i)=>Number(i%(n+1)===0))
  function mul(A,B) {
    const C=[]
    for(let i=0;i<n*n;i+=n) for(let j=0;j<n;++j) {
      let t=0
      for(let k=0;k<n;++k) t+=A[i+k]*B[j+k*n]
      C.push(t%3)
    }
    return C
  }
  const prod=(...args)=>args.reduce(mul)
  const sq=A=>mul(A,A)
  function closure(gens, size) {
    const rows=[one], seen=new Set([key(one)])
    for(const A of rows) for(const g of gens) {
      const B=mul(A,g), k=key(B)
      if(seen.has(k)) continue
      assert(rows.length<size)
      seen.add(k)
      rows.push(B)
    }
    assert.equal(rows.length,size)
    return rows
  }
  return {one,mul,prod,sq,closure}
}
{
  const {one,prod,sq,closure}=matrices(14)
  const [x0,x1,y0,y1]=['x0c','x1c','y0c','y1c'].map(matrix)
  for(const x of [x0,x1,y0,y1]) assert.deepEqual(prod(x,x,x),one)
  const n=(x,y)=>prod(x,sq(y),x)
  const b=(x,y)=>prod(x,n(x,y),sq(x))
  const n0=n(x0,y0), n1=n(x1,y1)
  const w=prod(n0,n1), wi=prod(sq(x1),y1,sq(x1),sq(x0),y0,sq(x0))
  assert.deepEqual(prod(w,wi),one)
  const u=prod(w,x0,wi), v=prod(w,y0,wi)
  const h0=prod(sq(x0),y0,x0,y0,sq(x0))
  const S=closure([n1,b(x1,y1),n(u,v),b(u,v),h0],64)
  let eights=0, squares=0
  for(const x of S) {
    const t=sq(sq(x))
    if(key(t)===key(one)||key(sq(t))!==key(one)) continue
    ++eights
    for(const y of S) if(key(sq(y))===key(t)) {
      ++squares
      assert.notEqual(key(prod(x,y,x)),key(y))
    }
  }
  console.log('G2(3)', S.length, eights, squares)
}
{
  const {one,mul,prod,sq,closure}=matrices(4)
  const canonical=A=>A.find(x=>x!==0)===1
  const norm=A=>canonical(A)?A:A.map(neg)
  const pkey=A=>key(norm(A))
  const unit=key(one)
  // Alternating form given by two consecutive hyperbolic pairs.
  // T_v(x) = x + <v,x>v, one generator for each projective v.
  const gens=[]
  for(let k=1;k<81;++k) {
    const v=[1,3,9,27].map(d=>Math.floor(k/d)%3)
    if(!canonical(v)) continue
    const l=[neg(v[1]),v[0],neg(v[3]),v[2]]
    const g=one.map((x,i)=>(x+v[i>>2]*l[i%4])%3)
    assert.deepEqual(prod(g,g,g),one)
    gens.push(g)
  }
  assert.equal(gens.length,40)
  const G=closure(gens,51840).filter(canonical)
  assert.equal(G.length,25920)
  const invol=G.filter(x=>key(x)!==unit&&pkey(sq(x))===unit)
  const remain=new Set(invol.map(key))
  const stats=[]
  for(const t of invol) {
    if(!remain.delete(key(t))) continue
    const orbit=[t]
    for(const a of orbit) for(const g of gens) {
      const y=norm(prod(g,a,sq(g)))
      if(remain.delete(key(y))) orbit.push(y)
    }
    const C=G.filter(g=>pkey(mul(t,g))===pkey(mul(g,t)))
    assert.equal(C.length*orbit.length,G.length)
    const roots=C.filter(a=>pkey(sq(a))===key(t))
    for(const a of roots) {
      assert(roots.some(b=>{
        const y=mul(a,b)
        if(pkey(y)===unit || pkey(y)===key(t) || pkey(sq(y))!==unit) return false
        return C.some(g=>pkey(mul(b,g))===pkey(mul(g,a)))
      }))
    }
    stats.push([orbit.length,C.length,roots.length])
  }
  assert.equal(remain.size,0)
  console.log('PSp4(3)', G.length, invol.length, JSON.stringify(stats))
}
