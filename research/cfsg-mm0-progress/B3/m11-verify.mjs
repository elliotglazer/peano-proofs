// Check the M11 bridge using only Node.js standard modules.
// The two signed relators are numerical transcriptions of Tau Ceti data.
// Copyright (c) 2026 The Tau Ceti contributors. See LICENSE and B3.md.
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {strict as assert} from 'node:assert'
import {pathToFileURL} from 'node:url'

export function verify(input,args=[]) {
const {images,events}=JSON.parse(input)
const hash=createHash('sha256').update(input).digest('hex')
const inverse=w=>[...w].reverse().map(c=>c^1).join('')
const relators=['2031312030','211121222']
const allowed=new Set(['01','10','23','32',...relators,...relators.map(inverse)])

// A proof is a directed path of elementary word moves. Length counts moves.
// All node constructors preserve the endpoints. Sharing saves repeated work.
let nodes=0
const refl=w=>({l:w,r:w,len:0n,peak:w.length})
function atom(w) {
  assert(allowed.has(w))
  nodes++
  return {l:w,r:'',len:1n,peak:w.length,tag:'erase'}
}
function sym(P) {
  if(!P.len) return P
  if(P.tag==='reverse') return P.P
  nodes++
  return {l:P.r,r:P.l,len:P.len,peak:P.peak,tag:'reverse',P}
}
function context(left,P,right='') {
  if(!P.len) return refl(left+P.l+right)
  if(!(left||right)) return P
  nodes++
  return {l:left+P.l+right,r:left+P.r+right,len:P.len,
          peak:left.length+P.peak+right.length,tag:'context',left,P,right}
}
function step(P,Q) {
  assert.equal(P.r,Q.l,'middle word mismatch')
  if(!P.len) return Q
  if(!Q.len) return P
  nodes++
  return {l:P.l,r:Q.r,len:P.len+Q.len,peak:Math.max(P.peak,Q.peak),tag:'then',P,Q}
}
const chain=(P,...rest)=>rest.reduce(step,P)
function at(P,k) {
  // Random access to any word in the fully expanded proof, even in reverse.
  assert(k>=0n&&k<=P.len)
  let prefix='',suffix=''
  for(;;) {
    if(k===0n) return prefix+P.l+suffix
    if(k===P.len) return prefix+P.r+suffix
    switch(P.tag) {
      case 'reverse': k=P.len-k; P=P.P; break
      case 'then':
        if(k<P.P.len) P=P.P
        else {k-=P.P.len;P=P.Q}
        break
      case 'context':
        prefix+=P.left
        suffix=P.right+suffix
        P=P.P
        break
      default: throw Error('invalid DAG')
    }
  }
}
function checkMove(a,b) {
  if (a.length<b.length) [a,b]=[b,a]
  const d=a.length-b.length
  for(let i=0;i<=b.length;i++)
    if(allowed.has(a.slice(i,i+d))&&a.slice(0,i)+a.slice(i+d)===b) return
  throw Error('not an elementary move')
}
function free(w) {
  // Erase w^-1 w from the middle out.
  let P=refl('')
  for(const a of w) P=step(context(inverse(a),P,a),atom(inverse(a)+a))
  return P
}
const cyclic=[]
for(const w of relators) for(const u of [w,inverse(w)]) for(let i=0;i<u.length;i++) {
  // u=AB and BA -> A^-1 ABA -> A^-1 A -> empty.
  const A=u.slice(0,i), B=u.slice(i)
  const P=chain(context('',sym(free(A)),B+A),context(inverse(A),atom(u),A),free(A))
  assert.equal(P.l,B+A)
  assert.equal(P.r,'')
  cyclic.push(P)
}

// Native model generated on eleven letters. Composition is from right to left.
const one='0123456789a'
const compose=(x,y)=>[...y].map(c=>x[parseInt(c,16)]).join('')
const invert=x=>[...one].map(c=>one[x.indexOf(c)]).join('')
function permutation(...cycles) {
  const p=[...one]
  for(const c of cycles) for(let i=0;i<c.length;i++) p[c[i]]=one[c[(i+1)%c.length]]
  return p.join('')
}
const native=[permutation([1,9],[3,10],[4,6],[7,8]),permutation([0,3,2,7],[1,4,5,8])]
const model=new Set([one])
for(const g of model) for(const s of native) model.add(compose(g,s))
assert.equal(model.size,7920)
assert.equal(images.length,2)
for(const g of images) assert(model.has(g))
const signed=images.flatMap(g=>[g,invert(g)])
const evalWord=w=>[...w].reduce((g,c)=>compose(g,signed[c]),one)
for(const w of relators) assert.equal(evalWord(w),one)

// Every table edge is labelled by an actual proof. Parent pointers carry
// proofs that a row word reduces to its parent's word. Stale targets are
// transported to current roots whenever they are used.
const words=[''],parent=[0],up=[null],table=[[]]
let merges=0
function find(i) {
  if(parent[i]===i) return [i,refl(words[i])]
  let root=i
  const pending=[]
  while(parent[root]!==root) {
    pending.push(root)
    root=parent[root]
  }
  let P=refl(words[root])
  while(pending.length) {
    const t=pending.pop()
    P=step(up[t],P)
    parent[t]=root
    up[t]=P
  }
  return [root,P]
}
function read(i,c) {
  assert.equal(parent[i],i)
  const edge=table[i][c]
  assert(edge,'missing edge in proof')
  const [k,R]=find(edge.end)
  const P=step(edge.P,R)
  assert.equal(P.l,words[i]+c)
  assert.equal(P.r,words[k])
  return [k,P]
}
function impose(i,c,j,P) {
  assert.equal(P.l,words[i]+c)
  assert.equal(P.r,words[j])
  const d=inverse(c)
  const reverse=step(context('',sym(P),d),context(words[i],atom(c+d)))
  const pending=[[i,c,j,P],[j,d,i,reverse]]
  while(pending.length) {
    const [s,a,t,D]=pending.pop()
    const [x,F]=find(s),[y,L]=find(t)
    const proof=chain(context('',sym(F),a),D,L)
    assert.equal(proof.l,words[x]+a)
    assert.equal(proof.r,words[y])
    if(!table[x][a]) {
      table[x][a]={end:y,P:proof}
      continue
    }
    const [z,E]=read(x,a)
    if(y===z) continue
    // y -> x a -> z. The larger root always points to the smaller.
    const match=step(sym(proof),E)
    const lose=Math.max(y,z),keep=Math.min(y,z)
    parent[lose]=keep
    up[lose]=(lose===y)?match:sym(match)
    merges++
    for (const a of '0123') {
      const e=table[lose][a]
      if(e) pending.push([lose,a,e.end,e.P])
    }
    table[lose]=null
  }
}
let scans=0
for(const event of events) {
  assert(Array.isArray(event)&&event.length===2)
  const [i,code]=event
  assert(Number.isSafeInteger(i)&&i>=0&&i<words.length)
  assert(Number.isSafeInteger(code)&&code>=-4&&code<cyclic.length)
  if(code<0) {
    const c=String(-1-code),j=words.length,w=words[i]+c
    words.push(w)
    table.push([])
    parent.push(j)
    up.push(null)
    impose(i,c,j,refl(w))
  } else {
    scans++
    const [x]=find(i)
    const erase=cyclic[code],w=erase.l
    let p=x,D=refl(words[x])
    for(const c of w.slice(0,-1)) {
      const [q,E]=read(p,c)
      D=step(context('',D,c),E)
      p=q
    }
    const last=w.slice(-1)
    const P=step(context('',sym(D),last),context(words[x],erase))
    impose(p,last,x,P)
  }
}

// Successful output consists of generator images, one word for each element,
// and the transition proof for each (element, signed letter) in that order.
const live=parent.map((p,i)=>i).filter(i=>parent[i]===i)
const byPerm=new Map(live.map(i=>[evalWord(words[i]),i]))
assert.equal(live.length,model.size)
assert.equal(byPerm.size,model.size)
assert.equal(words[byPerm.get(one)],'')
const order=[...model]
let count=0,total=0n,longest=0n,peak=0,maxWord=0
const paths=[]
for(const g of order) {
  assert(byPerm.has(g))
  const i=byPerm.get(g)
  maxWord=Math.max(maxWord,words[i].length)
  for(const c of '0123') {
    const [j,P]=read(i,c)
    assert.equal(byPerm.get(compose(g,signed[c])),j)
    assert.equal(P.l,words[i]+c)
    assert.equal(P.r,words[j])
    paths.push(P)
    count++
    total+=P.len
    if(P.len>longest) longest=P.len
    peak=Math.max(peak,P.peak)
  }
}
assert.equal(count,31680)
console.log(JSON.stringify({sha256:hash,events:events.length,scans,rows:words.length,merges,
                          live:live.length,nodes,transitions:count,maxWord,peak,
                          moves:total.toString(),longest:longest.toString()},null,2))

if(args[0]==='--path') {
  const row=Number(args[1]),letter=Number(args[2])
  assert(Number.isInteger(row)&&row>=0&&row<order.length)
  assert(Number.isInteger(letter)&&letter>=0&&letter<4)
  const P=paths[4*row+letter]
  const first=BigInt(args[3]??0), last=first+BigInt(args[4]??32)
  assert(first>=0n&&first<=P.len&&first<=last)
  console.log('native element',order[row],'from',P.l,'to',P.r,'moves',P.len.toString())
  let prev
  for(let k=first;k<=last&&k<=P.len;k++) {
    const w=at(P,k)
    if(k>first) checkMove(prev,w)
    console.log(k.toString(),w)
    prev=w
  }
} else if(args[0]==='--sample') {
  let tested=0
  for(const P of paths) if(P.len) {
    for(const t of [0n,P.len/2n,P.len-1n]) {
      checkMove(at(P,t),at(P,t+1n))
      tested++
    }
  }
  console.log('sampled valid single moves',tested)
} else assert.equal(args.length,0)
}

if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)
  verify(readFileSync(new URL('m11-proof.json',import.meta.url)),process.argv.slice(2))
