// B3.19. Exact small integer restrictions for field size five.
import assert from 'node:assert/strict'
const rows=[]
for(let d=-600;d<=600;++d) {
  if(!d||600%d)continue
  const X=25-d,Y=X*(X-1)/d
  if(!Number.isInteger(Y)||(X+5-8)%16||(Y-9)%16)continue
  if([X,Y,X+Y-1,X+Y,X-1].some(n=>Math.abs(n)<=1))continue
  const r=480*X*(X-1)/((X+5)**2)
  rows.push([X,Y,r])
}
assert.deepEqual(rows.sort((a,b)=>a[0]-b[0]),[[-125,105,525],[19,57,285],[35,-119,357]])
const sizes=[1,1,24,24,20,20,20,20,20,30,30,30]
const sign=[1,1,1,1,1,1,-1,-1,-1,-1,1,-1]
const base=[
  [1,1,1,1,1,1,1,1,1,1,1,1],
  [5,5,0,0,-1,-1,-1,-1,-1,1,1,1],
  [4,-4,-1,1,-2,2,0,0,0,0,0,0],
  [6,6,1,1,0,0,0,0,0,0,-2,0],
  [6,-6,1,-1,0,0,0,0,0,0,0,0],
  [4,4,-1,-1,1,1,-2,1,1,0,0,0],
  [4,-4,-1,1,1,-1,0,0,0,0,0,0],
]
const tests=base.flatMap(c=>[c,c.map((v,i)=>v*sign[i])])
function candidates(d,P) {
  const accepted=[]
  let tries=0
  for(let a=d;a>=-d;a-=5)for(let c=d;c>=-d;c-=3) {
    const w=P?[d,-4,a,1,c,2,-4,2,2,0,0,0]:[d,-5,a,0,c,1,-5,1,1,-1,-1,-1]
    ++tries
    const m=tests.map(r=>r.reduce((s,v,i)=>s+v*w[i]*sizes[i],0))
    if(m.every(n=>n>=0&&n%240===0))accepted.push([a,c])
  }
  console.log({d,tries,accepted})
  return accepted
}
assert.deepEqual(candidates(19,false),[])
assert.deepEqual(candidates(35,false),[[0,5]])
assert.deepEqual(candidates(4,true),[])
assert.deepEqual(candidates(20,true),[[-5,2]])
// Exhaust every ordered transposition pair in GL2(3).
const key=a=>a.join(''),I=[1,0,0,1],minus=[2,0,0,2]
const mul=([a,b,c,d],[e,f,g,h])=>[(a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3]
const order=(a,n)=>key(Array.from({length:n}).reduce(b=>mul(b,a),I))===key(I)
const invol=[]
for(let i=0;i<81;++i) {
  const a=[1,3,9,27].map(k=>Math.floor(i/k)%3)
  if(order(a,2)&&![key(I),key(minus)].includes(key(a)))invol.push(a)
}
const line=(a,z)=>[[0,1],[1,0],[1,1],[1,2]].findIndex(([x,y])=>
  (a[0]*x+a[1]*y-z*x)%3===0&&(a[2]*x+a[3]*y-z*y)%3===0)
let pairs=0
for(const a of invol)for(const b of invol) {
  if(line(a,1)===line(b,1)||!order(mul(a,b),3))continue
  assert.equal(line(a,2),line(b,2))
  ++pairs
}
assert.equal(pairs,24)
console.log({rows,pairs})
