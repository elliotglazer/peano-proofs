
/**
 * B3.6, finite Fourier and signed-degree calculation for the unitary Sylow group.
 * Run with Node >= 18. No packages or generated certificates are needed.
 * The small Gram entries and their determinants are integers below 2^53.
 * All degree equations, comparisons and branching use exact BigInt arithmetic.
 */
import assert from 'node:assert/strict'

const range = n => Array.from({length: 2*n+1}, (_,i) => i-n)
const square = x => x*x
const subtract = (v,w) => v.map((x,i) => x-w[i])
const rotate = ([b,x,u,v,w,z]) => [b,x,v,w,z,u]
const signature = row => row.join(',')

// The two nonnegative tail invariants and the principal minors of a 3x3 matrix.
function feasible([A,B,C,L,M,N,D,E]) {
  return A >= 0 && B >= 0 && C >= 0 && D >= 0 && E >= 0 &&
    A*B >= L*L && A*C >= M*M && B*C >= N*N &&
    A*B*C+2*L*M*N >= A*N*N+B*M*M+C*L*L
}
const initial = [15,15,208,-1,0,48,16,16]
const candidates = []
for (const b of range(3)) for (const x of range(3))
for (const u of range(4)) for (const v of range(4))
for (const w of range(4)) for (const z of range(4)) {
  const y = u+v+w+z
  const a = x+y
  const row = [b,x,u,v,w,z]
  if (a < 0 || (b-a)%4 !== 0 || row.every(t => !t)) continue
  const orbit = [row]
  for (let r=rotate(row); signature(r)!==signature(row); r=rotate(r)) orbit.push(r)
  if (orbit.some(r => signature(r) < signature(row))) continue
  const n = orbit.length
  const contribution = [b*b,x*x,y*y,b*x,b*y,x*y,
    square(u-v+w-z),square(u-w)+square(v-z)].map(t => n*t)
  if (feasible(subtract(initial,contribution))) candidates.push({a,b,x,orbit,n,contribution})
}
candidates.sort((p,q) => q.n-p.n || q.a-p.a)

// Replay all 21 entries of the full Gram matrix at a leaf. This is a separate
// check on the eight invariant coordinates used for pruning the search.
function checkGram(profile) {
  const rows = [[1,1,0,0,0,0], ...profile.flatMap(o => o.orbit)]
  for (let i=0; i<6; ++i) for (let j=0; j<=i; ++j) {
    const actual = rows.reduce((s,r) => s+r[i]*r[j],0)
    assert.equal(actual, i===j ? 16 : j===0 ? 0 : 12)
  }
}
const profiles = []
let gramNodes = 0
function enumerate(residue, start, profile) {
  gramNodes++
  assert(profile.length <= 96)
  if (residue.every(x => x===0)) {
    checkGram(profile)
    profiles.push(profile)
    return
  }
  for (let i=start; i<candidates.length; ++i) {
    const r = candidates[i]
    if ((r.n===2 && residue[7]>0) || (r.n===1 && residue[6]+residue[7]>0)) break
    const next = subtract(residue,r.contribution)
    if (feasible(next)) enumerate(next,i,[...profile,r])
  }
}
enumerate(initial,0,[])

const abs = x => x<0n ? -x : x
const cross = ([i,j,k],[l,m,n]) => [j*n-k*m,k*l-i*n,i*m-j*l]
const dot = (v,w) => v.reduce((s,x,i) => s+x*w[i],0n)
const standard = [[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]]
const stats = {gramNodes, candidates:candidates.length, profiles:profiles.length,
  degreeNodes:0, interval:0, linear:0, forced:0, split:0, depth:0, maxEndpoint:0}

function variable({a,b,x,n}) {
  // The signed multiplicity m of each nontrivial linear character of W.
  // m0=m+b and c=4*m+(b-a)/4.  The nonzero regular summand is required.
  const upperNegative = Math.min(-1,-1-b,-1+Math.floor((a-b)/16))
  const lowerPositive = Math.max(1,1-b,1+Math.ceil((a-b)/16))
  const lo = BigInt(64*upperNegative+4*b-3*a)
  const hi = BigInt(64*lowerPositive+4*b-3*a)
  assert(lo<0n && hi>0n && (lo-hi)%64n===0n)
  return {v:[a,b,x].map(BigInt), n:BigInt(n), lo, hi}
}

