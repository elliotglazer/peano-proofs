// Test the involutions of the group preserving 23 binary vectors in dimension 11.
// The outside 16 vectors for a heptad are an affine four-space in the quotient.
import { pathToFileURL } from 'node:url'
import { verifyRank } from './rank.mjs'

function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
function heptads(v) {
  check(v.length===23 && new Set(v).size===23 && v.every(x=>x>0 && x<2048),'vectors')
  const sums=v.flatMap((x,i)=>v.slice(i+1).map(y=>x^y))
  check(new Set(sums).size===253,'pair sums')
  const blocks=[]
  function choose(start,used,s) {
    if(used.length===7) {
      if(s===0) blocks.push(used)
      return
    }
    for(let i=start;i<=v.length-7+used.length;i++) choose(i+1,used.concat([v[i]]),s^v[i])
  }
  choose(0,[],0)
  check(blocks.length===253,'number of blocks')
  return blocks
}
function affine() {
  const permutations=[]
  let count=0
  function extend(a) {
    if(a.length===16) {
      count++
      if(!a.every((x,i)=>x===i) && a.every((x,i)=>a[x]===i)) permutations.push(a)
      return
    }
    for(let y=0;y<16;y++) if(!a.includes(y)) extend(a.concat(a.map(x=>x^a[0]^y)))
  }
  for(let t=0;t<16;t++) extend([t])
  check(count===322560,'affine group')
  return permutations
}
function chart(v,h) {
  // Choose a basis for the span of the heptad and four directions in the quotient.
  let span=[0]
  for(const x of h) if(!span.includes(x)) span=span.concat(span.map(y=>y^x))
  check(span.length===64,'heptad span')
  const out=v.filter(x=>!h.includes(x)), cosets=new Int32Array(2048).fill(-1)
  const origin=out[0]
  for(const x of span) cosets[x]=0
  let m=1
  for(const y of out) if(cosets[y^origin]<0) {
    const z=y^origin
    for(const x of span) cosets[x^z]=cosets[x]+m
    m*=2
    span=span.concat(span.map(x=>x^z))
  }
  const coords=out.map(x=>cosets[x^origin])
  check(m===16 && new Set(coords).size===16 && cosets[origin]===-1,'affine chart')
  const points=Array(16)
  out.forEach((x,i)=>{points[coords[i]]=x})
  // Express all vectors uniquely in a basis selected from those 16 points.
  const basis=[], code=new Int32Array(2048).fill(-1)
  span=[0]
  code[0]=0
  for(const [i,x] of points.entries()) if(code[x]===-1) {
    basis.push(i)
    for(const y of span) code[y^x]=code[y]+span.length
    span=span.concat(span.map(y=>y^x))
  }
  check(basis.length===11,'outside span')
  return {points,basis,code}
}
function countInvolutions(v,h,perms) {
  const {points,basis,code}=chart(v,h)
  let count=0
  for(const sigma of perms) {
    const images=basis.map(i=>points[sigma[i]])
    const image=x=>{
      let j=code[x], y=0
      while(j) {
        y^=images[31-Math.clz32(j&-j)]
        j&=j-1
      }
      return y
    }
    if(!points.every((x,i)=>image(x)===points[sigma[i]])) continue
    if(!h.every(x=>h.includes(image(x)))) continue
    check(v.filter(x=>image(x)===x).length===7,'involution support')
    count++
  }
  return count
}
export function verifyCharacteristic(verbose=false) {
  const v=verifyRank(), blocks=heptads(v), perms=affine()
  const counts=blocks.map(h=>countInvolutions(v,h,perms))
  check(perms.length===1695 && counts.every(k=>k===435),'count check')
  rejects(()=>heptads(v.slice(0,22).concat(v[0])),'vectors')
  rejects(()=>heptads(v.slice(0,22).concat(7)),'pair sums')
  rejects(()=>chart(v,blocks[0].slice(0,5)),'heptad span')
  if(verbose) {
    console.log('heptads',blocks.length)
    console.log('nonidentity affine involutions',perms.length)
    console.log('survivors per heptad',Array.from(new Set(counts)).join())
    console.log('negative controls passed 3')
  }
  return counts
}
if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url)
  verifyCharacteristic(true)
