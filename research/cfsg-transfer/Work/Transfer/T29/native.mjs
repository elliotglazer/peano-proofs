// node native.mjs CHECKOUT [zero-based indices]
// CHECKOUT must contain the pinned CFSG/ and Certificates/ trees.
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'
import {join} from 'node:path'
import {babyTest} from './baby.mjs'

const local = s => readFileSync(new URL(s,import.meta.url),'utf8')
const pin = new Map(local('objects.tsv').trim().split(/\r?\n/).map(s=>s.split('\t')))
const rows = JSON.parse(local('../../../Shared/catalogue_data/words.json')).rows
const dir = process.argv[2]
if(!dir) throw Error('Expected AxiomMath/CFSG checkout')
const files = new Map()
function read(name) {
  if(!pin.has(name)) throw Error('Unknown source '+name)
  if(!files.has(name)) {
    const bytes=readFileSync(join(dir,name))
    const id=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')
    if(pin.get(name)!==id) throw Error('Wrong blob or line endings '+name)
    files.set(name,bytes.toString('utf8'))
  }
  return files.get(name)
}

const todo = process.argv.length>3 ? process.argv.slice(3).map(Number) :
  Array.from({length:25},(_,i)=>i)
for(const i of todo) {
  if (!Number.isInteger(i) || i<0 || i>24) throw Error('Expected index 0 to 24')
  if (i===23) {
    const images=local('../../../B7/data/ThImages.txt').replace(/\r\n/g,'\n')
    const std=JSON.parse(local('../../../B7/data/sporadic.json')).Th.std
    const source=read('CFSG/Sporadic/Bridge/ThStd.txt').trim().split('\n')
      .map(line=>line.trim().split(/\s+/).map(Number))
    if(images!==read('CFSG/Sporadic/Bridge/ThImages.txt') ||
       JSON.stringify(std)!==JSON.stringify(source)) throw Error('Thompson input mismatch')
  }
  if(i===24) babyTest(read,rows[i],console.log)
  else console.log(fixedTest(read,rows,i))
}
if(process.argv.length===3 && files.size!==pin.size) throw Error('Unused source')

