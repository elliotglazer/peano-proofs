// Upper order of the ten-node Y diagram. Node.js, no library imports
// except the fixed word data and a comparison of its SHA-256 digest.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { pathToFileURL } from 'node:url'

function check(ok, why) { if (!ok) throw new Error(why) }
function reject(f, why) {
  try { f() } catch (e) { check(e.message===why, 'wrong error'); return }
  throw new Error('accepted invalid input')
}
const bytes=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
check(createHash('sha256').update(bytes).digest('hex')===
      '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','digest')
const rows=JSON.parse(bytes).rows
const letters='abcdefghij', spider='dcbdefdhi', edges='ab bc cd de dh ef fg gj hi'.split(' ')
const pairs=[]
for (const x of letters) for (const y of letters) if (x<y) {
  pairs.push((x+y).repeat(edges.includes(x+y)?3:2))
}
const relations=pairs.concat([spider.repeat(10)])

function compare(i, image, targetSpider) {
  check(image.length===10 && new Set(image).size===10,'injection')
  const row=rows[i]
  const map=Object.fromEntries(Array.from(letters,(c,k)=>[c,image[k]]))
  const prescribed=row.words.map(w=>w.map(a=>{
    check(0<=a && a<2*row.generators && a%2===0,'positive')
    return 'abcdefghijkl'[a/2]
  }).join(''))
  for (const x of image) check(prescribed.includes(x+x),'involution')
  for (const w of pairs) {
    const t=Array.from(w,c=>map[c]).join('')
    check(prescribed.includes(t) || prescribed.includes(t.slice(1)+t[0]),'pair relation')
  }
  const t=Array.from(spider,c=>map[c]).join('')
  const a=[t.slice(0,3),t.slice(3,6),t.slice(6)]
  check(targetSpider===(i===19?t:a[1]+a[0]+a[2]),'arm order')
  check(prescribed.includes(targetSpider.repeat(10)),'spider')
  console.log('Y432 map',i,image,t,targetSpider)
}

// Labels of cosets start at 1. A 0 entry denotes an unfilled slot.
// Adapted from HighRank/projective/diagram_action.mjs. An identification
// never increases a representative. Each edge in the stack triggers only
// scans of the cyclic words that can use that edge as first letter.
function index(nodes, subgroup, cap, returnAction=false) {
  const m=nodes.length
  const rules=Array.from(nodes,()=>[])
  for (const w of relations) {
    const word=Array.from(w,c=>nodes.indexOf(c))
    if (word.includes(-1)) continue
    for (const u of [word,word.slice().reverse()]) for (let j=0;j<u.length;j++) {
      const rest=u.slice(j+1).concat(u.slice(0,j))
      const a=rules[u[j]]
      if (!a.some(v=>v.join()===rest.join())) a.push(rest)
    }
  }
  const parent=new Int32Array(cap+1), table=new Int32Array((cap+1)*m)
  const conflicts=[], tasks=[]
  let n=1, lost=0
  function root(x) {
    while (parent[x]) { x=parent[x] }
    return x
  }
  function link(x,i,y) {
    const k=m*root(x)+i
    y=root(y)
    if (table[k]) {
      if (root(table[k])!==y) conflicts.push(table[k],y)
    } else {
      table[k]=y
      tasks.push(k)
    }
  }
  function fill(x,i,y) { link(x,i,y); link(y,i,x) }
  function settle() {
    while (conflicts.length || tasks.length) {
      if (conflicts.length) {
        const p=root(conflicts.pop()), q=root(conflicts.pop())
        if (p===q) continue
        const x=Math.min(p,q),y=Math.max(p,q)
        parent[y]=x
        lost++
        for (let i=0;i<m;i++) if (table[m*y+i]) link(x,i,table[m*y+i])
        continue
      }
      const k=tasks.pop(), x=Math.floor(k/m)
      if (parent[x]) continue
      for (const w of rules[k%m]) {
        let y=root(table[k]), z=x, j=0, h=w.length-1
        while (j<=h && table[m*y+w[j]]) y=root(table[m*y+w[j++]])
        if (j>h) {
          if (y!==x) conflicts.push(y,x)
          continue
        }
        while (h>j && table[m*z+w[h]]) z=root(table[m*z+w[h--]])
        if (j===h) fill(y,w[j],z)
      }
    }
  }
  for (const x of subgroup) fill(1,nodes.indexOf(x),1)
  settle()
  for (let x=1;x<=n;x++) for (let i=0;i<m && !parent[x];i++) {
    if (table[m*x+i]) continue
    check(n<cap,'row cap')
    fill(x,i,++n)
    settle()
  }
  // Check the finished table in the other direction as well.
  for (let x=1;x<=n;x++) if (!parent[x]) {
    for (let i=0;i<m;i++) {
      const y=root(table[m*x+i])
      check(y && root(table[m*y+i])===x,'reverse edge')
    }
    for (const w of relations) {
      let y=x
      for (const a of w) {
        const i=nodes.indexOf(a)
        if (i<0) { y=x; break }
        y=root(table[m*y+i])
      }
      check(x===y,'failed relator')
    }
  }
  for (const x of subgroup) check(root(table[m+nodes.indexOf(x)])===1,'root loop')
  if (returnAction) {
    const position=new Int32Array(n+1).fill(-1)
    let l=0
    for (let x=1;x<=n;x++) if (!parent[x]) position[x]=l++
    check(l===n-lost,'label count')
    return Array.from(nodes,(_,i)=>{
      const a=new Int32Array(l)
      for (let x=1;x<=n;x++) if (!parent[x]) {
        const y=position[root(table[m*x+i])]
        check(y>=0,'index range')
        a[position[x]]=y
      }
      return a
    })
  } else return [n,lost,n-lost]
}

export function fi23Action() {
  const a=index(letters,'abcdefghi',236886,true)
  check(a.length===10 && a[0].length===31671 && a[9][0]!==0,'degree or movement')
  return a
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) {
compare(19,letters,spider)
compare(24,'hgfedcbija','edcefgeij')
compare(25,'hgfabcdjke','abcafgajk')
reject(()=>compare(25,'hhfabcdjke','abcafgajk'),'injection')
reject(()=>compare(24,'ghfedcbija','edcefgeij'),'pair relation')
reject(()=>index('bcdef','bcde',2),'row cap')

let nodes=letters, total=1n
const drops='jgaihfedcb'
const indices=[31671,28160,728,243,72,6,5,4,3,2]
for (let k=0;k<drops.length;k++) {
  const h=nodes.replace(drops[k],'')
  const [created,lost,size]=index(nodes,h,236886)
  console.log(nodes,drops[k],created,lost,size)
  check(size===indices[k],'index mismatch')
  total*=BigInt(size)
  nodes=h
}
check(total===2n*4089470473293004800n,'order mismatch')
console.log('Y432 upper',total.toString())
}
