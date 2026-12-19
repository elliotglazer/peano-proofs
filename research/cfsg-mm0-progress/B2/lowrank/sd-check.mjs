// Exact checks for sd-columns and sd-twist. Run with Node, with no dependencies.
import assert from 'node:assert/strict'

const small = [
  [3,2,11],[-5,3,-125],[7,2,55],[-9,3,-729],[11,6,99],[-13,6,-2197],
  [-17,2,-4913],[19,9,171],[23,3,391],[-25,6,-15625],[27,14,243]
]
const abs = n => n < 0n ? -n : n
const gcd = (a,b) => b === 0n ? abs(a) : gcd(b,a%b)
const twoPart = n => abs(n) & -abs(n)
const candidates = h => {
  const m = twoPart(h+1n), N = h*h*(h*h-1n)
  const out = []
  // A signed divisor and its complementary signed divisor.
  for (let j=1n; j*j<=N; ++j) if (N%j===0n) {
    for (const d of new Set([j,-j,N/j,-N/j])) {
      const x = h*h-d, yy = x*(x-1n)
      if (yy%d!==0n) continue
      const y = yy/d
      if ([x,y,x+y-1n,x+y,x-1n].some(v => abs(v)<=1n)) continue
      if ((x-h-2n*m)%(4n*m) || (y-1n-2n*m)%(4n*m)) continue
      const a = (x-h)**2n, b = x*(x-1n), g = gcd(a,b)
      assert(a>0n && b>0n)
      out.push({x,y,a:a/g,b:b/g})
    }
  }
  return out.sort((u,v) => Math.sign(Number(u.a*v.b-u.b*v.a)))
}
const quotient = (a,b) => {
  assert.notEqual(b,0n)
  return b<0n ? [-a,-b] : [a,b]
}
const sum = terms => terms.reduce(([a,b],[c,d])=>[a*d+b*c,b*d],[0n,1n])
const equal = ([a,b],[c,d])=>assert.equal(a*d,b*c)
let total=0
for (const [H,count,X] of small) {
  const h = BigInt(H), q = abs(h), m = twoPart(h+1n)
  const list = candidates(h), {x,a,b} = list[0]
  assert.equal(list.length,count)
  assert.equal(x,BigInt(X))
  if (h===3n) equal([a,b],[32n,55n])
  else assert(4n*a>3n*b)
  assert(a*(2n*m-1n)*(h>0n ? 1n:q-1n) > 4n*b*(h>0n ? 1n:q))
  assert(list.some(({x,y})=> x===h**3n && y===-h*(h*h+h+1n)))
  for (const {x,y,a,b} of list) {
    total++
    const d = [1n,y,x,x+y-1n,x+y,x-1n]
    const z2 = [1n,1n,h*h,h*h,(h+1n)**2n,(h-1n)**2n]
    const tr = coeff => sum(coeff.map((v,i)=>quotient(BigInt(v)*z2[i],d[i])))
    equal(tr([1,0,-1,0,0,1]),[a,b])
    equal(tr([0,1,0,-1,0,1]),[a,b])
    equal(tr([1,0,0,1,-1,0]),[a*(h+1n),b*(h-1n)])
    equal(tr([0,1,1,0,-1,0]),[a*(h+1n),b*(h-1n)])
    if (x===h**3n) equal([h*(h-1n)*(h+1n)**2n*b,a],[h*h*(h*h+h+1n),1n])
    if (h===3n && x===11n) equal([h*(h-1n)*(h+1n)**2n*b,a],[165n,1n])
  }
  console.log('h=%s  count=%d  minimizing X=%s  minimum=%s/%s',h,count,x,a,b)
}
console.log('Small case integer and class-product identities passed for %d candidates.',total)

// Independent exact model checks on a larger range of admissible signs, also
// allowing odd q which are not prime powers to stress the arithmetic.
for (let q=3n; q<=8191n; q+=2n) {
  const h = q%4n===3n ? q:-q
  const m = twoPart(h+1n), x = h**3n, y = -h*(h*h+h+1n)
  const idx = h*h*(h*h+h+1n)
  assert.equal(x*(x+y-1n),h*h*y)
  assert.equal(idx*(x-h)**2n,h*(h-1n)*(h+1n)**2n*x*(x-1n))
  assert.equal((x-h-2n*m)%(4n*m),0n)
  assert.equal((y-1n-2n*m)%(4n*m),0n)
  for (const [deg,val] of [[x,h],[y,1n],[x+y-1n,h],[x+y,h+1n],[x-1n,h-1n]])
    assert.equal((idx*val)%deg,0n)
  if (q>=29n) {
    if (m===4n) {
      assert(5n*(5n*q+1n)<31n*(q-5n))
      assert(576n<20n*q+1n && 64n<12n*q+1n)
      assert(16n*5n*q*7n*(q-1n)>4n*q*25n*(5n*q+1n))
    } else {
      assert(3n*(3n*q+1n)<15n*(q-3n))
      assert(4n*3n*q*15n*(q-1n)>4n*q*9n*(3n*q+1n))
    }
  }
}
console.log('Classical parameter identities passed for all 4095 odd q from 3 to 8191.')