// Fixed source comparison. Read the pinned sources as data only.
function fixedTest(read, rows, index) {
  const row = rows[index], label = row.name
  const require = (ok, msg) => { if (!ok) throw new Error(label + ': ' + msg) }
  const eq = (a,b) => a.length === b.length && a.every((x,i)=>x === b[i])
  const ints = s => (s.match(/-?\d+/g) ?? []).map(Number)
  const words = s => s.trim().split('\n').map(ints)
  const unpack = s => Array.from(s.matchAll(/\((\d+), (true|false)\)/g),
                                m => 2 * Number(m[1]) + Number(m[2] === 'false'))
  const signed = z => {
    require(Number.isInteger(z) && z !== 0, 'bad signed letter')
    return 2 * (Math.abs(z)-1) + Number(z < 0)
  }
  const br = 'CFSG/Sporadic/Bridge/'
  const dat = 'Certificates/Data/CFSGNative/'
  const native = read('CFSG/Blueprint/NativeSporadic.lean')
  let d, p, I, seeds, mul, inverse, C
  if (index < 5) {
    d = Number(label.slice(1))
    I = Array.from({length:d},(_,i)=>i)
    mul = (a,b) => b.map(i=>a[i])
    inverse = a => I.map(k=>a.indexOf(k))
    const cycle = c => {
      const f = I.slice()
      c.forEach((v,i)=>{ f[v] = c[(i+1)%c.length] })
      return f
    }
    seeds = native.split('\n').slice(29+index*4,31+index*4).map(line =>
      Array.from(line.matchAll(/List\.formPerm \[([,\d ]+)\]/g), m=>cycle(ints(m[1]))).reduce(mul,I))
  } else {
    const name = index===14 ? 'ON' : index===20 ? 'Fi24prime' : label
    const n = native.split('def ' + name + 'Seed1 : String')[1]
    const [q,size,mode] = ints(n.split('seedMonoid ')[1].split(name)[0])
    p = q
    d = size
    require(p >= 2 && p<=11 && d>=7 && d<=781, 'matrix specification')
    const decode = s => {
      const body = s.slice(s.indexOf('\n') + 1)
      const t = mode === 1 ? Array.from(body.replace(/[ \t\n\r\v\f]/g,'')) :
        body.split(/[ \t\n\r\v\f]+/).filter(Boolean)
      require(t.length === d*d && t.every(x=>/^\d+$/.test(x)), 'input shape')
      return Uint8Array.from(t,x=>Number(x)%p)
    }
    seeds = Array.from(n.matchAll(/include_str "Data"\/"([^"]+)"/g)).slice(0,2)
      .map(m=>decode(read('CFSG/Blueprint/Data/'+m[1])))
    if (index===8) C = decode(read(br+'J4Conj.txt'))
    I = new Uint8Array(d*d)
    for(let i=0; i<d; ++i) I[i*(d+1)] = 1
    mul = (a,b) => {
      if (p<=3) return packedProduct(a,b,d,p)
      const c = new Uint8Array(d*d), acc = new Int32Array(d)
      for(let i=0; i<d*d; i+=d) {
        acc.fill(0)
        for(let k=0; k<d; ++k) {
          const t=a[i+k]
          if(t) for(let j=0; j<d; ++j) acc[j] += t*b[k*d+j]
        }
        for(let j=0; j<d; ++j) c[i+j] = acc[j]%p
      }
      return c
    }
    inverse = a => {
      const e = I.slice(), m=a.slice()
      for(let k=0; k<d; ++k) {
        let i=k
        while(i<d && !m[i*d+k]) ++i
        require(i<d, 'singular')
        for(const f of [m,e]) for(let j=0; j<d; ++j) {
          const t=f[i*d+j]
          f[i*d+j]=f[k*d+j]
          f[k*d+j]=t
        }
        let s=1
        while((s*m[k*d+k])%p !== 1) ++s
        for(const f of [m,e]) for(let j=0; j<d; ++j) f[k*d+j]=(s*f[k*d+j])%p
        for(let r=0; r<d; ++r) if (r!==k && m[r*d+k]) {
          const t=p-m[r*d+k]
          for(const f of [m,e]) for(let j=0; j<d; ++j)
            f[r*d+j]=(f[r*d+j]+t*f[k*d+j])%p
        }
      }
      return e
    }
  }
  const pairs = a => {
    const b = inverse(a)
    require(eq(mul(a,b),I) && eq(mul(b,a),I), 'bad inverse')
    return [a,b]
  }
  const evaluate = (table,w) => {
    require(w.every(k=>Number.isInteger(k) && k>=0 && k<table.length && table[k]), 'bad code')
    return w.length ? w.map(k=>table[k]).reduce(mul) : I
  }
  require(seeds.length===2 && seeds.every(a=>!eq(a,I)), 'bad seeds')
  const base = seeds.flatMap(pairs)
  let tuple, reverse
  if(index<3) {
    const proof=read(br+label+'.lean')
    tuple = ['alpha','beta'].map(n=>evaluate(base,
      unpack(proof.split('theorem '+n+'_eq :')[1].split(':= by')[0])))
    reverse = proof.split('def genWord ')[1].split('\n\n')[0].split('else').map(unpack)
  } else if (index===6) {
    const src=read(br+'J2NativeData.lean')
    const w=n=>unpack(src.split('def w'+n+' :')[1].split('\n\n')[0])
    tuple = ['Al','Be'].map(n=>evaluate(base,w(n)))
    reverse = [w('A'),w('B')]
  } else if(row.generators===2) {
    const b = [3,4].includes(index) ? 3 : 2
    tuple = [base[0],base[b]]
    reverse = [[0],[b]]
  } else {
    const parse = (s,n,f) => Array.from(
      s.split('def '+n+' ')[1].split('\n\n')[0].split(':=').at(-1).matchAll(/\[([^\[\]]*)\]/g),
      m=>f(m[1]))
    if(index===13) {
      const suz = read('Certificates/Data/Kernel/Spor/SuzBridge.lean')
      tuple = parse(suz,'imgWords',unpack).map(w=>evaluate(base,w))
      reverse = parse(suz,'surjWords',unpack)
    } else if(index===23) {
      const hex=read(br+'ThImages.txt').trim().split(/\s+/)
      require(hex.length===8*d && hex.every(t=>t.length===62), 'bad hex')
      const X = hex.map(t=>BigInt('0x'+Array.from(t).reverse().join('')))
      tuple=Array.from({length:8},(_,i)=>Uint8Array.from(I,(_,k)=>
        Number(X[i*d+Math.floor(k/d)]>>BigInt(k%d)&1n)))
      reverse=words(read(br+'ThStd.txt')).map(w=>w.map(signed))
    } else {
      let table=base
      if([20,21,22].includes(index)) {
        const f=dat+(index===20?'Fi24':label)+'/Data.lean'
        table=[]
        const wds=parse(read(f),index===21?'words':'chainWords',ints)
        for(const w of wds) {
          const g=evaluate(base.concat(table),w.map(signed))
          table.push(...pairs(g))
        }
      }
      if(index===15) {
        const program=read(dat+'Co1/Data.lean')
        const reg=[0,1].map(i=>evaluate(base,ints(program.split('w'+i+' := [')[1].split(']')[0]).map(signed)))
        for(const m of program.matchAll(/\.(iv|mu) (\d+) (\d+)(?: (\d+))?/g)) {
          const [i,j,k]=m.slice(2).map(Number)
          if(m[1]==='iv') reg[j]=pairs(reg[i])[1]
          else reg[k]=mul(reg[i],reg[j])
        }
        table=ints(program.split('sel := #[')[1].split(']')[0]).flatMap(i=>pairs(reg[i]))
      }
      const source = ({8:br+'J4', 12:dat+'Bridge/SurjDRu', 14:dat+'Bridge/ONGPL',
        15:dat+'Bridge/SurjDCo1', 17:dat+'Bridge/SurjDCo3', 19:dat+'Bridge/Fi23GPL',
        20:br+'Fi24', 21:dat+'Bridge/HN', 22:br+'Ly'})[index]
      const images=words(read(source+'Images.txt'))
      tuple=images.map(w=>evaluate(table,[8,14,19].includes(index)?w.map(signed):w))
      reverse=words(read(source+(index===8?'Std':'Surj')+'.txt')).map(w=>w.map(signed))
    }
  }
  require(tuple.length===row.generators && tuple.some(a=>!eq(a,I)), 'bad tuple')
  const images=tuple.flatMap(pairs)
  for(const [i,w] of row.words.entries())
    require(eq(evaluate(images,w),I),'relator '+i)
  require(reverse.length===2, 'reverse length')
  if(C) pairs(C)
  for(let i=0;i<2;++i) {
    const t=evaluate(images,reverse[i])
    require(C ? eq(mul(seeds[i],C),mul(C,t)) : eq(seeds[i],t),'recovery '+i)
  }
  // Each changed relator or reverse word appends a nonidentity image.
  const nz=images.findIndex(y=>!eq(y,I))
  require(!eq(evaluate(images,row.words[0].concat(nz)),I), 'false relation')
  require(!eq(evaluate(images,reverse[0].concat(nz)),evaluate(images,reverse[0])), 'false recovery')
  if(index===23) {
    const x=mul(seeds[0],seeds[1]), y=mul(x,seeds[1])
    const z=evaluate([x,y],Array.from('00010010011',Number))
    let t=z
    for(let k=0;k<4;++k) t=mul(mul(t,t),z)
    require(!eq(z,I) && eq(t,I),'order 31')
  }
  return [index,label,d,p||'perm',tuple.length,row.words.length,reverse.map(w=>w.length).join('/'),
          C?'conjugate':index===23?'containment+31':'equal'].join(' ')
}

