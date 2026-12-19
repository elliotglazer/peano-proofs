// Locate the two central words on the nine-letter common diagram.
import {fi23Action} from '../T11/subdiagram.mjs'
import {verifyRank} from './rank.mjs'
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const bytes=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
check(createHash('sha256').update(bytes).digest('hex')===
  '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','digest')
const rows=JSON.parse(bytes).rows
const letters='ABCDEFGHIJ', target='abcdefghijk'
const words=(i,a)=>rows[i].words.map(w=>w.map(j=>{
  check(j%2===0 && j<2*a.length,'encoding')
  return a[j/2]
}).join(''))
const row=words(24,target)
function assignment(images) {
  check(images.length===9 && new Set(images).size===9,'assignment')
  for(const w of words(19,letters)) {
    if(w.includes('J')||w.length===63) continue
    const p=Array.from(w,s=>images[letters.indexOf(s)]).join('')
    if(w.length===90) check(p==='efgeijedc'.repeat(10),'spider')
    else check(row.includes(p)||row.includes(Array.from(p).reverse().join('')),'pair')
  }
  const mapped=['DHICBAE','DHICEFG'].map(w=>Array.from(w,s=>images[letters.indexOf(s)]).join(''))
  check(mapped.join()==='edcfghi,edcfijk' && mapped.every(x=>row.includes(x.repeat(9))),'central words')
}
const g=fi23Action()
const conj='BACDEFGHDCEDFEHDCBJGFEDCHDEFGJ'
function perm(w) {
  const a=Array.from(w,c=>g[letters.indexOf(c)])
  return Int32Array.from(g[0],(_,x)=>a.reduce((y,f)=>f[y],x))
}
function checkWords(s,t) {
  const p=perm(s.repeat(9)), q=perm(t.repeat(9))
  check(p.every((x,i)=>x===i),'identity')
  const u=perm(Array.from(conj).reverse().join('')+'A'+conj)
  check(q.every((x,i)=>x===u[i]) && q[1]!==1,'central transposition')
}
function checkHeptad(v) {
  check(v.length===7 && new Set(v).size===7 && v.reduce((a,x)=>a^x)===0,'heptad')
}
function seventh(x) {
  const reps=new Map([[11589,'']])
  for(const [p,w] of reps) for(const [i,h] of g.entries())
    if(!reps.has(h[p])) reps.set(h[p],w+letters[i])
  const label=w=>Array.from(w).reverse().join('')+'A'+w
  const first=['','BACB','BACBDCED','BACBDCHD','BACBDEHD','BCDEHDCB']
  const prod=perm(first.map(label).join('')), last=perm(label(reps.get(x)))
  check(prod.every((y,i)=>y===last[i]),'seventh label')
}
assignment('hgfeijkdc')
checkWords('DHICBAE','DHICEFG')
const v=verifyRank(), heptad=v.slice(0,6).concat(v[12])
checkHeptad(heptad)
seventh(2527)
rejects(()=>assignment('ghfeijkdc'),'pair')
rejects(()=>checkWords('DHICEFG','DHICBAE'),'identity')
rejects(()=>checkWords('DHICBAE','DHICBAE'),'central transposition')
rejects(()=>checkHeptad(v.slice(0,7)),'heptad')
rejects(()=>seventh(11589),'seventh label')
console.log('nine letters hgfeijkdc, central words 1 and root label')
console.log('heptad',heptad.join())
console.log('seventh label 2527, negative controls passed 5')
