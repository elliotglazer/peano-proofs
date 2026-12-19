// Node 24. Use the 31671-point action, not a matrix or an abstract group name.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { pathToFileURL } from 'node:url'
import { fi23Action } from '../T11/subdiagram.mjs'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function reject(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const alphabet='ABCDEFGHIJ', n=31671, point=11589
const all=Array.from({length:n},(_,x)=>x)
const indices=w=>Array.from(w,x=>alphabet.indexOf(x))
const reverse=w=>Array.from(w).reverse().join('')
function action(g,w,x) {
  for(const j of w) x=g[j][x]
  return x
}
function permutation(g,w) {
  const a=indices(w)
  check(a.every(i=>0<=i && i<10),'alphabet')
  return Int32Array.from(all,x=>action(g,a,x))
}
function literal(g) {
  const bytes=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
  check(createHash('sha256').update(bytes).digest('hex')===
    '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','digest')
  const row=JSON.parse(bytes).rows[19]
  check(row.generators===10 && row.words.length===57,'row 19')
  for(const w of row.words) {
    check(w.every(j=>0<=j && j<20 && j%2===0),'letter')
    const word=w.map(x=>x/2)
    check(all.every(x=>action(g,word,x)===x),'relator')
  }
  check(all.some(x=>g[0][g[1][x]]!==g[1][g[0][x]]),'AB commutes')
  check(all.some(x=>g[0][x]!==g[9][x]),'AJ equal')
}
function paths(g,start) {
  const q=new Map([[start,'']])
  for(const [x,w] of q) for(const [j,a] of g.entries()) {
    const y=a[x]
    if(!q.has(y)) q.set(y,w+alphabet[j])
  }
  return q
}
function label(w) { return reverse(w)+'A'+w }
function commute(a,b) { return a.every((x,i)=>b[x]===a[b[i]]) }
const chosen=['','BACB','BACBDCED','BACBDCHD','BACBDEHD','BCDEHDCB',
  'BACBDCEDFEGF','BACBDEFGHDEF','BCDEFGHDCBEF','BCDEFGHDCBEDCFED','BCDEFGHDCBEFIHDCEDHI']
const base=[1,3,5,8]
function elementary(vs) {
  const tuples=[base]
  for(const [i,v] of vs.entries()) {
    check(v.every((x,j)=>v[x]===j),'not involutory')
    check(vs.slice(0,i).every(u=>commute(u,v)),'noncommuting pair')
    tuples.push(...tuples.map(b=>b.map(x=>v[x])))
  }
  const index=new Map(tuples.map((b,j)=>[b.join(),j]))
  check(index.size===2048,'dependent')
  return index
}
function pointwise(g,reps,vs,points) {
  const sizes=[n,3510], h=g.slice(0,9)
  check(paths(h,point).size===3510 && paths(h,1).size===28160 &&
    h.every(a=>a[0]===0),'suborbits')
  check(all.filter(x=>vs[0][x]===x).length===3511,'first fixed points')
  let remaining=all.filter(x=>vs[0][x]===x && vs[1][x]===x)
  for(const i of [2,3,6]) {
    const ws=remaining.map(x=>indices(label(reps.get(x))).map(j=>g[j]))
    const orbit=new Set([points[i]])
    for(const x of orbit) for(const w of ws) {
      let y=x
      for(const a of w) y=a[y]
      orbit.add(y)
    }
    sizes.push(orbit.size)
    check(remaining.length===[695,183,55][sizes.length-3],'common fixed points')
    remaining=remaining.filter(x=>vs[i][x]===x)
  }
  check(sizes.join()==='31671,3510,693,180,48','stabilizer lower bounds')
  check(4089470473293004800n===3n*2048n*sizes.reduce((a,b)=>a*BigInt(b),1n),'product')
  return sizes
}
function vector(x,g,reps,vs,index) {
  const a=permutation(g,label(reps.get(x)))
  const v=index.get(base.map(i=>a[i]).join())
  check(v!==undefined,'tuple absent')
  const word=vs.filter((_,i)=>(v>>i)&1)
  check(a.every((y,i)=>word.reduce((k,f)=>f[k],i)===y),'wrong vector')
  return v
}
export function verifyRank(verbose=false) {
  const g=fi23Action()
  literal(g)
  const reps=paths(g,point)
  check(reps.size===n,'transitivity')
  const root=permutation(g,label(reps.get(0)))
  check(g.slice(0,9).every(v=>commute(v,root)),'root label')
  const points=chosen.map(w=>action(g,indices(w),point))
  const vs=chosen.map(w=>permutation(g,label(w)))
  const index=elementary(vs)
  const sizes=pointwise(g,reps,vs,points)
  const basic=[...reps.keys()].filter(x=>vs.every(v=>v[x]===x))
  const vectors=basic.map(x=>vector(x,g,reps,vs,index))
  check(new Set(vectors).size===23 && vectors.length===23,'basic set')
  reject(()=>permutation(g,'X'),'alphabet')
  reject(()=>elementary(vs.slice(0,10).concat([vs[0]])),'dependent')
  reject(()=>elementary([g[0],g[1]]),'noncommuting pair')
  reject(()=>vector(points[0],g,reps,vs,new Map([[base.map(x=>vs[0][x]).join(),2]])),
    'wrong vector')
  if(verbose) {
    console.log('row 19 words 57, degree',reps.size,'root conjugator',reps.get(0))
    console.log('11 labels',points.join())
    console.log('four-point tuples',index.size)
    console.log('successive lower bounds',sizes.join())
    console.log('basic set',vectors.join())
    console.log('negative controls passed 4')
  }
  return vectors
}
if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) verifyRank(true)
