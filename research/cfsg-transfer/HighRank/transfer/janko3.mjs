// Verify the full right action, then use the base (0,1).
// Called by cosets.mjs with the action option.
function require(ok,msg) { if (!ok) throw Error(msg) }
function reject(f) {
  try { f() } catch { return }
  throw Error('unexpected acceptance')
}
const N=2643840
const first=1     // pair (0,1) encoded in base N
const u='aBabaBaBababaBabaBabaBaBababaBabaBabaBaBa'
const v='aBabaBabaBabaBabaBa'
function inverse(w) {
  return [...w].reverse().map(x=>x==='a'?'a':x==='b'?'B':'b').join('')
}

export function checkJanko(a,b,words) {
  require(N*N<Number.MAX_SAFE_INTEGER && a.length===N && b.length===N, 'domain')
  const B=new Int32Array(N)
  for(let i=0;i<N;i++){
    require(0<=a[i] && a[i]<N && 0<=b[i] && b[i]<N,'image')
    B[i]=b[b[i]]
  }
  for(let i=0;i<N;i++)require(a[a[i]]===i && b[B[i]]===i, 'inverse')
  const queue=new Int32Array(N), seen=new Uint8Array(N)
  let k=1
  seen[0]=1
  for(let i=0;i<k;i++){
    const x=queue[i]
    for(const y of [a[x],b[x]]) if(!seen[y]){seen[y]=1; queue[k++]=y}
  }
  require(k===N,'transitivity')
  const letters=[a,a,b,B]
  function rel(row) {
    require(row.length && row.every(i=>Number.isInteger(i)&&i>=0&&i<4),'letters')
    const bound=32768
    let tmp=new Int32Array(bound)
    for(let start=0;start<N;start+=bound){
      let n=Math.min(bound,N-start)
      for(let i=0;i<n;i++)tmp[i]=i+start
      for(const j of row){
        const p=letters[j]
        for(let i=0;i<n;i++)tmp[i]=p[tmp[i]]
      }
      for(let i=0;i<n;i++)require(tmp[i]===i+start,'literal word')
    }
  }
  require(words.length===8,'word count')
  for(const w of words)rel(w)
  function base(j){require(b[a[0]]===0 && b[a[j]]!==j,'base')}
  base(1)
  console.log('right action',N,'literal relators',words.length,'base',0,1,
              'ab moves 1 to',b[a[1]],'order',N*19)
  // Right action on ordered pairs. Empty word has code first.
  function move(z,w){
    let r=Math.floor(z/N), s=z%N
    for(let i=0;i<w.length;i++){
      let t=w[i]==='a'?a:w[i]==='b'?b:w[i]==='B'?B:null
      require(t,'test word')
      r=t[r];s=t[s]
    }
    return N*r+s
  }
  const id=w=>move(first,w)
  function group(gens,n){
    const H=new Map([[first,'']])
    for(const [z,w] of H)for(const h of gens){
      const y=move(z,h)
      if(!H.has(y)){
        require(H.size<n,'group overflow')
        H.set(y,w+h)
      }
    }
    require(H.size===n,'order')
    return H
  }
  const alphabet={x:u,y:v,X:inverse(u),Y:inverse(v)}
  function word(w) {
    require([...w].every(x=>x in alphabet),'xy letters')
    return [...w].map(x=>alphabet[x]).join('')
  }
  const t=id('a')
  require(t!==first && id(v.repeat(3))===t && id(u+'a')===id('a'+u),'centralizer')
  const C=group([u,v],1920)
  const D=group(['XYxy','XXYxyx','YXYxyy'].map(word),1920)
  require([...D.keys()].every(x=>C.has(x)),'derived subgroup')
  const S=group(['xxx','yyy','xyxY','yxYx','xyXXY'].map(word),128)
  function centralizer(H,U){
    const ans=new Map()
    for(const [x,w] of H){
      let ok=true
      for(const [y,g] of U) if(move(x,g)!==move(y,w)){ok=false; break}
      if(ok) ans.set(x,w)
    }
    return ans
  }
  const Z=centralizer(S,S)
  require(Z.size===2&&Z.has(t),'Sylow center')
  console.log('centralizing subgroup',C.size,'derived',D.size,'Sylow',S.size,'center',Z.size)
  // The orbit of a under conjugation. Reaching 26163 already suffices.
  let orbit=new Map([[t,'a']])
  for(const w of orbit.values()){
    for(const g of ['a','b','B']){
      let y=inverse(g)+w+g
      let j=id(y)
      if(!orbit.has(j)){
        require(orbit.size<26163,'orbit overflow')
        orbit.set(j,y)
      }
    }
  }
  require(orbit.size*C.size===N*19,'centralizer is exact')
  console.log('conjugates',orbit.size,'centralizer',C.size)
  const F=new Map(S)
  let changed
  do {
    changed=false
    for(const [x,w] of F){
      if(!F.has(id(inverse(u)+w+u)) || !F.has(id(inverse(v)+w+v))){
        F.delete(x); changed=true
      }
    }
  } while(changed)
  const Y=centralizer(C,F)
  console.log('core',F.size,'centralizer in C',Y.size)
  require(F.size===32&&F.has(t)&&Y.size===2&&Y.has(t),'normal core')
  let invs=0
  for(const [x,w] of F){
    let y=move(x,w)
    require(Z.has(y),'square')
    if(y===first && x!==first)invs++
  }
  require(invs===11,'type')
  console.log('involutions in core',invs)
  reject(()=>rel([0]))
  reject(()=>base(0))
  reject(()=>group([u],1920))
  reject(()=>group([u,v],100))
  reject(()=>word('q'))
  console.log('negative checks 5')
}
