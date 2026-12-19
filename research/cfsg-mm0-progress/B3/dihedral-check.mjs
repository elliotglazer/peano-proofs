/**
 * Independent ordinary-character and permutation checks of B3.12–16.
 * Every group, graph edge and induced permutation is computed from scratch.
 */
import assert from 'node:assert/strict'
import {seq,sum,a7,groupData,psl,characters} from './table-check.mjs'

function central(ambient) {
  const {N,one,prod}=ambient
  return groupData(3*N,(i,j)=>3*prod(Math.floor(i/3),Math.floor(j/3))+(i+j)%3,3*one)
}
function columns(name,A,central3=false) {
  const {N,G,one,prod,order,inv,conj,closure,centralizer}=A
  const {m,mod,pow,recip,lift,dot,rows}=characters(A)
  const invol=G.filter(x=>order[x]===2),t=invol[0],r=invol.length,H=centralizer([t])
  assert.equal(H.length*r,N)
  const U=H.filter(x=>order[x]%2)
  const L=H.length/(2*U.length)
  const a=H.find(x=>order[x]===L)
  const x=H.find(z=>order[z]===2&&conj(a,z)===inv[a])
  const S=closure([a,x])
  assert.equal(S.length,2*L)
  const acts=[x,prod(a,x)].map(s=>U.length/centralizer([s],U).length)
  const k=L*(acts[0]+acts[1])/2,l=L*(acts[0]-acts[1])/2
  const C=rows(G),d=C.map(c=>c.d),h=C.map(c=>lift(c(t)))
  const even=G.filter(x=>order[x]%2)
  const getRoot=n=>{
    for(let y=2;y<mod;++y) {
      const z=pow(y,(mod-1)/n)
      if(z!==1&&(n===3||pow(z,n/2)!==1))return z
    }
    throw Error('root')
  }
  const alpha=getRoot(L),zeta=central3?getRoot(3):1
  const T=[one]
  for(let i=1;i<L;++i)T.push(prod(T[i-1],a))
  const U0=central3?U.filter(u=>u%3===0):U
  for(let j=0;j<(central3?3:1);++j){
    const cols=[]
    for(let i=1;i<=L/2;++i) {
      const values=[]
      for(const b of seq(L))for(const u of U)
        values.push([prod(T[b],u),m((pow(alpha,i*b)-1)*pow(zeta,j*(u%3)))])
      const col=C.map(c=>lift(m(sum(values.map(([v,f])=>m(c(inv[v])*f))))*recip(values.length)))
      assert.equal(dot(d,col),0)
      assert.equal(dot(col,col),i===L/2?4:3)
      for(const prev of cols)assert.equal(dot(prev,col),2)
      cols.push(col)
      const z=m(sum(C.map((c,i)=>m(m(col[i]*h[i]**2)*recip(c.d)))))
      assert.equal(m(r*z),m(-2*(k*k-(i===L/2?l*l:0))))
    }
    for(const c of seq(C.length)) {
      if(!cols.some(col=>col[c]))continue
      const ht=cols[L/2-1][c]+sum(cols.slice(0,-1).map((col,i)=>(i%2?2:-2)*col[c]))
      assert.equal(ht,h[c])
      const av=m(sum(U0.map(u=>C[c](prod(t,u))))*recip(U0.length))
      assert.equal(av,m(ht))
      for(const z of T.slice(1)) {
        const selected=m(m(sum(U.map(u=>m(C[c](prod(z,u))*pow(zeta,(3-j)*(u%3))))))*recip(U.length))
        assert.equal(selected,C[c](z))
      }
    }
    const signs=cols.at(-1).map((v,i)=>v*h[i]).filter(Boolean)
    assert.deepEqual(signs.sort(),[-1,-1,1,1])
    if(!central3){
      const signed=cols.at(-1).map((v,i)=>v*d[i]).filter(Boolean)
      const a1=signed.find(y=>y!==-1&&((y+1)%4===0))
      assert.equal(2*k*k*a1*(a1-1),r*(a1+1)**2)
      assert(15*2*k*k>=8*r&&3*2*k*k<=8*r)
    }
  }
  console.log(name,{N,L,r,k,l,classes:C.length,labels:central3?3:1})
}

