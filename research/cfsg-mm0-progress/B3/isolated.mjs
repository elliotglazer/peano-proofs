
/** Small complete table checks for B3.4 and the auxiliary theorem of B3.6. */
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
const prod=(A,B)=>A.flatMap((a,i)=>B.map((b,j)=>A.flatMap((c,k)=>B.map((d,l)=>a[k]*B.length+b[l]))))
function permutation(gens) {
  const degree=gens[0].length
  const elements=[seq(degree)], index=new Map([[elements[0].join(),0]])
  const mul=(r,s)=>s.map(j=>r[j])
  for(const a of elements) for(const b of gens) {
    const c=mul(a,b),key=c.join()
    if(!index.has(key)) {
      index.set(key,elements.length)
      elements.push(c)
    }
  }
  return elements.map(a=>elements.map(b=>index.get(mul(a,b).join())))
}
const S3=permutation([[1,0,2],[1,2,0]])
const S4=permutation([[1,0,2,3],[1,2,3,0]])
const A5=permutation([[1,2,0,3,4],[1,2,3,4,0]])
const A6=permutation([[1,2,0,3,4,5],[1,2,3,4,0,5],[0,1,2,4,5,3]])
const cyclic=n=>seq(n).map(i=>seq(n).map(j=>(i+j)%n))
function indexTwo(m,r,c) {
  return seq(2*m).map(i=>seq(2*m).map(j=>{
    const a=+(i>=m),b=+(j>=m)
    return (i+(a?r:1)*(j%m)+c*a*b)%m+m*(a^b)
  }))
}
// Elementary order-16 additive group on even-weight vectors of binary length
// five. A coordinate 5-cycle is a fixed-point-free automorphism off zero.
const E=seq(32).filter(x=>x.toString(2).split('1').length%2===1)
const rot=(x,i)=>((x<<i)|(x>>(5-i)))&31
const X5=seq(80).map(i=>seq(80).map(j=>
  E.indexOf(E[i%16]^rot(E[j%16],i>>4))+16*(((i>>4)+(j>>4))%5)))
function check(name,G) {
  const labels=seq(G.length)
  for(const i of labels) {
    assert.deepEqual([...G[i]].sort((a,b)=>a-b),labels)
    for(const j of labels) for(const k of labels)
      if(G[G[i][j]][k]!==G[i][G[j][k]])assert.fail('associativity')
  }
  const inv=labels.map(x=>G[x].indexOf(0))
  const conj=(x,g)=>G[G[inv[g]][x]][g]
  const commute=(x,y)=>G[x][y]===G[y][x]
  const order=labels.map(x=>{
    let v=x,n=1
    while(v!==0){v=G[v][x];++n}
    return n
  })
  const classes=labels.map(x=>[...new Set(labels.map(g=>conj(x,g)))])
  const invol=labels.filter(x=>order[x]===2)
  const odd=x=>order[x]%2===1
  const gen=xs=>{
    const H=new Set([0])
    for(const h of H)for(const x of xs)H.add(G[h][x])
    return H
  }
  const core=gen(labels.filter(x=>odd(x)&&gen(classes[x]).size%2===1))
  assert.equal(core.size%2,1)
  let isolated=0
  for(const t of invol) {
    const iso=classes[t].every(y=>y===t||!commute(y,t))
    assert.equal(iso,classes[t].every(y=>odd(G[t][y])))
    assert.equal(iso,classes[t].every(y=>core.has(G[t][y])))
    if(!iso)continue
    ++isolated
    const C=labels.filter(x=>commute(x,t))
    for(const s of invol.filter(x=>x!==t&&commute(x,t))) {
      for(const y of classes[s]) {
        const z=G[t][y]
        assert.equal(order[z]%4,2)
        let w=0
        for(let i=0;i<order[z]/2;++i)w=G[w][z]
        assert(classes[G[t][s]].includes(w))
        assert(odd(G[w][z]))
        if(commute(y,t))assert(C.some(g=>conj(s,g)===y))
      }
    }
  }
  console.log(name,{order:G.length,oddCore:core.size,involutions:invol.length,isolated})
}
for(const [name,G] of Object.entries({S3,S4,A5,A6,S3xS3:prod(S3,S3),Q16:indexTwo(8,7,4),
  SD32:indexTwo(16,7,0),D64:indexTwo(32,31,0),S3xQ8:prod(S3,indexTwo(4,3,2)),
  S3xC4:prod(S3,cyclic(4)),X5}))check(name,G)
const orbits=[]
for(const u of E.slice(1))if(!orbits.some(O=>O.includes(u)))orbits.push(seq(5).map(i=>rot(u,i)))
assert.equal(orbits.length,3)
const trace=t=>t.toString(2).split('1').length%2===1?1:-1
const eta=orbits.map(O=>orbits.map(P=>O.reduce((s,u)=>s+trace(P[0]&u),0)))
for(const row of eta)assert.deepEqual([...row].sort((a,b)=>a-b),[-3,1,1])
const Q=[...Array(5).fill([-1,-1,-1]),...seq(3).map(i=>seq(3).map(j=>+(i===j)))]
for(const i of seq(3))for(const j of seq(3))
  assert.equal(Q.reduce((s,r)=>s+r[i]*r[j],0),5+Number(i===j))
for(const i of seq(3))for(const j of seq(3))if(i!==j) {
  for(const row of eta) {
    let total=0
    for(const x of orbits[i]) for(const y of orbits[j]) total+=row[orbits.findIndex(O=>O.includes(x^y))]
    assert.equal(total,5*row[i]*row[j])
  }
}
console.log('C5 orbit sums',eta)