// Two masks per block of columns store entries 1 and 2 respectively.
// In F_3 the sum has +1 at (0,+), (+,0), (-,-), and -1 symmetrically.
function packedProduct(a,b,d,p) {
  const w=(d+31)>>5, length=d*w
  const pos=new Int32Array(length), neg=new Int32Array(length)
  const u=new Int32Array(length), v=new Int32Array(length)
  for(let i=0; i<d; ++i) for(let j=0; j<d; ++j) {
    const k=i*w+(j>>5)
    if(b[i*d+j]===1) pos[k]|=1<<j
    if(b[i*d+j]===2) neg[k]|=1<<j
  }
  for(let i=0; i<d; ++i) for(let k=0; k<d; ++k) {
    const t=a[i*d+k]
    if(!t) continue
    const f=t===1 ? pos : neg, g=t===1 ? neg : pos
    let l=i*w, m=k*w
    if(p===2) for(let j=0;j<w;++j) u[l++] ^= pos[m++]
    else for(let j=0;j<w;++j,++l,++m) {
      const x=u[l], y=v[l], r=f[m], s=g[m], c=~(x|y), h=~(r|s)
      u[l]=(c&r)|(h&x)|(y&s)
      v[l]=(c&s)|(h&y)|(x&r)
    }
  }
  const out=new Uint8Array(d*d)
  for(let i=0; i<d; ++i) for(let j=0; j<d; ++j) {
    const k=i*w+(j>>5)
    out[i*d+j]=((u[k]>>>j)&1)+2*((v[k]>>>j)&1)
  }
  return out
}
