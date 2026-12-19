// An alternative Y432 inside the 25 diagram separates the two central words
// of its Y433 subdiagram whenever the 25 diagram has a noncyclic image.
import {fi23Action} from '../T11/subdiagram.mjs'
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
const alpha='abcdefghijkl', base='ABCDEFGHIJ'
const standard='hgfabcdjke', alternate='dcbafghjki', large='edcbafghjkl'
const words=i=>rows[i].words.map(w=>w.map(j=>{
  check(j%2===0 && j<2*rows[i].generators,'letter')
  return alpha[j/2]
}).join(''))
const literal=words(25)
function matches(i,images,omit,spider) {
  check(images.length===rows[i].generators && new Set(images).size===images.length,'images')
  const skipped=[]
  for(const w of words(i)) {
    const p=Array.from(w,c=>images[alpha.indexOf(c)]).join('')
    if(w.length===63) { skipped.push(p.slice(0,7)); continue }
    if(w.length===90) {
      check(p===spider.repeat(10),'spider')
      continue
    }
    check(literal.includes(p)||literal.includes(Array.from(p).reverse().join('')),'pair')
  }
  check(skipped.join()===omit,'ninth powers')
}
matches(24,large,'abcfghj,abcfjkl','abcafgajk')
matches(19,standard,'hgfabcj','afgabcajk')
matches(19,alternate,'dcbafgj','abcafgajk')
rejects(()=>matches(19,'cdbafghjki','cdbafgj','abcafgajk'),'pair')
const pull=w=>Array.from(w,c=>base[alternate.indexOf(c)]).join('')
const z1=pull('afghbcj')
check(z1==='DEFGCBH','pullback')
check(literal.includes('ajklbcf'.repeat(9)),'second word')
const g=fi23Action()
const act=(w,x)=>Array.from(w).reduce((y,c)=>g[base.indexOf(c)][y],x)
function distinguish(w) {
  const p=Int32Array.from(g[0],(_,x)=>act(w.repeat(9),x))
  check(p[0]===0 && p[1]===7999 && g[9][0]===1,'moved point')
  check(p[g[9][0]]!==g[9][p[0]],'commutation')
  check(p.every((x,i)=>p[x]===i),'square')
  return p
}
const p=distinguish(z1)
rejects(()=>distinguish('ABCDEFH'),'moved point')
console.log('24 and two 19 diagrams',large,standard,alternate)
console.log('z1',z1,p[0],p[1],'J moves 0 to',g[9][0])
console.log('negative controls passed 2')
