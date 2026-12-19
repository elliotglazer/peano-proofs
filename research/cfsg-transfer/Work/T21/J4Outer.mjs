/* Additional J4 checks using exactly the affine coordinates of the J4 test.
   node Work/T21/J4Outer.mjs. No large degree matrix data needed here. */
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
const bytes=readFileSync(new URL('../../HighRank/quasithin/j4/certificate.json',import.meta.url));
console.log('J4 affine certificate',createHash('sha256').update(bytes).digest('hex'));
const d=JSON.parse(bytes), range=n=>Array.from({length:n},(_,i)=>i);
const dec=s=>{
  assert(/^[0-9a-f]{36}$/.test(s));
  const M=range(12).map(i=>parseInt(s.slice(33-3*i,36-3*i),16));
  assert.equal(M[11],2048);
  return M;
};
const A=d.g.map(dec), H=d.h[0].map(dec);
const parity=x=>{x^=x>>>8; x^=x>>>4; return 0x6996>>>(x&15)&1;};
const col=(M,x)=>M.reduce((y,t,i)=>y|(parity(x&t)<<i),0);
const row=(M,x)=>M.reduce((y,t,i)=>y^(x>>i&1?t:0),0);
const sorted=L=>L.sort((x,y)=>x-y);
function orbit(v,op,cap){
  const L=[v],S=new Set([String(v)]);
  for(let a of L)for(let M of A){
    const b=op(M,a),s=String(b);
    if(!S.has(s)){S.add(s);L.push(b);assert(L.length<=cap);}
  }
  assert.equal(L.length,cap);
  return L;
}
const pairs=orbit(22,col,276), rest=orbit(1,col,1771);
assert.deepEqual(sorted([...pairs,...rest]),range(2048).slice(1));
assert.equal(pairs.filter(x=>pairs.includes(x^22)).length,44);
const star=[22,124,147,322,341,650,718,787,914,970,993,1039,1178,1200,
  1235,1518,1526,1673,1730,1889,1936,1970,2022];
const stars=orbit(star,(M,x)=>sorted(x.map(t=>col(M,t))),24);
const I=range(24),e=I.map(i=>I.map(j=>{
  if(i===j)return 0;
  const c=stars[i].filter(t=>stars[j].includes(t));
  assert.equal(c.length,1);
  return c[0];
}));
assert.deepEqual(sorted(I.flatMap(i=>e[i].slice(i+1))),sorted(pairs));
for(let i of I)for(let j of I)for(let k of I)assert.equal(e[i][j]^e[j][k],e[i][k]);
let span=new Set([0]);
for(let u of e[0])for(let x of span)span.add(x^u);
assert.equal(span.size,2048);
const blocks=[];
for(let y=1;y<2048;y++){
  const P=I.filter(i=>parity(y&e[0][i])),Q=I.filter(i=>!P.includes(i));
  const B=P.length<Q.length?P:Q;
  assert([8,12].includes(B.length));
  if(B.length===8)blocks.push(B);
}
assert.equal(blocks.length,759);
assert.equal(new Set(blocks.map(String)).size,759);
const B=blocks[0],outside=I.filter(i=>!B.includes(i)),b=outside[0];
const through=blocks.filter(L=>L.includes(b)&&B.filter(i=>L.includes(i)).length===4);
const labels=through.map(L=>B.filter(i=>L.includes(i)).toString());
assert.equal(through.length,70);
assert.equal(new Set(labels).size,70);
function separate(subfamily){
  const bits=outside.map(i=>subfamily.map(L=>+L.includes(i)).join(''));
  assert.equal(new Set(bits).size,16);
}
separate(through);
assert.throws(()=>separate(through.slice(0,3)),assert.AssertionError);
console.log('linear orbits 276,1771; stars',stars.length,'span',span.size,
  'octads',blocks.length,'tested',through.length,'signatures distinct 16');
const planes=orbit(d.plane,(M,x)=>sorted(x.map(t=>row(M,t))),15180);
const fixed=planes.filter(P=>H.every(M=>P.every(x=>P.includes(row(M,x)))));
assert.deepEqual(fixed,[d.plane]);
const perm=H.map(M=>d.plane.map(x=>d.plane.indexOf(row(M,x))));
assert.deepEqual(perm,[[1,0,2],[0,2,1],[0,1,2]]);
const weights=[1,15180,3400320,32643072,28336,54405120,82575360];
const total=weights.reduce((a,b)=>a+b);
assert.equal(total,173067389);
const valid=range(64).filter(m=>total%weights.slice(1).reduce(
  (s,x,i)=>s+(m>>i&1?x:0),1)===0);
assert.deepEqual(valid,[0,63]);
assert.equal(759*40320*16,2*501397585920/2048);
console.log('dividing subsets',valid,'fixed planes',fixed.length,
  'induced',JSON.stringify(perm),'normalizer ratio at most 2');
