// The 27 weights and nine seed rows give a standalone GF(4) assignment.
// For the complementary tests on the permutation factor use T11 D4.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { pathToFileURL } from 'node:url'
import { fi23Action } from '../T11/subdiagram.mjs'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const alpha='ABCDEFGHI', core='BCDEFH'
const edges='AB BC CD DE EF FG DH HI'.split(' ')
const spider='DCBDEFDHI'.repeat(10), z='ABCDEFH'.repeat(9), r='DHICEFG'.repeat(9)
export const bWord='BCDEFGHDCBEFIHDCBAEDFAHGIEICIAGBAGBDBHFIHIFIBIFIHBAFDEABCDHIFEBCDHGFEDCB'
const id=Array.from({length:27},(_,i)=>Array.from({length:27},(_,j)=>Number(i===j)))
const seeds=[
  ['A',0,1,'133333333333330030303000000'],
  ['A',1,16,'211111111110013303030030000'],
  ['A',14,10,'022222020202001101010111110'],
  ['G',0,10,'111111313131330030303000000'],
  ['G',6,16,'222220101010110111110100003'],
  ['G',26,1,'000000202020220222222222221'],
  ['I',0,6,'000000000000000000003000000'],
  ['I',5,15,'000001000000000000000000000'],
  ['I',20,6,'200000000000000000000000000']
]
const adjacent=(a,b)=>edges.includes(a+b)||edges.includes(b+a)
const same=(a,b)=>a.length===b.length && a.every((x,i)=>x===b[i])

function permutations() {
  const roots=[[1,0,0,0,0,0]]
  const pos=new Map([[roots[0].join(),0]])
  const p=Object.fromEntries(Array.from(core,c=>[c,[]]))
  for(const v of roots) for(const [i,a] of Array.from(core).entries()) {
    const x=v.map((y,j)=>y-v[i]*(i===j?2:adjacent(a,core[j])?-1:0))
    if(!pos.has(x.join())) {
      check(roots.length<27,'degree cap')
      pos.set(x.join(),roots.length)
      roots.push(x)
    }
    p[a].push(pos.get(x.join()))
  }
  check(roots.length===27,'degree')
  return p
}
export function nineMatrices(rows=seeds) {
  const p=permutations(), g={A:[],G:[],I:[]}
  for(const c of core) g[c]=p[c].map(i=>id[i])
  for(const [x,i,n,s] of rows) {
    check(/^[0-3]{27}$/.test(s) && !g[x][i],'seed')
    const q=[i]
    g[x][i]=Array.from(s,Number)
    for(const j of q) for(const c of core) if(!adjacent(x,c)) {
      const k=p[c][j], y=p[c].map(a=>g[x][j][a])
      if(g[x][k]) check(same(g[x][k],y),'orbit consistency')
      else { g[x][k]=y; q.push(k) }
    }
    check(q.length===n,'row orbit')
  }
  for(const c of alpha) check(id.every((_,j)=>g[c][j]?.length===27),'incomplete')
  return g
}
// Binary coefficient pairs for 0,1,w,w+1 where w^2=w+1.
const times=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
const mul=(a,b)=>a.map(v=>id.map((_,j)=>v.reduce((s,x,k)=>s^times[x][b[k][j]],0)))
const scalar=(x,t)=>x.every((v,i)=>v.every((y,j)=>y===(i===j?t:0)))
const val=(g,w)=>Array.from(w).reduce((x,c)=>mul(x,g[c]),id)
function verify(g) {
  let n=0
  for(const x of alpha) for(const y of alpha) if(x<=y) {
    const w=(x+y).repeat(x===y?1:adjacent(x,y)?3:2)
    check(scalar(val(g,w),1),'Coxeter word')
    n++
  }
  check(scalar(val(g,z),1),'ninth power')
  check(scalar(val(g,r),1),'second ninth power')
  check(scalar(val(g,spider),3),'spider')
  return n+1
}
function row18() {
  const bytes=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
  check(createHash('sha256').update(bytes).digest('hex')===
    '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','digest')
  const row=JSON.parse(bytes).rows[18]
  check(row.generators===2 && row.words.length===13,'row 18')
  return row.words.map(w=>w.map(i=>{
    check(Number.isInteger(i) && 0<=i && i<4,'signed letter')
    return 'aAbB'[i]
  }).join(''))
}
function testPair(g,words) {
  const b=val(g,bWord), a=g.A
  const t={a,A:a,b,B:val({b},'b'.repeat(12))}
  check(scalar(mul(t.b,t.B),1) && !scalar(b,1),'matrix b')
  const values=words.map(w=>{
    const m=val(t,w)
    const i=[1,3,2].findIndex(k=>scalar(m,k))
    check(i>=0,'nonscalar')
    return i
  })
  return values
}
function permPair(words) {
  const h=fi23Action()
  const g=Object.fromEntries(Array.from(alpha,(c,i)=>[c,h[i]]))
  const unit=Int32Array.from(g.A,(_,i)=>i)
  const run=(letters,w)=>{
    const maps=Array.from(w,c=>letters[c])
    return unit.map(x=>maps.reduce((j,p)=>p[j],x))
  }
  const R=run(g,r), b=run(g,bWord), a=g.A
  check(!same(R,unit) && R.every((x,i)=>R[x]===i),'permutation R')
  check(same(run(g,spider),unit) && same(run(g,z),unit),'quotient')
  const t={a,A:a,b,B:run({b},'b'.repeat(12))}
  check(same(run(t,'bB'),unit) && !same(b,unit),'permutation b')
  return words.map(w=>{
    const p=run(t,w)
    check(same(p,unit)||same(p,R),'unidentified permutation residual')
    return Number(!same(p,unit))
  })
}
function main() {
  const g=nineMatrices(), words=row18()
  const n=verify(g), s=testPair(g,words), t=permPair(words)
  console.log('GF4 dimension 27, defining words',n,'S=3I, R=I')
  console.log('row 18 S exponents',s.join())
  console.log('row 18 R exponents',t.join())
  check(s[1]===1 && s[2]===0 && t[1]===0 && t[2]===1,'odd products')
  rejects(()=>nineMatrices(seeds.slice(0,-1)),'incomplete')
  rejects(()=>verify({...g,A:g.G}),'Coxeter word')
  rejects(()=>verify(Object.fromEntries(Object.keys(g).map(c=>[c,id]))),'spider')
  rejects(()=>testPair(g,['a']),'nonscalar')
  rejects(()=>permPair(['a']),'unidentified permutation residual')
  console.log('negative controls passed 5')
}
if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) main()
