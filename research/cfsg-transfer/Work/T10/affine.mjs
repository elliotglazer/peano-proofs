// All elementary subgroups of a Sylow group of the 24-point affine stabilizer.
import { pathToFileURL } from 'node:url'
import { verifyRank } from './rank.mjs'
function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const degree=24, N=4096
const identity=Array.from({length:degree},(_,i)=>i)
function octads(v) {
  check(v.length===degree && new Set(v).size===degree,'cardinality')
  const sums=v.flatMap((x,i)=>v.slice(i+1).map(y=>x^y))
  check(new Set(sums).size===276,'pair sums')
  const sets=[]
  function choose(start,used,s) {
    if(used.length===8) {
      if(s===0) sets.push(used)
      return
    }
    for(let i=start;i<=degree-8+used.length;i++) choose(i+1,used.concat([i]),s^v[i])
  }
  choose(0,[],0)
  check(sets.length===759,'octads')
  return sets
}
function coordinates(v,indices) {
  const code=new Int32Array(N).fill(-1), basis=[], span=[0]
  code[0]=0
  for(const i of indices) {
    if(code[v[i]]>=0) continue
    basis.push(i)
    const r=span.length
    for(let j=0;j<r;j++) {
      const a=v[i]^span[j]
      code[a]=r+j
      span.push(a)
    }
  }
  return {code,basis,span}
}
function chart(v,H) {
  const outside=identity.filter(x=>!H.includes(x)), {span}=coordinates(v,H)
  check(span.length===128,'octad rank')
  const coords=new Int32Array(N).fill(-1)
  for(const x of span) coords[x]=0
  const origin=v[outside[0]], points=Array(16)
  let m=1
  for(const j of outside) {
    const z=v[j]^origin
    if(coords[z]===-1) {
      const r=span.length
      for(let i=0;i<r;i++) {
        const y=span[i]^z
        coords[y]=coords[span[i]]+m
        span.push(y)
      }
      m*=2
    }
    check(points[coords[z]]===undefined,'coordinate collision')
    points[coords[z]]=j
  }
  check(m===16 && coords[origin]===-1,'affine dimension')
  const {basis,code}=coordinates(v,outside)
  check(basis.length===11 && H.every(x=>code[v[x]]===-1),'outside rank')
  check(H.every(x=>code[v[x]^v[H[0]]]>=0),'outside span')
  return points
}
function sum(mask,v) {
  check(mask>=0 && mask<(1<<v.length),'coordinate mask')
  let x=0
  for(let i=0;mask;i++,mask>>=1) if(mask&1) x^=v[i]
  return x
}
function lift(v,H,points,f) {
  const p=Array(degree), {basis,code}=coordinates(v,points)
  for(let i=0;i<16;i++) p[points[i]]=points[f(i)]
  const image=basis.map(i=>v[p[i]])
  check(points.every(i=>sum(code[v[i]],image)===v[p[i]]),'outside permutation')
  const good=[]
  for(const j of H) {
    for(const x of H) p[x]=v.indexOf(v[j]^sum(code[v[x]^v[H[0]]],image))
    if(new Set(p).size===degree && !p.includes(-1)) good.push(p.slice())
  }
  check(good.length===1,'octad completion')
  const a=good[0], b=coordinates(v,identity)
  check(b.basis.length===12,'full rank')
  check(v.every((x,i)=>sum(b.code[x],b.basis.map(k=>v[a[k]]))===v[a[i]]),'linear extension')
  return a
}
function group(gs) {
  const perms=[identity], pos=new Map([[identity.join(),0]])
  for(const g of perms) for(const s of gs) {
    const h=g.map(x=>s[x])
    if(pos.has(h.join())) continue
    check(perms.length<1024,'Sylow cap')
    pos.set(h.join(),perms.length)
    perms.push(h)
  }
  check(perms.length===1024,'Sylow order')
  // Use full permutations of 24 points for the multiplication table rows.
  const involutions=[]
  for(const [i,p] of perms.entries()) if(i && p.every((x,j)=>p[x]===j)) involutions.push(i)
  const product=Array(perms.length)
  for(const i of involutions) product[i]=Uint16Array.from(perms,q=>{
    const j=pos.get(perms[i].map(k=>q[k]).join())
    check(j!==undefined,'product')
    return j
  })
  return {perms,involutions,product}
}
function stats(v,gs) {
  const {perms,involutions,product}=group(gs)
  // The first coordinate in the label list is the origin. The other entries
  // include all 11 basis vectors, interpreted as differences from the origin.
  const axes=Array.from({length:11},(_,i)=>v.indexOf(2048+(1<<i)))
  check(v[0]===2048 && axes.every(i=>i>=0),'basis axes')
  const fixed=Array(perms.length)
  for(const j of involutions) {
    const p=perms[j], images=axes.map(k=>v[p[k]]^v[p[0]])
    fixed[j]=new Uint8Array(2048)
    for(let x=0;x<2048;x++) fixed[j][x]=(sum(x,images)===x)
  }
  const counts=[1], largest=[2048], all=Array.from({length:2048},(_,i)=>i)
  function visit(H,eligible,U,d) {
    for(const y of eligible) {
      const coset=H.map(i=>product[y][i])
      if(coset.some(x=>x<y)) continue
      const next=eligible.filter(x=>x>y && product[y][x]===product[x][y])
      const points=U.filter(x=>fixed[y][x])
      counts[d]=(counts[d]||0)+1
      largest[d]=Math.max(largest[d]||0,points.length)
      visit(H.concat(coset),next,points,d+1)
    }
  }
  visit([0],involutions,all,1)
  return {counts,largest}
}
export function verifyAffine(verbose=false) {
  const v=[0,...verifyRank()].map(x=>x|2048)
  const sets=octads(v), H=sets[0]
  for(const h of sets) chart(v,h)
  const points=chart(v,H)
  const gs=[x=>x^8,x=>x^((x&8)>>1),x=>x^((x&4)>>1),x=>x^((x&2)>>1)]
    .map(f=>lift(v,H,points,f))
  const {counts,largest}=stats(v,gs)
  check(counts.join()==='1,191,2091,3643,1449,130,2','elementary subgroup totals')
  check(largest.join()==='2048,128,64,64,64,8,8','fixed-space totals')
  check(largest.every((size,i)=>i===0 || size*(1<<i)<2048),'rank obstruction')
  rejects(()=>octads(v.slice(0,23).concat(2048)),'cardinality')
  rejects(()=>octads(v.slice(0,23).concat(2048+3)),'pair sums')
  rejects(()=>chart(v,H.slice(0,6)),'octad rank')
  rejects(()=>group(gs.slice(1)),'Sylow order')
  rejects(()=>lift(v,H,points,x=>x===0?1:x),'outside permutation')
  if(verbose) {
    console.log('octads',sets.length,'first',H.join())
    console.log('outside',points.join())
    console.log('elementary subgroups by rank',counts.join())
    console.log('largest fixed space sizes',largest.join())
    console.log('negative controls passed 5')
  }
  return {counts,largest}
}
if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) verifyAffine(true)
