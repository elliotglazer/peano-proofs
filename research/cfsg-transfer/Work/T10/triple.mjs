// A threefold extension. Coset enumeration adapted from
// HighRank/projective/diagram_action.mjs, without the 17th power.
function check(ok,msg) { if(!ok) throw new Error(msg) }
function rejects(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected failure'); return }
  throw new Error('negative control accepted')
}
const alphabet='ABCDEFGHIJKL', m=12
const edges='AB BC CD DE EF FG GJ DH HI AK KL'.split(' ')
const rels=[]
for(let i=0;i<m;i++) for(let j=0;j<i;j++) {
  const s=alphabet[j]+alphabet[i]
  rels.push(s.repeat(edges.includes(s)?3:2))
}
rels.push('L'+'HFEDCBA'.repeat(9),'DCBDEFDHI'.repeat(10))
const subgroup='ABCDEFGHIJL', omitted='DCBAKLDEFGJDHI'.repeat(17)
const letters=w=>Array.from(w,c=>alphabet.indexOf(c))
const rules=Array.from(alphabet,()=>[])
const seen=new Set()
for(const r of rels) for(const v of [r,Array.from(r).reverse().join('')]) for(let i=0;i<v.length;i++){
  const w=v.slice(i)+v.slice(0,i)
  if(seen.has(w)) continue
  seen.add(w)
  const a=letters(w)
  rules[a[0]].push(a.slice(1))
}

function enumerate(cap) {
  const parent=new Int32Array(cap+1), table=new Int32Array(m*(cap+1))
  const q=[], conflicts=[]
  let count=1,lost=0
  function root(x) {
    while(parent[x]) {
      const y=parent[x]
      if(parent[y]) parent[x]=parent[y]
      x=y
    }
    return x
  }
  function coincide(x,y) { if(x!==y) conflicts.push(x,y) }
  function link(x,a,y) {
    x=root(x)
    y=root(y)
    const k=x*m+a
    if(table[k]) { coincide(table[k],y); return }
    table[k]=y
    q.push(x,a)
  }
  function fill(x,a,y) { link(x,a,y); link(y,a,x) }
  function settle() {
    while(conflicts.length||q.length) {
      while(conflicts.length) {
        let x=root(conflicts.pop()),y=root(conflicts.pop())
        if(x===y) continue
        if(x>y) [x,y]=[y,x]
        parent[y]=x
        lost++
        for(let a=0;a<m;a++) if(table[y*m+a]) link(x,a,table[y*m+a])
      }
      if(!q.length) continue
      const a=q.pop(),x=q.pop()
      if(parent[x]) continue
      const y=root(table[m*x+a])
      table[m*x+a]=y
      for(const w of rules[a]) {
        let l=y,r=x,k=0,h=w.length-1
        while(k<=h && table[m*l+w[k]]) {
          const i=m*l+w[k++]
          l=table[i]=root(table[i])
        }
        if(k>h) { coincide(l,r); continue }
        while(k<h && table[m*r+w[h]]) {
          const i=m*r+w[h--]
          r=table[i]=root(table[i])
        }
        if(k===h) fill(l,w[k],r)
      }
    }
  }
  for(const a of letters(subgroup)) fill(1,a,1)
  settle()
  for(let x=1;x<=count;x++) for(let a=0;a<m && !parent[x];a++) {
    if(table[m*x+a]) continue
    check(count<cap,'row cap')
    fill(x,a,++count)
    settle()
  }
  console.log('allocated, merged, surviving',count,lost,count-lost)
  const N=920808
  check(count===921796 && lost===988 && count-lost===N,'degree')
  const pos=new Int32Array(count+1).fill(-1)
  const g=Array.from(alphabet,()=>new Int32Array(N))
  let k=0
  for(let x=1;x<=count;x++) if(!parent[x]) pos[x]=k++
  check(k===N,'count')
  for(let x=1;x<=count;x++) if(!parent[x]) for(let a=0;a<m;a++) {
    const y=pos[root(table[m*x+a])]
    check(y>=0,'slot')
    g[a][pos[x]]=y
  }
  return g
}
function test(g,w) {
  const maps=letters(w).map(i=>g[i])
  for(let x=0;x<g[0].length;x++) {
    let y=x
    for(const h of maps) y=h[y]
    check(y===x,'word')
  }
}
rejects(()=>enumerate(8),'row cap')
const g=enumerate(1450000)
for(const a of letters(subgroup)) check(g[a][0]===0,'subgroup')
for(const c of alphabet) test(g,c+c)
for(const w of rels) test(g,w)
rejects(()=>test(g,omitted),'word')
const maps=letters(omitted).map(i=>g[i])
const kernel=new Int32Array(920808)
for(let x=0;x<kernel.length;x++) {
  let y=x
  for(const h of maps) y=h[y]
  kernel[x]=y
}
for(let x=0;x<kernel.length;x++) {
  const y=kernel[x], z=kernel[y]
  check(y!==x && kernel[z]===x,'regular kernel')
  for(const h of g) check(h[kernel[h[x]]]===z,'inversion')
}
console.log('kernel cycles',kernel.length/3,'inverted by all twelve letters')
const marked=new Uint8Array(920808), q=[0]
marked[0]=1
for(const x of q) for(const h of g) {
  const y=h[x]
  if(!marked[y]) { marked[y]=1; q.push(y) }
}
check(q.length===920808,'transitive')
console.log('transitive, all',rels.length+12,'words, negative controls passed 2')