// Native Mathieu group in the subgroup comparison. Use the two permutations
// in sd-models, with one character (hex) per image.
const id = '0123456789a'
function cycles(...lists) {
  const p = [...id]
  for (const a of lists)
    for (let i=0; i<a.length; i++) p[a[i]]=id[a[(i+1)%a.length]]
  return p.join('')
}
function product(g,h) {
  let s=''
  for (const i of h) s+=g[Number.parseInt(i,16)]
  return s
}
const z=cycles([1,9],[3,10],[4,6],[7,8])
const a=cycles([0,3,2,7],[1,4,5,8])
const M=new Set([id])
for (const g of M) for (const t of [z,a]) M.add(product(g,t))
assert.equal(M.size,7920)
assert.equal(product(z,z),id)
const cent=[...M].filter(g=>product(z,g)===product(g,z)).length
const inv=[...M].filter(g=>g!==id && product(g,g)===id).length
assert.equal(cent,48)
assert.equal(inv*cent,M.size)
console.log('Native Mathieu order=%d, involutions=%d, centralizer=%d',M.size,inv,cent)

// sd-trivial §4. Enumerate after the field and torus restrictions, including
// every degree divisibility from the involution class sum.
const torusExceptions=[]
for (const h of [11n,-9n,31n,-29n]) {
  const k=abs(h-1n)/2n, H=2n*abs(h)*(h*h-1n)
  for (const {x,y,a,b} of candidates(h)) {
    const num=h*(h-1n)*(h+1n)**2n*b
    if (num%a) continue
    const r=num/a
    if ([[x,h],[y,1n],[x+y-1n,h],[x+y,h+1n],[x-1n,h-1n]]
        .some(([deg,v])=>(r*v)%deg)) continue
    if ((r*H)%(120n*k)) continue
    torusExceptions.push([h,x,y,r])
    const L=quotient(-H*k,3n*r)
    for (const xj of [x,x+y-1n]) {
      const [n,d]=sum([quotient(-1n,y),quotient(-h*h,xj),
                       quotient((h+1n)**2n,y+xj)])
      assert.notEqual(n*L[1],d*L[0])
    }
    const [n,d]=sum([quotient(L[0],L[1]*(h+1n)**2n),quotient(-1n,x+y)])
    assert(n!==0n && d%n!==0n)
  }
}
torusExceptions.sort((u,v)=>Number(v[0]-u[0] || u[1]-v[1]))
assert.deepEqual(torusExceptions,[
  [11n,99n,441n,19845n],[11n,451n,-615n,16605n],
  [-9n,135n,-335n,5025n],[-29n,667n,2553n,625485n]
])
console.log('Trivial odd core: all 4 residual A5 torus cases excluded.')

// sd-inverted §§3–4. Check the two exact rational expressions before using
// the polynomial factorization, plus the complete small-parameter lists.
for (const [H] of small) {
  const h=BigInt(H)
  for (const {x,y,a,b} of candidates(h)) {
    if (y!==-1n) {
      equal(sum([[-1n,1n],quotient(-1n,y),quotient(4n,y+1n)]),
            quotient(-1n*(x-h)**2n*(x+h)**2n,x*(x-1n)*(x*x-2n*x+h*h)))
      equal(quotient(-2n*h*h*(h+1n)**2n*a,h*(h-1n)*(h+1n)**2n*b),
            quotient(-2n*h*(x-h)**2n,(h-1n)*x*(x-1n)))
      assert.equal((h-1n)*(x+h)**2n-2n*h*(x*x-2n*x+h*h),-(h+1n)*(x-h)**2n)
    }
  }
}
const h9=-9n, e9=3n, list9=candidates(h9)
assert.deepEqual(list9.map(({x})=>x).sort((u,v)=>Number(u-v)),[-729n,71n,135n])
for (const {a,b} of list9) {
  const n=e9*e9*h9*(h9-1n)*(h9+1n)**2n*b
  assert.equal(n/gcd(n,a)%3n,0n)
}
let excluded=0
for (const h of [11n,-13n,19n]) {
  const e=abs(h+1n)/4n
  assert.equal(twoPart(h+1n),4n)
  for (const {x} of candidates(h)) {
    assert.notEqual((x-h)%(8n*e*e),0n)
    excluded++
  }
}
console.log('Inverted odd core: all %d small candidates excluded.',excluded+list9.length)