// Endpoints are denominators. A singleton is encoded by lo===hi.
// Each interval contains the reciprocals of all still allowed signed degrees.
const directions = [[1,0],[0,1],[1,1],[1,-1],[1,2],[1,-2],
  [2,1],[2,-1],[3,1],[3,-1],[4,1],[4,-1]].map(t => t.map(BigInt))
function intervalFailure(vars) {
  const den = vars.reduce((s,r) => s*abs(r.lo*r.hi),1n)
  for (const [p,q] of directions) {
    let min=(p+4n*q)*den, max=min
    for (const {v:[a,b,x],n,lo,hi} of vars) {
      const w = n*a*a*(p*b+q*(5n*x-a))
      const left=w*(den/lo), right=w*(den/hi)
      min += left<right ? left : right
      max += left<right ? right : left
    }
    if (min>0n || max<0n) return true
  }
  return false
}

function exclude(vars,depth=0) {
  stats.degreeNodes++
  stats.depth=Math.max(stats.depth,depth)
  assert(depth<=128, 'unresolved depth')
  for (const {lo,hi} of vars) {
    assert(abs(lo)<10000000n && abs(hi)<10000000n)
    stats.maxEndpoint=Math.max(stats.maxEndpoint,Number(abs(lo)),Number(abs(hi)))
  }
  if (intervalFailure(vars)) {
    stats.interval++
    return
  }
  const free=vars.filter(r => r.lo!==r.hi)
  let S=[1n,1n,1n]
  for (const {lo,hi,n,v} of vars) {
    if (lo===hi) S=S.map((s,i) => s+n*lo*v[i])
  }
  const vectors = [...standard,...free.map(r => r.v)]
  for (const x of vectors) for (const y of vectors) {
    const f=cross(x,y)
    const active=free.filter(r => dot(f,r.v)!==0n)
    const target = -dot(f,S)
    if (!active.length && target!==0n) {
      stats.linear++
      return
    }
    if (active.length===1) {
      const r=active[0]
      const k=r.n*dot(f,r.v)
      const d=target/k
      if (k*d!==target || (d-r.lo)%64n!==0n || (d>r.lo && d<r.hi)) {
        stats.linear++
        return
      }
      stats.forced++
      return exclude(vars.map(t => t===r ? {...r,lo:d,hi:d} : t),depth+1)
    }
  }
  // Completeness uses only that this split checks the nearest endpoint and
  // all remaining values. The score merely determines the order of splits.
  let chosen, endpoint, scoreNum=-1n, scoreDen=1n
  for (const r of free) {
    const [a,b,x]=r.v
    const d=r.hi<=-r.lo ? r.hi : r.lo
    const score=r.n*a*a*(4n*abs(b)+abs(5n*x-a))
    if (score*scoreDen>scoreNum*abs(d)) {
      scoreNum=score
      scoreDen=abs(d)
      chosen=r
      endpoint=d
    }
  }
  assert(chosen, 'unexcluded assignment')
  stats.split++
  const fixed={...chosen,lo:endpoint,hi:endpoint}
  const rest=endpoint>0n ? {...chosen,hi:endpoint+64n} : {...chosen,lo:endpoint-64n}
  for (const next of [fixed,rest]) {
    exclude(vars.map(r => r===chosen ? next : r),depth+1)
  }
}
for (const profile of profiles) exclude(profile.map(variable))
assert.equal(stats.candidates,28)
assert.equal(stats.profiles,56)
assert.equal(stats.degreeNodes,stats.interval+stats.linear+stats.forced+stats.split)
assert.equal(stats.interval+stats.linear,stats.profiles+stats.split)
console.log('Excluded every profile with a regular Sylow summand',stats)
