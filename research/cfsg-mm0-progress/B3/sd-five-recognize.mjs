// B3.20. Match the two actions over L of order 40, with direct arithmetic
// on the isotropic lines of the Hermitian space over F25.
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i),F=seq(25)
const enc=(x,y)=>((x%5+5)%5)+5*((y%5+5)%5)
const re=x=>x%5,im=x=>Math.floor(x/5)
const add=(x,y)=>enc(re(x)+re(y),im(x)+im(y))
const neg=x=>enc(-re(x),-im(x))
const sub=(x,y)=>add(x,neg(y))
const bar=x=>enc(re(x),-im(x))
const mul=(x,y)=>enc(re(x)*re(y)+2*im(x)*im(y),re(x)*im(y)+im(x)*re(y))
const norm=x=>mul(x,bar(x))
const pow=(x,n)=>n===0?1:mul(x,pow(x,n-1))
const inv=x=>pow(x,23)
const s=F.find(x=>new Set(seq(24).map(j=>pow(x,j))).size===24)
const lambda=pow(s,21),r=norm(s)
const key=(a,b)=>25*a+b
const I=125,omega=seq(126)
const pts=F.flatMap(a=>F.filter(b=>add(b,bar(b))===neg(norm(a))).map(b=>[a,b]))
const ids=new Map(pts.map(([a,b],i)=>[key(a,b),i]))
const point=(a,b)=>ids.get(key(a,b))
assert.equal(pts.length,I)
assert.equal(point(0,0),0)
const perm=(on,i=I)=>Uint8Array.from(omega,t=>t===I?i:on(...pts[t],t))
const compose=(g,h)=>Uint8Array.from(h,i=>g[i])
const inverse=g=>{const v=new Uint8Array(g.length);for(let i=0;i<v.length;++i)v[g[i]]=i;return v}
const translations=pts.map(([a,b])=>perm((c,d)=>point(add(a,c),sub(add(b,d),mul(a,bar(c))))))
const inverses=translations.map(t=>inverse(t))
const U=pts.map((_,i)=>i).filter(i=>!pts[i][0])
const x=perm((a,b)=>point(mul(lambda,a),mul(r,b)))
const X=[Uint8Array.from(omega)]
for(let i=1;i<8;++i)X.push(compose(x,X[i-1]))
const z=X[4]
const y=perm((a,b,i)=>i?point(neg(mul(a,inv(bar(b)))),inv(b)):I,0)
assert.deepEqual(compose(x,X[7]),X[0])
assert.deepEqual(compose(y,y),X[0])
assert.deepEqual(compose(y,compose(x,y)),X[3])
const L=U.flatMap(u=>X.map(t=>compose(translations[u],t)))
const external=omega.filter(t=>z[t]!==t)
const base=[],orbits=[]
for(const t of external)if(!orbits.some(a=>a.includes(t))) {
  const a=L.map(g=>g[t]);assert.equal(new Set(a).size,40)
  base.push(t);orbits.push(a)
}
assert.equal(base.length,3)
assert.deepEqual(external.length,120)
const probe=base[0]
const tags=new Int8Array(126).fill(-1)
for(let i=0;i<8;++i)tags[X[i][probe]]=i
// Check y t_{y(p)}^{-1} y t_p y in B. Its values at 0 and probe
// determine a unique possible translation and X-exponent.
const counts=[0,0,0,0]
function check(w,p,count) {
  const left=inverses[w[p]],right=translations[p]
  const evalAt=t=>w[left[w[right[w[t]]]]]
  const b=evalAt(0),i=tags[inverses[b][evalAt(probe)]]
  if(i<0)return false
  if(count)counts[1]++
  const f=translations[b],g=X[i]
  for(let t=0;t<125;++t)if(evalAt(t)!==f[g[t]])return false
  if(count)counts[2]++
  return true
}

const sigma=Uint8Array.from(omega),back=new Uint8Array(126),w=new Uint8Array(126)
const picks=[]
function test() {
  counts[0]++
  for(let i=0;i<126;++i)back[sigma[i]]=i
  for(let i=0;i<126;++i)w[i]=back[y[sigma[i]]]
  if(!check(w,probe,true))return
  if(!external.every(t=>check(w,t,false)))return
  counts[3]++
  assert.deepEqual(y,w)
  picks.push(base.map(t=>sigma[t]))
}
function match(i,remaining) {
  if(i===3){test();return}
  for(const j of remaining) {
    const tail=remaining.filter(q=>q!==j)
    for(const t of orbits[j]) {
      for(let k=0;k<40;++k)sigma[orbits[i][k]]=L[k][t]
      match(i+1,tail)
    }
  }
}
match(0,[0,1,2])
assert.deepEqual([s,lambda,r,...base],[7,10,2,5,30,40])
assert.deepEqual(counts,[384000,94860,6,6])
console.log({s,lambda,r,base,counts,picks})
export {I,omega,x,y,z,translations,inverses,X,compose,inverse,probe,tags}