function cliques(adjacency,size) {
  const out=[]
  function visit(part,candidates) {
    if(part.length===size) {out.push(part);return}
    if(part.length+candidates.length<size)return
    for(const y of candidates)
      visit([...part,y],candidates.filter(z=>z>y&&adjacency[y].includes(z)))
  }
  visit([],seq(adjacency.length))
  return out
}

function geometry(A) {
  const {G,one,perm,order,conj,commute,inv,normalizer,centralizer}=A
  const vertices=G.filter(i=>order[i]===3&&i<inv[i]&&perm[i].filter((x,j)=>x!==j).length===3)
  const J=seq(vertices.length)
  assert.equal(J.length,35)
  const adj=vertices.map(x=>J.filter(j=>x!==vertices[j]&&commute(x,vertices[j])))
  const lineGraph=J.map(i=>J.filter(j=>i!==j&&adj[i].some(k=>adj[k].includes(j))))
  const cl=cliques(lineGraph,5)
  assert.equal(cl.length,21)
  const meets=cl.map(L=>seq(21).filter(j=>L!==cl[j]&&L.some(x=>cl[j].includes(x))))
  const points=cliques(meets,6)
  assert.equal(points.length,7)
  for(const i of J) {
    const dist=Array(35).fill(-1),queue=[i]
    dist[i]=0
    for(const y of queue)for(const z of adj[y])if(dist[z]===-1) {
      queue.push(z);dist[z]=dist[y]+1
    }
    assert.deepEqual(seq(4).map(d=>dist.filter(v=>v===d).length),[1,4,12,18])
    const u=vertices[i],M=normalizer([one,u,inv[u]])
    assert.equal(M.length,72)
    const V=centralizer([u],M).filter(x=>order[x]===2)
    assert.equal(V.length,3)
    for(const v of J) {
      assert.equal(V.filter(x=>conj(vertices[v],x)===vertices[v]||
        conj(vertices[v],x)===inv[vertices[v]]).length,dist[v]===0?3:dist[v]===3?1:0)
      assert.deepEqual(seq(4).map(d=>adj[v].filter(y=>dist[y]===d).length),
        [[0,4,0,0],[1,0,3,0],[0,1,0,3],[0,0,2,2]][dist[v]])
    }
  }
  for(let i=0;i<21;++i)for(let j=0;j<i;++j)
    assert.equal(meets[i].filter(x=>meets[j].includes(x)).length,meets[i].includes(j)?5:4)
  const key=a=>[...a].sort((x,y)=>x-y).join(',')
  const induce=sets=>{
    const map=new Map(sets.map((s,i)=>[key(s),i]))
    return f=>sets.map(s=>map.get(key(s.map(x=>f[x]))))
  }
  const actL=induce(cl),actP=induce(points)
  const images=new Set()
  for(const g of G) {
    const onVertices=vertices.map(v=>{
      const h=conj(v,g)
      return vertices.indexOf(Math.min(h,inv[h]))
    })
    const p=actP(actL(onVertices))
    assert.deepEqual(key(p),key(seq(7)))
    assert.equal(sum(p.map((v,j)=>p.slice(j+1).filter(z=>z<v).length))%2,0)
    images.add(p.join(','))
  }
  assert.equal(images.size,2520)
  console.log('seven points',{vertices:vertices.length,lines:cl.length,points:points.length,
    evenPermutations:images.size})
}

const alt=a7()
geometry(alt)
columns('A7',alt)
columns('A7 x C3',central(alt),true)
for(const q of [7,17,23,31,41,47]) {
  const model=psl(q)
  columns('PSL2('+q+')',model)
  if(q<30)columns('PSL2('+q+') x C3',central(model),true)
}
