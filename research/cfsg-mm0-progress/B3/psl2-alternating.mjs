// The exceptional A1 indices omitted by the catalogue.
// Each matrix is encoded row by row. A permutation lists the images of 0,...,d-1.
import {strict as assert} from 'node:assert'
import {createHash} from 'node:crypto'

const cases=[
  [4,5,'0110','0232','02143','12340'],
  [5,5,'0140','0141','02143','13204'],
  [9,6,'0120','0474','013254','231405']
]
const seq=n=>Array.from({length:n},(_,i)=>i)
const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>y!==x)).map(w=>String(x)+w)):['']
const parity=w=>[...w].reduce((s,x,i)=>s+[...w.slice(i+1)].filter(y=>y<x).length,0)%2
const compose=(u,v)=>[...v].map(c=>u[c]).join('')
for(const [q,d,x,y,X,Y] of cases) {
  const p=q===5?5:q===4?2:3
  // The digit a+p*b denotes a+b*u. For q=4 take u^2=-1-u.
  // For q=9 take u^2=-1. Only b=0 occurs in the prime field case.
  const pack=(a,b)=>((a%p+p)%p)+p*((b%p+p)%p)
  const pair=x=>[x%p,Math.floor(x/p)]
  const byField=f=>seq(q).map(x=>seq(q).map(y=>f(...pair(x),...pair(y))))
  const plus=byField((a,b,c,d)=>pack(a+c,b+d))
  const times=byField((a,b,c,d)=>pack(a*c-b*d,a*d+b*c-(q===4?b*d:0)))
  const neg=seq(q).map(x=>times[p-1][x])
  for(let i=1;i<q;i++)assert(times[i].includes(1))
  const norm=w=>[w,[...w].map(c=>neg[c]).join('')].sort()[0]
  const dot=(a,b,c,d)=>plus[times[a][c]][times[b][d]]
  function mult(u,v) {
    const [a,b,c,d]=u,[e,f,g,h]=v
    return norm([dot(a,b,e,g),dot(a,b,f,h),dot(c,d,e,g),dot(c,d,f,h)].join(''))
  }
  const sl=new Set()
  for(let i=0;i<q**4;i++) {
    const w=i.toString(q).padStart(4,'0')
    const [a,b,c,d]=w
    if(plus[times[a][d]][neg[times[b][c]]]===1) sl.add(norm(w))
  }
  const alt=new Set(perms(seq(d)).filter(w=>!parity(w)))
  assert.equal(sl.size,alt.size)
  assert(sl.has(x)&&sl.has(y)&&alt.has(X)&&alt.has(Y))
  const map=new Map([['1001',seq(d).join('')]])
  for(const [u,v] of map) for(const [s,t] of [[x,X],[y,Y]]){
    const w=mult(u,s),z=compose(v,t)
    assert(sl.has(w)&&alt.has(z))
    if(map.has(w))assert.equal(map.get(w),z)
    else map.set(w,z)
  }
  assert.equal(map.size,sl.size)
  assert.equal(new Set(map.values()).size,alt.size)
  let checked=0
  for(const [u,U] of map)for(const [v,V] of map) {
    assert.equal(map.get(mult(u,v)),compose(U,V))
    checked++
  }
  const rows=[...map].sort()
  const digest=createHash('sha256').update(JSON.stringify(rows)).digest('hex')
  console.log(JSON.stringify({q,alternatingDegree:d,size:map.size,checked,digest}))
  if(process.argv[2]==='--maps')console.log(JSON.stringify(rows))
}
