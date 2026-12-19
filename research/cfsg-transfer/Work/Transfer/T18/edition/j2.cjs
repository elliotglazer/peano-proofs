const assert=require('node:assert/strict'),{execFileSync}=require('node:child_process')
const revision='a41915e0ff87cecea74bdae2913db9b498a39c90'
function read(file) {
  return execFileSync('git',['--no-lazy-fetch','-C',process.argv[2],'show',
    revision+':CFSG/'+file],{encoding:'utf8'}).replaceAll('\r','')
}
const M=name=>read('Timmesfeld/Moufang/'+name+'.lean')
function lines(n){
  const L=['00','11','01'.repeat(5)]
  for(let i=2;i<n;i++){
    L.push(''+i+i,('0'+i).repeat(2),('1'+i).repeat(3),('10'+i).repeat(5))
    for(let j=2;j<i;j++) L.push((''+j+i).repeat(2)+'0')
  }
  if(n===7)L.push('23456')
  return L
}
function edges(n,N,b) {
  const src=M(n===4?'A6Data':'J2Data')
  const chunks=[...src.matchAll(/def edgeBlk\d+ .*? := (0x\w+)/g)].map(m=>BigInt(m[1]))
  const T=Array.from({length:N},()=>Array(n).fill(-1)),E=[]
  for(let j=0;j<n*N;j++){
    const u=Number((chunks[j>>11]>>BigInt((2*b+4)*(j%2048)))&((1n<<BigInt(2*b+4))-1n))
    const x=u%(1<<b), z=(u>>b)&15,y=u>>(b+4)
    assert(x<N && y<N && !(z%2) && z/2<n && T[x][z/2]<0)
    T[x][z/2]=y
    E.push([x,z/2,y])
  }
  return [T,E]
}
function verify(n,N,b,bad=false){
  const [T,E]=edges(n,N,b), proved=Array.from({length:N},()=>Array(n).fill(false))
  if(bad)T[0][n-1]=0
  let total=0
  function mark(x,i,y) {
    assert(T[x][i]===y && T[y][i]===x)
    for(const t of [x,y])if(!proved[t][i]){total++;proved[t][i]=true}
  }
  E.slice(0,N-1).forEach(([x,i,y],j)=>{assert(y===j+1 && x<y);mark(x,i,y)})
  if(n===7)for(let i=0;i<4;i++)mark(0,i,0)
  const counts=[total]
  const L=lines(n)
  while(total<N*n) {
    for(let x=0;x<N;x++)for(const w of L) {
      let a=x,missing=null
      for(const i of w) {
        if(!proved[a][i]){
          if(missing){missing=null;break}
          missing=[a,i,T[a][i]]
        }
        a=T[a][i]
      }
      if(missing){assert(a===x);mark(...missing)}
    }
    assert(total>counts.at(-1));counts.push(total)
  }
  console.log(n,counts.join(' '))
}
for(const args of [[4,1080,11],[7,560,10]]) {
  verify(...args)
  assert.throws(()=>verify(...args,true),assert.AssertionError)
}
const J=M('J2Mat'), gens=[...J.matchAll(/def mat(?:D|C|X\d) [^=]+= *\n *(\[\[[\[\]\s,\d]+\]\])/g)].map(m=>JSON.parse(m[1]))
const I=Array.from({length:14},(_,i)=>Array.from({length:14},(_,j)=>+(i===j)))
const mul=(A,B)=>A.map(r=>r.map((_,i)=>r.reduce((s,v,k)=>s+v*B[k][i],0)%5))
const prod=(w,G=gens)=>[...w].reduce((p,i)=>mul(p,G[i]),I)
function relations(G) {
  assert(G.length===7)
  for(const A of G)assert(A.length===14&&A.every(r=>r.length===14&&r.every(x=>x>=0&&x<5)))
  for(const w of lines(7))assert.deepEqual(prod(w,G),I)
}
relations(gens)
assert.notDeepEqual(prod('01'),I)
const wrong=structuredClone(gens);wrong[0][0][0]^=1
assert.throws(()=>relations(wrong),assert.AssertionError)
function native(i){
  const x=read('Blueprint/Data/J2G1-f5r14B0.m'+i).split('\n').slice(1).map(s=>s.trim()).filter(Boolean)
  assert(x.length===14&&x.every(s=>/^[0-4]{14}$/.test(s)))
  return x.map(s=>Array.from(s,Number))
}
const A=native(1),B=native(2)
assert.deepEqual(prod('0101261010516315'),A)
assert.deepEqual(prod('013513610152'),B)
assert.deepEqual(mul(A,A),I);assert.deepEqual(mul(mul(B,B),B),I)
function signed(w){
  const pieces=[...w.matchAll(/\((\d), (true|false)\)/g)]
  assert(pieces.length&&pieces.every(m=>+m[1]<3&&(m[2]==='true'||m[1]==='1')))
  return pieces.map(m=>m[2]==='true'?+m[1]:3)
}
const G=[A,B,gens[0],mul(B,B)]
const dword=J.split('def wordD ')[1].split('@')[0]
assert.deepEqual(prod(signed(dword),G),gens[0])
for(let i=1;i<=6;i++){
  const w=J.split('def genWord ')[1].split('| '+i+' =>')[1].split('|')[0]
  assert.deepEqual(prod(signed(w),G),gens[i])
}
for(const [p,w] of [[3,'1012310210314'],[5,'1231421361']]){
  assert.notDeepEqual(prod(w),I)
  assert.deepEqual(prod(w.repeat(p)),I)
  assert.deepEqual(prod('0'+w),prod(w+'0'))
}
for(let i=2;i<=6;i++){
  const g='10'+i+'101'
  assert.deepEqual(prod(g+'0'),prod(i+g))
  assert.deepEqual(prod(g+i),prod('0'+i+g))
}
console.log('J2',lines(7).length,'relations, both maps, two orders, five conjugators, controls passed')
