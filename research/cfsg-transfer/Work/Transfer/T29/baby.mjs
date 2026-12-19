// Deterministic binary check on the two native 4370-dimensional rows.
// A row is packed in 137 words of 32 bits, with the lowest column first.
export function babyTest(read,row,report,smoke=false) {
  const d=4370, w=137, size=d*w
  const I=new Uint32Array(size)
  const require=(ok,msg)=>{ if(!ok) throw Error(msg) }
  for(let i=0;i<d;++i) I[i*w+(i>>5)]=1<<i
  function unpack(a,i,v) {
    for(let j=0;j<w;++j) {
      a[i*w+j]=Number(v & 0xffffffffn)
      v>>=32n
    }
    require(!v && !(a[i*w+w-1]>>>18),'row overflow')
  }
  function input(i) {
    const s=read('CFSG/Blueprint/NativeSporadicData/BRows'+i+'.lean')
    const vals=s.split('def BRows'+i+' : List Nat := [')[1].split(']')[0].match(/0x[\da-f]+/ig)
    require(vals.length===d,'input size')
    const M=new Uint32Array(size)
    vals.forEach((v,k)=>unpack(M,k,BigInt(v)))
    return M
  }
  const A=input(1), B=input(2)
  const eq=(a,b)=>a.length===b.length && a.every((x,i)=>x===b[i])
  const tab=new Uint32Array(4*256*w)
  let products=0
  function mul(a,b) {
    require(a.length===size && b.length===size,'input matrix')
    ++products
    const c=new Uint32Array(size)
    // For each word position build four tables of 256 sums of rows of b.
    for(let k=0;k<w;++k) {
      for(let t=0;t<4;++t) {
        const off=t*256*w
        for(let bit=0;bit<8;++bit) {
          const r=32*k+8*t+bit
          const block=(1<<bit)*w, m=off+block
          if(r>=d) { tab.fill(0,m,m+block); continue }
          for(let j=0;j<block;j+=w) {
            for(let i=0;i<w;++i) tab[m+j+i]=tab[off+j+i]^b[r*w+i]
          }
        }
      }
      for(let r=0;r<size;r+=w) {
        const bits=a[r+k]
        const m0=(bits&255)*w, m1=(((bits>>>8)&255)+256)*w
        const m2=(((bits>>>16)&255)+512)*w, m3=((bits>>>24)+768)*w
        for(let j=0;j<w;++j) c[r+j] ^= tab[m0+j]^tab[m1+j]^tab[m2+j]^tab[m3+j]
      }
    }
    return c
  }
  function pow(a,n) {
    require(n>0 && Number.isSafeInteger(n),'invalid power')
    if(n===1) return a
    const t=pow(a,n>>1), tt=mul(t,t)
    return n%2 ? mul(tt,a) : tt
  }
  function action(a,v) {
    const out=new Uint32Array(w)
    for(let i=0;i<d;++i) if((v[i>>5]>>>i)&1)
      for(let j=0;j<w;++j) out[j]^=a[i*w+j]
    return out
  }
  require(!eq(A,I) && !eq(B,I),'trivial seed')
  require(eq(mul(A,A),I) && eq(pow(B,3),I),'seed orders')
  const AB=mul(A,B)
  for(const i of [0,1,55,137,1023,2084,4369])
    require(eq(action(B,A.subarray(i*w,(i+1)*w)),AB.subarray(i*w,(i+1)*w)),'naive product')
  require(!eq(AB,I),'false relation')
  report('seeds 2 3, products '+products)
  if(smoke) return

  const path='CFSG/Sporadic/Bridge/'
  const bdata=read(path+'BData.lean')
  const ops=bdata.split('def bProg : List Ins :=')[1].split(']')[0]
  const regs=Array(25).fill(I)
  regs[1]=A
  regs[2]=B
  const instructions=Array.from(ops.matchAll(/\.(mu|pwr) (\d+) (\d+) (\d+)/g))
  require(instructions.length===207 && !ops.includes('.iv'),'register program')
  for(const m of instructions) {
    const [i,j,k]=m.slice(2).map(Number)
    regs[k]=m[1]==='mu' ? mul(regs[i],regs[j]) : pow(regs[j],i)
  }
  const positions=[11,6,13,10,16,17,18,15,8,3,5]
  require(bdata.includes('['+positions.join(', ')+'].getD k 0'),'positions')
  const T=positions.map(i=>regs[i])
  require(T.some(t=>!eq(t,I)) && T.every(t=>eq(mul(t,t),I)),'involutions')
  report('registers 207, involutions 11, products '+products)
  const word=indices=>indices.map(i=>T[i]).reduce(mul)
  require(row.name==='B' && row.generators===11 && row.words.length===69,'B row')
  for(const [i,v] of row.words.entries()) {
    require(v.every(z=>z>=0 && z<22 && !(z%2)), 'positive involutory words')
    const letters=v.map(z=>z>>1)
    let k=1
    while(letters.length%k || !letters.every((t,j)=>t===letters[j%k])) ++k
    const base=word(letters.slice(0,k))
    require(eq(pow(base,letters.length/k),I),'B relation '+i)
  }
  report('relations 69, products '+products)
  const R=word([0,1,2,3,4,5,6,7]), S=word([4,8,9,10])
  const Ri=word([7,6,5,4,3,2,1,0]), Si=word([10,9,8,4])
  const X=pow(mul(pow(R,7),S),15)
  const Y=mul(mul(pow(mul(Ri,Si),10),word([0,1])),pow(mul(S,R),10))

  const tree=read(path+'BTree.txt').trim().split('\n').map(l=>l.trim().split(/\s+/).map(Number))
  require(tree.length===d-1 && tree.every(([r,t],i)=>r<=i && r>=0 && [0,1].includes(t)),'tree')
  const chunks=read(path+'BRow0.txt').trim().split(/\s+/).map(BigInt)
  require(chunks.length===79 && chunks.every(x=>x>=0n && x<(1n<<56n)),'row chunks')
  const seed=chunks.reduceRight((s,x)=>(s<<56n)+x,0n)
  function spin(v,a,b) {
    const M=new Uint32Array(size)
    unpack(M,0,v)
    for(const [j,[r,t]] of tree.entries())
      M.set(action(t?b:a,M.subarray(r*w,(r+1)*w)),(j+1)*w)
    return M
  }
  // Simultaneously eliminate on [U | V] to compute U^{-1}V.
  function solve(U,V) {
    const a=U.slice(), b=V.slice()
    for(let j=0;j<d;++j) {
      const k=j>>5, mask=1<<j
      let i=j
      while(i<d && !(a[i*w+k]&mask)) ++i
      require(i<d,'singular spin at '+j)
      if(i!==j) for(const m of [a,b]) for(let l=0;l<w;++l) {
        const z=m[i*w+l]
        m[i*w+l]=m[j*w+l]
        m[j*w+l]=z
      }
      for(let r=0;r<size;r+=w) if(r!==j*w && (a[r+k]&mask))
        for(let l=0;l<w;++l) {
          a[r+l]^=a[j*w+l]
          b[r+l]^=b[j*w+l]
        }
    }
    require(eq(a,I),'elimination')
    return b
  }
  const U=spin(1n,A,B), V=spin(seed,X,Y)
  const G=solve(U,V), H=solve(V,U)
  require(eq(mul(G,H),I) && eq(mul(H,G),I),'conjugator inverse')
  require(eq(mul(A,G),mul(G,X)) && eq(mul(B,G),mul(G,Y)),'conjugacies')
  require(!eq(mul(A,G),mul(G,Y)),'interchanged generators')
  report('invertible spin and conjugator, both seeds recovered, products '+products)
}
