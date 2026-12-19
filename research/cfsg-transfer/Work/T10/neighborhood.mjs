// The only extra graph check for the central extension at row 20.
import { t } from '../T11/paired.mjs'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const K=t[10], L=t[11], gs=t.slice(1,10)
const nodes=[16,34,75,167,347,646,169,360,1226]
const N=Array.from({length:306936},(_,i)=>i).filter(i=>K[i]===i && i!==3)
const C=N.filter(i=>L[i]===i)
function orbit(p) {
  const q=new Set([p])
  for(const x of q) for(const h of gs) q.add(h[x])
  return q
}
function partition(a,b,c) {
  check(a.size===1080 && b.size===2160 && c.size===28431,'sizes')
  check(!a.has(181584) && !b.has(16) && !a.has(2) && !b.has(2),'overlap')
  check(C.length===3240 && C.every(x=>a.has(x)||b.has(x)),'common neighbors')
  check(N.length===31671 && N.every(x=>a.has(x)||b.has(x)||c.has(x)),'neighbors')
}
function connectedOmitted(a,b) {
  check(nodes.every(x=>a.has(x)),'seed orbit')
  const q=new Set([16])
  for(const x of q) for(const [i,y] of nodes.entries()) if(gs[i][x]===x) q.add(y)
  check(q.size===9,'seed connectivity')
  for(const x of b) check(gs.every(g=>g[x]!==x),'cross edge')
}
const a=orbit(16), b=orbit(181584), c=orbit(2)
partition(a,b,c)
connectedOmitted(a,b)
check(gs.some(g=>g[2]===2),'outside adjacency')
rejects(()=>partition(b,a,c),'sizes')
rejects(()=>connectedOmitted(a,new Set([34])),'cross edge')
console.log('neighbors at K',N.length,'also at L',C.length)
console.log('B through J orbit lengths',a.size,b.size,c.size)
console.log('negative controls passed 2')
